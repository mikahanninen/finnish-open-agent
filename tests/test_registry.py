"""Offline checks that the directory registry stays valid and its generated files are current."""

from __future__ import annotations

import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = ROOT / "scripts"


def _load(name: str):
    spec = importlib.util.spec_from_file_location(name, SCRIPTS / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _load_module():
    return _load("render_catalog")


def test_registry_is_valid():
    rc = _load_module()
    data = rc.load_registry()
    assert rc.validate(data) == []


def test_catalog_is_up_to_date():
    rc = _load_module()
    data = rc.load_registry()
    expected = rc.render(data).strip()
    actual = (ROOT / "ecosystem" / "CATALOG.md").read_text(encoding="utf-8").strip()
    assert actual == expected, "Run: python scripts/render_catalog.py"


def test_wilma_entry_present_and_attributed():
    rc = _load_module()
    entries = {e["id"]: e for e in rc.load_registry()["entries"]}
    wilma = entries.get("wilmai")
    assert wilma is not None
    assert wilma["author"] == "aikarjal"
    assert wilma["repo"].startswith("https://github.com/aikarjal/wilmai")


def test_maiklubi_entry_present_and_attributed():
    rc = _load_module()
    entries = {e["id"]: e for e in rc.load_registry()["entries"]}
    maiklubi = entries.get("maiklubi")
    assert maiklubi is not None
    assert maiklubi["author"] == "Janne Mäkelä"
    assert maiklubi["repo"].startswith("https://github.com/jannemakela/maiklubi")


def test_every_entry_has_finnish_description_category_and_check_date():
    rc = _load_module()
    data = rc.load_registry()
    categories = {c["id"] for c in data["categories"]}
    for entry in data["entries"]:
        assert entry.get("description_fi"), f"{entry['id']} is missing description_fi"
        assert entry["category"] in categories, f"{entry['id']} has an unknown category"
        assert entry["scope"] in rc.SCOPES, f"{entry['id']} has an unknown scope"
        assert rc._is_iso_date(entry["checked"]), f"{entry['id']} needs a YYYY-MM-DD checked date"


def test_validation_catches_a_broken_entry():
    rc = _load_module()
    data = rc.load_registry()
    broken = {**data, "entries": [*data["entries"], {"id": "x", "name": "X", "kinds": ["nope"]}]}
    errors = rc.validate(broken)
    assert any("unknown kind 'nope'" in e for e in errors)
    assert any("missing required field 'category'" in e for e in errors)
    assert any("must have a 'repo' or 'homepage'" in e for e in errors)


def test_site_directory_is_up_to_date():
    rd = _load("render_directory")
    for path, rendered in rd.outputs(rd.load()).items():
        assert path.read_text(encoding="utf-8") == rendered, (
            f"{path.name} is stale. Run: python scripts/render_directory.py"
        )


def test_site_directory_lists_every_entry_in_both_languages():
    rd = _load("render_directory")
    data = rd.load()
    page = (ROOT / "docs" / "index.html").read_text(encoding="utf-8")
    for entry in data["entries"]:
        assert f'id="e-{entry["id"]}"' in page, f"{entry['id']} is not on the page"
        assert f'"e.{entry["id"]}.d":' in page, f"{entry['id']} has no English text on the page"


def test_link_checker_recognises_github_repositories():
    cl = _load("check_links")
    assert cl.github_repo("https://github.com/ggml-org/llama.cpp") == ("ggml-org", "llama.cpp")
    assert cl.github_repo("https://github.com/aikarjal/wilmai/") == ("aikarjal", "wilmai")
    assert cl.github_repo("https://github.com/owner/repo/tree/main/docs") is None
    assert cl.github_repo("https://huggingface.co/BAAI/bge-m3") is None
