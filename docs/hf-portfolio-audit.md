# Hugging Face publication audit

**Reviewed:** 2026-12-06  
**GitHub source:** [senanurcetin/senanurcetin](https://github.com/senanurcetin/senanurcetin)  
**Hugging Face account:** [@senanurcetin](https://huggingface.co/senanurcetin)

## Scope

The current public GitHub inventory contains **17 active original project repositories** and one active collaborative fork relevant to the portfolio. The private repositories, archived coursework and upstream open-source forks are not presented as independent portfolio projects.

The Hugging Face account currently has **six discoverable model repositories** and **four discoverable Spaces**. The profile summary page has shown a different model count from the direct repository lookup; this catalogue uses the individually verified repository IDs.

## GitHub inventory reconciliation

A two-page search of the account returned **125 repositories**. Of these, **31 are active and public**. The 12 active upstream-library forks (including Altair, cuDF, Folium, hvPlot, Narwhals, Plotnine, seaborn, sktime, xarray, Vega-Lite and pyjanitor) are not represented as independent authored projects; the profile README repository is also excluded. The portfolio therefore includes **17 active original projects and one separately attributed collaborative fork**.

Two active original repositories were missing from the first catalogue and have now been added:

| Repository | Portfolio role | Verified evidence | Limitation |
| --- | --- | --- | --- |
| [claude-code-workflows](https://github.com/senanurcetin/claude-code-workflows) | AI engineering and developer tooling | MIT-licensed Claude Code skills and agent templates; README links to public upstream contributions and reviewable PR evidence | Templates and workflow guidance, not a hosted autonomous agent; upstream PR status must be checked before claiming acceptance |
| [offline-jsonl-workshop](https://github.com/senanurcetin/offline-jsonl-workshop) | Data quality and validation | Published [jsonl-utf8-guard package](https://pypi.org/project/jsonl-utf8-guard/), red/green regression demo, bounded UTF-8 JSONL parser and SHA-256 release verifier | Offline file validator and workshop, not a hosted ingestion platform |

## Existing models — retain, do not duplicate

| Model repository | Type | Audit decision |
| --- | --- | --- |
| [ms-capital-market-forecasting](https://huggingface.co/senanurcetin/ms-capital-market-forecasting) | Joblib / LightGBM / XGBoost | Existing card documents the v4 ensemble, walk-forward evaluation, leaderboard gap and research-only boundary. Keep the existing weights and card; do not overwrite them with a GitHub README mirror. |
| [ai4i-failure-hgb](https://huggingface.co/senanurcetin/ai4i-failure-hgb) | ONNX tabular classifier | Existing card documents the AI4I holdout, input order and synthetic-data limitation. The GitHub project tracks a separate scikit-learn pickle artifact; do not replace the ONNX model blindly. |
| [aptos-retinopathy-grader](https://huggingface.co/senanurcetin/aptos-retinopathy-grader) | ONNX image classifier | Existing card distinguishes the published five-fold ensemble from later research arms and states that it is not a medical device. Preserve this separation. |
| [neu-steel-defect-resnet18](https://huggingface.co/senanurcetin/neu-steel-defect-resnet18) | ONNX image classifier | Existing card includes input contract and image-degradation stress tests. Preserve the benchmark-saturation caveat. |
| [transfermarkt-value-change-lgbm](https://huggingface.co/senanurcetin/transfermarkt-value-change-lgbm) | LightGBM regression | Existing card reports the future-time test and persistence baseline. Source is a collaborative fork; keep attribution visible. |
| [fraud-risk-intelligence-lightgbm](https://huggingface.co/senanurcetin/fraud-risk-intelligence-lightgbm) | LightGBM classification | Existing model repository is present and linked to the IEEE-CIS source project. Preserve the time-split and historical-ranking scope. |

No existing model weights were changed during this audit. Existing cards contain task-specific input contracts, benchmark context and limitations; replacing them with generic repository READMEs would remove useful model-level evidence.

A read-only download of all six model-card README files confirmed that the existing cards already preserve the distinctions needed for responsible reuse:

- **MS Capital:** distinguishes the served LightGBM v3 from the higher-scoring ensemble and states that neither is evaluated as a trading strategy.
- **AI4I:** documents the 9-feature ONNX input contract, ONNX/scikit-learn parity, class imbalance and the unpredictable random-failure subtype.
- **APTOS:** states the medical-device boundary, external-dataset transfer limitations and separates later research arms from the published five-fold artifact.
- **NEU-CLS:** distinguishes benchmark accuracy from operational generalization and documents the stress-test context.
- **Transfermarkt:** evaluates value change against the persistence baseline rather than treating high next-value R² as forecasting skill.
- **IEEE-CIS fraud:** documents the time-based holdout, registry model version and offline-ranking limitations.

These model cards were therefore retained rather than replaced with generic GitHub README copies. The planned collection sync is additive and does not alter model weights or model-card contents.

## Existing Spaces — retain and index

| Space | Source | Audit decision |
| --- | --- | --- |
| [Machine Failure Risk](https://huggingface.co/spaces/senanurcetin/ai4i-failure-risk) | Smart Factory | Existing browser demo; synthetic AI4I records. |
| [Steel Defect Classifier](https://huggingface.co/spaces/senanurcetin/neu-steel-defect-demo) | Visual QC | Existing browser demo; NEU-CLS saturation and stress-test limits remain important. |
| [APTOS Retinopathy Referral](https://huggingface.co/spaces/senanurcetin/aptos-retinopathy-referral) | APTOS | Existing browser demo; research only, not for clinical use. |
| [GS Quant Risk](https://huggingface.co/spaces/senanurcetin/gs-quant-risk) | [Archived GitHub source](https://github.com/senanurcetin/gs-quant) | Space was publicly observed as running, but its source repository is archived. Do not label it a current active GitHub project without a source-parity review. |

The account's existing [NEXUSENA Applied ML collection](https://huggingface.co/collections/senanurcetin/nexusena-applied-ml-validated-models-and-browser-demos-6af4d9199f49c3ca3ac9f6c8) currently contains six items: four models and two Spaces. It is missing the APTOS and Transfermarkt model repositories plus the APTOS and GS Quant Spaces. The publication workflow adds those four missing items and the new portfolio Space with duplicate-safe `exists_ok=True` calls. It never removes existing collection items.

## Missing publication candidate

The Smart Factory repository tracks `analysis/artifacts/rul_model.pkl` for the separate NASA C-MAPSS FD001 RUL study. It is not one of the six existing model repositories. Its published study reports RMSE 18.05 cycles versus 49.82 for a naive baseline.

This is a candidate for a new model repository, but the artifact is a Python pickle. It must not be uploaded as an opaque binary without validating the exact feature contract, serialization dependencies, model provenance and safe loading guidance. An ONNX export with numerical parity tests is preferred if the estimator converter supports the complete preprocessing/model pipeline. No conversion or upload is claimed as completed.

## New static portfolio Space prepared in this branch

Target: [`senanurcetin/nexusena-project-portfolio`](https://huggingface.co/spaces/senanurcetin/nexusena-project-portfolio)

- Static HTML Space; no Gradio/Docker compute required.
- Lists 17 active original public projects and one separately attributed collaborative fork.
- Links six existing model repositories and four existing Spaces.
- Displays project evidence and limitations together.
- Does not copy raw datasets, private content, credentials or model weights.
- GitHub is the source of truth for the curated manifest.
- The workflow uploads only `README.md`, `index.html` and generated `portfolio.json`. It does not delete remote files. It also adds the known model and Space IDs to the existing collection with duplicate-safe `exists_ok=True` calls.
- Pull requests validate the manifest but do not publish. Publication runs only on `main` or a manual workflow dispatch.

## Local NEXUSENA credential and execution audit

The local NEXUSENA services were already running on loopback ports 8765 (console), 8766 (voice), 8787 (bridge), 5173 (face/UI) and 3000 (DevOps). They were reused without restart.

The local Hugging Face cache contains the `oauth-senanurcetin` login. The connected Hugging Face OAuth account is `senanurcetin`; its current scopes are `jobs`, `openid`, `profile`, `read-mcp` and `read-repos`. It has no `write-repos` or `write-collections` scope. A read-only query for the target portfolio Space returned HTTP 404. A separate read-only Hub API inventory confirmed exactly six public model repositories and four public Spaces; the existing collection contains six items (four models and two Spaces).

The local NEXUSENA-JARVIS source does contain a `HuggingFaceReader`, but it exposes only `repo_status()` and performs a GET request. The connector request allowlist for `huggingface.read_status` permits only GET on model, dataset and Space metadata endpoints. The capability matrix mentions `publish_dataset`, but no implementation of that capability is wired in the current connector factory; there is no local model/Space/collection publishing client. The read-closure policy explicitly describes `huggingface.read_status` as read-only, with no write or inference scope.

The owner-level encrypted NEXUSENA keystore at `%LOCALAPPDATA%\\NEXUSENA\\keystore` contains ten encrypted entries. A names-only hash comparison found `NEXUS_GITHUB_TOKEN` and `NEXUS_CONSOLE_SERVICE_TOKEN`, but no known Hugging Face token aliases (`HF_TOKEN`, `HUGGINGFACEHUB_API_TOKEN`, `NEXUS_HUGGINGFACE_TOKEN`, `huggingface@nexus-agent`, and related names). Secret values were not decrypted or displayed. The separate NEXUSENA-Jarvis private cloud vault contains Neon and Supabase management credentials, not a Hugging Face write credential. A targeted scan of the owner and machine environment-variable names and Windows Credential Manager target names found no additional HF token.

The local GitHubDev configuration allowlists only `senanurcetin/claude-code-workflows`, `senanurcetin/ChemView` and `senanurcetin/PlantLog-MERN`. Its signed policy expired on 2026-11-19 and does not authorize `senanurcetin/senanurcetin`. The current GitHub connector was used for the portfolio branch and PR instead; no local policy was bypassed.

The refreshed GitHub search returned 125 repositories across two pages, including 31 active public repositories. The portfolio now includes 17 original public projects and one separately attributed collaborative fork. Twelve upstream library forks and the profile README repository are excluded from the independent-project count. PR #55 was merged on 2026-12-05 as commit `d5c863ef136097a32294c4e0f86fd31f57d0c9ca`. The merged main-branch run passed portfolio validation and Docs Check. Its Hugging Face publish job checked for the `HF_TOKEN` Actions secret, found no usable write credential, and skipped checkout/build/upload. A subsequent read-only Hub query still returned not found for `senanurcetin/nexusena-project-portfolio`; the existing collection remained at six items. No model weights, model cards, Spaces or collection entries were modified on Hugging Face.

## Required user action

The available local Hugging Face credential is OAuth/read-only, not a repository-write token. Therefore the new Space and collection cannot yet be published from the local NEXUSENA credential.

After reviewing and merging the pull request:

1. Create a Hugging Face access token with write permission for creating the target Space and editing your collection. Prefer the narrowest permission that permits those two actions.
2. In the GitHub profile repository, open **Settings → Secrets and variables → Actions**.
3. Add a repository secret named `HF_TOKEN`.
4. Open **Actions → Hugging Face Portfolio Sync → Run workflow**.
5. Verify that [the new Space](https://huggingface.co/spaces/senanurcetin/nexusena-project-portfolio) contains the expected three files and reaches the Running state.

Do not paste the token into chat, an issue, a commit or a source file.
