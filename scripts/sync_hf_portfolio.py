#!/usr/bin/env python3
"""Publish the static portfolio Space and idempotently complete its HF collection."""
from __future__ import annotations

import os
from pathlib import Path

from huggingface_hub import HfApi, add_collection_item, get_collection

ROOT = Path(__file__).resolve().parents[1]
SPACE_ID = "senanurcetin/nexusena-project-portfolio"
COLLECTION_SLUG = "senanurcetin/nexusena-applied-ml-validated-models-and-browser-demos-6af4d9199f49c3ca3ac9f6c8"
ALLOW = ["README.md", "index.html", "portfolio.json"]

COLLECTION_ITEMS = [
    ("senanurcetin/ms-capital-market-forecasting", "model", "V4 ensemble and walk-forward evaluation; research only, not investment advice."),
    ("senanurcetin/ai4i-failure-hgb", "model", "AI4I 2020 benchmark classifier; synthetic milling records, not a real-plant failure probability."),
    ("senanurcetin/aptos-retinopathy-grader", "model", "Retinal grading research model; not a medical device or diagnostic service."),
    ("senanurcetin/neu-steel-defect-resnet18", "model", "NEU-CLS classifier; benchmark saturation and image-degradation limits are documented."),
    ("senanurcetin/transfermarkt-value-change-lgbm", "model", "Collaborative sports-analytics model; value-change metric and persistence baseline matter."),
    ("senanurcetin/fraud-risk-intelligence-lightgbm", "model", "IEEE-CIS time-split fraud research; historical ranking evidence, not a live payment system."),
    ("senanurcetin/ai4i-failure-risk", "space", "Browser demo using synthetic AI4I milling records."),
    ("senanurcetin/neu-steel-defect-demo", "space", "Six-class NEU-CLS browser demo; see the benchmark saturation caveat."),
    ("senanurcetin/aptos-retinopathy-referral", "space", "On-device retinal referral benchmark; research only, not for clinical use."),
    ("senanurcetin/gs-quant-risk", "space", "Existing VaR/expected-shortfall demo; its GitHub source repository is archived."),
    ("senanurcetin/nexusena-project-portfolio", "space", "Index of current GitHub projects, existing model cards and browser demos."),
]


def main() -> int:
    token = os.environ.get("HF_TOKEN")
    if not token:
        raise SystemExit("HF_TOKEN is missing. Add a Hugging Face write token as a GitHub Actions secret.")
    folder = ROOT / "hf-space"
    missing = [name for name in ALLOW if not (folder / name).is_file()]
    if missing:
        raise SystemExit("Missing Space files: " + ", ".join(missing))

    api = HfApi(token=token)
    identity = api.whoami()
    if identity.get("name") != "senanurcetin":
        raise SystemExit("HF_TOKEN is not authenticated as senanurcetin; refusing to publish.")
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
        commit_message="Sync NEXUSENA portfolio from GitHub",
    )
    remote_files = set(api.list_repo_files(repo_id=SPACE_ID, repo_type="space"))
    missing_remote = sorted(set(ALLOW) - remote_files)
    if missing_remote:
        raise SystemExit("Upload returned without all expected files: " + ", ".join(missing_remote))

    # Add every known model and Space with exists_ok=True: this is repeatable
    # and never removes or duplicates existing collection entries.
    for item_id, item_type, note in COLLECTION_ITEMS:
        add_collection_item(
            collection_slug=COLLECTION_SLUG,
            item_id=item_id,
            item_type=item_type,
            note=note,
            exists_ok=True,
            token=token,
        )
    collection = get_collection(COLLECTION_SLUG, token=token)
    actual_ids = {item.item_id for item in collection.items}
    missing_items = sorted({item_id for item_id, _kind, _note in COLLECTION_ITEMS} - actual_ids)
    if missing_items:
        raise SystemExit("Collection verification failed; missing: " + ", ".join(missing_items))

    info = api.repo_info(repo_id=SPACE_ID, repo_type="space")
    if bool(getattr(info, "private", False)):
        raise SystemExit("Portfolio Space exists but is private; refusing to report a public publication.")
    sdk = getattr(info, "sdk", None)
    if sdk not in (None, "static"):
        raise SystemExit(f"Portfolio Space SDK is {sdk!r}, expected static.")
    revision = getattr(info, "sha", None) or getattr(commit, "oid", None) or "uploaded"
    print(f"Verified {SPACE_ID} at revision {revision}; files: {', '.join(ALLOW)}")
    print(f"Verified collection {COLLECTION_SLUG}; indexed {len(COLLECTION_ITEMS)} model/Space items.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
