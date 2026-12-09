# 01 · Google Nano Banana 3: All 7 Official Endpoints, OpenAPI Limits & Token Pricing

> **Verified:** `2026-12-09` against Google DeepMind / Google Cloud official launch documentation (`2026-12-08` GA) and live `fal.ai` OpenAPI schemas (`google/nano-banana-3*`).  
> **Plykit Hub:** [Nano Banana 3 Live Hub on Plykit (All 7 Endpoints Active)](https://plykit.ai/nano-banana-3?utm_source=github&utm_medium=guide&utm_campaign=awesome-nano-banana-3-prompts) · [Prompt Library](https://plykit.ai/nano-banana-3/prompts?utm_source=github&utm_medium=guide&utm_campaign=awesome-nano-banana-3-prompts)

---

## 1. The Paradigm Shift: Editability & Structured Outputs

Released on **December 8, 2026** (`gemini-nano-banana-3`), Nano Banana 3 moves AI image workflows beyond single flat raster "prompt roulette." Rather than regenerating an entire frame whenever one color, word, or object needs revision, it introduces:

- **Object isolation & hard/soft masking** (edit one element while locking the rest of the frame)
- **3–6 layer raster decomposition** (clean inpainted background plate + aligned RGBA foreground layers)
- **Native 4-channel RGBA transparency** (true alpha masks without fake checkerboards)
- **Hybrid layered SVG export** (`image/svg+xml` with live `<text>` nodes and `<g>` layer groups)
- **Exact HEX color & named font targeting**
- **Direct 2K/4K/8K upsampling** and **promptable dense visual perception** (instance segmentation, monocular metric depth, surface normals)

---

## 2. All 7 Official `fal.ai` Endpoints & Google API Equivalents

| # | `fal.ai` Endpoint | Google `v1beta` Interactions Equivalent | Required Inputs | Key Optional Parameters & Defaults | Output Shape |
|---|---|---|---|---|---|
| 1 | `google/nano-banana-3` | `gemini-nano-banana-3` (`ImageResponseFormat`) | `prompt` | `resolution` (`1K` def, `2K`, `4K`, `8K`), `aspect_ratio` (`auto` + 14 ratios incl. `4:1/1:4/8:1/1:8`), `background` (`auto/transparent/opaque`), `output_format` (`png` def, `jpeg`, `webp`), `thinking_level` (`medium` def, `minimal/high`), `num_images` (`1..4`), `enable_web_search`, `enable_image_search`, `system_prompt`, `seed` | `images[]`, `description` |
| 2 | `google/nano-banana-3/edit` | `gemini-nano-banana-3` (multi-turn / `mask` / `video` / `pdf` inputs) | `prompt` | All base params + `image_urls` (up to `14` refs; `image_urls[0]` = `BASE_IMAGE` when masked), `mask_url` (lossless binary PNG), `video_url` (`<=15MB` or YouTube URL), `pdf_url` (`<=15MB`) | `images[]`, `description` |
| 3 | `google/nano-banana-3/layer-decomposition` | `gemini-nano-banana-3` (layer decomposition prompt + `thinking_level="high"`) | `image_url` | `num_layers` (`3..6`, def `4`), `layers` (3–6 explicit strings overriding `num_layers`), `prompt`, `resolution` (def `2K`), `thinking_level` (def `high`), `aspect_ratio` (`auto`) | `layers[]` (`[0]` inpainted RGB bg + `[1..N]` RGBA PNGs), `description` |
| 4 | `google/nano-banana-3/segment` | `gemini-nano-banana-3` (`background="transparent"` object extraction) | `image_url` | `objects` (up to `10` subjects), `marked_image_url` (annotated copy with boxes/circles/arrows), `prompt`, `placement` (`original` def, `centered`), `resolution` (def `2K`), `thinking_level` (def `medium`) | `images[]` (RGBA PNGs), `description` |
| 5 | `google/nano-banana-3/svg-layering` | `gemini-nano-banana-3` (`ImageConfig.task="svg_layering"`) | `prompt` | `image_urls` (up to `14` refs), `resolution` (def `1K`), `aspect_ratio`, `thinking_level` (def `medium`), `system_prompt` | `svg` (`image/svg+xml`), `preview_image` (PNG), `description` |
| 6 | `google/nano-banana-3/upsample` | `gemini-nano-banana-3` (`ImageConfig.task="upscale"`) | `image_urls` (`1..14`) | `resolution` (`2K` def, `4K`, `8K` — **no `1K`**), `output_format` (`png` def, `jpeg`, `webp`) — **no text prompt or aspect override** | `images[]` |
| 7 | `google/nano-banana-3/dense-perception` | `gemini-nano-banana-3` (Vision Banana dense perception tasks) | `image_url`, `task` | `task` (`instance_segmentation`, `metric_depth`, `surface_normals`), `target` (e.g. `car`), `prompt` (geometry steering), `resolution` (def `2K`), `thinking_level` (def `high`) | `image` (1:1 lossless PNG map), `task`, `description` |

---

## 3. Hard Technical Constraints & Gotchas

1. **`transparent` requires `png`**: Setting `background="transparent"` with `jpeg` fails validation (`400 INVALID_ARGUMENT`). Always pair `transparent` with `output_format="png"`.
2. **`8K` upsampling requires `>= 2K` input**: You cannot jump a `1K` draft straight to `8K` in `upsample`; stage `1K -> 2K` first, or generate natively at `2K` before calling `upsample` at `8K`.
3. **8K file sizes & latency**: An `8K` image at `16:9` is `10880x6120` (~`100 MB` as PNG; roughly half as JPEG). Independent API tests (`flaviocopes.com`) measured ~`12–16s` for simple `1K` generation and ~`44–52s` for `layer-decomposition` / `svg-layering`, while Google documents that `4K`/`8K` with `thinking_level="high"` can take **several minutes** (set timeouts >= `300s` and run asynchronously via queues).
4. **Google API `v1beta` requirement**: Transparent backgrounds, hard binary masks, layer decomposition, layered SVGs, and upscaling require the `v1beta` endpoint (`Interactions API`).
5. **Hard mask prerequisites**: Base image MUST be opaque; `mask_url` MUST be a lossless PNG whose EXIF-oriented dimensions match `image_urls[0]` pixel-for-pixel (white `>127` = edit, black `<=127` = preserve). Google advises keeping base images `<= 2K` for mask edits and upsampling afterward.

---

## 4. Verified Upstream Pricing Matrix (Read Date: `2026-12-09`)

> Note: Google Gemini API offers **no free API tier** for `gemini-nano-banana-3` (Paid Tier only; paid data is excluded from training Google models per Google Terms).

| Channel | Input Tokens (Text/Img/Vid) | Output Text & Thinking | Output Image Tokens | `1K` (`1,120` tok) Image Floor | `2K` (`1,680` tok) Image Floor | `4K` (`3,780` tok) Image Floor | `8K` (`11,340` tok) Image Floor |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Google Gemini API (Standard)** | `$1.50 / 1M` | `$7.50 / 1M` | `$30.00 / 1M` | `$0.0336` | `$0.0504` | `$0.1134` (~`$0.113`) | `$0.3402` |
| **Google Gemini API (Batch 50% off)** | `$0.75 / 1M` | `$3.75 / 1M` | `$15.00 / 1M` | `$0.0168` | `$0.0252` | `$0.0567` | `$0.1701` |
| **`fal.ai` (`google/nano-banana-3*`)** | `$1.764 / 1M` | `$8.823 / 1M` | `$35.294 / 1M` | `$0.03953` + input/think | `$0.05929` + input/think | `$0.13341` + input/think | `$0.40023` + input/think |

- **Hidden cost multiplier**: Every output layer in `layer-decomposition` (`3..6` layers) and every extracted cutout in `segment` bills its own image output token block, and `thinking_level="high"` adds reasoning tokens on top. Always draft at `1K` (`minimal` or `medium` thinking) before scaling to `4K`/`8K` or multi-layer exports.
- **Google Search Grounding**: First `5,000` grounded requests/month are shared free across Gemini 3+ models, then `$14 / 1,000` requests (`fal.ai` per-call search surcharge is currently `unknown` until verified on an authorized live billing receipt).
