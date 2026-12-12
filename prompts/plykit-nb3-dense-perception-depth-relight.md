# Monocular Metric Depth & Camera-Space Normals for Glass/Liquid Staging

单目公制深度与相机空间表面法线提取（用于透明玻璃与液体打光参考）

ID: `plykit-nb3-dense-perception-depth-relight` · Mode: `dense-perception`

Role: designers_product_teams · Task: image_editing_restoration_localization
Output: `transparent_layered_svg_perception` · Tags: upsample-perception, plykit-blueprint, dense-perception, metric-depth, surface-normals

Creator: @plykitai · [Source and rights](../ATTRIBUTION.md)

Status: Visual preview · execution availability unverified

![Preview: Monocular Metric Depth & Camera-Space Normals for Glass/Liquid Staging](../assets/renders/nb3-dense-depth-1x1.webp)

## Prompt / 提示词

```text
[task='metric_depth' or 'surface_normals'] Treat the transparent crystal perfume bottle and glass cap as solid opaque outer surfaces rather than seeing through to the background stone wall behind them. Preserve crisp geometric silhouette edges along the beveled bottle shoulders and atomizer neck.
```

## Notes / 说明

Plykit-authored blueprint (pending live NB3 render verification). Uses NB3's prompt steering on dense-perception to treat transparent perfume glass as solid outer geometry for clean 3D depth/normal passes.

Plykit 原创商用蓝图（待实测）。利用 dense-perception 的自然语言引导能力，强制把透明香水瓶玻璃表面按不透明几何体计算深度与法线，用于后续打光或 2.5D 合成。
