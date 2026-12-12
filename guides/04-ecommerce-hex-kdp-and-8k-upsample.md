> Maintained 2026-12-12. [Google Gemini image documentation](https://ai.google.dev/gemini-api/docs/image-generation) · [Google pricing](https://ai.google.dev/gemini-api/docs/pricing) · [Plykit current quote](https://plykit.ai/nano-banana-3). Mode labels and parameter tables below describe the maintained Plykit workflow; they are not a direct Google API specification. Historic examples are not a fresh runtime verification.

# 04 · E-Commerce HEX Color Lock, Amazon KDP Workflows & 4K/8K Upsampling

> **Plykit Hub:** [Explore Nano Banana 3 on Plykit](https://plykit.ai/nano-banana-3?utm_source=github&utm_medium=guide&utm_campaign=awesome-nano-banana-3-prompts)

---

## 1. E-Commerce Product Studio: HEX Lock & Curved Packaging Wraps

Merchants burn huge budgets re-shooting colorways and localized SKU packaging. Nano Banana 3 solves both with two repeatable patterns:

### Pattern A: Strict HEX Variant Recoloring
- Always pass exact hex strings (`#0EA5E9`, `#C86D49`) rather than fuzzy adjectives (`"sky blue"`).
- Name fewer HEX colors per prompt (`1–2` targets) to prevent color bleed across trims.
- Lock non-target materials explicitly: *"Recolor only the anodized aluminum bottle body to matte #0EA5E9. Keep the brushed brass cap, embossed label text, specular highlights, and studio lighting identical."*

### Pattern B: 3D Curved & Crushed Packaging Wrap
- Pair `image_urls[0]` (an evenly lit blank product vessel) + `image_urls[1]` (flat 2D dieline/label artwork).
- Describe physical surface deformation: *"Wrap the flat label from image 2 around the blank aluminum can in image 1 so it follows the cylindrical curvature, bending naturally across condensation droplets while leaving the silver lid and rim exposed."*
- For dense 6pt nutrition/ingredient panels, **render at `2K` minimum** (`1K` softens micro-text) and set `thinking_level="high"`.

---

## 2. Amazon KDP Coloring Books & Full-Wrap Covers

Nano Banana 3 introduces major upgrades for Amazon KDP publishers:
1. **Interior Coloring Pages (`300 DPI` Print Ready)**:
   - Prompt explicitly for `"clean continuous solid black ink outlines (#000000) on pure flat white background (#FFFFFF), zero grey shading, zero crosshatching, zero halftone dots, closed vector-clean regions ready for crayon/marker coloring"`.
   - Draft layouts at `1K` (`aspect_ratio="3:4"` or `"4:5"` matching 8.5×11" trim), inspect line closure, then run **`upsample` to `4K`** (`$0.113` Google / `$0.133` fal base) for crisp 300+ DPI print interiors.
2. **Full-Wrap KDP Covers (`svg-layering` + Extreme Ratios)**:
   - Use `svg-layering` with quoted **Front Title**, **Subtitle**, **Author Name**, **Spine Title**, and **Back Blurb + Blank White ISBN Barcode Box (`#FFFFFF`)** so you can tweak trim width or subtitle copy directly in Illustrator/Figma without regenerating the cover illustration.
   - Or leverage NB3's new **`4:1` / `8:1` / `1:4` / `1:8`** extreme aspect ratios for horizontal e-commerce A+ detail strips and tall vertical bookmarks/spines.

---

## 3. Two-Stage `1K -> 2K -> 8K` Upsampling Rules (`upsample`)

`8K` costs **~10x more** than `1K` (`11,340` vs `1,120` image output tokens: `$0.3402` vs `$0.0336` Google Standard; `$0.4002` vs `$0.0395` fal base). Never burn `8K` on exploratory drafts:

1. **Draft at `1K`** (`minimal` or `medium` thinking) to verify layout, HEX color harmony, and text placement.
2. **Refine / Mask-Edit at `2K`**: `2K` is Google's recommended floor for legible fine typography and is the **mandatory prerequisite resolution for `8K` upsampling** (`upsample` rejects `< 2K` sources for `8K`).
3. **Upsample Approved Masters Last**: Call `upsample` (`resolution="4K"` for A4/KDP print, or `"8K"` for large-format posters/billboards/heavy crops). Remember `upsample` takes `image_urls` ONLY (`1–14` images) and ignores text prompts or aspect ratio changes.
