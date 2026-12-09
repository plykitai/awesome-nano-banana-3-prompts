# Contributing to Awesome Nano Banana 3 Prompts / 贡献指南

Thank you for helping build the open, creator-credited knowledge base for **Google Nano Banana 3 (`gemini-nano-banana-3`)** across all 7 official endpoints!

## How to Submit a Prompt / 如何投稿提示词

1. **Quick Issue Submission (No Git required)**: Open a [Submit a Nano Banana 3 Prompt](.github/ISSUE_TEMPLATE/submit-prompt.yml) issue with the full prompt, endpoint mode, resolution/thinking settings, and public source URL.
2. **Pull Request (Fastest merge)**:
   - Add a new entry to `data/prompts.json` following the schema below.
   - Regenerate and validate locally:
     ```bash
     python3 scripts/build_readme.py
     python3 scripts/validate_entries.py
     ```
   - Open a PR against `main`. CI checks both `scripts/validate_entries.py` and `scripts/build_readme.py --check` (`scripts/ci-validate.yml.example`).

## Entry Schema (`data/prompts.json`)

| Field | Required | Rules |
|---|---|---|
| `id` | Yes | Unique kebab-case slug (e.g., `flaviocopes-moka-pot-hex-recolor`) |
| `origin` | Yes | `"community"` (external verified post/docs) or `"plykit-lab"` (Plykit-authored blueprint) |
| `verification_status` | Yes | `"official_example"`, `"community_tested"`, or `"authored_blueprint_pending_render"` (never mislabel unrendered drafts as live renders) |
| `title_en` / `title_zh` | Yes | Concise, descriptive bilingual titles |
| `category` | Yes | One of: `object-isolation-edit`, `layer-decomposition`, `rgba-cutouts`, `editable-svg`, `hex-brand-lock`, `ui-ad-typography`, `upsample-perception`, `ecommerce-kdp` |
| `mode` | Yes | One of: `text-to-image`, `edit`, `layer-decomposition`, `segment`, `svg-layering`, `upsample`, `dense-perception` |
| `author` | Yes | `@handle` (external creator/publisher) or `@plykitai` |
| `source_url` | Yes | Direct public URL to the original post/documentation or Plykit reference |
| `published_at` | Yes | ISO date (`YYYY-MM-DD`) |
| `resolution` | Yes | Recommended tier: `1K`, `2K`, `4K`, or `8K` |
| `aspect` | Yes | Supported aspect ratio (`auto`, `1:1`, `16:9`, `9:16`, `4:5`, `3:4`, `3:2`, `2:3`, `4:3`, `5:4`, `21:9`, `4:1`, `1:4`, `8:1`, `1:8`) |
| `thinking_level` | Yes | `minimal`, `medium`, `high`, or `n/a` (for `upsample`) |
| `prompt_lang` | Yes | ISO language code (`en`, `zh`, etc.) |
| `prompt_completeness` | Yes | `"full"` |
| `prompt` | Yes | Complete reproducible prompt text (`>= 50` chars, or explicit multi-image upsample instruction) |
| `tags` | Yes | 2–5 short lowercase tags |

## Attribution & 24h Takedown Policy / 署名与 24 小时下架机制

- **Original Creators First**: Every external entry credits the original `@author` and links directly to their public post or official guide. Never copy aggregator descriptions or hotlink third-party CDN media.
- **24-Hour Takedown SLA**: If you are a creator and want an entry edited, re-credited, or removed, open a [Creator Edit / Takedown Request](.github/ISSUE_TEMPLATE/takedown-request.yml) issue or email `support@plykit.ai`. We process all verified requests within 24 hours.
