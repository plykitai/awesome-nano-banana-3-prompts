# 3-Turn Interior Staging Sequence + Final 4K Upscale Discipline
> **低成本多轮家装搭建（1K 连续加软装后终版升 4K）**

[![Run on Plykit](https://img.shields.io/badge/Run_Nano_Banana_3-Plykit.ai-0EA5E9?style=for-the-badge)](https://plykit.ai/nano-banana-3/prompts?prompt=roos-4turn-room-to-4k-upscale&utm_source=github&utm_medium=prompt_file&utm_campaign=awesome-nano-banana-3-prompts)

| Field | Value |
|---|---|
| **ID** | `roos-4turn-room-to-4k-upscale` |
| **Origin & Verification** | External (@roosnewsletter · Community Tested Example) / 社区实测样例 |
| **Author / Credit** | [@roosnewsletter](https://roo.beehiiv.com/p/nano-banana-3-prompts) |
| **Mode** | `upsample` |
| **Official Endpoint** | `google/nano-banana-3/upsample` |
| **Category** | `upsample-perception` |
| **Resolution / Aspect / Thinking** | `4K` · `auto` · `thinking=n/a` |
| **Language** | `en` |
| **Published** | `2026-12-08` |
| **Tags** | `multi-turn`, `upsample`, `interior`, `cost-control` |

## Production Notes / 实战要点

- **EN:** Roo's Newsletter workflow: draft room + green velvet sofa + brass lamp across 1K turns (~$0.0336/turn Google), then send the approved 2K/master image to upsample (no text prompt parameter on fal upsample).
- **ZH:** 先在 1K 分辨率用「单轮只加一物+Keep Clause」低成本搭好硬装、绿丝绒沙发与黄铜落地灯，最后把定稿图送入 upsample 端点升 4K（注意 fal upsample 不接收文本 prompt）。

## Full Verbatim Prompt

```text
[Workflow Master -> Upsample 4K] Step 1 (1K text-to-image): An empty modern living room, white walls, oak floor, large window on the left, eye-level camera. Step 2 (1K edit): Add a green velvet sofa against the back wall. Keep the room, window, floor and camera angle unchanged. Step 3 (1K edit): Add a brass floor lamp to the right of the sofa, switched on, warm light. Keep the sofa, room and camera angle unchanged. Step 4 (upsample to 4K): Submit the approved master URL in image_urls with resolution='4K' and zero prompt overrides.
```

---

- **Run on Plykit (All 7 Endpoints Live):** [Open Nano Banana 3 Hub (upsample) →](https://plykit.ai/nano-banana-3/prompts?prompt=roos-4turn-room-to-4k-upscale&utm_source=github&utm_medium=prompt_file&utm_campaign=awesome-nano-banana-3-prompts)
- **Original Source / Credit:** [@roosnewsletter](https://roo.beehiiv.com/p/nano-banana-3-prompts)
- **Takedown / Update:** Creator of this prompt? [Open a 24h Takedown / Edit Request](../.github/ISSUE_TEMPLATE/takedown-request.yml) or email `support@plykit.ai`.
