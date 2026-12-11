# 2.5D Game Key-Art Depth Decomposition (4 Parallax Plates)
> **2.5D 游戏主视觉 4 景深图层拆解（自动修补桥拱背景）**

[![Run on Plykit](https://img.shields.io/badge/Run_Nano_Banana_3-Plykit.ai-0EA5E9?style=for-the-badge)](https://plykit.ai/nano-banana-3/prompts?prompt=google-cloud-4layer-parallax-game&utm_source=github&utm_medium=prompt_file&utm_campaign=awesome-nano-banana-3-prompts)

| Field | Value |
|---|---|
| **ID** | `google-cloud-4layer-parallax-game` |
| **Origin & Verification** | External (@GoogleCloud · Official Google Docs Example) / Google 官方文档样例 |
| **Author / Credit** | [@GoogleCloud](https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana) |
| **Mode** | `layer-decomposition` |
| **Official Endpoint** | `google/nano-banana-3/layer-decomposition` |
| **Category** | `layer-decomposition` |
| **Resolution / Aspect / Thinking** | `2K` · `16:9` · `thinking=high` |
| **Language** | `en` |
| **Published** | `2026-12-08` |
| **Tags** | `layer-decomposition`, `parallax`, `game-art`, `2.5d` |

## Production Notes / 实战要点

- **EN:** Groups small secondary props ('traveler and mossy cliff ledge') together so total plates stay within the 3–6 layer limit while reconstructing hidden bridge arches.
- **ZH:** 将人物与近景苔藓岩壁合并为一个图层，严格控制在 3–6 层上限内，同时完整补齐人物身后的石桥拱洞。

## Full Verbatim Prompt

```text
Decompose this 16:9 adventure-game key art into 4 aligned depth layers for 2.5D parallax: Layer 1 clean inpainted golden sky, mountains, and valley with the bridge, traveler, and pine trees removed; Layer 2 transparent PNG of ONLY the ancient sandstone viaduct with the hidden stone arch behind the traveler reconstructed; Layer 3 transparent PNG of ONLY the traveler in the orange cloak and mossy cliff ledge; Layer 4 transparent PNG of ONLY the right-edge foreground pine tree and ferns. Keep exact original positions and scale.
```

---

- **Run on Plykit (All 7 Endpoints Live):** [Open Nano Banana 3 Hub (layer-decomposition) →](https://plykit.ai/nano-banana-3/prompts?prompt=google-cloud-4layer-parallax-game&utm_source=github&utm_medium=prompt_file&utm_campaign=awesome-nano-banana-3-prompts)
- **Original Source / Credit:** [@GoogleCloud](https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana)
- **Takedown / Update:** Creator of this prompt? [Open a 24h Takedown / Edit Request](../.github/ISSUE_TEMPLATE/takedown-request.yml) or email `support@plykit.ai`.
