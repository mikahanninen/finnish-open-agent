#!/usr/bin/env python3
"""Validate ecosystem/registry.yaml and (re)generate ecosystem/CATALOG.md.

The registry is the single source of truth for the directory. This script checks
that every entry has the required fields, then renders a human-readable catalog
grouped by category that links out to each project. We never copy code — the
catalog only links to sources, preserving each author's ownership and license.

Usage:
    python scripts/render_catalog.py            # write CATALOG.md
    python scripts/render_catalog.py --check     # validate + fail if out of date
"""

from __future__ import annotations

import datetime as dt
import sys
from pathlib import Path

try:
    import yaml
except ImportError:  # pragma: no cover
    sys.exit("PyYAML is required: `uv pip install -e '.[dev]'` (or `pip install pyyaml`).")

ROOT = Path(__file__).resolve().parent.parent
REGISTRY = ROOT / "ecosystem" / "registry.yaml"
CATALOG = ROOT / "ecosystem" / "CATALOG.md"

REQUIRED = [
    "id",
    "name",
    "kinds",
    "author",
    "license",
    "category",
    "scope",
    "checked",
    "description",
    "description_fi",
]
CATEGORY_REQUIRED = ["id", "title", "title_fi", "blurb", "blurb_fi"]
SCOPES = ("finnish", "global")
KIND_BADGE = {
    "mcp": "MCP",
    "skill": "Skill",
    "agent": "Agent",
    "library": "Library",
    "framework": "Framework",
    "model": "Model",
    "tool": "Tool",
    "spec": "Spec",
}


def load_registry() -> dict:
    data = yaml.safe_load(REGISTRY.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or "entries" not in data:
        sys.exit("registry.yaml must be a mapping with an 'entries' list.")
    return data


def _is_iso_date(value: object) -> bool:
    try:
        dt.date.fromisoformat(str(value))
    except ValueError:
        return False
    return True


def validate(data: dict) -> list[str]:
    errors: list[str] = []

    category_ids: list[str] = []
    for i, cat in enumerate(data.get("categories") or []):
        where = f"category {cat.get('id', f'#{i}')}"
        for field in CATEGORY_REQUIRED:
            if not cat.get(field):
                errors.append(f"[{where}] missing required field '{field}'")
        if cat.get("id") in category_ids:
            errors.append(f"[{where}] duplicate category id")
        category_ids.append(cat.get("id"))
    if not category_ids:
        errors.append("registry.yaml must define a 'categories' list.")

    seen_ids: set[str] = set()
    used_categories: set[str] = set()
    for i, entry in enumerate(data.get("entries", [])):
        where = entry.get("id", f"#{i}")
        for field in REQUIRED:
            if not entry.get(field):
                errors.append(f"[{where}] missing required field '{field}'")
        if not entry.get("first_party") and not (entry.get("repo") or entry.get("homepage")):
            errors.append(f"[{where}] external entries must have a 'repo' or 'homepage' URL")
        eid = entry.get("id")
        if eid in seen_ids:
            errors.append(f"[{where}] duplicate id '{eid}'")
        seen_ids.add(eid)
        for kind in entry.get("kinds", []):
            if kind not in KIND_BADGE:
                errors.append(f"[{where}] unknown kind '{kind}' (allowed: {', '.join(KIND_BADGE)})")
        category = entry.get("category")
        if category and category not in category_ids:
            errors.append(f"[{where}] unknown category '{category}'")
        used_categories.add(category)
        if entry.get("scope") and entry["scope"] not in SCOPES:
            errors.append(f"[{where}] scope must be one of: {', '.join(SCOPES)}")
        for field in ("checked", "added"):
            if entry.get(field) and not _is_iso_date(entry[field]):
                errors.append(f"[{where}] '{field}' must be a YYYY-MM-DD date")
        if bool(entry.get("finnish_note")) != bool(entry.get("finnish_note_fi")):
            errors.append(f"[{where}] 'finnish_note' and 'finnish_note_fi' go together")

    for cid in category_ids:
        if cid not in used_categories:
            errors.append(f"[category {cid}] has no entries; remove it or add some")
    return errors


def entry_link(entry: dict, self_repo: str) -> str:
    if entry.get("first_party"):
        path = entry.get("path", "")
        return f"{self_repo}/tree/main/{path}" if path else self_repo
    return entry.get("repo") or entry["homepage"]


def entries_by_category(data: dict) -> list[tuple[dict, list[dict]]]:
    """Categories in registry order, each with its entries in display order.

    First-party entries lead, then Finnish-scope entries, then the rest, each
    group alphabetically.
    """
    grouped: list[tuple[dict, list[dict]]] = []
    for cat in data.get("categories") or []:
        entries = [e for e in data["entries"] if e.get("category") == cat["id"]]
        entries.sort(
            key=lambda e: (
                not e.get("first_party"),
                e.get("scope") != "finnish",
                e["name"].lower(),
            )
        )
        if entries:
            grouped.append((cat, entries))
    return grouped


def render(data: dict) -> str:
    self_repo = (data.get("self_repo") or "").rstrip("/")
    entries = data["entries"]
    finnish = sum(1 for e in entries if e.get("scope") == "finnish")
    lines = [
        "# 🇫🇮 Finnish Open Agent — Directory",
        "",
        "> Auto-generated from [`registry.yaml`](./registry.yaml) by "
        "`scripts/render_catalog.py`. **Do not edit by hand.**",
        "",
        "A curated, link-only directory of open AI components — models, frameworks, MCP "
        "servers, skills and tools — with Finnish services and the Finnish language as "
        "sections of their own. Every project below is owned by its author and used under "
        "its own license — we link, we don't copy. To add yours, see "
        "[CONTRIBUTING.md](../CONTRIBUTING.md).",
        "",
        f"**{len(entries)} entries** ({finnish} Finnish) in "
        f"{len(entries_by_category(data))} categories. Badges: "
        + " · ".join(f"`{b}`" for b in KIND_BADGE.values())
        + " · `🇫🇮` Finnish service or language.",
        "",
    ]

    for cat, cat_entries in entries_by_category(data):
        lines.append(f"## {cat['title']}")
        lines.append("")
        lines.append(cat["blurb"])
        lines.append("")
        for e in cat_entries:
            badges = " ".join(f"`{KIND_BADGE[k]}`" for k in e.get("kinds", []))
            if e.get("scope") == "finnish":
                badges += " `🇫🇮`"
            link = entry_link(e, self_repo)
            fp = " · _first-party_" if e.get("first_party") else ""
            desc = " ".join(e["description"].split())
            tags = ", ".join(e.get("tags", []))
            lines.append(f"### [{e['name']}]({link}) {badges}")
            lines.append("")
            lines.append(desc)
            lines.append("")
            if e.get("finnish_note"):
                lines.append(f"🇫🇮 {' '.join(e['finnish_note'].split())}")
                lines.append("")
            meta = [f"**Author:** {e['author']}{fp}", f"**License:** {e['license']}"]
            if e.get("language"):
                meta.append(f"**Lang:** {e['language']}")
            if e.get("homepage") and e.get("repo"):
                meta.append(f"**Site:** {e['homepage']}")
            if tags:
                meta.append(f"**Tags:** {tags}")
            meta.append(f"**Checked:** {e['checked']}")
            lines.append(" · ".join(meta))
            lines.append("")
    lines.append("---")
    lines.append("")
    lines.append(
        "Listing here is not an endorsement, and licenses are recorded as stated by each "
        "author on the date shown — verify a project's license and code before using it."
    )
    lines.append("")
    return "\n".join(lines)


def main() -> None:
    check = "--check" in sys.argv
    data = load_registry()
    errors = validate(data)
    if errors:
        print("Registry validation failed:", file=sys.stderr)
        for e in errors:
            print("  -", e, file=sys.stderr)
        sys.exit(1)
    rendered = render(data)
    if check:
        current = CATALOG.read_text(encoding="utf-8") if CATALOG.exists() else ""
        if current.strip() != rendered.strip():
            sys.exit("CATALOG.md is out of date. Run: python scripts/render_catalog.py")
        print("Registry valid and CATALOG.md up to date.")
        return
    CATALOG.write_text(rendered + "\n", encoding="utf-8")
    print(f"Wrote {CATALOG.relative_to(ROOT)} ({len(data['entries'])} entries).")


if __name__ == "__main__":
    main()
