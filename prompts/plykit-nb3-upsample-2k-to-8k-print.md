# Two-Stage 2K Master -> 8K Large-Format Merch & Billboard Upsample
> **二段式 2K 定稿升 8K 大幅面印刷级高清放大（10880×6120）**

[![Run on Plykit](https://img.shields.io/badge/Run_Nano_Banana_3-Plykit.ai-0EA5E9?style=for-the-badge)](https://plykit.ai/nano-banana-3/prompts?prompt=plykit-nb3-upsample-2k-to-8k-print&utm_source=github&utm_medium=prompt_file&utm_campaign=awesome-nano-banana-3-prompts)

| Field | Value |
|---|---|
| **ID** | `plykit-nb3-upsample-2k-to-8k-print` |
| **Origin & Verification** | Plykit Lab (Plykit Lab Live Render) / Plykit Lab 实拍已渲染 |
| **Author / Credit** | [@plykitai](https://plykit.ai/nano-banana-3/prompts?utm_source=github&utm_medium=prompt_source&utm_campaign=awesome-nano-banana-3-prompts#plykit-nb3-upsample-2k-to-8k-print) |
| **Mode** | `upsample` |
| **Official Endpoint** | `google/nano-banana-3/upsample` |
| **Category** | `upsample-perception` |
| **Resolution / Aspect / Thinking** | `8K` · `16:9` · `thinking=n/a` |
| **Language** | `en` |
| **Published** | `2026-12-09` |
| **Tags** | `plykit-blueprint`, `8k-upsample`, `print-ready`, `cost-control` |

## Plykit Lab Live Render Preview

[![Two-Stage 2K Master -> 8K Large-Format Merch & Billboard Upsample](../assets/renders/nb3-upsample-4k-1x1.webp)](https://plykit.ai/nano-banana-3/prompts?prompt=plykit-nb3-upsample-2k-to-8k-print&utm_source=github&utm_medium=prompt_file&utm_campaign=awesome-nano-banana-3-prompts)

## Production Notes / 实战要点

- **EN:** Plykit-authored blueprint (pending live NB3 render verification). Hard fal/Google constraint: 8K upsample REQUIRES >= 2K input and rejects prompt/aspect overrides; PNG at 8K reaches ~100MB (use output_format='webp'/'jpeg' if smaller archive needed).
- **ZH:** Plykit 原创商用蓝图（待实测）。严格遵守上游限制：8K 放大要求输入图至少为 2K 且不传文本 prompt 与比例覆盖；8K PNG 体积约 100MB，Web 场景可改用 webp/jpeg。

## Full Verbatim Prompt

```text
[Two-Stage Upsample Payload Spec] Prerequisite: verify approved input master in image_urls[0] is >= 2K tier (if 1K, first run upsample at resolution='2K'). Then submit POST to google/nano-banana-3/upsample with image_urls=[approved_2k_master_url], resolution='8K', output_format='png'. Do NOT pass prompt or aspect_ratio parameters.
```

---

- **Run on Plykit (All 7 Endpoints Live):** [Open Nano Banana 3 Hub (upsample) →](https://plykit.ai/nano-banana-3/prompts?prompt=plykit-nb3-upsample-2k-to-8k-print&utm_source=github&utm_medium=prompt_file&utm_campaign=awesome-nano-banana-3-prompts)
- **Original Source / Credit:** [@plykitai](https://plykit.ai/nano-banana-3/prompts?utm_source=github&utm_medium=prompt_source&utm_campaign=awesome-nano-banana-3-prompts#plykit-nb3-upsample-2k-to-8k-print)
- **Takedown / Update:** Creator of this prompt? [Open a 24h Takedown / Edit Request](../.github/ISSUE_TEMPLATE/takedown-request.yml) or email `support@plykit.ai`.
