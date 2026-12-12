# Hard-Mask Background Restage (100% Pixel-Locked Product Label)

二值硬遮罩商拍换景（100% 锁定商品原像素与微距小字不重绘）

ID: `plykit-nb3-mask-packaging-proof` · Mode: `edit`

Role: designers_product_teams · Task: image_editing_restoration_localization
Output: `before_after_edit_tool` · Tags: object-isolation-edit, plykit-blueprint, binary-mask, label-preservation, product-studio

Creator: @plykitai · [Source and rights](../ATTRIBUTION.md)

Status: Blueprint · execution availability unverified

## Prompt / 提示词

```text
Replace ONLY the white-masked background area around the skincare serum bottle with a sunlit minimalist bathroom vanity of honed cream limestone, soft morning window light entering from upper-left, and a natural crisp contact shadow directly beneath the bottle base. Keep the black-masked glass dropper bottle, foil seal, and all fine ingredient text 100% pixel-identical with zero distortion.
```

## Notes / 说明

Plykit-authored blueprint (pending live NB3 render verification). Protects sensitive skincare/supplement labels by keeping the product inside black mask pixels (<=127) and staging only white mask pixels.

Plykit 原创商用蓝图（待实测）。通过二值遮罩把护肤品/保健品微距小字锁在黑色保留区，仅重绘白色背景区域与台面物理接触影。
