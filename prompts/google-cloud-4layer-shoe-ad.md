# 4-Layer Poster Decomposition with Restored Occluded Headline

成品跑鞋海报 4 层自动拆解（智能补全被遮挡大字）

ID: `google-cloud-4layer-shoe-ad` · Mode: `layer-decomposition`

Role: designers_product_teams · Task: brand_ui_game_interactive_assets
Output: `transparent_layered_svg_perception` · Tags: layer-decomposition, inpainting, motion-ready, ad-design

Creator: @GoogleCloud · [Source and rights](../ATTRIBUTION.md)

Status: Blueprint · execution availability unverified

## Prompt / 提示词

```text
Decompose this 16:9 poster into 4 aligned layers on the original canvas: Layer 1 clean inpainted warm plaster wall with the diagonal window shadow; Layer 2 transparent PNG of ONLY the giant bold "MOTION" headline with the hidden middle letters "O", "T", and "I" fully restored behind the shoe; Layer 3 transparent PNG of ONLY the floating sculptural running shoe; Layer 4 transparent PNG of the corner metadata text. Keep every layer at its exact original position and size.
```

## Notes / 说明

Explicitly names all 4 layers and commands restoration of the hidden 'O', 'T', 'I' letters behind the shoe. Use thinking_level='high' so coordinates do not drift.

显式命名全部 4 个图层并指定补全被鞋身挡住的 O/T/I 字母；必须配合 thinking_level='high' 防止图层错位偏移。
