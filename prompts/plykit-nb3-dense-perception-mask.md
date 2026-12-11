# Dense Perception Instance Segmentation -> Zero-Paint Binary Edit Mask
> **密集视觉感知自动实例分割 → 零手绘直出二值编辑遮罩闭环**

[![Run on Plykit](https://img.shields.io/badge/Run_Nano_Banana_3-Plykit.ai-0EA5E9?style=for-the-badge)](https://plykit.ai/nano-banana-3/prompts?prompt=plykit-nb3-dense-perception-mask&utm_source=github&utm_medium=prompt_file&utm_campaign=awesome-nano-banana-3-prompts)

| Field | Value |
|---|---|
| **ID** | `plykit-nb3-dense-perception-mask` |
| **Origin & Verification** | Plykit Lab (Plykit Blueprint (Pending Live Render)) / Plykit 原创蓝图（待实测出图） |
| **Author / Credit** | [@plykitai](https://plykit.ai/nano-banana-3/prompts?utm_source=github&utm_medium=prompt_source&utm_campaign=awesome-nano-banana-3-prompts#plykit-nb3-dense-perception-mask) |
| **Mode** | `dense-perception` |
| **Official Endpoint** | `google/nano-banana-3/dense-perception` |
| **Category** | `upsample-perception` |
| **Resolution / Aspect / Thinking** | `2K` · `auto` · `thinking=high` |
| **Language** | `en` |
| **Published** | `2026-12-09` |
| **Tags** | `plykit-blueprint`, `dense-perception`, `instance-segmentation`, `auto-mask` |

## Production Notes / 实战要点

- **EN:** Plykit-authored blueprint (pending live NB3 render verification). Automates mask creation by requesting flat-color instance segmentation for a named target + shadow, ready to threshold into mask_url.
- **ZH:** Plykit 原创商用蓝图（待实测）。调用 dense-perception（instance_segmentation）精准标出目标家具及投影边界，经二值化即可直接喂给 edit 端点的 mask_url。

## Full Verbatim Prompt

```text
[task='instance_segmentation', target='accent armchair'] Segment the primary upholstered accent armchair in the foreground along with its direct floor contact shadow into a clean flat-color pixel-aligned instance mask so it can be thresholded into a lossless binary PNG edit mask. Ignore wall artwork and potted plants.
```

---

- **Run on Plykit (All 7 Endpoints Live):** [Open Nano Banana 3 Hub (dense-perception) →](https://plykit.ai/nano-banana-3/prompts?prompt=plykit-nb3-dense-perception-mask&utm_source=github&utm_medium=prompt_file&utm_campaign=awesome-nano-banana-3-prompts)
- **Original Source / Credit:** [@plykitai](https://plykit.ai/nano-banana-3/prompts?utm_source=github&utm_medium=prompt_source&utm_campaign=awesome-nano-banana-3-prompts#plykit-nb3-dense-perception-mask)
- **Takedown / Update:** Creator of this prompt? [Open a 24h Takedown / Edit Request](../.github/ISSUE_TEMPLATE/takedown-request.yml) or email `support@plykit.ai`.
