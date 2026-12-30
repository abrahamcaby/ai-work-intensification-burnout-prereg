# Analysis Pipeline (v23 - Lean Validated Core)

**SIMULATED DATA NOTICE:** The simulated datasets in `data/` and every table and figure in `output/` were generated from 100% synthetic data for pre-registration pipeline testing prior to IRB approval and human data collection. No real participant data exist in this repository. `data/qualtrics_preview_export_researcher_test_deidentified.csv` is a Qualtrics preview export of 4 researcher-entered test responses (not simulated, not from participants), with ResponseId values blanked.

**Primary predictor:** AI Intensification and Boundary-Erosion Composite (AIBC), the unit-weighted mean of the standardized time-refill (TR), parallel AI (PA), and off-hours AI (OH) sub-scores.

## Execution Modes (`--mode`)

`02_clean_and_analyze.py` enforces three separate execution modes with separate output directories so simulated runs, Qualtrics preview checks, and real main-study outputs can never overwrite or contaminate each other:

1. **`--mode synthetic`** (writes to `output/`, labeled `SIMULATED_PIPELINE_TEST`): runs the full cleaning, psychometric, OLS-HC3, Holm-Bonferroni, bootstrap, and MI pipeline on `data/synthetic_qualtrics_export.csv`, including a forced continuous + categorical MI pipeline check.
2. **`--mode preview --input <csv>`** (writes to `output_preview/`, labeled `PREVIEW_SCHEMA_VALIDATION`): validates a Qualtrics preview CSV export with a 3-row header, such as the included file with 4 known-answer preview rows (schema, matrix tags, numeric category mapping, PHQ-8 0-3 recodes and 0/24 endpoints, binary 0/1 coding, consent, and both BlockOrders) and exits cleanly without running OLS.
3. **`--mode main --input <csv>`** (writes to `output_main/`, labeled `MAIN_STUDY`): refuses to run while `PILOT_SPEEDER_CUTOFF_IS_PLACEHOLDER = True`, never injects artificial missingness, and runs MI only if natural H1 covariate/outcome missingness exceeds 2%.

## Folder Map

- `01_generate_synthetic_qualtrics.py` - Generates `data/synthetic_qualtrics_export.csv` (328 simulated rows including 3 Preview/Test rows, 1 refused-consent row, and 1 earlier `Finished=1` screen-out duplicate, yielding N = 269 analytic rows) and `data/preview_known_answer_test.csv` (4 known-answer preview rows, comprising 3 eligible responses and 1 refused-consent response, covering PHQ-8 totals 0 and 24, all 4 PHQ levels 0-3, binaries, numeric category codes, and both BlockOrders).
- `02_clean_and_analyze.py` - Reproducible pipeline: parses 3-row Qualtrics CSVs, maps numeric category codes (`1..K`) to canonical labels, validates `BlockOrder` strictly (missing becomes `NaN`), enforces `CONSENT == 1`, deduplicates `PROLIFIC_PID` preferring eligible completions over `Finished=1` screen-outs, applies a fixed pilot-locked speeder cutoff, fits raw outcomes directly for unstandardized slopes, computes a dedicated `Joint_IDS_REQ_Wald` Holm row (individual joint-model coefficients left unadjusted; full-precision p-values and CIs used for all rules), derives `P1-inc` unique R-squared CI from the signed semipartial r bootstrap plus a secondary beta-vs-.10 check, runs straight-liner and BlockOrder sensitivities, exports `item_missingness.csv`, and runs coherent categorical + continuous M=20 MI.
- `requirements.txt` - Exact Python package versions tested on Python 3.13.5.
- `output/` - Simulated pipeline test outputs (`exclusion_flow.csv`, `item_missingness.csv`, `descriptives_reliability.csv`, `regression_results.csv`, `mi_sensitivity.csv`, `analysis_summary.md`, `fig1_h1_h2_coefficients.png`, `fig2_intensification_detachment_burnout.png`).
- `output_preview/` - Preview schema validation outputs (`preview_validation_report.json`, `preview_row_audit.csv`).

## How to Reproduce

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python 01_generate_synthetic_qualtrics.py
python 02_clean_and_analyze.py --mode synthetic
python 02_clean_and_analyze.py --mode preview --input data/preview_known_answer_test.csv
```

To validate a Qualtrics preview CSV export:
```bash
python 02_clean_and_analyze.py --mode preview --input /path/to/real_qualtrics_preview_export.csv
```

## Software Versions Tested
- Python 3.13.5
- numpy 2.5.5, pandas 3.1.2, scipy 1.18.1, statsmodels 0.15.0, matplotlib 3.11.2
