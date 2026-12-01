# MAGI-2 与 Muse Video 批量预算 / Batch video budgets

在提交视频前，用 SuperH3 的公开估价接口计算整批费用。Python 3.9+ 即可运行。估价无需注册或 API Key。

Get a batch estimate with Python 3.9+ and the public SuperH3 estimator. The examples below perform anonymous GET requests.

## MAGI-2 1080P 按条与按秒

从同一个输出规格开始比较。2026 年 11 月 29 日按无参考素材核价，4 秒选按秒为 **3.4848 积分**，6 秒时按条为 **5.082 积分**、按秒为 **5.2272 积分**。提交前重新核价。

Compare the plans at the same resolution and duration. On November 29, 2026, the public estimate for one 4-second 1080P clip was **3.4848 credits** per second plan. At 6 seconds, the per-clip plan was **5.082 credits**, compared with **5.2272 credits** on the per-second plan.

```sh
python video_budget.py compare magi --seconds 4 --count 20
python video_budget.py compare magi --seconds 6 --count 20
```

## Muse Video 720P 长镜头

同日核价，10、30、60 秒档单条分别为 **0.4356、0.8712、1.7424 积分**。30 条 60 秒镜头按该估价共 **52.272 积分**。

At the same check, the 10-, 30- and 60-second 720P tiers cost **0.4356, 0.8712 and 1.7424 credits per clip**. Thirty 60-second clips were estimated at **52.272 credits**.

```sh
python video_budget.py compare muse --seconds 60 --count 30
```

## 试用和接入 / Try and integrate

- 浏览器里比较镜头时长和数量。 [在线预算工具](https://noahjson-superh3-minimax-h3-api.static.hf.space/budget.html)
- 读取已启用、已定价的公开条目数及每个规格的核价时间。 [公开目录](https://superh3.com/api/v1/products) · [自动更新的估价快照](video-prices.json)
- 导入 n8n 模板做预算、正式报价、确认生成和结果查询。 [工作流 JSON](superh3-video-budget.n8n.json)
- 查看实时报价，或用个人 API Key 接入。API 金额使用整数微积分，1,000,000 微积分等于 1 积分。 [模型价格](https://superh3.com/portal?view=prices&utm_source=github&utm_medium=referral&utm_campaign=video_budget) · [创建 API Key](https://superh3.com/portal?view=api&utm_source=github&utm_medium=referral&utm_campaign=video_budget)

公开估价按单条、指定画质和时长、无参考素材计算。真实任务在确认后使用当次的正式报价。为每条镜头保留同一个幂等 UUID，任务已受理后用返回的任务 ID 查询和下载。

## n8n 模板用法 / n8n workflow setup

1. 导入 JSON，打开 **Configure batch**。默认运行 `estimate`，将分镜表的行填入 `storyboard`。每行包含镜头名、`magi` 或 `muse`、时长和数量，输出每档单条费用、所选模型 UUID 与整批费用。此步骤无需凭据。上面的 20 条和 30 条示例均为估价。
2. 需要生成时，在五个带认证的 HTTP 节点绑定自己的 n8n Header Auth 凭据，Header Name 为 `Authorization`，Value 为 `Bearer <your key>`。选择 `quote`，在 `quoteRequests` 中为每条镜头填入请求和已保存的幂等 UUID。参考素材使用自己的 SuperH3 素材 ID，排列顺序与提示词一致。每次正式报价和提交最多 10 条。
3. 查看 **Quote receipts**。确认所有镜头、确切总费用和条款后，将回执列表复制到 `quoteReceipts`，填入 `approvedTotalMicrocredits` 和 `APPROVE VIDEO SPEND`，切换为 `submit`。工作流会在提交前重新核价，任一价格变化即要求复核。报价约 5 分钟有效。
4. 每条提交结束后，**Save original task IDs** 会在 n8n 执行记录中单独保存回执。整批结束后，可在 **Submit one clip at a time** 的 **Done** 输出查看全部回执。遇到 `needs_reconciliation`，保留原幂等 UUID，用同一 API Key 对该行的 `lookup_path` 发起 GET（例如 `GET /api/v1/product-tasks?idempotency_key={UUID}`）。查到原任务后，用返回的 `data[0].id`。查不到时保留待核对状态，先核对原单，避免重跑整批。将已确认的 ID 填入 `taskIds`，运行 `status` 查看结果，将 `downloadFinishedResults` 设为 `true` 可取回可下载的原文件。

Estimate mode is the default. The 20- and 30-clip examples are estimates. Formal quote and submit runs accept up to 10 clips. Submit mode requires the recorded approval and verifies that fresh quotes match it before submitting. Each receipt is saved in n8n's execution history before the next submission. For a `needs_reconciliation` row, keep the original UUID and use its `lookup_path` with the same SuperH3 API key to check the original submission before any retry. Status mode accepts the returned task IDs and can download completed assets.

Verify the target model and supported references in the catalogue. [OpenAPI](https://superh3.com/agents/openapi.json) · [Live catalogue](https://superh3.com/api/v1/products) · [Import a workflow](https://docs.n8n.io/workflows/export-import/)
