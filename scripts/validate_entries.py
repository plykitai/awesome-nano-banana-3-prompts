#!/usr/bin/env python3
"""Strict repository hygiene, attribution, UTM, asset, and schema validator for awesome-nano-banana-3-prompts."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "prompts.json"

VALID_ORIGINS = {"plykit-lab", "community"}
VALID_VERIFICATION = {
    "official_example",
    "community_tested",
    "plykit_live_rendered",
    "authored_blueprint_pending_render",
}
VALID_CATEGORIES = {
    "object-isolation-edit",
    "layer-decomposition",
    "rgba-cutouts",
    "editable-svg",
    "hex-brand-lock",
    "ui-ad-typography",
    "upsample-perception",
    "ecommerce-kdp",
}
VALID_MODES = {
    "text-to-image",
    "edit",
    "layer-decomposition",
    "segment",
    "svg-layering",
    "upsample",
    "dense-perception",
}
VALID_ENDPOINTS = {
    "google/nano-banana-3",
    "google/nano-banana-3/edit",
    "google/nano-banana-3/layer-decomposition",
    "google/nano-banana-3/segment",
    "google/nano-banana-3/svg-layering",
    "google/nano-banana-3/upsample",
    "google/nano-banana-3/dense-perception",
}
VALID_RESOLUTIONS = {"1K", "2K", "4K", "8K"}
VERIFIED_EXTERNAL_PREFIXES = (
    "https://cloud.google.com/",
    "https://deepmind.google/",
    "https://blog.google/",
    "https://flaviocopes.com/",
    "https://roo.beehiiv.com/",
    "https://sloosh.ai/",
    "https://x.com/",
    "https://github.com/",
    "https://www.reddit.com/",
)
FORBIDDEN_DOMAINS = [
    "beatapi.io",
    "evalcases.com",
    "skillry.dev",
    "flaq.ai",
    "happywanhub.com",
]
PLYKIT_URL_RE = re.compile(r"https://plykit\.ai[^\s)\"'>]*")
MAX_ASSET_BYTES = 300 * 1024


def main() -> int:
    errors: list[str] = []

    if not DATA_PATH.exists():
        print("FAIL: data/prompts.json not found", file=sys.stderr)
        return 1

    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    entries = data.get("entries", [])
    if not (25 <= len(entries) <= 35):
        errors.append(f"Expected 25..35 entries, got {len(entries)}")

    seen_ids: set[str] = set()
    seen_prompts: set[str] = set()
    modes_seen: set[str] = set()
    lab_count = 0
    comm_count = 0

    for idx, e in enumerate(entries, 1):
        eid = e.get("id", "")
        if not eid or not re.fullmatch(r"[a-z0-9-]+", eid):
            errors.append(f"Entry #{idx}: invalid kebab-case id '{eid}'")
        if eid in seen_ids:
            errors.append(f"Duplicate id: {eid}")
        seen_ids.add(eid)

        origin = e.get("origin")
        ver = e.get("verification_status")
        if origin not in VALID_ORIGINS:
            errors.append(f"{eid}: invalid origin '{origin}'")
        elif origin == "plykit-lab":
            lab_count += 1
            if e.get("author") != "@plykitai":
                errors.append(f"{eid}: plykit-lab entry must credit @plykitai")
            if ver not in {"plykit_live_rendered", "authored_blueprint_pending_render"}:
                errors.append(f"{eid}: plykit-lab entry invalid verification_status '{ver}'")
            if ver == "plykit_live_rendered":
                pa = e.get("preview_asset")
                if not pa or not (ROOT / pa).exists():
                    errors.append(f"{eid}: plykit_live_rendered requires existing preview_asset, got {pa!r}")
        else:
            comm_count += 1
            if ver not in {"official_example", "community_tested"}:
                errors.append(f"{eid}: community entry invalid verification_status '{ver}'")

        if e.get("category") not in VALID_CATEGORIES:
            errors.append(f"{eid}: invalid category '{e.get('category')}'")

        mode = e.get("mode")
        if mode not in VALID_MODES:
            errors.append(f"{eid}: invalid mode '{mode}'")
        else:
            modes_seen.add(mode)

        ep = e.get("endpoint_id")
        if ep not in VALID_ENDPOINTS:
            errors.append(f"{eid}: invalid endpoint_id '{ep}'")

        res = e.get("resolution")
        if res not in VALID_RESOLUTIONS:
            errors.append(f"{eid}: invalid resolution '{res}'")
        elif mode == "upsample" and res == "1K":
            errors.append(f"{eid}: upsample endpoint only accepts 2K/4K/8K, got '{res}'")

        for req in ("title_en", "title_zh", "author", "source_url", "published_at", "aspect", "thinking_level", "prompt"):
            if not str(e.get(req, "")).strip():
                errors.append(f"{eid}: missing required field '{req}'")

        if not str(e.get("author", "")).startswith("@"):
            errors.append(f"{eid}: author must start with '@', got '{e.get('author')}'")

        src = str(e.get("source_url", ""))
        if origin == "community" and not src.startswith(VERIFIED_EXTERNAL_PREFIXES):
            errors.append(f"{eid}: community source_url must be a verified public URL, got '{src}'")

        prompt_txt = str(e.get("prompt", "")).strip()
        if len(prompt_txt) < 50:
            errors.append(f"{eid}: prompt too short ({len(prompt_txt)} chars)")
        if prompt_txt in seen_prompts:
            errors.append(f"{eid}: duplicate prompt text")
        seen_prompts.add(prompt_txt)

        if not (ROOT / "prompts" / f"{eid}.md").exists():
            errors.append(f"{eid}: missing generated prompts/{eid}.md")

    missing_modes = VALID_MODES - modes_seen
    if missing_modes:
        errors.append(f"Missing coverage for official modes: {sorted(missing_modes)}")

    # Check assets/ directory and file sizes
    assets_dir = ROOT / "assets"
    if not assets_dir.exists():
        errors.append("Missing assets/ directory")
    else:
        for asset in assets_dir.rglob("*"):
            if asset.is_file() and asset.stat().st_size > MAX_ASSET_BYTES:
                errors.append(f"Asset too large (>300KB): {asset.relative_to(ROOT)} ({asset.stat().st_size} bytes)")

    # Scan text files for forbidden domains, leaked internal paths, or untagged plykit links
    text_exts = {".md", ".json", ".yml", ".yaml", ".py"}
    plykit_links_checked = 0
    for fpath in ROOT.rglob("*"):
        if not fpath.is_file() or ".git" in fpath.parts or fpath.suffix not in text_exts:
            continue
        rel = str(fpath.relative_to(ROOT))
        if rel == "scripts/validate_entries.py":
            continue
        content = fpath.read_text(encoding="utf-8", errors="ignore")
        low = content.lower()
        for dom in FORBIDDEN_DOMAINS:
            if dom in low:
                errors.append(f"Forbidden competitor domain '{dom}' found in {rel}")
        if "/home/dylan" in content or "staging.plykit.ai" in content:
            errors.append(f"Internal path or staging host leaked in {rel}")
        if fpath.suffix == ".md" and rel not in {"LICENSE", "CONTRIBUTING.md"}:
            for url in PLYKIT_URL_RE.findall(content):
                plykit_links_checked += 1
                if "utm_source=github" not in url:
                    errors.append(f"Plykit URL missing utm_source=github in {rel}: {url}")

    # Verify required core files exist
    for req_file in [
        "README.md",
        "README.zh-CN.md",
        "LICENSE",
        "CONTRIBUTING.md",
        "skill/SKILL.md",
        "skills/nano-banana-3-prompts/SKILL.md",
        "guides/01-seven-endpoints-and-specs.md",
        "guides/02-editability-keep-clauses-and-masks.md",
        "guides/03-layers-rgba-and-editable-svg.md",
        "guides/04-ecommerce-hex-kdp-and-8k-upsample.md",
        "assets/hero-architecture.webp",
        "assets/seven-endpoints-map.webp",
    ]:
        if not (ROOT / req_file).exists():
            errors.append(f"Missing required repository file: {req_file}")

    if errors:
        print(f"VALIDATION FAILED ({len(errors)} errors):", file=sys.stderr)
        for err in errors[:30]:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print(
        f"VALIDATION PASSED: {len(entries)} entries ({comm_count} external + {lab_count} plykit-lab blueprints), "
        f"{len(modes_seen)}/7 official modes covered, {plykit_links_checked} Plykit UTM links checked, "
        f"0 forbidden domains, 0 leaked internal paths, 0 missing assets."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
