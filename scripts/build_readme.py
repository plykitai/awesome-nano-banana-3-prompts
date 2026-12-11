#!/usr/bin/env python3
"""Deterministic generator for prompts/*.md, README.md (EN), and README.zh-CN.md (ZH).

Usage:
  python3 scripts/build_readme.py          # Generate/update files
  python3 scripts/build_readme.py --check  # Fail if generated files differ from disk
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "prompts.json"
PROMPTS_DIR = ROOT / "prompts"

UTM_README = "utm_source=github&utm_medium=readme&utm_campaign=awesome-nano-banana-3-prompts"
UTM_PROMPT = "utm_source=github&utm_medium=prompt_file&utm_campaign=awesome-nano-banana-3-prompts"

CATEGORY_META = [
    ("object-isolation-edit", "Object Isolation, Masks & Surgical Edits", "对象隔离、遮罩与精准局部编辑"),
    ("layer-decomposition", "Auto Layer Decomposition & 2.5D Parallax", "自动图层拆解与 2.5D 视差分层"),
    ("rgba-cutouts", "Native RGBA Transparent Cutouts & Stickers", "原生 RGBA 透明抠图与贴纸"),
    ("editable-svg", "Hybrid Layered SVG & Live Editable Text", "分层 SVG 与活字可编辑海报"),
    ("hex-brand-lock", "HEX Brand Color Lock & Curved Packaging", "HEX 品牌色锁定与曲面包装贴图"),
    ("ui-ad-typography", "Pixel-Perfect UI, Posters & Localization", "像素级界面、广告排版与多语本地化"),
    ("upsample-perception", "4K/8K Upsample & Dense Visual Perception", "4K/8K 超分放大与密集视觉感知"),
    ("ecommerce-kdp", "E-Commerce Studios & Amazon KDP Workflows", "电商商拍工坊与 Amazon KDP 出版"),
]

VERIFICATION_LABELS = {
    "official_example": ("Official Google Docs Example", "Google 官方文档样例"),
    "community_tested": ("Community Tested Example", "社区实测样例"),
    "plykit_live_rendered": ("Plykit Lab Live Render", "Plykit Lab 实拍已渲染"),
    "authored_blueprint_pending_render": ("Plykit Blueprint (Pending Live Render)", "Plykit 原创蓝图（待实测出图）"),
}


def truncate_oneline(text: str, limit: int = 105) -> str:
    clean = " ".join(text.replace("|", "\\|").split())
    return clean if len(clean) <= limit else clean[: limit - 1].rstrip() + "…"


def render_prompt_file(entry: dict) -> str:
    run_url = f"https://plykit.ai/nano-banana-3/prompts?prompt={entry['id']}&{UTM_PROMPT}"
    ver_en, ver_zh = VERIFICATION_LABELS.get(entry.get("verification_status", ""), ("Verified Entry", "已核验条目"))
    origin_badge = (
        f"Plykit Lab ({ver_en})"
        if entry["origin"] == "plykit-lab"
        else f"External ({entry['author']} · {ver_en})"
    )
    lines = [
        f"# {entry['title_en']}",
        f"> **{entry['title_zh']}**",
        "",
        f"[![Run on Plykit](https://img.shields.io/badge/Run_Nano_Banana_3-Plykit.ai-0EA5E9?style=for-the-badge)]({run_url})",
        "",
        "| Field | Value |",
        "|---|---|",
        f"| **ID** | `{entry['id']}` |",
        f"| **Origin & Verification** | {origin_badge} / {ver_zh} |",
        f"| **Author / Credit** | [{entry['author']}]({entry['source_url']}) |",
        f"| **Mode** | `{entry['mode']}` |",
        f"| **Official Endpoint** | `{entry['endpoint_id']}` |",
        f"| **Category** | `{entry['category']}` |",
        f"| **Resolution / Aspect / Thinking** | `{entry['resolution']}` · `{entry['aspect']}` · `thinking={entry['thinking_level']}` |",
        f"| **Language** | `{entry.get('prompt_lang', 'en')}` |",
        f"| **Published** | `{entry['published_at']}` |",
        f"| **Tags** | {', '.join(f'`{t}`' for t in entry.get('tags', []))} |",
        "",
    ]

    if entry.get("preview_asset"):
        lines.extend([
            "## Plykit Lab Live Render Preview",
            "",
            f"[![{entry['title_en']}](../{entry['preview_asset']})]({run_url})",
            "",
        ])

    if entry.get("notes_en") or entry.get("notes_zh"):
        lines.extend([
            "## Production Notes / 实战要点",
            "",
        ])
        if entry.get("notes_en"):
            lines.append(f"- **EN:** {entry['notes_en']}")
        if entry.get("notes_zh"):
            lines.append(f"- **ZH:** {entry['notes_zh']}")
        lines.append("")

    lines.extend([
        "## Full Verbatim Prompt",
        "",
        "```text",
        entry["prompt"],
        "```",
        "",
        "---",
        "",
        f"- **Run on Plykit (All 7 Endpoints Live):** [Open Nano Banana 3 Hub ({entry['mode']}) →]({run_url})",
        f"- **Original Source / Credit:** [{entry['author']}]({entry['source_url']})",
        "- **Takedown / Update:** Creator of this prompt? [Open a 24h Takedown / Edit Request](../.github/ISSUE_TEMPLATE/takedown-request.yml) or email `support@plykit.ai`.",
        "",
    ])
    return "\n".join(lines)


def render_readme_en(data: dict) -> str:
    entries = data["entries"]
    total = len(entries)
    lab_count = sum(1 for e in entries if e["origin"] == "plykit-lab")
    rendered_entries = [e for e in entries if e.get("preview_asset")]
    rendered_count = len(rendered_entries)
    pending_count = sum(1 for e in entries if e.get("verification_status") == "authored_blueprint_pending_render")
    comm_count = total - lab_count
    updated = data["updated_at"]

    by_cat: dict[str, list[dict]] = {slug: [] for slug, _, _ in CATEGORY_META}
    for e in entries:
        by_cat.setdefault(e["category"], []).append(e)

    parts = [
        f"<!-- AUTO-GENERATED BY scripts/build_readme.py ON {updated}. Edit data/prompts.json instead. -->",
        "",
        "# Awesome Nano Banana 3 Prompts",
        "",
        "<p align=\"center\">",
        f"  <a href=\"https://plykit.ai/nano-banana-3?{UTM_README}\">",
        "    <img src=\"assets/hero-architecture.webp\" alt=\"Awesome Nano Banana 3 Prompts — 29 curated prompts across all 7 official endpoints, guides, and installable Agent Skill\" width=\"100%\" />",
        "  </a>",
        "</p>",
        "",
        "<p align=\"center\">",
        "  <a href=\"README.md\"><strong>English</strong></a> · <a href=\"README.zh-CN.md\"><strong>简体中文</strong></a>",
        "</p>",
        "",
        "<p align=\"center\">",
        f"  <img src=\"https://img.shields.io/badge/Prompts-{total}_Curated-0EA5E9?style=flat-square\" alt=\"Prompts count\" />",
        "  <img src=\"https://img.shields.io/badge/Endpoints-All_7_Live-10B981?style=flat-square\" alt=\"All 7 Endpoints\" />",
        "  <img src=\"https://img.shields.io/badge/Agent_Skill-SKILL.md_Ready-8B5CF6?style=flat-square\" alt=\"Agent Skill Ready\" />",
        "  <img src=\"https://img.shields.io/badge/License-MIT-blue?style=flat-square\" alt=\"MIT License\" />",
        "</p>",
        "",
        f"The open-source, creator-credited prompt library, technical handbook, and installable AI Agent Skill for **Google Nano Banana 3 (`gemini-nano-banana-3`, GA Dec 8, 2026)** across all 7 official `fal.ai` / Gemini API endpoints: **Text-to-Image, Precision Edit (Masks/Video/PDF), 3–6 Layer Decomposition, RGBA Segmentation, Hybrid Layered SVG, 2K->8K Upsample, and Dense Visual Perception**.",
        "",
        f"**[▶ Run All 7 Endpoints Live on Plykit](https://plykit.ai/nano-banana-3?{UTM_README})** · **[🧩 Browse Prompt Library](https://plykit.ai/nano-banana-3/prompts?{UTM_README})** · **[📖 Read the 2026 NB3 Guide](https://plykit.ai/posts/nano-banana-3-prompt-guide-2026?{UTM_README})** · **[🤖 Install Agent Skill](#installable-ai-agent-skill)**",
        "",
        f"> **Live Release Status (`{updated}`):** Google launched Nano Banana 3 on Dec 8, 2026 and all 7 `fal.ai` endpoints went live on Dec 9, 2026. **All 7 official Nano Banana 3 endpoints are LIVE & ACTIVE on Plykit ([`/nano-banana-3`](https://plykit.ai/nano-banana-3?{UTM_README}))** with transparent workspace credit quotes. This repository includes **{rendered_count} live-rendered Plykit Lab visual samples** (`assets/renders/`), **{pending_count} authored workflow blueprints pending gallery render**, and **{comm_count} creator-credited external/official prompts**.",
        "",
        f"- **{total} curated full prompts** in [`prompts/`](prompts/) and machine-readable [`data/prompts.json`](data/prompts.json) (**{rendered_count} live-rendered Plykit Lab samples** + **{pending_count} Plykit blueprints** + **{comm_count} verified external/official prompts**)",
        "- **100% creator-credited**: every external prompt links directly to its original public post or Google documentation with a 24h takedown SLA",
        "- **Truth-synced parameters**: every endpoint ID, enum, default, resolution token cost, and limitation verified against live `fal.ai` OpenAPI schemas (`2026-12-09`)",
        "- **Plykit Open Ecosystem**: companion to [`plykitai/awesome-happywan-prompts`](https://github.com/plykitai/awesome-happywan-prompts)",
        "",
        "---",
        "",
        "## Table of Contents",
        "",
        "- [7 Official Endpoints & API Token Pricing](#7-official-endpoints--api-token-pricing)",
        "- [Production Guides](#production-guides)",
        "- [Installable AI Agent Skill](#installable-ai-agent-skill)",
        f"- [Curated Prompt Library ({total} Entries)](#curated-prompt-library)",
    ]
    for slug, en_name, _ in CATEGORY_META:
        cnt = len(by_cat.get(slug, []))
        anchor = en_name.lower().replace(",", "").replace("&", "").replace("/", "").replace(".", "").replace("  ", " ").strip().replace(" ", "-")
        parts.append(f"  - [{en_name}](#{anchor}) ({cnt})")
    parts.extend([
        "- [Credits, Licensing & 24h Takedown](#credits-licensing--24h-takedown)",
        "",
        "---",
        "",
        "## 7 Official Endpoints & API Token Pricing",
        "",
        f"<a href=\"https://plykit.ai/nano-banana-3?{UTM_README}\"><img src=\"assets/seven-endpoints-map.webp\" alt=\"Google Nano Banana 3 — 7 Official fal.ai Endpoints & Constraints Matrix\" width=\"100%\" /></a>",
        "",
        "| Mode | Official `fal.ai` Endpoint | Required | Key Verified Constraints |",
        "|---|---|---|---|",
        "| **Text to Image** | `google/nano-banana-3` | `prompt` | `1K–8K`, 15 ratios (`auto` + `4:1/1:4/8:1/1:8`), `background=transparent` requires `png` |",
        "| **Precision Edit** | `google/nano-banana-3/edit` | `prompt` | `<=14 image_urls`, lossless binary `mask_url` (`<=2K` base), `video_url`/`pdf_url` `<=15MB` |",
        "| **Layer Decomposition** | `google/nano-banana-3/layer-decomposition` | `image_url` | `3–6` registered PNGs (`layers[0]` inpainted bg), `thinking=high` default; never force `transparent` |",
        "| **Object Segmentation** | `google/nano-banana-3/segment` | `image_url` | Extract `<=10` `objects` onto RGBA PNGs; `marked_image_url`; `placement=original|centered` |",
        "| **Layered SVG** | `google/nano-banana-3/svg-layering` | `prompt` | Hybrid `image/svg+xml` (live `<text>` + `<g>` + embedded PNG) + `preview_image`; single-turn |",
        "| **Upsample (2K–8K)** | `google/nano-banana-3/upsample` | `image_urls` (`1..14`) | `2K/4K/8K` only (`8K` REQUIRES `>=2K` input); rejects text `prompt` & `aspect_ratio` |",
        "| **Dense Perception** | `google/nano-banana-3/dense-perception` | `image_url`, `task` | `instance_segmentation` / `metric_depth` / `surface_normals` -> 1:1 lossless PNG map |",
        "",
        "### Upstream API Token Rates (Verified `2026-12-09`, Paid Tier Only)",
        "- **Google Gemini API (Standard):** `$1.50/1M` input · `$7.50/1M` text/thinking out · `$30.00/1M` image out -> **`1K = $0.0336`** (`1,120` tok) · **`2K = $0.0504`** (`1,680` tok) · **`4K = $0.1134`** (`3,780` tok) · **`8K = $0.3402`** (`11,340` tok); Batch API = 50% off.",
        "- **`fal.ai` (`google/nano-banana-3*`):** `$1.764/1M` input · `$8.823/1M` text/thinking out · `$35.294/1M` image out (`1K = $0.03953` image floor + input & thinking tokens).",
        f"- **Cost Rule:** Draft at `1K`, edit at `2K`, and call `upsample` (`4K`/`8K`) ONLY on approved masters. All 7 endpoints are live on [`plykit.ai/nano-banana-3`](https://plykit.ai/nano-banana-3?{UTM_README}) with upfront workspace credit quotes before every run (`120` free credits on email verification, never-expiring packs from `$4.90`, Starter from `$9.90/mo`).",
        "",
        "---",
        "",
        "## Production Guides",
        "",
        "1. **[01 · All 7 Official Endpoints, OpenAPI Limits & Token Pricing](guides/01-seven-endpoints-and-specs.md)**",
        "2. **[02 · Editability First: Keep Clauses, Hard Masks, Soft Annotations & Auto-Masking](guides/02-editability-keep-clauses-and-masks.md)**",
        "3. **[03 · Auto Layer Decomposition, Native RGBA Cutouts & Hybrid Layered SVG](guides/03-layers-rgba-and-editable-svg.md)**",
        "4. **[04 · E-Commerce HEX Color Lock, Amazon KDP Workflows & 4K/8K Upsampling](guides/04-ecommerce-hex-kdp-and-8k-upsample.md)**",
        "",
        "---",
        "",
        "## Installable AI Agent Skill",
        "",
        "Equip Claude Code, Codex, Cursor, or OpenClaw with our **Nano Banana 3 Prompt Director** ([`skills/nano-banana-3-prompts/SKILL.md`](skills/nano-banana-3-prompts/SKILL.md), legacy alias [`skill/SKILL.md`](skill/SKILL.md)) to enforce all 7 endpoint constraints, Keep Clauses, HEX locks, and 1K->2K->8K cost rules:",
        "",
        "```bash",
        "# Install directly via skills CLI (Claude Code / Codex / Cursor / OpenClaw)",
        "npx skills add plykitai/awesome-nano-banana-3-prompts",
        "```",
        "",
        "---",
        "",
        f"## Plykit Lab Live Renders Showcase ({rendered_count} Verified Outputs)",
        "",
        "Every preview below is a live Nano Banana 3 output hosted on Plykit. Click any render to open its prompt card directly in the interactive gallery:",
        "",
        "| Preview | Prompt & Specs | Actions |",
        "|---|---|---|",
    ])
    for e in rendered_entries:
        run_url = f"https://plykit.ai/nano-banana-3/prompts?prompt={e['id']}&{UTM_README}"
        parts.append(
            f"| <a href=\"{run_url}\"><img src=\"{e['preview_asset']}\" alt=\"{e['title_en']}\" width=\"220\" /></a> | **[{e['title_en']}](prompts/{e['id']}.md)**<br>`{e['mode']}` · `{e['resolution']}` · `{e['aspect']}` | [View Prompt](prompts/{e['id']}.md)<br>[▶ Run on Plykit]({run_url}) |"
        )
    parts.extend([
        "",
        "---",
        "",
        "## Curated Prompt Library",
        "",
    ])

    for slug, en_name, _ in CATEGORY_META:
        items = by_cat.get(slug, [])
        parts.append(f"### {en_name}")
        parts.append("")
        parts.append("| Title & Preview | Mode | Res / Think | Origin & Credit | Actions |")
        parts.append("|---|---|---|---|---|")
        for e in items:
            if e.get("verification_status") == "plykit_live_rendered":
                origin_tag = "🧪 Plykit Lab (Live Render)"
            elif e["origin"] == "plykit-lab":
                origin_tag = "Plykit Blueprint (Pending Render)"
            else:
                origin_tag = f"[{e['author']}]({e['source_url']})"
            run_url = f"https://plykit.ai/nano-banana-3/prompts?prompt={e['id']}&{UTM_README}"
            thumb = f"<br><img src=\"{e['preview_asset']}\" width=\"140\" alt=\"{e['title_en']}\" />" if e.get("preview_asset") else ""
            parts.append(
                f"| **[{e['title_en']}](prompts/{e['id']}.md)**{thumb} | `{e['mode']}` | `{e['resolution']}` / `{e['thinking_level']}` | {origin_tag} | [Prompt](prompts/{e['id']}.md) · [▶ Run]({run_url}) |"
            )
        parts.append("")

    parts.extend([
        "---",
        "",
        "## Credits, Licensing & 24h Takedown",
        "",
        "- **Repository & Blueprint License:** [MIT License](LICENSE) covers scripts, guides, diagrams in `assets/`, `skill/SKILL.md`, and Plykit-authored blueprints.",
        "- **External Prompt Ownership:** All external official and community prompts remain the property of their credited authors/publishers.",
        "- **24h Creator Takedown SLA:** Open a [Takedown Request](.github/ISSUE_TEMPLATE/takedown-request.yml) or email `support@plykit.ai`.",
        f"- **Interactive Hub:** [Explore Nano Banana 3 on Plykit →](https://plykit.ai/nano-banana-3?{UTM_README})",
        "",
    ])
    return "\n".join(parts)


def render_readme_zh(data: dict) -> str:
    entries = data["entries"]
    total = len(entries)
    lab_count = sum(1 for e in entries if e["origin"] == "plykit-lab")
    rendered_entries = [e for e in entries if e.get("preview_asset")]
    rendered_count = len(rendered_entries)
    pending_count = sum(1 for e in entries if e.get("verification_status") == "authored_blueprint_pending_render")
    comm_count = total - lab_count
    updated = data["updated_at"]

    by_cat: dict[str, list[dict]] = {slug: [] for slug, _, _ in CATEGORY_META}
    for e in entries:
        by_cat.setdefault(e["category"], []).append(e)

    parts = [
        f"<!-- AUTO-GENERATED BY scripts/build_readme.py ON {updated}. Edit data/prompts.json instead. -->",
        "",
        "# Awesome Nano Banana 3 Prompts（简体中文版）",
        "",
        "<p align=\"center\">",
        f"  <a href=\"https://plykit.ai/zh/nano-banana-3?{UTM_README}\">",
        "    <img src=\"assets/hero-architecture.webp\" alt=\"Awesome Nano Banana 3 Prompts — 29 条精选提示词、7 大官方端点规范与可安装 Agent Skill\" width=\"100%\" />",
        "  </a>",
        "</p>",
        "",
        "<p align=\"center\">",
        "  <a href=\"README.md\"><strong>English</strong></a> · <a href=\"README.zh-CN.md\"><strong>简体中文</strong></a>",
        "</p>",
        "",
        f"面向 **Google Nano Banana 3（`gemini-nano-banana-3`，2026-12-08 正式 GA）** 的开源提示词库、7 端点实战指南与可安装 AI Agent Skill，完整覆盖 **文生图、遮罩/视频/PDF 精准编辑、3–6 层自动拆解、原生 RGBA 透明抠图、活字分层 SVG、2K→8K 放大与密集视觉感知**。",
        "",
        f"**[▶ 立即在 Plykit 实跑全部 7 大端点](https://plykit.ai/zh/nano-banana-3?{UTM_README})** · **[🧩 浏览提示词库](https://plykit.ai/zh/nano-banana-3/prompts?{UTM_README})** · **[📖 阅读 2026 NB3 终极攻略](https://plykit.ai/zh/posts/nano-banana-3-prompt-guide-2026?{UTM_README})**",
        "",
        f"> **实时上线状态（{updated}）：** Google 于 12 月 8 日正式发布 Nano Banana 3，全量 7 个 `fal.ai` 端点已上线。**全部 7 大官方端点已在 Plykit 正式可用（[立即体验 `/nano-banana-3`](https://plykit.ai/zh/nano-banana-3?{UTM_README})）**，工作台提交前明码显示实时积分报价。本仓已回流 **{rendered_count} 张 Plykit Lab 实拍渲染图**（`assets/renders/`），另含 **{pending_count} 条待实测出图的商用蓝图** 与 **{comm_count} 条带原帖署名的外部核验提示词**。",
        "",
        "## 7 大官方端点与上游定价速查（2026-12-09 核验）",
        "",
        f"<a href=\"https://plykit.ai/zh/nano-banana-3?{UTM_README}\"><img src=\"assets/seven-endpoints-map.webp\" alt=\"Google Nano Banana 3 7 大 fal.ai 官方端点与硬约束\" width=\"100%\" /></a>",
        "",
        "- **Google 原厂（Standard）：** 输入 `$1.50/1M` · 文本/思考输出 `$7.50/1M` · 图像输出 `$30.00/1M`（`1K=$0.0336`, `2K=$0.0504`, `4K=$0.1134`, `8K=$0.3402`，Batch 半价）。",
        "- **`fal.ai` 7 端点：** 输入 `$1.764/1M` · 文本/思考 `$8.823/1M` · 图像输出 `$35.294/1M`（`1K` 图像底价 `$0.03953`，另加输入与 `thinking` Token）。",
        "- **省成本铁律：** 1K 起草、2K 编辑排版，定稿后再调用 `upsample`（注意 `8K` 强制要求输入图 `>=2K`）。",
        "",
        "## 深度实战指南",
        "",
        "1. [01 · 7 大官方端点、OpenAPI 限制与 Token 计费解析](guides/01-seven-endpoints-and-specs.md)",
        "2. [02 · 可编辑性核心：Keep Clause、二值硬遮罩与自动分割闭环](guides/02-editability-keep-clauses-and-masks.md)",
        "3. [03 · 自动图层拆解、原生 RGBA 抠图与混合分层 SVG 真相](guides/03-layers-rgba-and-editable-svg.md)",
        "4. [04 · 电商 HEX 锁色、Amazon KDP 出版与 4K/8K 放大工作流](guides/04-ecommerce-hex-kdp-and-8k-upsample.md)",
        "",
        f"## Plykit Lab 实拍渲染预览（{rendered_count} 张现网实拍）",
        "",
        "| 实拍预览 | 标题与参数 | 操作 |",
        "|---|---|---|",
    ]
    for e in rendered_entries:
        run_url = f"https://plykit.ai/zh/nano-banana-3/prompts?prompt={e['id']}&{UTM_README}"
        parts.append(
            f"| <a href=\"{run_url}\"><img src=\"{e['preview_asset']}\" alt=\"{e['title_zh']}\" width=\"220\" /></a> | **[{e['title_zh']}](prompts/{e['id']}.md)**<br>`{e['mode']}` · `{e['resolution']}` · `{e['aspect']}` | [查看提示词](prompts/{e['id']}.md)<br>[▶ 在 Plykit 运行]({run_url}) |"
        )
    parts.extend([
        "",
        f"## 精选提示词库（共 {total} 条：{rendered_count} 实拍 + {pending_count} 蓝图 + {comm_count} 外部核验）",
        "",
    ])

    for slug, _, zh_name in CATEGORY_META:
        items = by_cat.get(slug, [])
        parts.append(f"### {zh_name}（{len(items)}）")
        parts.append("")
        parts.append("| 标题与预览 | 端点模式 | 分辨率 / 思考 | 来源与署名 | 操作 |")
        parts.append("|---|---|---|---|---|")
        for e in items:
            if e.get("verification_status") == "plykit_live_rendered":
                origin_tag = "🧪 Plykit Lab 实拍"
            elif e["origin"] == "plykit-lab":
                origin_tag = "Plykit 商用蓝图（待渲染）"
            else:
                origin_tag = f"[{e['author']}]({e['source_url']})"
            run_url = f"https://plykit.ai/zh/nano-banana-3/prompts?prompt={e['id']}&{UTM_README}"
            thumb = f"<br><img src=\"{e['preview_asset']}\" width=\"140\" alt=\"{e['title_zh']}\" />" if e.get("preview_asset") else ""
            parts.append(
                f"| **[{e['title_zh']}](prompts/{e['id']}.md)**{thumb} | `{e['mode']}` | `{e['resolution']}` / `{e['thinking_level']}` | {origin_tag} | [提示词](prompts/{e['id']}.md) · [▶ 运行]({run_url}) |"
            )
        parts.append("")

    parts.extend([
        "---",
        "",
        "- **署名与 24h 下架：** 所有外部提示词均保留原作者署名与公开来源链接；如需修改或撤下，请提交 [Takedown Request](.github/ISSUE_TEMPLATE/takedown-request.yml) 或邮件联系 `support@plykit.ai`。",
        f"- **回到 Plykit：** [访问 Nano Banana 3 中文专区 →](https://plykit.ai/zh/nano-banana-3?{UTM_README})",
        "",
    ])
    return "\n".join(parts)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="Fail if generated files differ from disk")
    args = parser.parse_args()

    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    PROMPTS_DIR.mkdir(parents=True, exist_ok=True)

    outputs: dict[Path, str] = {
        ROOT / "README.md": render_readme_en(data),
        ROOT / "README.zh-CN.md": render_readme_zh(data),
    }
    for entry in data["entries"]:
        outputs[PROMPTS_DIR / f"{entry['id']}.md"] = render_prompt_file(entry)

    mismatches: list[str] = []
    for path, content in outputs.items():
        if args.check:
            if not path.exists() or path.read_text(encoding="utf-8") != content:
                mismatches.append(str(path.relative_to(ROOT)))
        else:
            path.write_text(content, encoding="utf-8")

    if args.check:
        if mismatches:
            print(f"OUT OF SYNC ({len(mismatches)} files): {', '.join(mismatches)}", file=sys.stderr)
            return 1
        print(f"IN SYNC: {len(outputs)} generated files match data/prompts.json.")
        return 0

    print(f"GENERATED {len(outputs)} files ({len(data['entries'])} prompts + README.md + README.zh-CN.md).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
