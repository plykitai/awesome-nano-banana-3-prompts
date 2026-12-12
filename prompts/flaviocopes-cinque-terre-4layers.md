# Cinque Terre Poster 4-Layer Registered PNG Decomposition

五渔村海报 4 层全画幅对齐拆解（实测约 50s · 4,480 图像 Token）

ID: `flaviocopes-cinque-terre-4layers` · Mode: `layer-decomposition`

Role: designers_product_teams · Task: brand_ui_game_interactive_assets
Output: `transparent_layered_svg_perception` · Tags: layer-decomposition, high-thinking, verified-api-run, poster

Creator: @flaviocopes · [Source and rights](../ATTRIBUTION.md)

Status: Blueprint · execution availability unverified

## Prompt / 提示词

```text
Decompose this image into 4 separate full-canvas registered layers (do not re-center, enlarge, or crop any layer): (1) clean background sea and sky with foreground objects removed, (2) the terracotta cliffside houses isolated on a transparent background, (3) the yellow wooden fishing boat isolated on a transparent background, and (4) the CINQUE TERRE title lettering isolated on a transparent background.
```

## Notes / 说明

Live API test observed 4,258 thinking tokens + 4x1,120 output image tokens (~$0.168 Google est, ~50s). Critical tip: do NOT force background='transparent' or Layer 0 fails to inpaint.

社区 API 实测（约 50 秒，输出 1 张修补背景+3 张透明 RGBA 前景）：切记不要在图层拆解时强制传 background='transparent'，否则 Layer 0 背景修补会变透明。
