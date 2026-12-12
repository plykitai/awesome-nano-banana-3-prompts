> Maintained 2026-12-12. [Google Gemini image documentation](https://ai.google.dev/gemini-api/docs/image-generation) · [Google pricing](https://ai.google.dev/gemini-api/docs/pricing) · [Plykit current quote](https://plykit.ai/nano-banana-3). Mode labels and parameter tables below describe the maintained Plykit workflow; they are not a direct Google API specification. Historic examples are not a fresh runtime verification.

# 03 · Auto Layer Decomposition, Native RGBA Cutouts & Hybrid Layered SVG

> **Verified:** `2026-12-09` from `{layer-decomposition,segment,svg-layering}` OpenAPI schemas and live API benchmarks (`flaviocopes.com`, Google Cloud Dev Guide).
> **Plykit Hub:** [Explore NB3 Prompt Recipes on Plykit](https://plykit.ai/nano-banana-3/prompts?utm_source=github&utm_medium=guide&utm_campaign=awesome-nano-banana-3-prompts)

---

## 1. Auto Layer Decomposition (`layer-decomposition`)

Instead of flattening foreground text, products, and scenery into one grid, `layer-decomposition` separates an input image into **`3` to `6` full-canvas PNG layers** in z-order:
- **`layers[0]`**: Cleanly **inpainted opaque background** (foreground items removed and hidden wall/sky reconstructed).
- **`layers[1..N]`**: **Transparent RGBA foreground plates** aligned to the exact original canvas coordinates.

### Rules for Tight Spatial Registration
1. **Default `thinking_level` to `high`**: Lower thinking levels can return re-centered or enlarged cutouts that drift when recomposited.
2. **Match `aspect_ratio` to the source image** (or leave `auto`) and explicitly state `"do not re-center, enlarge, or crop any layer; preserve exact canvas coordinates"`.
3. **Name every layer in order** using the `layers[]` array (`3..6` items) and explicitly call out hidden letters or geometry to reconstruct (e.g., `"restoring the hidden middle letters 'O', 'T', 'I' behind the shoe"`).
4. **Do NOT force `background="transparent"` on layer decomposition**: Live API testing (`flaviocopes.com`) proved forcing global transparency forces Layer 0 to become transparent instead of returning a clean inpainted background plate.
5. **Know the ceiling**: Decomposition caps at **6 layers** (busy scenes get grouped) and returns **raster PNGs**, not vector files. Expect `40–55s` execution time at `high` thinking.

---

## 2. Native RGBA Cutouts & Object Segmentation (`segment`)

Use `segment` (or `background="transparent"` + `output_format="png"` on base generation) when you want true 4-channel RGBA PNGs without a separate background-removal API:
- **`placement="original"`** (default): Preserves exact canvas position so you can drop the cutout back into a multi-layer layout.
- **`placement="centered"`**: Centers each extracted item with even transparent margins for product catalogs or sticker sheets.
- **Crowded scenes**: Supply `marked_image_url` (a copy of `image_url` with a bold red circle/box/arrow) alongside the clean `image_url` so NB3 isolates the exact target without transferring the red mark onto the cutout.
- **Avoid competing words**: Never write `"white background"`, `"checkerboard"`, `"studio floor"`, or `"plinth"` in a transparency prompt. Specify `"isolated on a transparent background"`, `"keep interior handle gaps transparent"`, and choose either `"no cast shadow"` (clean stickers) or `"soft semi-transparent contact shadow"` (grounded product drop-ins).

---

## 3. Hybrid Layered SVG (`svg-layering`) — Marketing Claim vs. Code Reality

Both Google's blog and real developer testing confirm critical engineering nuances for `svg-layering`:
- **What it actually outputs**: A self-contained `image/svg+xml` file containing **live editable `<text>` elements**, named `<g>` layer groups, exact HEX vector shapes (`<rect fill="#14213D">`), AND **embedded base64 raster PNG layers** alongside a flattened `preview_image` PNG.
- **Why that matters**:
  1. You **CAN** open the `.svg` in Figma/Illustrator or edit `<text>` copy, HEX fills, and translations directly in XML/DOM with zero extra model calls.
  2. You **CANNOT** treat it as a 5 KB hand-coded icon: live tests measured ~`2.68 MB` hybrid SVGs because of embedded base64 textures. Optimize/extract embedded PNG plates before shipping to production web DOM!
  3. **Single-turn constraint**: `svg_layering` does not currently support multi-turn `previous_interaction_id` chaining in the API—iterate your raster visual first, or edit the exported SVG directly.
