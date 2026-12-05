#!/usr/bin/env python3
"""Validate the curated HF portfolio manifest and build the static Space data."""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "docs" / "hf-portfolio-manifest.json"
OUTPUT = ROOT / "hf-space" / "portfolio.json"
TOKEN_PATTERN = re.compile(r"hf_[A-Za-z0-9]{20,}")


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def validate_url(value: str, allowed_hosts: set[str], label: str) -> None:
    parsed = urlparse(value)
    require(parsed.scheme == "https", f"{label}: URL must use HTTPS")
    require(parsed.hostname in allowed_hosts, f"{label}: unexpected host {parsed.hostname!r}")


def validate(data: dict) -> None:
    require(data.get("schema_version") == 1, "Unsupported manifest schema_version")
    require(data.get("updated_at") == "2026-12-05", "Update updated_at when refreshing the manifest")
    projects = data.get("projects")
    models = data.get("models")
    spaces = data.get("spaces")
    require(isinstance(projects, list) and len(projects) == 16, "Expected 15 original projects and 1 collaborative fork")
    require(sum(p.get("source_kind") == "original" for p in projects) == 15, "Expected exactly 15 original projects")
    require(sum(p.get("source_kind") == "collaborative-fork" for p in projects) == 1, "Expected exactly 1 attributed collaborative fork")
    require(isinstance(models, list) and len(models) == 6, "Expected six existing Hugging Face model repositories")
    require(isinstance(spaces, list) and len(spaces) == 4, "Expected four existing Hugging Face Spaces")
    project_ids = [p.get("id") for p in projects]
    require(len(project_ids) == len(set(project_ids)), "Duplicate project IDs")
    for p in projects:
        for key in ("id", "title", "category", "summary", "evidence", "limitations", "repo_url", "source_kind"):
            require(isinstance(p.get(key), str) and p[key].strip(), f"Project {p.get('id')}: missing {key}")
        validate_url(p["repo_url"], {"github.com"}, f"Project {p['id']} repo_url")
        require(p["repo_url"].startswith("https://github.com/senanurcetin/"), f"Project {p['id']}: repository must belong to senanurcetin")
        if p.get("demo_url"):
            validate_url(p["demo_url"], {"github.com", "huggingface.co", "senanur-cetin.vercel.app", "fraud-project-web.vercel.app", "smart-factory-app.onrender.com", "ms-capital-market-forecasting-mfy6rngulq4fpaovzrhntf.streamlit.app", "visual-qc-project-pearl.vercel.app", "vision2dcs-nexus-demo.vercel.app", "plantlog-nexus-demo.vercel.app", "excel-csv-reporting-automation.vercel.app"}, f"Project {p['id']} demo_url")
    for kind in ("models", "spaces"):
        ids = [item.get("id") for item in data[kind]]
        require(len(ids) == len(set(ids)), f"Duplicate {kind} IDs")
        for item in data[kind]:
            require(item.get("id") and item.get("title") and item.get("url"), f"Incomplete {kind} item")
            validate_url(item["url"], {"huggingface.co"}, f"{kind} {item['id']} url")
            require(item["url"].startswith("https://huggingface.co/senanurcetin/"), f"{kind} {item['id']}: wrong owner")
    serialized = json.dumps(data, ensure_ascii=False)
    require(not TOKEN_PATTERN.search(serialized), "Possible Hugging Face token found in manifest")
    require("private" not in serialized.lower() or "private repositories" in serialized.lower(), "Review private-content references")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--validate-only", action="store_true")
    args = parser.parse_args()
    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    validate(data)
    if not args.validate_only:
        OUTPUT.parent.mkdir(parents=True, exist_ok=True)
        OUTPUT.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"Built {OUTPUT.relative_to(ROOT)}: {len(data['projects'])} projects, {len(data['models'])} models, {len(data['spaces'])} Spaces")
    else:
        print(f"Manifest valid: {len(data['projects'])} projects, {len(data['models'])} models, {len(data['spaces'])} Spaces")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
