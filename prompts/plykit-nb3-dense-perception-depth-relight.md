# Monocular Metric Depth & Camera-Space Normals for Glass/Liquid Staging
> **单目公制深度与相机空间表面法线提取（用于透明玻璃与液体打光参考）**

[![Run on Plykit](https://img.shields.io/badge/Run_Nano_Banana_3-Plykit.ai-0EA5E9?style=for-the-badge)](https://plykit.ai/nano-banana-3/prompts?prompt=plykit-nb3-dense-perception-depth-relight&utm_source=github&utm_medium=prompt_file&utm_campaign=awesome-nano-banana-3-prompts)

| Field | Value |
|---|---|
| **ID** | `plykit-nb3-dense-perception-depth-relight` |
| **Origin & Verification** | Plykit Lab (Plykit Lab Live Render) / Plykit Lab 实拍已渲染 |
| **Author / Credit** | [@plykitai](https://plykit.ai/nano-banana-3/prompts?utm_source=github&utm_medium=prompt_source&utm_campaign=awesome-nano-banana-3-prompts#plykit-nb3-dense-perception-depth-relight) |
| **Mode** | `dense-perception` |
| **Official Endpoint** | `google/nano-banana-3/dense-perception` |
| **Category** | `upsample-perception` |
| **Resolution / Aspect / Thinking** | `2K` · `auto` · `thinking=high` |
| **Language** | `en` |
| **Published** | `2026-12-09` |
| **Tags** | `plykit-blueprint`, `dense-perception`, `metric-depth`, `surface-normals` |

## Plykit Lab Live Render Preview

[![Monocular Metric Depth & Camera-Space Normals for Glass/Liquid Staging](../assets/renders/nb3-dense-depth-1x1.webp)](https://plykit.ai/nano-banana-3/prompts?prompt=plykit-nb3-dense-perception-depth-relight&utm_source=github&utm_medium=prompt_file&utm_campaign=awesome-nano-banana-3-prompts)

## Production Notes / 实战要点

- **EN:** Plykit-authored blueprint (pending live NB3 render verification). Uses NB3's prompt steering on dense-perception to treat transparent perfume glass as solid outer geometry for clean 3D depth/normal passes.
- **ZH:** Plykit 原创商用蓝图（待实测）。利用 dense-perception 的自然语言引导能力，强制把透明香水瓶玻璃表面按不透明几何体计算深度与法线，用于后续打光或 2.5D 合成。

## Full Verbatim Prompt

```text
[task='metric_depth' or 'surface_normals'] Treat the transparent crystal perfume bottle and glass cap as solid opaque outer surfaces rather than seeing through to the background stone wall behind them. Preserve crisp geometric silhouette edges along the beveled bottle shoulders and atomizer neck.
```

---

- **Run on Plykit (All 7 Endpoints Live):** [Open Nano Banana 3 Hub (dense-perception) →](https://plykit.ai/nano-banana-3/prompts?prompt=plykit-nb3-dense-perception-depth-relight&utm_source=github&utm_medium=prompt_file&utm_campaign=awesome-nano-banana-3-prompts)
- **Original Source / Credit:** [@plykitai](https://plykit.ai/nano-banana-3/prompts?utm_source=github&utm_medium=prompt_source&utm_campaign=awesome-nano-banana-3-prompts#plykit-nb3-dense-perception-depth-relight)
- **Takedown / Update:** Creator of this prompt? [Open a 24h Takedown / Edit Request](../.github/ISSUE_TEMPLATE/takedown-request.yml) or email `support@plykit.ai`.
