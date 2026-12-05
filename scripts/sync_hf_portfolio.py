#!/usr/bin/env python3
"""Publish only the static portfolio files to the Hugging Face Space."""
from __future__ import annotations

import os
from pathlib import Path

from huggingface_hub import HfApi

ROOT = Path(__file__).resolve().parents[1]
SPACE_ID = "senanurcetin/nexus-project-portfolio"
ALLOW = ["README.md", "index.html", "portfolio.json"]


def main() -> int:
    token = os.environ.get("HF_TOKEN")
    if not token:
        raise SystemExit("HF_TOKEN is missing. Add a Hugging Face write token as a GitHub Actions secret.")
    folder = ROOT / "hf-space"
    missing = [name for name in ALLOW if not (folder / name).is_file()]
    if missing:
        raise SystemExit("Missing Space files: " + ", ".join(missing))

    api = HfApi(token=token)
    api.create_repo(
        repo_id=SPACE_ID,
        repo_type="space",
        space_sdk="static",
        private=False,
        exist_ok=True,
    )
    commit = api.upload_folder(
        repo_id=SPACE_ID,
        repo_type="space",
        folder_path=str(folder),
        allow_patterns=ALLOW,
        commit_message="Sync NEXUS portfolio from GitHub",
    )
    remote_files = set(api.list_repo_files(repo_id=SPACE_ID, repo_type="space"))
    missing_remote = sorted(set(ALLOW) - remote_files)
    if missing_remote:
        raise SystemExit("Upload returned without all expected files: " + ", ".join(missing_remote))
    info = api.repo_info(repo_id=SPACE_ID, repo_type="space")
    revision = getattr(info, "sha", None) or getattr(commit, "oid", None) or "uploaded"
    print(f"Verified {SPACE_ID} at revision {revision}; files: {', '.join(ALLOW)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
