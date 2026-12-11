# 4-Layer Poster Decomposition with Restored Occluded Headline
> **成品跑鞋海报 4 层自动拆解（智能补全被遮挡大字）**

[![Run on Plykit](https://img.shields.io/badge/Run_Nano_Banana_3-Plykit.ai-0EA5E9?style=for-the-badge)](https://plykit.ai/nano-banana-3/prompts?prompt=google-cloud-4layer-shoe-ad&utm_source=github&utm_medium=prompt_file&utm_campaign=awesome-nano-banana-3-prompts)

| Field | Value |
|---|---|
| **ID** | `google-cloud-4layer-shoe-ad` |
| **Origin & Verification** | External (@GoogleCloud · Official Google Docs Example) / Google 官方文档样例 |
| **Author / Credit** | [@GoogleCloud](https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana) |
| **Mode** | `layer-decomposition` |
| **Official Endpoint** | `google/nano-banana-3/layer-decomposition` |
| **Category** | `layer-decomposition` |
| **Resolution / Aspect / Thinking** | `2K` · `16:9` · `thinking=high` |
| **Language** | `en` |
| **Published** | `2026-12-08` |
| **Tags** | `layer-decomposition`, `inpainting`, `motion-ready`, `ad-design` |

## Production Notes / 实战要点

- **EN:** Explicitly names all 4 layers and commands restoration of the hidden 'O', 'T', 'I' letters behind the shoe. Use thinking_level='high' so coordinates do not drift.
- **ZH:** 显式命名全部 4 个图层并指定补全被鞋身挡住的 O/T/I 字母；必须配合 thinking_level='high' 防止图层错位偏移。

## Full Verbatim Prompt

```text
Decompose this 16:9 poster into 4 aligned layers on the original canvas: Layer 1 clean inpainted warm plaster wall with the diagonal window shadow; Layer 2 transparent PNG of ONLY the giant bold "MOTION" headline with the hidden middle letters "O", "T", and "I" fully restored behind the shoe; Layer 3 transparent PNG of ONLY the floating sculptural running shoe; Layer 4 transparent PNG of the corner metadata text. Keep every layer at its exact original position and size.
```

---

- **Run on Plykit (All 7 Endpoints Live):** [Open Nano Banana 3 Hub (layer-decomposition) →](https://plykit.ai/nano-banana-3/prompts?prompt=google-cloud-4layer-shoe-ad&utm_source=github&utm_medium=prompt_file&utm_campaign=awesome-nano-banana-3-prompts)
- **Original Source / Credit:** [@GoogleCloud](https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana)
- **Takedown / Update:** Creator of this prompt? [Open a 24h Takedown / Edit Request](../.github/ISSUE_TEMPLATE/takedown-request.yml) or email `support@plykit.ai`.
