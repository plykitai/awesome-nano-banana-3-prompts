# Two-Stage 2K Master -> 8K Large-Format Merch & Billboard Upsample

二段式 2K 定稿升 8K 大幅面印刷级高清放大（10880×6120）

ID: `plykit-nb3-upsample-2k-to-8k-print` · Mode: `upsample`

Role: designers_product_teams · Task: image_editing_restoration_localization
Output: `single_image` · Tags: upsample-perception, plykit-blueprint, 8k-upsample, print-ready, cost-control

Creator: @plykitai · [Source and rights](../ATTRIBUTION.md)

Status: Visual preview · execution availability unverified

![Preview: Two-Stage 2K Master -> 8K Large-Format Merch & Billboard Upsample](../assets/renders/nb3-upsample-4k-1x1.webp)

## Prompt / 提示词

```text
[Two-Stage Upsample Payload Spec] Prerequisite: verify approved input master in image_urls[0] is >= 2K tier (if 1K, first run upsample at resolution='2K'). Then submit POST to google/nano-banana-3/upsample with image_urls=[approved_2k_master_url], resolution='8K', output_format='png'. Do NOT pass prompt or aspect_ratio parameters.
```

## Notes / 说明

Plykit-authored blueprint (pending live NB3 render verification). Hard fal/Google constraint: 8K upsample REQUIRES >= 2K input and rejects prompt/aspect overrides; PNG at 8K reaches ~100MB (use output_format='webp'/'jpeg' if smaller archive needed).

Plykit 原创商用蓝图（待实测）。严格遵守上游限制：8K 放大要求输入图至少为 2K 且不传文本 prompt 与比例覆盖；8K PNG 体积约 100MB，Web 场景可改用 webp/jpeg。
