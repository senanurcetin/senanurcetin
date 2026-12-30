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
DATE_PATTERN = re.compile(r"^\d{4}-\d{2}-\d{2}$")
DEMO_HOSTS = {
    "github.com",
    "senanurcetin.github.io",
    "huggingface.co",
    "senanur-cetin.vercel.app",
    "fraud-project-web.vercel.app",
    "smart-factory-app.onrender.com",
    "ms-capital-market-forecasting-mfy6rngulq4fpaovzrhntf.streamlit.app",
    "visual-qc-project-pearl.vercel.app",
    "vision2dcs-nexusena-demo.vercel.app",
    "plantlog-nexusena-demo.vercel.app",
    "excel-csv-reporting-automation.vercel.app",
    "pypi.org",
}


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def validate_url(value: str, allowed_hosts: set[str], label: str) -> None:
    parsed = urlparse(value)
    require(parsed.scheme == "https", f"{label}: URL must use HTTPS")
    require(parsed.hostname in allowed_hosts, f"{label}: unexpected host {parsed.hostname!r}")


def validate(data: dict) -> None:
    require(data.get("schema_version") == 1, "Unsupported manifest schema_version")
    require(isinstance(data.get("updated_at"), str) and DATE_PATTERN.fullmatch(data["updated_at"]), "updated_at must use YYYY-MM-DD")
    projects = data.get("projects")
    models = data.get("models")
    spaces = data.get("spaces")
    scope = data.get("scope", {})
    require(isinstance(projects, list) and projects, "projects must be a non-empty list")
    original_count = sum(p.get("source_kind") == "original" for p in projects)
    fork_count = sum(p.get("source_kind") == "collaborative-fork" for p in projects)
    require(original_count == scope.get("active_original_public_projects"), "Original project count does not match scope metadata")
    require(fork_count == scope.get("collaborative_fork_projects"), "Collaborative fork count does not match scope metadata")
    require(isinstance(models, list) and models, "models must be a non-empty list")
    require(isinstance(spaces, list) and spaces, "spaces must be a non-empty list")
    project_ids = [p.get("id") for p in projects]
    require(len(project_ids) == len(set(project_ids)), "Duplicate project IDs")
    for p in projects:
        for key in ("id", "title", "category", "summary", "evidence", "limitations", "repo_url", "source_kind"):
            require(isinstance(p.get(key), str) and p[key].strip(), f"Project {p.get('id')}: missing {key}")
        validate_url(p["repo_url"], {"github.com"}, f"Project {p['id']} repo_url")
        require(p["repo_url"].startswith("https://github.com/senanurcetin/"), f"Project {p['id']}: repository must belong to senanurcetin")
        if p.get("demo_url"):
            validate_url(p["demo_url"], DEMO_HOSTS, f"Project {p['id']} demo_url")
        if p.get("model_url"):
            validate_url(p["model_url"], {"huggingface.co"}, f"Project {p['id']} model_url")
        for url in p.get("models", []):
            validate_url(url, {"huggingface.co"}, f"Project {p['id']} model link")
        for url in p.get("spaces", []):
            validate_url(url, {"huggingface.co"}, f"Project {p['id']} Space link")
    for kind, prefix in (("models", "https://huggingface.co/senanurcetin/"), ("spaces", "https://huggingface.co/spaces/senanurcetin/")):
        ids = [item.get("id") for item in data[kind]]
        require(len(ids) == len(set(ids)), f"Duplicate {kind} IDs")
        for item in data[kind]:
            require(item.get("id") and item.get("title") and item.get("url"), f"Incomplete {kind} item")
            validate_url(item["url"], {"huggingface.co"}, f"{kind} {item['id']} url")
            require(item["url"].startswith(prefix), f"{kind} {item['id']}: wrong owner or repository type")
            if item.get("source_repo"):
                validate_url(item["source_repo"], {"github.com"}, f"{kind} {item['id']} source_repo")
            if item.get("space_url"):
                validate_url(item["space_url"], {"huggingface.co"}, f"{kind} {item['id']} space_url")
    if data.get("collection_url"):
        validate_url(data["collection_url"], {"huggingface.co"}, "collection_url")
    serialized = json.dumps(data, ensure_ascii=False)
    require(not TOKEN_PATTERN.search(serialized), "Possible Hugging Face token found in manifest")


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
