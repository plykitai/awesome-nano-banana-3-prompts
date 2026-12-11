# Cinque Terre Poster 4-Layer Registered PNG Decomposition
> **五渔村海报 4 层全画幅对齐拆解（实测约 50s · 4,480 图像 Token）**

[![Run on Plykit](https://img.shields.io/badge/Run_Nano_Banana_3-Plykit.ai-0EA5E9?style=for-the-badge)](https://plykit.ai/nano-banana-3/prompts?prompt=flaviocopes-cinque-terre-4layers&utm_source=github&utm_medium=prompt_file&utm_campaign=awesome-nano-banana-3-prompts)

| Field | Value |
|---|---|
| **ID** | `flaviocopes-cinque-terre-4layers` |
| **Origin & Verification** | External (@flaviocopes · Community Tested Example) / 社区实测样例 |
| **Author / Credit** | [@flaviocopes](https://flaviocopes.com/nano-banana-3/) |
| **Mode** | `layer-decomposition` |
| **Official Endpoint** | `google/nano-banana-3/layer-decomposition` |
| **Category** | `layer-decomposition` |
| **Resolution / Aspect / Thinking** | `1K` · `3:4` · `thinking=high` |
| **Language** | `en` |
| **Published** | `2026-12-09` |
| **Tags** | `layer-decomposition`, `high-thinking`, `verified-api-run`, `poster` |

## Production Notes / 实战要点

- **EN:** Live API test observed 4,258 thinking tokens + 4x1,120 output image tokens (~$0.168 Google est, ~50s). Critical tip: do NOT force background='transparent' or Layer 0 fails to inpaint.
- **ZH:** 社区 API 实测（约 50 秒，输出 1 张修补背景+3 张透明 RGBA 前景）：切记不要在图层拆解时强制传 background='transparent'，否则 Layer 0 背景修补会变透明。

## Full Verbatim Prompt

```text
Decompose this image into 4 separate full-canvas registered layers (do not re-center, enlarge, or crop any layer): (1) clean background sea and sky with foreground objects removed, (2) the terracotta cliffside houses isolated on a transparent background, (3) the yellow wooden fishing boat isolated on a transparent background, and (4) the CINQUE TERRE title lettering isolated on a transparent background.
```

---

- **Run on Plykit (All 7 Endpoints Live):** [Open Nano Banana 3 Hub (layer-decomposition) →](https://plykit.ai/nano-banana-3/prompts?prompt=flaviocopes-cinque-terre-4layers&utm_source=github&utm_medium=prompt_file&utm_campaign=awesome-nano-banana-3-prompts)
- **Original Source / Credit:** [@flaviocopes](https://flaviocopes.com/nano-banana-3/)
- **Takedown / Update:** Creator of this prompt? [Open a 24h Takedown / Edit Request](../.github/ISSUE_TEMPLATE/takedown-request.yml) or email `support@plykit.ai`.
