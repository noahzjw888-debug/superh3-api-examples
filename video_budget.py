#!/usr/bin/env python3
"""Compare public SuperH3 video estimates or refresh the public demo's snapshot."""

import argparse
import json
import time
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from decimal import Decimal
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen


BASE = "https://superh3.com/api/v1"
SNAPSHOT = Path(__file__).with_name("video-prices.json")
BEIJING = timezone(timedelta(hours=8))
UNIT = 1_000_000


@dataclass(frozen=True)
class Plan:
    family: str
    billing: str
    model: str
    resolution: str
    seconds: range


PLANS = (
    Plan("magi", "per_video", "bb77a5f5-6a83-4308-b45e-a6139f8ea1a6", "1080P", range(4, 31)),
    Plan("magi", "per_second", "d4378a31-5380-433a-81a0-32492b8eccd1", "1080p", range(4, 31)),
    Plan("muse", "per_video", "24c88000-e38a-4c39-9e15-5bae1ce5d436", "720p", range(10, 11)),
    Plan("muse", "per_video", "e27054a7-4b57-41ef-8308-81a749092ee1", "720p", range(20, 21)),
    Plan("muse", "per_video", "1b0cbfb3-e6f6-4987-b8c4-cd1e160f7c45", "720p", range(30, 31)),
    Plan("muse", "per_video", "007ad726-3ebb-43b1-b918-5afd6d98b40f", "720p", range(40, 41)),
    Plan("muse", "per_video", "ff7f29ad-eabe-4a82-b6b0-d7a7aa6f4fca", "720p", range(50, 51)),
    Plan("muse", "per_video", "d2c8afb2-08a9-4b78-bf8a-f9be2384314f", "720p", range(60, 61)),
)


def public_json(path, **params):
    query = "?" + urlencode(params) if params else ""
    request = Request(BASE + path + query, headers={
        "Accept": "application/json",
        "User-Agent": "SuperH3-Video-Budget/1.0",
    })
    for attempt in range(2):
        try:
            with urlopen(request, timeout=12) as response:
                return json.load(response)
        except HTTPError as exc:
            if attempt or exc.code not in (429, 500, 502, 503, 504):
                raise
        except (URLError, TimeoutError):
            if attempt:
                raise
        time.sleep(2)


def active_catalog():
    billing = public_json("/config")["billing"]
    if billing.get("unit") != "microcredits" or billing.get("microcredits_per_credit") != UNIT:
        raise ValueError("Unexpected billing unit in the public configuration")
    rows = public_json("/products")["data"]
    if not isinstance(rows, list):
        raise ValueError("Unexpected public catalogue response")
    return {
        row["id"]: row for row in rows
        if all(row.get(key) is True for key in ("available", "enabled", "priced"))
    }


def estimate(plan, seconds):
    response = public_json("/products/video-estimates", resolution=plan.resolution, seconds=seconds)
    data = response["data"]
    if not isinstance(data, dict):
        raise ValueError("Unexpected public estimate response")
    if plan.model not in data:
        return None
    result = data[plan.model]
    amount = result.get("cost_microcredits", result.get("cost"))
    if (type(amount) is not int or amount <= 0
            or result.get("cost", amount) != amount
            or str(result.get("resolution", "")).casefold() != plan.resolution.casefold()
            or Decimal(str(result.get("seconds", 0))) != seconds):
        raise ValueError(f"Unexpected public estimate for {plan.family} at {seconds}s")
    return {
        "family": plan.family,
        "billing": plan.billing,
        "model": plan.model,
        "resolution": plan.resolution,
        "seconds": seconds,
        "cost_microcredits": amount,
    }


def estimates(catalogue, requests):
    requests = [(plan, seconds) for plan, seconds in requests if plan.model in catalogue]
    with ThreadPoolExecutor(max_workers=3) as workers:
        results = workers.map(lambda pair: estimate(*pair), requests)
        return [result for result in results if result is not None]


def refresh():
    catalogue = active_catalog()
    samples = (4, 5, 6, 10, 15, 20, 25, 30, 40, 50, 60)
    requests = [(plan, seconds) for plan in PLANS for seconds in samples if seconds in plan.seconds]
    rows = estimates(catalogue, requests)
    payload = {
        "schema": 1,
        "microcredits_per_credit": UNIT,
        "catalogue_count": len(catalogue),
        "estimates": rows,
    }
    now = datetime.now(BEIJING).replace(microsecond=0)
    if SNAPSHOT.exists():
        previous = json.loads(SNAPSHOT.read_text(encoding="utf-8"))
        verified_at = datetime.fromisoformat(previous.pop("verified_at"))
        if payload == previous and timedelta(0) <= now - verified_at < timedelta(hours=12):
            print(f"Checked {len(rows)} estimates. The current snapshot is still fresh.")
            return
    payload["verified_at"] = now.isoformat()
    draft = SNAPSHOT.with_suffix(".tmp")
    draft.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    draft.replace(SNAPSHOT)
    print(f"Published snapshot: {len(rows)} estimates across {len(catalogue)} catalogue options.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    subcommands = parser.add_subparsers(dest="mode", required=True)
    subcommands.add_parser("refresh", help="Update the static preview from anonymous GET requests")
    compare = subcommands.add_parser("compare", help="Estimate a batch without creating tasks")
    compare.add_argument("family", choices=("magi", "muse"))
    compare.add_argument("--seconds", required=True, type=int)
    compare.add_argument("--count", type=int, default=1)
    options = parser.parse_args()

    try:
        if options.mode == "refresh":
            refresh()
            return 0
        if not 1 <= options.count <= 10_000:
            parser.error("--count must be between 1 and 10000")
        plans = [(plan, options.seconds) for plan in PLANS
                 if plan.family == options.family and options.seconds in plan.seconds]
        if not plans:
            parser.error("MAGI-2 supports 4–30 seconds here, Muse offers 10/20/30/40/50/60s tiers")
        rows = estimates(active_catalog(), plans)
        if not rows:
            parser.exit(1, "No currently verified estimate for that specification.\n")
        for row in sorted(rows, key=lambda x: x["cost_microcredits"]):
            unit = Decimal(row["cost_microcredits"]) / UNIT
            name = "MAGI-2" if row["family"] == "magi" else "Muse Video"
            print(f"{name} {row['resolution'].upper()} {row['seconds']}s {row['billing']}: "
                  f"{unit:f} credits × {options.count} = {unit * options.count:f} credits")
    except (OSError, ValueError, ArithmeticError, KeyError, TypeError) as exc:
        parser.exit(1, f"Public price check failed: {exc}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
