---
name: nano-banana-3-prompts
description: 'Write Nano Banana 3 image prompts and editing plans. Use for image editing, Keep Clause, layer decomposition, RGBA cutouts, HEX recolor, 图片编辑、补底拆层、透明抠图、海报排版与阶梯超分。'
license: MIT
---

# Nano Banana 3 prompts / 图片工作流

Convert an EN or ZH brief into a copyable prompt, mode, required inputs, output format and quote assumptions. Preserve the user's requested model. Paid submission requires authorization and a current Plykit quote.

Choose text-to-image for a new scene; edit for a controlled change; layer-decomposition for 3–6 aligned PNG layers; segment for transparent cutouts; svg-layering for hybrid SVG; upsample for enlargement; dense-perception for masks/depth/normals. These are Plykit workflow labels; consult current Google documentation before a direct Google API integration.

Write edits as [Change] + [Target] + [Material/HEX] + [Keep Clause]. Name unchanged objects, lighting, camera angle and packaging text. Quote every exact string, assign headline/subline/CTA roles and specify a font; check fine print at 2K. Use 1–2 HEX targets per turn.

Draft at 1K, approve edits at 2K, then upscale the approved master. 8K upsampling needs >=2K input; omit prompt and aspect overrides for upsample. Transparent output requires PNG. A hard mask is a lossless binary PNG matching the oriented opaque base pixel-for-pixel; white edits, black preserves. Layer 0 must remain an opaque reconstructed background; foreground layers carry alpha. Hybrid SVG may contain embedded raster content; deliverable is not native Figma/PSD.

For waxy portraits, try the Anti-Slop preset: natural window side light, matte skin, visible pores, restrained local contrast, soft shadow falloff, no beauty smoothing. If realism remains weak, discuss NB 2.1; consider GPT Image 2.6 for complex poster typography or Chinese neon text. Verify availability before switching. Do not promise perfect brand text, arithmetic or unchanged pixels.

Return the prompt and parameter plan plus checks for text, color, alpha and layout. Decomposition may take 1–10 minutes: track the existing job instead of resubmitting. Preflight rejection deducts 0 credits; upstream failure, terminal timeout or probe rejection receives 100% automatic credit refund. Running jobs cannot be cancelled for a mid-run refund.
前置拦截 0 扣；上游故障、终态超时或探针拒收 100% 原路自动退分；运行中不支持中途取消退分。

Read [endpoints and pricing](references/endpoints-and-pricing.md) for mode-specific inputs, current official documentation and live quote instructions. Read [pitfalls and routing](references/pitfalls-and-routing.md) for eight failure cases and model-selection boundaries. Read [prompt templates](references/prompt-templates.md) for full editing and layering templates.

中文执行：先选新图、局部编辑、拆层、抠图、混合 SVG、超分或感知图模式。按“改动＋目标＋材质/色值＋保持条款”写提示词，明确哪些元素不变。1K 草稿通过后做 2K，再按需升到 8K；透明图用 PNG，补底层保持不透明。交付前核文字、色值、透明边缘与布局；拆层耐心等待原任务，不盲目重发。复杂排版或写实人像不达标时，先说明原因再讨论换模。
