# Site Sync Brief

Use this file when the website content is updated. The goal is to keep the website aligned with the GitHub portfolio surface without inventing new claims.

## Canonical content source

- Primary source: `docs/portfolio-manifest.json`
- Supporting source: `README.md`
- Site source of truth for case studies: `src/data/projects.js` and `src/data/profile.js` in `senanurcetin/nexusena-web-v2`

## Hero positioning

Canonical public site headline:

`Data Scientist | AI Engineer | Applied Machine Learning`

## Homepage order

1. `ieee-fraud-detection-analytics`
2. `ms-capital-market-forecasting`
3. `gs-quant`
4. `smart-factory-app`
5. `visual-qc-project`
6. `APTOS-2019-diabetic-retinopathy`
7. `ot-sentinel`
8. `football-player-performance-analysis`
9. `nexusena-commerce-intelligence`

Supporting industrial AI/developer-tool projects (`Ops-Copilot`, `Vision2DCS`) can appear after the flagship modeling case studies, with their research and readiness boundaries prominent. Historical industrial demonstrations (`ChemView`, `PlantLog-MERN`) remain in the secondary/archive collection. Do not label an active research project as abandoned merely because it is not a flagship.

## Required proof per lead project

See `lead_projects` in the manifest. Metrics must match the site case-study pages and the repository READMEs exactly.

**Verified source nuances for any future site refresh (2 November 2026):** MS Capital has **292 feature columns but only 264 distinct features**, per its redundancy audit; its default served prediction model is **LightGBM v3**, whereas the **+0.129 leaderboard score belongs to the separately submitted v4 ensemble**. Football Intelligence is a **Workintech team-project fork** with a 13-page PBIP comprising **9 presentation pages, 2 drillthrough pages and 2 tooltip pages**; historical screenshots cover presentation pages, and post-cutover Desktop refresh remains unverified. Preserve these qualifiers if rebuilding website cards or summaries. This brief does not modify the website source.

## Reading path defaults

The default path is `Data Scientist`. Other paths: `AI Engineer` and `Analytics Engineering and BI`.

## Tone constraints

- Conservative on claims; report results that fell short
- No production-scale language unless the repo proves it
- Market forecasting is research only, not investment advice
- Medical imaging work is not a medical device
