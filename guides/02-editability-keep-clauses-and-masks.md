> Maintained 2026-12-12. [Google Gemini image documentation](https://ai.google.dev/gemini-api/docs/image-generation) · [Google pricing](https://ai.google.dev/gemini-api/docs/pricing) · [Plykit current quote](https://plykit.ai/nano-banana-3). Mode labels and parameter tables below describe the maintained Plykit workflow; they are not a direct Google API specification. Historic examples are not a fresh runtime verification.

# 02 · Editability First: Keep Clauses, Hard Masks, Soft Annotations & Auto-Masking

> **Verified:** `2026-12-09` from Google Cloud's official prompting & developer guides plus early creator field tests.
> **Related Hub:** [Read the Complete 2026 NB3 Guide on Plykit](https://plykit.ai/posts/nano-banana-3-prompt-guide-2026?utm_source=github&utm_medium=guide&utm_campaign=awesome-nano-banana-3-prompts)

---

## 1. Why Editability Changes Prompt Structure

Earlier image generators behaved like slot machines: changing a sofa's fabric or a poster's headline meant regenerating the entire image and hoping the composition survived. Nano Banana 3 separates **what changes** from **what locks**.

### The 4 Habits That Prevent Scene Drift
1. **End every edit with an explicit Keep Clause**: Name the immutable elements (*"Keep the room architecture, lighting, oak floor, rug, and camera angle unchanged. Change nothing else."*).
2. **Target one unambiguous element**: Anchor by canvas position (*"the pendant lamp on the left"*), reference slot (*"from image 2"*), or visual mark (*"circled in red"*).
3. **One change per turn, 1–2 hops from an approved master**: Long 10-turn chains soften micro-textures; branch variants directly from your sharpest approved `1K`/`2K` master and upscale at the very end.
4. **Match control weight to risk**:
   - **Text-only `edit`**: Material/color swaps, lighting shifts, language translation.
   - **Soft-mask annotation (`marked_image_url` / sketch)**: Moving furniture, pointing at crowded-scene items with arrows/boxes where surrounding lighting needs natural blending.
   - **Hard binary PNG `mask_url`**: E-commerce labels, faces, or architectural geometry where unmasked pixels MUST remain pixel-locked.

---

## 2. Hard Binary Masks (`mask_url`) vs. Soft Annotations

### Hard Binary Mask Rules (`edit`)
- `image_urls[0]` MUST be an **opaque** base image (`<= 2K` recommended before upsampling).
- `mask_url` MUST be a **lossless PNG** matching the EXIF-oriented pixel dimensions of `image_urls[0]`:
  - **White pixels (`> 127`)**: Editable region.
  - **Black pixels (`<= 127`)**: Preserved region.
- **Expand the mask past cast shadows & reflections**: A tight silhouette mask leaves a "ghost shadow" behind after removing an object. Include a small margin covering the old object's shadow and reflection.

### Automated Zero-Paint Masking via `dense-perception`
You no longer need to paint masks manually in Photoshop:
1. Call `dense-perception` with `task="instance_segmentation"` and `target="sofa"` (or `task="metric_depth"`).
2. Threshold the target object's flat-color mask (dilating slightly for shadow margin) into a lossless binary PNG.
3. Pass that binary PNG directly as `mask_url` to `edit`.

---

## 3. Real-World Failure Modes Observed on Launch Week

- **Selective edit leakage**: Even with text prompts, @nicdunz documented a case where asking NB3 to recolor only a chair got the green right but lost surrounding flowers. **Fix**: Add explicit nouns in the Keep Clause (*"keep all flowers on the side table identical"*) or switch to `mask_url`.
- **Plastic-skin portraits**: Unspecified portrait edits can over-smooth skin. **Fix**: Explicitly describe `"visible skin pores, fine lines, natural fabric weave, zero airbrushing or smoothing"`.
- **Misspelled copy**: Unquoted text descriptions invite filler copy. **Fix**: Always wrap exact strings in quotation marks (`"SUMMER SALE"`) and specify typographic role (`headline`, `subline`, `CTA button`).
