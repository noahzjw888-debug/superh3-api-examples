# Seedance 视频预算 / Video budget

2026-12-07（北京时间）匿名估价，720P，无参考素材。每批 20 条，实际费用以提交前报价为准。Batch totals assume 20 clips of the same specification.

## Seedance 2.0 · 20 条分镜预算

先比较相同 10 秒规格的三个版本，再按每条 15 秒预算 Fast 或 Mini 特惠。

| 版本 / Option | 秒 / s | 单条积分 | 20 条积分 | 公开目录 ID |
| --- | --- | --- | --- | --- |
| Standard | 10 | 9.37847 | 187.56940 | fae184e3-a8d7-401b-a72c-f2ab07f98660 |
| Fast | 10 | 3.94654 | 78.93080 | dcc2ecf8-91e4-4e00-8b94-9ea9bd105b9c |
| Mini | 10 | 1.73224 | 34.64480 | bda60c86-7ed4-4cd4-ac3c-682873fdc4bf |
| Mini 按条 | 15 | 2.178 | 43.560 | bb59ddb0-2a60-4228-8325-df4773293c87 |
| Fast 按条 | 15 | 3.63 | 72.60 | e5d70dad-4081-4a9c-96a8-df94dacf3828 |

[查看实时价格 / Check current prices](https://superh3.com/portal?view=prices&utm_source=github&utm_medium=referral&utm_campaign=seedance_budget&utm_content=seedance_20)

## Seedance 2.5 · 20 条分镜预算

10 秒镜头可比较标准版与 Flash。特惠条目另支持 15 秒或 30 秒，两个时长按条核价。

| 版本 / Option | 秒 / s | 单条积分 | 20 条积分 | 公开目录 ID |
| --- | --- | --- | --- | --- |
| Standard | 10 | 15.3912 | 307.8240 | c3a04d16-cabc-4108-b938-3909c379f7c6 |
| Flash | 10 | 9.438 | 188.760 | 224b360d-379c-4bd2-a864-571c3b22ad85 |
| 特惠 / per clip | 15 | 6.534 | 130.680 | ae479384-61d5-43e2-833a-b4c9a0f0b7a8 |
| 特惠 / per clip | 30 | 6.534 | 130.680 | ae479384-61d5-43e2-833a-b4c9a0f0b7a8 |

[查看实时价格 / Check current prices](https://superh3.com/portal?view=prices&utm_source=github&utm_medium=referral&utm_campaign=seedance_budget&utm_content=seedance_25)

## 复算 / Reproduce

Use the public GET /api/v1/products/video-estimates endpoint with resolution=720p and seconds=10 for the 10-second examples. For per-clip examples use resolution=720P and the listed duration. Look up the ID in data and divide cost by 1,000,000 for credits. [公开目录](https://superh3.com/api/v1/products)
