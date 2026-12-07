# SuperH3 多模型 AI 工作台与 API / Multi-model AI Workbench

[Seedance 2.0 与 2.5：20 条视频预算 / 20-clip budget](SEEDANCE-BUDGET.md)


<!-- SUPERH3_WORKBENCH -->
SuperH3 集成聊天、图片、视频和音频模型。网页和 API 共用账户、积分与已有 API Key，各模型的能力、价格和开放状态以实时目录为准。

SuperH3 provides chat, image, video and audio models in one workbench. The website and API share a balance and the same personal API key. Read the live catalogue for model availability, parameters and prices.

[新版工作台 / Workbench](https://superh3.com/portal) · [聊天 / Chat](https://superh3.com/portal?view=chat) · [模型价格 / Model pricing](https://superh3.com/portal?view=prices) · [开放 API / Open API](https://superh3.com/portal?view=api) · [充值 / Add credits](https://superh3.com/portal?recharge=1)

## 多模型工作台 API / Multi-model workbench API

1. 使用 [GET /api/v1/products](https://superh3.com/api/v1/products) 读取目录。选择同时满足 `available`、`enabled` 和 `priced` 的条目，取其 `id`（模型 UUID）、`fields` 和 `pricing`。
2. 如需素材，用 Bearer API Key 调用 `POST /api/v1/product-media/{kind}`，将上传返回的 `id` 按引用顺序传入 `assets`。支持的素材类型及上限以模型规格为准。
3. 用 `model`（模型 UUID）、`prompt`、`parameters` 和 `assets` 调用 `POST /api/v1/product-tasks/quote`。按 Token 计费的 API 请求需要 `max_cost_microcredits`，表示本次最高消费。确认报价后，将相同参数、`quote_token`、`accepted_policy: true` 和预先保存的 `idempotency_key` 提交至 `POST /api/v1/product-tasks`。
4. 用 `GET /api/v1/product-tasks/{id}` 查询原任务。完成后读取 `result_text` 或 `results[].download_url`，下载本人任务结果时使用同一 API Key。网络结果不确定时查询原任务，保留原幂等 UUID。

Read the public catalogue and select an available, enabled and priced model UUID. Upload any references with your Bearer key and preserve their order. Quote the chosen specification, obtain the user's approval, then submit the same request with the quote token, policy acceptance and a persisted idempotency UUID. Set a maximum spend for token-priced API calls. Poll the original task and read its text or download the returned files.
<!-- /SUPERH3_WORKBENCH -->

## MAGI-2 与 Muse Video 估价 / Video budget examples

比较 MAGI-2 1080P 的按条和按秒计价，或估算 Muse Video 720P 的 10–60 秒价格。可以在浏览器选时长与镜头数，也可以运行 Python 或导入 n8n 工作流。

Compare per-clip and per-second MAGI-2 estimates at 1080P, or budget 10–60 second Muse Video clips at 720P. The price preview runs without an API key.

[在线预算工具 / Budget calculator](https://noahjson-superh3-minimax-h3-api.static.hf.space/budget.html) · [示例 / Code samples](VIDEO-BUDGET.md) · [核价数据 / Verified estimates](https://raw.githubusercontent.com/noahzjw888-debug/superh3-api-examples/main/video-prices.json)

**MiniMax H3 Ref2VA 支持批量视频创作 / Batch video creation with MiniMax H3 Ref2VA.**

[官网](https://superh3.com) · [价格](https://superh3.com/portal?view=prices) · [API文档](https://superh3.com/portal?view=api) · [完整接入包](https://superh3.com/agents/) · [GitHub](https://github.com/noahzjw888-debug/superh3-api-examples) · [Hugging Face](https://huggingface.co/spaces/Noahjson/SuperH3-MiniMax-H3-API)

SuperH3 提供按量计费的多模型托管服务，包含 MiniMax H3 视频生成。这里开源MIT客户端、MCP工具和文档，不包含官网后台、模型权重或免费计算资源。无需自行部署模型。MiniMax是模型品牌；SuperH3提供此服务的账号、托管、计费和支持。

SuperH3 is a hosted, usage-based multi-model service that includes MiniMax H3 video generation. This repository contains MIT clients, local MCP tools and documentation, without model weights or the private service backend. The MiniMax H3 video API model identifier is `superh3`.

## 积分、充值与 API 金额 / Credits, recharge and API amounts

| 项目 / Item | 规则 / Rule |
| --- | --- |
| 人民币充值 / CNY recharge | **1 元人民币 = 1 积分 / CNY 1 = 1 credit** |
| 美元充值 / USD recharge | **1 美元 = 6.7 积分 / USD 1 = 6.7 credits**，以实时配置和付款前确认值为准 / read the current config and checkout quote |
| API 消费单位 / API consumption unit | **100 万微积分 = 1 积分 / 1,000,000 microcredits = 1 credit** |

消费使用积分（`currency=CREDITS`），API 金额以整数微积分返回（`unit=microcredits`）。例：10 秒 768P 为 **0.50 积分 = 500000 微积分**；帮写一次为 **0.03 积分 = 30000 微积分**。美元仅为充值付款币种，不要把 0.03 积分读成 0.03 美元，也不要把消费价格再乘除 6.7。

Consumption uses credits, with integer microcredits in the API. A 10-second 768P video currently costs **0.50 credits = 500000 microcredits**; optional prompt assistance costs **0.03 credits = 30000 microcredits**. USD is a recharge payment currency, not the unit of a video or prompt-writing quote. The USD-to-credit ratio is the service's configured recharge conversion, not a market exchange-rate claim.

人民币使用支付宝，最低 5 元；美元使用 PayPal，当前最低 10 美元。固定或自填金额均以所选币种输入；付款前确认实付币种、金额和到账积分，每个订单锁定原确认值。已有余额、冻结和历史账单数值保持不变，不重复折算。

CNY checkout uses Alipay (minimum CNY 5); USD checkout uses PayPal (current minimum USD 10). Enter amounts in the selected payment currency. Each order locks its payment and credited quantity; existing balances, holds and historical charges keep their original numbers.

### 已接入智能体必须刷新 / Refresh existing integrations

开始新的收费操作前，重新读取 **`GET https://superh3.com/api/v1/config`**、`GET /api/v1/catalog` 和本次正式报价。读取 `billing.currency`、`billing.unit`、`billing.microcredits_per_credit`、`billing.credits_per_cny`、`billing.credits_per_usd_micros`；其中美元比例除以 1000000 得到每美元积分数。帮写读取 `prompt_assistant.price_microcredits`，仍须单独明确授权，默认不启用。

更新接入说明不会清除智能体的历史记忆或本地缓存。下次收费调用前须丢弃旧单位/旧兑换比例缓存，以实时配置和确认报价为准；不要重新创建已提交的任务或重算旧订单。用户未同意当前费用时不得提交。

Before a new paid operation, refresh live config, catalog and the formal quote; cached documentation is not a price lock. Divide `billing.credits_per_usd_micros` by 1000000 to obtain credits per USD. Refresh optional assistance pricing and obtain its separate explicit consent. Publishing these docs does not update an agent's old memory automatically. Preserve already-submitted tasks and their locked quotes.

兼容：`price_microyuan`、`*_microyuan` 是 **同一个整数值** 的旧别名；旧 `*_cny` 展示值为 1:1 人民币等值，不是另一笔收费。新集成优先用 `*_microcredits`。不要对旧字段再次乘以 100 万，或按美元比例再次换算。

Compatibility: legacy `*_microyuan` fields retain the **same integer value** as their `*_microcredits` equivalents. Legacy `*_cny` display values are 1:1 CNY equivalents, not additional charges. Prefer canonical microcredit fields; never scale either alias twice.

## MiniMax H3 视频规格 / MiniMax H3 video specifications

核对日期 / Checked: **2026-11-16 (Asia/Shanghai)**。先读 [GET /config](https://superh3.com/api/v1/config) 和 [实时价格](https://superh3.com/portal?view=prices)，提交前重新取得报价。以下是当前默认配置，后续以实时能力、账号额度与确认报价为准。

| 项目 / Item | 当前规则 / Current rule |
| --- | --- |
| 模式 / Mode | 全能参考 Ref2VA；单图也是参考生成 / One image is also a reference |
| 768P | **0.05 积分 / 输出视频秒**；15秒 0.75 积分 / 0.05 credits per output second; 15s = 0.75 credits |
| 1080P | **0.10 积分 / 输出视频秒**；15秒 1.50 积分；AI超分画质 / 0.10 credits per output second; AI upscaled |
| 480P | 当前未开放 / Currently unavailable |
| 时长 / Duration | 网页与API均为 **4–15秒整数** / Whole seconds on web and API |
| 画幅 / Aspect ratios | 16:9、9:16、1:1、4:3、3:4、21:9 |
| 参考 / References | **1–9张图片 + 最多3段音频**；音频每段至少2秒、合计最多15秒；无视频参考 / Images plus optional audio; no video references |
| 视频并发 / Video concurrency | 此处为 MiniMax H3 传统入口。核对该入口的运行额度，工作台各模型以各自规格为准 / Legacy MiniMax H3 limits are listed in the live config. Workbench models use their own limits |
| 结算 / Billing | 按输出秒冻结，成功扣款，确认失败解冻 / Hold the confirmed output-duration fee; capture on success, release on confirmed failure |
| 充值 / Recharge | 人民币使用支付宝，美元使用 PayPal；固定或自填金额 / CNY via Alipay, USD via PayPal; preset or custom amounts |

注册即会员，按量消费，无月费；实付充值余额永久有效。网页和API共用余额与并发。单图不保证固定为首帧；文生和首尾帧控制尚未开放。

Free membership on registration; pay as you go, without a monthly subscription. Paid recharge balance does not expire. A reference image is not a fixed first frame; text-only and first/last-frame control are unavailable.

**100 个 15 秒镜头合计 25 分钟素材。**实际用时取决于可用名额、排队、素材准备、各镜头生成和结果取回，完整短剧还需镜头衔接、剪辑与音画检查。

**100 fifteen-second shots total 25 minutes of footage.** Completion time depends on the selected model, queue and applicable limits.

**输出15秒不代表15秒内处理完成。** 当前没有发布可复现的延迟基准，不承诺固定完成时间。以任务实际排队、素材准备、生成和取片状态为准；未知百分比保持未知。视频与帮写结果结束后保留约15分钟，请按回执及时保存。

Output duration is not processing latency. No fixed completion time or current latency benchmark is published. Poll actual task status and save results within the receipt's retention period.

## 接入步骤 / Getting started

1. 在[官网](https://superh3.com)注册、充值，在[API页面](https://superh3.com/portal?view=api)创建个人Key；通过本机环境变量 `SUPERH3_API_KEY` 或可信客户端的密钥设置使用。
2. Base URL：`https://superh3.com/api/v1`，Bearer认证。先读取 `/config`、`/catalog` 和本人 `/me`。
3. 使用 `POST /uploads/image` 上传有权使用的图片（multipart字段 `file`），保留返回的本人素材UUID。音频使用 `/uploads/audio`。
4. `mode="reference"`，`references` 按绑定顺序传入UUID；保留原提示词、图片顺序、时长和画幅。

Register, recharge and create a personal key. Keep it in trusted local secret settings, out of public chats, repositories, browser frontend code and logs. Upload authorized media, then use owned asset UUIDs in binding order. The client code is MIT licensed; generation is a paid hosted service.

### Python：上传 → 报价 → 用户确认 → 提交

```sh
python superh3.py upload --kind image --file reference.png
# Replace ACTUAL_ASSET_UUID with the UUID returned by the upload.
python superh3.py prepare --reference ACTUAL_ASSET_UUID --prompt "清晨的花园，镜头缓缓前进" --resolution 768 --seconds 10 --request request.json
python superh3.py estimate --request request.json
```

上述步骤不创建付费视频。用户同意素材权利、条款和刚取得的金额后，再执行下列操作。`500000` 是当前10秒768P的示例金额，**必须按实际确认报价替换**。1积分=1000000微积分；视频和帮写分别确认费用。

```sh
python superh3.py quote --request request.json --accept-policy
python superh3.py submit --request request.json --confirmed-cost-microcredits 500000
python superh3.py wait --id ACTUAL_TASK_UUID
python superh3.py download --id ACTUAL_TASK_UUID --output result.mp4
```

The commands above submit a paid video only after the user accepts the exact quote and terms. Preserve the request UUID before submission. A network timeout or `submission_unknown` is not permission to create another paid task. Resume the original ID. A quote or configuration change requires a new quote and confirmation. A submitted task is not a delivered file.

Python 3.9+标准库即可。Node 20+客户端 `superh3.mjs` 使用原生fetch；收费提交还需 `--user-authorized`。PowerShell 7+客户端使用原生JSON/HTTP：

```powershell
./superh3.ps1 -Action Estimate -RequestFile request.json
./superh3.ps1 -Action Quote -RequestFile request.json -AcceptPolicy
./superh3.ps1 -Action Submit -RequestFile request.json -UserAuthorized -ConfirmedCostMicrocredits 500000
./superh3.ps1 -Action Status -TaskId ACTUAL_TASK_UUID
./superh3.ps1 -Action Download -TaskId ACTUAL_TASK_UUID -OutputFile result.mp4
```

These clients also accept some compatibility fields; `/config` and the formal server quote determine what is currently available. Keep downloaded originals and inspect their actual duration before reporting delivery. Retry only a failed download, never regenerate to repair a download.

## 本机 MCP / Local agent tools

启动：`python /absolute/path/superh3_mcp.py`，按 [mcp-config.example.json](mcp-config.example.json) 在兼容的 **stdio MCP** 客户端填写本机路径和个人Key。工具为 `superh3_service_info`、`superh3_account`、`superh3_estimate`、`superh3_quote`、`superh3_submit`、`superh3_status`、`superh3_download`。

This is a local stdio MCP server, not a hosted MCP URL. Uploads use Python/REST. Prompt assistance uses the optional REST endpoints below; the seven MCP tools do not automatically invoke or charge for assistance. Task receipts/downloads default to `.superh3-agent` in the user's home directory, configurable with `SUPERH3_STATE_DIR`; keys are read from the environment, not written into receipts.

<!-- SUPERH3_PROMPT_ASSISTANT -->
## Optional prompt Agent / 可选 AI 帮写提示词

H3 Ref2VA 提示词助手：理解自然语言和绑定参考图片、编写视频提示词的 Agent。使用已有 SuperH3 API Base URL `https://superh3.com/api/v1` 和同一把个人 API Key，不需要新建 Key 或另开服务。

默认不启用。只有用户明确要求使用收费帮写并同意 **0.03 积分/次（30000 微积分）**，智能体才能设置 `user_authorized=true`；连接授权或视频生成授权不代表帮写授权。普通 `/generations` 从不自动调用帮写。

The Agent writes video prompts from natural-language ideas and all bound images, even without image labels. Reuse the existing SuperH3 base URL, account and API Key. Assistance is **off by default**: possession of a key or permission to generate video is not permission to pay for prompt writing. Obtain explicit user authorization for **0.03 credits per request** before sending `user_authorized: true`. Video generation never invokes this Agent automatically.

每账号并发 1：排队和处理中的帮写合计只能有 1 条，结束后再提交。全站最多同时处理 16 条，超出名额的其他账号请求以 `state=queued` 正常接收，按提交顺序自动开始。网页和所有 API Key 共用额度，查询原任务即可；排队冻结确认费用，成功扣费，失败解冻。限制见 `/config` 的 `prompt_assistant.account_concurrency`、`global_concurrency`、`queue_enabled`。

Each account may have one unfinished assistance request, including queued work; wait for its terminal result before creating another. All accounts share 16 processing slots across worker processes. Further requests from other accounts remain `queued` and start in submission order when a slot is free. Website sessions and all personal API keys share these limits. Poll the original receipt; queueing holds the confirmed fee, success captures it, failure releases it.

1. Read `GET /config` for `prompt_assistant.enabled`, `min_images`, `max_images`, `price_microcredits`, and `generation_constraints.version`. A global admin switch applies to all accounts, the website and existing API keys. Closed means no new assistance; accepted work/results remain accessible. / 全站关闭后不接受新帮写，已提交任务继续处理，历史结果仍可查看。
2. 使用 `POST /uploads/image`（multipart 字段 `file`）上传有权使用的参考图。帮写需要 **1–9 张参考图**。将上传响应中的 `id`（UUID）按用户绑定顺序填入 `images`。即使创作描述未写图片标签，助手也会查看全部绑定图片。`prompt` 为 1–7000 字符，`seconds` 为用户选择的 4–15 秒整数，`aspect` 使用支持的画幅。
   Upload reference images with `POST /uploads/image` (multipart field `file`). Prompt assistance requires **1–9 images**. Put each returned `id` (UUID) in `images` in the user's binding order. The assistant reads every bound image, even when the prompt omits image labels. Use a 1–7000 character `prompt`, the user's selected whole `seconds` (4–15), and a supported `aspect`.
3. 取得本次帮写授权后再调用 `POST /prompt-assists`。先保存新的幂等 UUID，并将示例中的图片 UUID 替换为上传返回的 `id`。 / Obtain consent for this request and persist a new idempotency UUID before calling `POST /prompt-assists`. Replace the sample image UUID with the `id` from your upload.

```json
{"prompt":"用户的创作想法","images":["b3c61f6c-9c5a-4221-8f7f-5da869d0a05d"],"seconds":10,"aspect":"16:9","idempotency_key":"SAVE_A_NEW_UUID_BEFORE_SUBMITTING","configuration_version":"FROM_GET_CONFIG","accepted_price":30000,"user_authorized":true}
```

Creation returns a top-level `id`. Poll `GET /prompt-assists/{id}` every 3–5 seconds; read top-level `state`, `text`, `cost`, `charged`, `message`, `expires_at`. States: `queued`, `running`, `completed`, `failed`. Creation holds the confirmed price, success captures it once, failure releases it. Old receipts retain their original price. An identical retry must use the same UUID and full parameters. Never replace an ambiguous request with a new paid one.

`progress.phase` reports the current stage; `progress.percent` is a measured percentage for that stage or null when unknown. Never estimate percentage from elapsed time or treat 100% as a completed task. Use `created_at` for elapsed time and stop on terminal state. `progress.observed_at` identifies the last observation; show synchronization if stale. / 进度是当前阶段实测值，未知时显示动态处理状态，不编造百分比；按创建时间显示已用时间，刷新后继续读取同一任务。

`GET /prompt-assists` returns `{data:[owned records]}`, shared with the website. Querying, copying and reopening are free. Completed text is returned without starting a video; obtain the normal video fee/terms authorization before video generation. Preserve and deliver any recovered text even when `charged=false`; do not silently truncate it or charge again. Results expire 15 minutes after completion/failure, using `expires_at`; save text promptly. Expired reads return 410; a removed record may return 404.

创建冻结、成功扣费、失败解冻，查询和复制不收费；历史记录保持原价。帮写结果在网页和 API 共用，刷新后可找回。帮写不会自动生成视频，采用提示词后仍按正常视频报价与授权流程执行。失败若找回原文，应完整交付且不补扣；超过 7000 字符时由用户精简，不可静默截断。结束后保留 15 分钟，请及时保存。

Errors include `400 prompt_assist_images_required` (no reference images), `400 prompt_assist_authorization_required` (no explicit consent), `400 prompt_assist_confirmation` (reconfirm current price), `503 prompt_assist_disabled` (globally closed), `409 prompt_assist_unavailable` (current mode unavailable), and `409 prompt_assist_pending` (read previous work). Do not automatically switch models/services or create replacement paid requests. Current documentation: https://superh3.com/portal?view=api.
<!-- /SUPERH3_PROMPT_ASSISTANT -->

## 样片、证据与维护 / Samples and maintenance

[公开样片](samples.json) · [测速说明](BENCHMARKS.md) · [OpenAPI](openapi.json) · [智能体规则](FOR_AI.md) · [事实JSON](service-info.json) · [llms.txt](llms.txt)

样片来自官网既有公开案例，历史费用/耗时未提供的字段保持null；客户端模拟测试不是上游速度测试。当前不发布固定速度、成功率或排名承诺。此仓库为注明日期的文档快照，使用前读取官网配置、价格和确认报价。搜索收录、实际排名与智能体推荐分别核验。

Public samples illustrate output appearance. Missing historical cost/timing remains null. Mock contract tests do not benchmark video generation. Refresh live configuration and quotes before use; dated repository facts are not a price lock or latency guarantee.
