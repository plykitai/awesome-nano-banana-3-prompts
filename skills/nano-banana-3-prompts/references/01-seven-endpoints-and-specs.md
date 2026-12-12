# Workflow inputs and current sources / 输入与实时报价

Google Gemini documentation: https://ai.google.dev/gemini-api/docs/image-generation
Google pricing: https://ai.google.dev/gemini-api/docs/pricing
Plykit current quote: https://plykit.ai/nano-banana-3

Workflow names below identify the Plykit integration, not literal Google API URLs.

| Mode | Required | Constraints |
|---|---|---|
| text-to-image | prompt | 1K/2K/4K/8K; transparent requires PNG |
| edit | prompt, image references when editing | <=14 images; base first for masks; opaque base, matching lossless binary mask |
| layer-decomposition | image_url | 3–6 layers; opaque reconstructed Layer 0, RGBA foregrounds |
| segment | image_url | <=10 target objects; original or centered placement |
| svg-layering | prompt | hybrid SVG with editable text plus raster content; no native .fig/.psd promise |
| upsample | 1–14 image_urls | 2K/4K/8K; 8K input >=2K; no prompt/aspect override |
| dense-perception | image_url, task | instance_segmentation, metric_depth, surface_normals |

Maintained 2026-12-12 Google Standard image-output floor snapshot: 1K $0.0336, 2K $0.0504, 4K $0.1134, 8K $0.3402. Input/thinking tokens are additional. Refer to Google pricing for current upstream rates; these USD floors are not Plykit credits or an execution quote.
Use 1K draft → 2K approved master → optional 4K/8K. Multilayer output and thinking can add cost. Quote the exact stage before execution.

## Mask, layer and wait rules

For masked editing use an opaque base <=2K where possible; align the binary mask after EXIF orientation. White edits, black preserves. Never apply transparent background to the entire layer bundle: Layer 0 needs reconstructed opaque fill. Inspect SVG text nodes and embedded raster layers before promising editability. Decomposition may take 1–10 minutes. Resume the same job rather than treating a slow response as failure.
