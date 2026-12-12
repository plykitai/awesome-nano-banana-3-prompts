# Hard Binary Mask Apparel Swap (Keep Trench Coat & Pose)

二值硬遮罩服装替换（严格锁死风衣、站姿与石阶）

ID: `google-cloud-binary-mask-apparel` · Mode: `edit`

Role: designers_product_teams · Task: image_editing_restoration_localization
Output: `before_after_edit_tool` · Tags: object-isolation-edit, binary-mask, fashion, multi-ref, official-guide

Creator: @GoogleCloud · [Source and rights](../ATTRIBUTION.md)

Status: Blueprint · execution availability unverified

## Prompt / 提示词

```text
Replace only the masked jeans with the pleated black wool midi skirt from image 2. Keep the leather trench coat, pose, and concrete steps locked.
```

## Notes / 说明

Pairs an opaque base image (<=2K recommended) with a pixel-aligned lossless binary PNG mask_url plus image 2 garment reference so unmasked pixels remain locked.

搭配不透明底图（建议 <=2K）、像素对齐的无损二值 PNG mask_url 与参考服饰图 2，保证遮罩外像素零漂移。
