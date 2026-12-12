# Dense Perception Instance Segmentation -> Zero-Paint Binary Edit Mask

密集视觉感知自动实例分割 → 零手绘直出二值编辑遮罩闭环

ID: `plykit-nb3-dense-perception-mask` · Mode: `dense-perception`

Role: designers_product_teams · Task: image_editing_restoration_localization
Output: `transparent_layered_svg_perception` · Tags: upsample-perception, plykit-blueprint, dense-perception, instance-segmentation, auto-mask

Creator: @plykitai · [Source and rights](../ATTRIBUTION.md)

Status: Blueprint · execution availability unverified

## Prompt / 提示词

```text
[task='instance_segmentation', target='accent armchair'] Segment the primary upholstered accent armchair in the foreground along with its direct floor contact shadow into a clean flat-color pixel-aligned instance mask so it can be thresholded into a lossless binary PNG edit mask. Ignore wall artwork and potted plants.
```

## Notes / 说明

Plykit-authored blueprint (pending live NB3 render verification). Automates mask creation by requesting flat-color instance segmentation for a named target + shadow, ready to threshold into mask_url.

Plykit 原创商用蓝图（待实测）。调用 dense-perception（instance_segmentation）精准标出目标家具及投影边界，经二值化即可直接喂给 edit 端点的 mask_url。
