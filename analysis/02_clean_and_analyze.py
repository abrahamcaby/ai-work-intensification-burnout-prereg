#!/usr/bin/env python3
"""
02_clean_and_analyze.py

End-to-end reproducible cleaning, psychometric reliability, pre-registered OLS
regression (HC3 robust standard errors), bootstrap H2/H1 ratio, signed
semipartial-r P1-inc unique-R2 CI, Tier 2 Holm-Bonferroni correction,
multiple-imputation sensitivity, and figure generation for Study Protocol v23
(Lean Validated Core, Option A).

Primary predictor: AI Intensification and Boundary-Erosion Composite (AIBC).

Usage:
    python 02_clean_and_analyze.py --mode synthetic [--input path/to/csv]
    python 02_clean_and_analyze.py --mode preview --input path/to/preview_export.csv
    python 02_clean_and_analyze.py --mode main --input path/to/main_export.csv
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from statsmodels.imputation.mice import MICEData
from statsmodels.stats.multitest import multipletests
from statsmodels.stats.outliers_influence import variance_inflation_factor
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
DEFAULT_SYNTHETIC_PATH = ROOT / "data" / "synthetic_qualtrics_export.csv"

BOOTSTRAP_SEED = 20261226
BOOTSTRAP_N = 2000
SESOI_BETA = 0.10
SESOI_UNIQUE_R2 = 0.02
MI_SEED = 20261228
MI_M = 20
MI_TRIGGER_PROP = 0.02

# Speeder rule: exclude completion times below 40% of the median duration of the
# N = 40 timing pilot. PILOT_SPEEDER_CUTOFF_SEC is a PLACEHOLDER until that pilot
# is run; it must be replaced by the pilot-locked value (in seconds) and frozen on
# OSF before main launch. Main mode refuses to run while the placeholder flag is True.
PILOT_SPEEDER_CUTOFF_SEC: float | None = 344.0
PILOT_SPEEDER_CUTOFF_IS_PLACEHOLDER = True

PREVIEW_TEST_STATUS_NUMERIC = {1, 2}
PREVIEW_TEST_STATUS_LABELS = {"survey preview", "survey test", "preview", "test"}
VALID_BLOCK_ORDERS = {"OrderA_AI_First", "OrderB_Outcomes_First"}

# Explicit numeric-to-label dictionaries (QSF exports strictly numeric codes 1..K)
OCC_CODE_MAP = {
    1: "Tech_Engineering",
    2: "Business_Finance",
    3: "Analytics_Research",
    4: "Creative_Marketing",
    5: "Healthcare_Legal_Other",
}
GENDER_CODE_MAP = {
    1: "Woman",
    2: "Man",
    3: "Nonbinary_Other",
    4: "Prefer_not_to_say",
}
INCOME_CODE_MAP = {
    1: "Under_50k",
    2: "50k_75k",
    3: "75k_100k",
    4: "100k_150k",
    5: "150k_plus",
    6: "Prefer_not_to_say",
}
REMOTE_CODE_MAP = {1: "Remote", 2: "Hybrid", 3: "Onsite"}
# Job tenure (QID35): 1 = Less than 1 year, 2 = 1 to 2 years, 3 = 3 to 4 years, 4 = 5 or more years.
# Codes 3 and 4 replace the earlier 3 to 5 years and more than 5 years categories.
TENURE_CODE_MAP = {1: "Under_1yr", 2: "1_to_2yr", 3: "3_to_4yr", 4: "5_or_more_yr"}

# BAT-12 subscales (Schaufeli, Desart, & De Witte, 2020): mapped by subscale content
BAT_EX = [f"BAT_EX_{i}" for i in range(1, 4)]
BAT_MD = [f"BAT_MD_{i}" for i in range(1, 4)]
BAT_CI = [f"BAT_CI_{i}" for i in range(1, 4)]
BAT_EI = [f"BAT_EI_{i}" for i in range(1, 4)]
BAT12_COLS = BAT_EX + BAT_MD + BAT_CI + BAT_EI
BAT9_COLS = BAT_EX + BAT_MD + BAT_EI  # Study-specific sensitivity excluding Cognitive Impairment

TR_INT_COLS = ["TR_INT_1", "TR_INT_2"]
TR_EXT_COLS = ["TR_EXT_1", "TR_EXT_2"]
TR_COLS = TR_INT_COLS + TR_EXT_COLS
PA_COLS = [f"PA_{i}" for i in range(1, 5)]
OH_COLS = [f"OH_{i}" for i in range(1, 5)]
AI_BEHAV_COLS = TR_COLS + PA_COLS + OH_COLS
PHQ_COLS = [f"PHQ_{i}" for i in range(1, 9)]

REQUIRED_INPUT_COLUMNS = [
    "StartDate", "Status", "Finished", "Duration (in seconds)", "PROLIFIC_PID", "BlockOrder",
    "CONSENT", "SCR_US", "SCR_FT", "SCR_KNOW", "SCR_AIFREQ", "SCR_PRO", "SCR_AWCI",
    "BEN_TIME_1", "BEN_TIME_2", "BEN_TIME_3", "BEN_CAP_1", "BEN_CAP_2", "BEN_CAP_3",
    *AI_BEHAV_COLS,
    "IDS_1", "IDS_2", "IDS_3", "IDS_4", "IDS_5",
    "REQ_1", "REQ_2", "REQ_3", "REQ_4",
    "BC_1", "BC_2", "BC_3",
    *BAT12_COLS,
    *PHQ_COLS,
    "QWI_1", "QWI_2", "QWI_3", "QWI_4", "QWI_5",
    "TECH_1", "TECH_2", "TECH_3", "TECH_4", "TECH_5",
    "NEUR_1", "NEUR_2", "NEUR_3", "NEUR_4",
    "JCTRL_1", "JCTRL_2", "JCTRL_3",
    "JINSEC_1", "JINSEC_2",
    "HOURS_WK", "SUPERVISOR", "OCC_GROUP", "AI_INTENSITY", "CONCURRENT_AGENTS",
    "AI_MANDATE", "AGE", "GENDER", "INCOME", "REMOTE", "TENURE",
    "ATTN_1", "ATTN_2",
]


def map_categorical(series: pd.Series, code_map: dict[int, str]) -> pd.Series:
    """Map numeric Qualtrics codes (1..K, int or float-string) or canonical labels to clean strings."""
    valid_labels = set(code_map.values())

    def _conv(val):
        if pd.isna(val):
            return np.nan
        s = str(val).strip()
        if s == "":
            return np.nan
        if s in valid_labels:
            return s
        try:
            f = float(s)
            if np.isfinite(f) and f.is_integer() and int(f) in code_map:
                return code_map[int(f)]
        except ValueError:
            pass
        return np.nan

    return series.map(_conv)


def cronbach_alpha(df_items: pd.DataFrame) -> float:
    sub = df_items.dropna()
    k = sub.shape[1]
    if k < 2 or len(sub) < 5:
        return np.nan
    item_vars = sub.var(axis=0, ddof=1)
    total_var = sub.sum(axis=1).var(ddof=1)
    if total_var <= 0:
        return np.nan
    return float((k / (k - 1.0)) * (1.0 - item_vars.sum() / total_var))


def score_mean_min_prop(df: pd.DataFrame, cols: list[str], min_prop: float = 0.75) -> pd.Series:
    min_n = int(np.ceil(len(cols) * min_prop - 1e-9))
    sub = df[cols]
    valid_n = sub.notna().sum(axis=1)
    return sub.mean(axis=1).where(valid_n >= min_n, np.nan)


def zscore(s: pd.Series) -> pd.Series:
    return (s - s.mean()) / s.std(ddof=1)


def three_way_verdict(beta: float, ci_low: float, ci_high: float, sesoi: float = SESOI_BETA) -> str:
    if beta > 0 and ci_low >= sesoi:
        return "Supported"
    if ci_low >= -sesoi and ci_high <= sesoi:
        return "Not supported"
    return "Inconclusive"


def compute_vif(model, term_name: str) -> float:
    exog = model.model.exog
    names = model.model.exog_names
    idx = names.index(term_name)
    return float(variance_inflation_factor(exog, idx))


def load_qualtrics_csv(path: Path) -> pd.DataFrame:
    raw_head = pd.read_csv(path, nrows=2, encoding="utf-8-sig")
    sample_meta = str(raw_head.iloc[1, 0])
    assert "ImportId" in sample_meta, f"Expected Qualtrics ImportId JSON in row 3, got: {sample_meta}"
    df = pd.read_csv(path, skiprows=[1, 2], encoding="utf-8-sig")
    df.columns = [str(c).strip() for c in df.columns]
    return df


def reconcile_matrix_export_tags(df: pd.DataFrame) -> tuple[pd.DataFrame, list[str]]:
    renamed = []
    cols = set(df.columns)
    # Fallback for QID21 Form-field default numeric suffix export (NUM_CONTEXT_1..3)
    form_fallback = {"NUM_CONTEXT_1": "HOURS_WK", "NUM_CONTEXT_2": "CONCURRENT_AGENTS", "NUM_CONTEXT_3": "AGE"}
    for src_col, dst_col in form_fallback.items():
        if dst_col not in cols and src_col in cols:
            df = df.rename(columns={src_col: dst_col})
            renamed.append(f"{src_col} -> {dst_col}")
            cols = set(df.columns)
    for expected in REQUIRED_INPUT_COLUMNS:
        if expected in cols:
            continue
        candidates = [c for c in df.columns if c.endswith("_" + expected) and c not in REQUIRED_INPUT_COLUMNS]
        if len(candidates) == 1:
            df = df.rename(columns={candidates[0]: expected})
            renamed.append(f"{candidates[0]} -> {expected}")
            cols = set(df.columns)
    return df, renamed


# Intended QID21 form-field ranges. The QSF importer rejects per-field validation on
# TE/FORM choices, so these ranges are enforced here: out-of-range values become NaN.
FORM_FIELD_RANGES = {"HOURS_WK": (0, 100), "CONCURRENT_AGENTS": (0, 30), "AGE": (18, 99)}


def apply_form_field_range_checks(df: pd.DataFrame) -> tuple[pd.DataFrame, dict[str, int]]:
    df = df.copy()
    flagged: dict[str, int] = {}
    for col, (lo, hi) in FORM_FIELD_RANGES.items():
        if col not in df.columns:
            continue
        vals = pd.to_numeric(df[col], errors="coerce")
        bad = vals.notna() & ((vals < lo) | (vals > hi))
        flagged[col] = int(bad.sum())
        df.loc[bad, col] = np.nan
    return df, flagged


def is_preview_or_test(status: pd.Series) -> pd.Series:
    num = pd.to_numeric(status, errors="coerce")
    lab = status.astype(str).str.strip().str.lower()
    return num.isin(list(PREVIEW_TEST_STATUS_NUMERIC)) | lab.isin(PREVIEW_TEST_STATUS_LABELS)


def holm_adjust(pvals: list[float]) -> list[float]:
    return [float(x) for x in multipletests(pvals, method="holm")[1]]


def rubin_pool(estimates: list[float], variances: list[float]) -> dict:
    m = len(estimates)
    q = np.asarray(estimates, dtype=float)
    u = np.asarray(variances, dtype=float)
    qbar = float(q.mean())
    ubar = float(u.mean())
    b = float(q.var(ddof=1)) if m > 1 else 0.0
    total = ubar + (1.0 + 1.0 / m) * b
    se = float(np.sqrt(total))
    if b > 0:
        dfree = (m - 1) * (1.0 + ubar / ((1.0 + 1.0 / m) * b)) ** 2
    else:
        dfree = np.inf
    from scipy import stats as sps
    tcrit = float(sps.t.ppf(0.975, dfree)) if np.isfinite(dfree) else 1.959964
    return {
        "estimate": qbar,
        "se": se,
        "ci_low": qbar - tcrit * se,
        "ci_high": qbar + tcrit * se,
        "df": dfree,
        "within_var": ubar,
        "between_var": b,
        "m": m,
    }


def _reconstruct_nominal(completed: pd.DataFrame, dummy_cols: list[str], levels: list[str], orig_series: pd.Series, rng: np.random.Generator) -> pd.Series:
    """
    Reconstruct a single nominal variable coherently from imputed non-reference
    dummies (reference probability = 1 - sum(non-ref dummies), clipped >= 0 and
    normalized across all levels, then sampled categorically for missing rows).
    Observed rows keep their exact original category.
    """
    out = orig_series.copy()
    miss_idx = out.index[out.isna()]
    if len(miss_idx) == 0:
        return out
    mat = completed.loc[miss_idx, dummy_cols].to_numpy(dtype=float)
    non_ref = np.clip(mat, 0.0, 1.0)
    ref = np.clip(1.0 - non_ref.sum(axis=1, keepdims=True), 0.0, 1.0)
    probs = np.hstack([ref, non_ref])
    row_sums = probs.sum(axis=1, keepdims=True)
    probs = np.where(row_sums > 0, probs / np.where(row_sums > 0, row_sums, 1.0), 1.0 / len(levels))
    draws = [levels[int(rng.choice(len(levels), p=p))] for p in probs]
    out.loc[miss_idx] = draws
    return out


def run_multiple_imputation(df: pd.DataFrame, base_covs: str, label: str) -> dict:
    """
    20-imputation multiple imputation by chained equations (statsmodels MICE)
    for H1, pooling the AIBC_z coefficient with Rubin's rules. Categorical
    variables (OCC_GROUP, GENDER) are mapped to canonical strings first, encoded
    with safe integer-indexed dummy column names (avoiding patsy SyntaxError on
    numeric floats), and reconstructed coherently as single nominal draws.
    """
    cols_needed = [
        "BAT_12_z", "AIBC_z", "QWI_Workload_z", "NEUR_MiniIPIP_z", "JCTRL_Autonomy_z",
        "JINSEC_Insecurity_z", "HOURS_WK_z", "AI_INTENSITY_z", "AGE_z",
        "SUPERVISOR", "AI_MANDATE", "BlockOrder_B", "OCC_GROUP", "GENDER",
    ]
    work = df[cols_needed].copy().reset_index(drop=True)
    orig_occ = work["OCC_GROUP"].copy()
    orig_gen = work["GENDER"].copy()

    occ_levels = sorted(orig_occ.dropna().unique().tolist())
    gen_levels = sorted(orig_gen.dropna().unique().tolist())

    occ_d_cols = []
    for k, lvl in enumerate(occ_levels[1:], start=1):
        cname = f"occ_lvl_{k}"
        work[cname] = np.where(orig_occ.isna(), np.nan, (orig_occ == lvl).astype(float))
        occ_d_cols.append(cname)

    gen_d_cols = []
    for k, lvl in enumerate(gen_levels[1:], start=1):
        cname = f"gen_lvl_{k}"
        work[cname] = np.where(orig_gen.isna(), np.nan, (orig_gen == lvl).astype(float))
        gen_d_cols.append(cname)

    work = work.drop(columns=["OCC_GROUP", "GENDER"]).astype(float)

    imp_data = MICEData(work, perturbation_method="gaussian", rng=MI_SEED)
    imp_data.update_all(10)
    formula = f"BAT_12_z ~ AIBC_z + {base_covs}"
    rng_cat = np.random.default_rng(MI_SEED + 7)
    ests, vars_ = [], []
    for _ in range(MI_M):
        imp_data.update_all(5)
        completed = imp_data.data.copy()
        completed["OCC_GROUP"] = _reconstruct_nominal(completed, occ_d_cols, occ_levels, orig_occ, rng_cat)
        completed["GENDER"] = _reconstruct_nominal(completed, gen_d_cols, gen_levels, orig_gen, rng_cat)
        for c in ["SUPERVISOR", "AI_MANDATE", "BlockOrder_B"]:
            completed[c] = (completed[c] >= 0.5).astype(int)
        res = smf.ols(formula=formula, data=completed).fit(cov_type="HC3")
        ests.append(float(res.params["AIBC_z"]))
        vars_.append(float(res.bse["AIBC_z"]) ** 2)
    pooled = rubin_pool(ests, vars_)
    pooled["label"] = label
    return pooled


def coerce_and_map(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    numeric_prefixes = (
        "Progress", "Duration (in seconds)", "Finished", "CONSENT",
        "SCR_", "BEN_", "TR_", "PA_", "OH_", "IDS_", "REQ_", "BC_",
        "BAT_", "PHQ_", "QWI_", "TECH_", "NEUR_", "JCTRL_", "JINSEC_",
        "HOURS_WK", "SUPERVISOR", "AI_INTENSITY", "CONCURRENT_AGENTS",
        "AI_MANDATE", "AGE", "ATTN_",
    )
    for col in df.columns:
        if col.startswith(numeric_prefixes):
            df[col] = pd.to_numeric(df[col], errors="coerce")
    df["Finished"] = pd.to_numeric(df["Finished"], errors="coerce").fillna(0).astype(int)
    df["StartDate"] = pd.to_datetime(df["StartDate"], errors="coerce")

    df["OCC_GROUP"] = map_categorical(df["OCC_GROUP"], OCC_CODE_MAP)
    df["GENDER"] = map_categorical(df["GENDER"], GENDER_CODE_MAP)
    df["INCOME"] = map_categorical(df["INCOME"], INCOME_CODE_MAP)
    df["REMOTE"] = map_categorical(df["REMOTE"], REMOTE_CODE_MAP)
    df["TENURE"] = map_categorical(df["TENURE"], TENURE_CODE_MAP)

    bo = df["BlockOrder"].astype(str).str.strip()
    df["BlockOrder"] = bo.where(bo.isin(VALID_BLOCK_ORDERS), np.nan)
    return df


def run_preview_validation(df: pd.DataFrame, renamed_cols: list[str], out_dir: Path, form_range_flags: dict[str, int] | None = None) -> None:
    """Validate Qualtrics preview CSV schema, recodes, consent routing, and known answers without running OLS."""
    elig_mask = (
        (df["CONSENT"] == 1)
        & (df["SCR_US"] == 1)
        & (df["SCR_FT"] == 1)
        & (df["SCR_KNOW"] == 1)
        & (df["SCR_AIFREQ"] >= 3)
        & (df["SCR_PRO"] >= 4)
        & (df["SCR_AWCI"] >= 4)
    )
    df_elig = df.loc[elig_mask]
    df_out = df.loc[~elig_mask]

    phq_vals = df_elig[PHQ_COLS].to_numpy(dtype=float) if len(df_elig) else np.array([], dtype=float)
    valid_phq = phq_vals[~np.isnan(phq_vals)]
    phq_min = float(valid_phq.min()) if len(valid_phq) else np.nan
    phq_max = float(valid_phq.max()) if len(valid_phq) else np.nan
    phq_levels_seen = sorted({int(x) for x in valid_phq}) if len(valid_phq) else []
    phq_totals = (score_mean_min_prop(df, PHQ_COLS, 7.0 / 8.0) * 8.0).tolist()
    phq_totals_elig = (score_mean_min_prop(df_elig, PHQ_COLS, 7.0 / 8.0) * 8.0).tolist() if len(df_elig) else []

    sup_vals = sorted({int(x) for x in df_elig["SUPERVISOR"].dropna().unique()})
    mand_vals = sorted({int(x) for x in df_elig["AI_MANDATE"].dropna().unique()})
    consent_vals = sorted({int(x) for x in df["CONSENT"].dropna().unique()})
    orders_seen = sorted(df_elig["BlockOrder"].dropna().unique().tolist())

    # Verify refused-consent / screened-out rows have NO downstream data leak (BlockOrder, BAT, PHQ, OCC, GENDER all NaN)
    downstream_cols = ["BlockOrder", "OCC_GROUP", "GENDER", *BAT12_COLS, *PHQ_COLS]
    no_downstream_leak = True if len(df_out) == 0 else bool(df_out[downstream_cols].isna().all().all())

    checks = {
        "all_required_columns_present": True,
        "has_eligible_consented_rows": len(df_elig) >= 2,
        "refusal_or_screenout_has_no_downstream_leak": no_downstream_leak,
        "phq8_within_0_to_3_on_eligible": (len(valid_phq) > 0 and phq_min >= 0 and phq_max <= 3),
        "phq8_all_four_levels_0_1_2_3_observed": phq_levels_seen == [0, 1, 2, 3],
        "phq8_endpoints_0_and_24_observed": (0.0 in phq_totals_elig and 24.0 in phq_totals_elig),
        "binary_fields_valid_0_or_1": (
            set(sup_vals).issubset({0, 1})
            and set(mand_vals).issubset({0, 1})
            and set(consent_vals).issubset({0, 1})
        ),
        "occ_group_mapped_cleanly_on_eligible": len(df_elig) > 0 and int(df_elig["OCC_GROUP"].notna().sum()) == len(df_elig),
        "gender_mapped_cleanly_on_eligible": len(df_elig) > 0 and int(df_elig["GENDER"].notna().sum()) == len(df_elig),
        "both_block_orders_observed_on_eligible": set(orders_seen) == VALID_BLOCK_ORDERS,
        "contains_preview_or_test_rows": bool(is_preview_or_test(df["Status"]).any()),
        "form_fields_within_intended_ranges": not any((form_range_flags or {}).values()),
    }

    audit = pd.DataFrame({
        "ResponseId": df["ResponseId"] if "ResponseId" in df.columns else np.arange(len(df)),
        "PROLIFIC_PID": df["PROLIFIC_PID"],
        "Status": df["Status"],
        "Finished": df["Finished"],
        "CONSENT": df["CONSENT"],
        "BlockOrder": df["BlockOrder"],
        "eligible_per_rules": elig_mask.astype(int),
        "PHQ_8_total": phq_totals,
        "SUPERVISOR": df["SUPERVISOR"],
        "AI_MANDATE": df["AI_MANDATE"],
        "OCC_GROUP": df["OCC_GROUP"],
        "GENDER": df["GENDER"],
    })
    audit.to_csv(out_dir / "preview_row_audit.csv", index=False)

    report = {
        "mode": "preview",
        "data_status": "PREVIEW_SCHEMA_VALIDATION",
        "rows_inspected": len(df),
        "matrix_tags_reconciled": renamed_cols,
        "form_field_out_of_range_counts": form_range_flags or {},
        "phq_levels_seen": phq_levels_seen,
        "phq_totals_per_row": phq_totals,
        "block_orders_seen": orders_seen,
        "checks": checks,
        "preview_validation_passed": all(checks.values()),
    }
    (out_dir / "preview_validation_report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(f"Preview validation complete ({len(df)} rows). Passed all checks: {report['preview_validation_passed']}. Report saved to {out_dir / 'preview_validation_report.json'}.")
    if not report["preview_validation_passed"]:
        print("Failed checks:", {k: v for k, v in checks.items() if not v})
        sys.exit(1)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="v23 Lean Validated Core cleaning and analysis pipeline.")
    parser.add_argument(
        "--mode",
        choices=["synthetic", "preview", "main"],
        default="synthetic",
        help="Execution mode: synthetic (pipeline test), preview (Qualtrics export schema check only), or main (production study).",
    )
    parser.add_argument(
        "--input",
        type=str,
        default=None,
        help="Path to Qualtrics 3-row CSV export. Defaults to data/synthetic_qualtrics_export.csv in synthetic mode.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    mode = args.mode

    if mode == "synthetic":
        data_path = Path(args.input).resolve() if args.input else DEFAULT_SYNTHETIC_PATH
        out_dir = ROOT / "output"
        data_status = "SIMULATED_PIPELINE_TEST"
    elif mode == "preview":
        if not args.input:
            sys.exit("ERROR: --mode preview requires --input path/to/preview_export.csv")
        data_path = Path(args.input).resolve()
        out_dir = ROOT / "output_preview"
        data_status = "PREVIEW_SCHEMA_VALIDATION"
    else:
        if not args.input:
            sys.exit("ERROR: --mode main requires --input path/to/main_export.csv")
        if PILOT_SPEEDER_CUTOFF_IS_PLACEHOLDER or PILOT_SPEEDER_CUTOFF_SEC is None:
            sys.exit(
                "ERROR: --mode main refused because PILOT_SPEEDER_CUTOFF_IS_PLACEHOLDER is True. "
                "Complete the N=40 timing pilot, lock PILOT_SPEEDER_CUTOFF_SEC, and set "
                "PILOT_SPEEDER_CUTOFF_IS_PLACEHOLDER = False before running main-study analysis."
            )
        data_path = Path(args.input).resolve()
        out_dir = ROOT / "output_main"
        data_status = "MAIN_STUDY"

    out_dir.mkdir(parents=True, exist_ok=True)

    df = load_qualtrics_csv(data_path)
    df, renamed_cols = reconcile_matrix_export_tags(df)
    missing_cols = [c for c in REQUIRED_INPUT_COLUMNS if c not in df.columns]
    assert not missing_cols, f"Input file is missing required columns: {missing_cols}"

    df = coerce_and_map(df)
    df, form_range_flags = apply_form_field_range_checks(df)
    if any(form_range_flags.values()):
        print(f"Form-field range check: out-of-range values set to missing: {form_range_flags}")

    if mode == "preview":
        run_preview_validation(df, renamed_cols, out_dir, form_range_flags)
        return

    # PHQ-8 range check (0-3 scale)
    phq_max = float(df[PHQ_COLS].max().max())
    phq_min = float(df[PHQ_COLS].min().min())
    assert phq_max <= 3, f"PHQ-8 values exceed 3 (max = {phq_max}); check QID15 RecodeValues (1-4 -> 0-3)."
    assert phq_min >= 0, f"PHQ-8 values below 0 (min = {phq_min})."

    # 1. Pre-registered sequential exclusions
    flow = []
    n_start = len(df)
    flow.append({"step": 0, "rule": "Raw Qualtrics rows (including preview/test rows)", "excluded": 0, "remaining": n_start})

    # Step 0.5: drop Qualtrics Preview (Status 1) and Test (Status 2) rows
    prev_mask = is_preview_or_test(df["Status"])
    df = df.loc[~prev_mask].copy()
    flow.append({"step": 0.5, "rule": "Qualtrics Preview/Test rows (Status 1 or 2)", "excluded": int(prev_mask.sum()), "remaining": len(df)})

    # Step 0.75: drop rows with missing/blank PROLIFIC_PID
    has_pid = df["PROLIFIC_PID"].notna() & (df["PROLIFIC_PID"].astype(str).str.strip() != "")
    n_nopid = int((~has_pid).sum())
    df = df.loc[has_pid].copy()
    flow.append({"step": 0.75, "rule": "Missing or blank PROLIFIC_PID", "excluded": n_nopid, "remaining": len(df)})

    # Step 1: Duplicate PROLIFIC_PID.
    # Qualtrics marks routed screen-outs (FL_5) as Finished = 1, so we rank eligible
    # complete submissions (Finished==1, consented, eligible, >=75% BAT-12 answered)
    # ahead of screen-outs or incomplete attempts, breaking ties by earliest StartDate.
    df["_elig_complete"] = (
        (df["Finished"] == 1)
        & (df["CONSENT"] == 1)
        & (df["SCR_US"] == 1)
        & (df["SCR_FT"] == 1)
        & (df["SCR_KNOW"] == 1)
        & (df["SCR_AIFREQ"] >= 3)
        & (df["SCR_PRO"] >= 4)
        & (df["SCR_AWCI"] >= 4)
        & (df[BAT12_COLS].notna().sum(axis=1) >= 9)
    ).astype(int)
    df["_complete"] = (df["Finished"] == 1).astype(int)
    df["_row"] = np.arange(len(df))
    df = df.sort_values(["_elig_complete", "_complete", "StartDate", "_row"], ascending=[False, False, True, True])
    dup_mask = df["PROLIFIC_PID"].duplicated(keep="first")
    df = df.loc[~dup_mask].sort_values("_row").drop(columns=["_elig_complete", "_complete", "_row"]).copy()
    flow.append({"step": 1, "rule": "Duplicate PROLIFIC_PID (keep earliest eligible complete submission)", "excluded": int(dup_mask.sum()), "remaining": len(df)})

    # Step 1.5: Affirmative informed consent required (CONSENT == 1)
    consent_mask = df["CONSENT"] == 1
    n_noconsent = int((~consent_mask).sum())
    df = df.loc[consent_mask].copy()
    flow.append({"step": 1.5, "rule": "No affirmative informed consent (CONSENT != 1)", "excluded": n_noconsent, "remaining": len(df)})

    # Step 2: Screener eligibility (locked cutoffs: SCR_AIFREQ >= 3, SCR_PRO >= 4, SCR_AWCI >= 4)
    elig_mask = (
        (df["SCR_US"] == 1)
        & (df["SCR_FT"] == 1)
        & (df["SCR_KNOW"] == 1)
        & (df["SCR_AIFREQ"] >= 3)
        & (df["SCR_PRO"] >= 4)
        & (df["SCR_AWCI"] >= 4)
    )
    n_inelig = int((~elig_mask).sum())
    df = df.loc[elig_mask].copy()
    flow.append({"step": 2, "rule": "Ineligible per screener (US/FT/Knowledge/AI freq/PRO/AWCI)", "excluded": n_inelig, "remaining": len(df)})

    # Reverse-score NEUR_2 and NEUR_4 (Mini-IPIP items 9R and 19R; 1-5 -> 6 - x)
    df["NEUR_2_R"] = 6.0 - df["NEUR_2"]
    df["NEUR_4_R"] = 6.0 - df["NEUR_4"]

    df["BAT_total"] = score_mean_min_prop(df, BAT12_COLS, 0.75)
    df["TR_score"] = score_mean_min_prop(df, TR_COLS, 0.75)
    df["PA_score"] = score_mean_min_prop(df, PA_COLS, 0.75)
    df["OH_score"] = score_mean_min_prop(df, OH_COLS, 0.75)

    # Step 3: Incomplete primary predictor (AIBC) or primary outcome (BAT-12)
    complete_primary = df[["BAT_total", "TR_score", "PA_score", "OH_score"]].notna().all(axis=1)
    n_incomp = int((~complete_primary).sum())
    df = df.loc[complete_primary].copy()
    flow.append({"step": 3, "rule": "Incomplete primary predictor (AIBC) or outcome (BAT-12)", "excluded": n_incomp, "remaining": len(df)})

    # Step 4: Failed either attention check
    attn_pass = (df["ATTN_1"] == 4) & (df["ATTN_2"] == 2)
    n_attn = int((~attn_pass).sum())
    df = df.loc[attn_pass].copy()
    flow.append({"step": 4, "rule": "Failed instructed-response attention check (ATTN_1 or ATTN_2)", "excluded": n_attn, "remaining": len(df)})

    # Step 5: Speeders (fixed pilot-locked cutoff; placeholder only allowed in synthetic mode)
    assert PILOT_SPEEDER_CUTOFF_SEC is not None, "Set PILOT_SPEEDER_CUTOFF_SEC from the timing pilot before running."
    speed_cutoff = float(PILOT_SPEEDER_CUTOFF_SEC)
    median_dur = float(df["Duration (in seconds)"].median())
    speed_pass = df["Duration (in seconds)"] >= speed_cutoff
    n_speed = int((~speed_pass).sum())
    df = df.loc[speed_pass].copy()
    ph = "placeholder, to be locked from timing pilot" if PILOT_SPEEDER_CUTOFF_IS_PLACEHOLDER else "pilot-locked"
    flow.append({"step": 5, "rule": f"Speeder (duration < fixed cutoff {speed_cutoff:.1f}s; {ph})", "excluded": n_speed, "remaining": len(df)})

    # Save pre-straight-liner dataframe for sensitivity retaining zero-variance BAT-12/AI rows
    df_with_sl = df.copy()

    # Step 6: Straight-liners (SD == 0 across BAT-12 or across 12 AI behavioral items)
    bat_sd = df[BAT12_COLS].std(axis=1, ddof=0)
    behav_sd = df[AI_BEHAV_COLS].std(axis=1, ddof=0)
    sl_pass = (bat_sd > 0) & (behav_sd > 0)
    n_sl = int((~sl_pass).sum())
    df = df.loc[sl_pass].copy()
    flow.append({"step": 6, "rule": "Straight-liner (zero variance on BAT-12 or AI behavioral items)", "excluded": n_sl, "remaining": len(df)})

    flow_df = pd.DataFrame(flow)
    flow_df.to_csv(out_dir / "exclusion_flow.csv", index=False)

    # 2. Compute composite scores, descriptives, reliability, and item-level missingness
    scale_defs = {
        "BAT_12": BAT12_COLS,
        "BAT_9": BAT9_COLS,
        "BAT_EX_Exhaustion": BAT_EX,
        "BAT_MD_MentalDistance": BAT_MD,
        "BAT_CI_CognitiveImpairment": BAT_CI,
        "BAT_EI_EmotionalImpairment": BAT_EI,
        "PHQ_8": PHQ_COLS,
        "TR_TimeRefill": TR_COLS,
        "TR_Internal": TR_INT_COLS,
        "TR_External": TR_EXT_COLS,
        "PA_ParallelAgents": PA_COLS,
        "OH_OffHours": OH_COLS,
        "BEN_Total": [f"BEN_TIME_{i}" for i in range(1, 4)] + [f"BEN_CAP_{i}" for i in range(1, 4)],
        "BEN_TimeSaved": [f"BEN_TIME_{i}" for i in range(1, 4)],
        "BEN_NewCap": [f"BEN_CAP_{i}" for i in range(1, 4)],
        "IDS_WorkIntensification": [f"IDS_{i}" for i in range(1, 6)],
        "REQ_PsychDetachment": [f"REQ_{i}" for i in range(1, 5)],
        "BC_BoundaryControl": [f"BC_{i}" for i in range(1, 4)],
        "QWI_Workload": [f"QWI_{i}" for i in range(1, 6)],
        "TECH_Overload": [f"TECH_{i}" for i in range(1, 6)],
        "NEUR_MiniIPIP": ["NEUR_1", "NEUR_2_R", "NEUR_3", "NEUR_4_R"],
        "JCTRL_Autonomy": [f"JCTRL_{i}" for i in range(1, 4)],
        "JINSEC_Insecurity": [f"JINSEC_{i}" for i in range(1, 3)],
    }

    def score_all_scales(frame: pd.DataFrame) -> pd.DataFrame:
        frame = frame.copy()
        for name, cols in scale_defs.items():
            if name == "PHQ_8":
                frame[name] = score_mean_min_prop(frame, cols, 7.0 / 8.0) * len(cols)
            else:
                frame[name] = score_mean_min_prop(frame, cols, 0.75)
        frame["AIBC_raw"] = (zscore(frame["TR_TimeRefill"]) + zscore(frame["PA_ParallelAgents"]) + zscore(frame["OH_OffHours"])) / 3.0
        frame["AIBC_z"] = zscore(frame["AIBC_raw"])
        frame["REQ_NonDetachment"] = 6.0 - frame["REQ_PsychDetachment"]
        for col in [
            "BAT_12", "BAT_9", "PHQ_8", "BEN_Total", "IDS_WorkIntensification",
            "REQ_PsychDetachment", "REQ_NonDetachment", "BC_BoundaryControl", "QWI_Workload",
            "TECH_Overload", "NEUR_MiniIPIP", "JCTRL_Autonomy", "JINSEC_Insecurity",
            "HOURS_WK", "AI_INTENSITY", "CONCURRENT_AGENTS", "AGE",
        ]:
            frame[f"{col}_z"] = zscore(frame[col])
        # Strict BlockOrder coding: OrderB -> 1, OrderA -> 0, missing/invalid -> NaN (never silently Order A)
        frame["BlockOrder_B"] = frame["BlockOrder"].map({"OrderA_AI_First": 0.0, "OrderB_Outcomes_First": 1.0})
        return frame

    df = score_all_scales(df)
    df_with_sl = score_all_scales(df_with_sl)

    # Item-level missingness table (promised in preregistration)
    all_scale_items = []
    seen_items = set()
    for cols in scale_defs.values():
        for c in cols:
            raw_c = c.replace("_R", "")
            if raw_c not in seen_items and raw_c in df.columns:
                seen_items.add(raw_c)
                all_scale_items.append(raw_c)
    item_miss_rows = []
    for c in all_scale_items:
        n_miss = int(df[c].isna().sum())
        item_miss_rows.append({
            "item": c,
            "n_analytic": len(df),
            "n_missing": n_miss,
            "pct_missing": round(100.0 * n_miss / max(1, len(df)), 3),
            "data_status": data_status,
        })
    pd.DataFrame(item_miss_rows).to_csv(out_dir / "item_missingness.csv", index=False)

    desc_rows = []
    for name, cols in scale_defs.items():
        alpha = cronbach_alpha(df[cols])
        s = df[name]
        desc_rows.append({
            "scale": name,
            "n_items": len(cols),
            "n_valid": int(s.notna().sum()),
            "pct_missing_scale": round(100.0 * s.isna().mean(), 2),
            "mean": round(float(s.mean()), 3),
            "sd": round(float(s.std(ddof=1)), 3),
            "median": round(float(s.median()), 3),
            "min": round(float(s.min()), 3),
            "max": round(float(s.max()), 3),
            "cronbach_alpha": round(alpha, 3) if not np.isnan(alpha) else np.nan,
            "data_status": data_status,
        })
    desc_rows.append({
        "scale": "AIBC_Composite_12items",
        "n_items": 12,
        "n_valid": int(df["AIBC_raw"].notna().sum()),
        "pct_missing_scale": round(100.0 * df["AIBC_raw"].isna().mean(), 2),
        "mean": round(float(df["AIBC_raw"].mean()), 3),
        "sd": round(float(df["AIBC_raw"].std(ddof=1)), 3),
        "median": round(float(df["AIBC_raw"].median()), 3),
        "min": round(float(df["AIBC_raw"].min()), 3),
        "max": round(float(df["AIBC_raw"].max()), 3),
        "cronbach_alpha": round(cronbach_alpha(df[AI_BEHAV_COLS]), 3),
        "data_status": data_status,
    })
    pd.DataFrame(desc_rows).to_csv(out_dir / "descriptives_reliability.csv", index=False)

    # Benefit-factor diagnostic (6 custom items: BEN_TIME_1..3 vs BEN_CAP_1..3)
    ben_time_cols = [f"BEN_TIME_{i}" for i in range(1, 4)]
    ben_cap_cols = [f"BEN_CAP_{i}" for i in range(1, 4)]
    ben_corr = df[ben_time_cols + ben_cap_cols].corr()
    eigvals_ben = np.sort(np.linalg.eigvalsh(ben_corr.to_numpy(dtype=float)))[::-1]
    within_time = float(np.mean([ben_corr.loc[a, b] for i, a in enumerate(ben_time_cols) for b in ben_time_cols[i + 1:]]))
    within_cap = float(np.mean([ben_corr.loc[a, b] for i, a in enumerate(ben_cap_cols) for b in ben_cap_cols[i + 1:]]))
    cross_ben = float(np.mean([ben_corr.loc[a, b] for a in ben_time_cols for b in ben_cap_cols]))

    # 3. Pre-registered OLS regressions with HC3 robust standard errors
    base_covs = (
        "QWI_Workload_z + NEUR_MiniIPIP_z + JCTRL_Autonomy_z + JINSEC_Insecurity_z "
        "+ HOURS_WK_z + SUPERVISOR + C(OCC_GROUP) + AI_INTENSITY_z "
        "+ AI_MANDATE + AGE_z + C(GENDER) + BlockOrder_B"
    )
    no_neur_covs = base_covs.replace(" + NEUR_MiniIPIP_z", "")
    no_aiint_covs = base_covs.replace(" + AI_INTENSITY_z", "")

    model_specs = [
        ("H1_Primary_BAT12", f"BAT_12_z ~ AIBC_z + {base_covs}", "AIBC_z", "Tier 1 Primary", df),
        ("H2_Robustness_PlusBenefits", f"BAT_12_z ~ AIBC_z + BEN_Total_z + {base_covs}", "AIBC_z", "Tier 1b Robustness", df),
        ("P1_inc_PlusTechnoOverload", f"BAT_12_z ~ AIBC_z + TECH_Overload_z + {base_covs}", "AIBC_z", "Tier 2 Secondary", df),
        ("PHQ8_Secondary_Outcome", f"PHQ_8_z ~ AIBC_z + {base_covs}", "AIBC_z", "Tier 2 Secondary", df),
        ("Mech_IDS_Intensification", f"IDS_WorkIntensification_z ~ AIBC_z + {base_covs}", "AIBC_z", "Tier 2 Convergent (IDS, 5-year stem)", df),
        ("Mech_REQ_Detachment", f"REQ_PsychDetachment_z ~ AIBC_z + {base_covs}", "AIBC_z", "Tier 2 Mechanism", df),
        ("Mech_BC_BoundaryControl", f"BC_BoundaryControl_z ~ AIBC_z + {base_covs}", "AIBC_z", "Tier 2 Mechanism", df),
        ("Joint_IDS_coef_on_BAT12", f"BAT_12_z ~ IDS_WorkIntensification_z + REQ_NonDetachment_z + {base_covs}", "IDS_WorkIntensification_z", "Tier 2 Joint Individual Coef (unadjusted)", df),
        ("Joint_REQNonDet_coef_on_BAT12", f"BAT_12_z ~ IDS_WorkIntensification_z + REQ_NonDetachment_z + {base_covs}", "REQ_NonDetachment_z", "Tier 2 Joint Individual Coef (unadjusted)", df),
        ("Sens_H1_NoNeuroticism", f"BAT_12_z ~ AIBC_z + {no_neur_covs}", "AIBC_z", "Sensitivity", df),
        ("Sens_H2_NoNeuroticism", f"BAT_12_z ~ AIBC_z + BEN_Total_z + {no_neur_covs}", "AIBC_z", "Sensitivity", df),
        ("Sens_H1_NoAIIntensity", f"BAT_12_z ~ AIBC_z + {no_aiint_covs}", "AIBC_z", "Sensitivity", df),
        ("Sens_H1_BAT9", f"BAT_9_z ~ AIBC_z + {base_covs}", "AIBC_z", "Sensitivity", df),
        ("Sens_H1_RetainStraightLiners", f"BAT_12_z ~ AIBC_z + {base_covs}", "AIBC_z", "Sensitivity", df_with_sl),
        ("Exploratory_BlockOrder_MainEffect", f"BAT_12_z ~ AIBC_z + {base_covs}", "BlockOrder_B", "Exploratory Order Check", df),
        ("Exploratory_AIBC_x_BlockOrder", f"BAT_12_z ~ AIBC_z * BlockOrder_B + {base_covs.replace(' + BlockOrder_B', '')}", "AIBC_z:BlockOrder_B", "Exploratory Order Check", df),
    ]

    outcome_units = {
        "BAT_12_z": ("BAT_12", "BAT-12 points"),
        "BAT_9_z": ("BAT_9", "BAT-9 points"),
        "PHQ_8_z": ("PHQ_8", "PHQ-8 points"),
    }

    reg_rows = []
    raw_stats: dict[str, dict[str, float]] = {}
    fitted = {}
    for label, formula, focal, tier, frame in model_specs:
        res = smf.ols(formula=formula, data=frame).fit(cov_type="HC3")
        fitted[label] = res
        beta = float(res.params[focal])
        se = float(res.bse[focal])
        ci_low, ci_high = [float(x) for x in res.conf_int().loc[focal]]
        pval = float(res.pvalues[focal])
        vif = compute_vif(res, focal)

        if focal == "AIBC_z:BlockOrder_B":
            red_f = f"BAT_12_z ~ AIBC_z + {base_covs}"
        elif f"{focal} + " in formula:
            red_f = formula.replace(f"{focal} + ", "")
        else:
            red_f = formula.replace(f" + {focal}", "")
        res_red = smf.ols(formula=red_f, data=frame.loc[res.model.data.row_labels]).fit()
        unique_r2 = float(res.rsquared - res_red.rsquared)

        # Fit raw outcome directly for unstandardized slopes (avoids full-sample vs subset SD mismatch)
        outcome = formula.split("~")[0].strip()
        if outcome in outcome_units and focal == "AIBC_z":
            raw_col, unit = outcome_units[outcome]
            raw_formula = formula.replace(f"{outcome} ~", f"{raw_col} ~", 1)
            res_raw = smf.ols(formula=raw_formula, data=frame.loc[res.model.data.row_labels]).fit(cov_type="HC3")
            b_unstd = float(res_raw.params[focal])
            b_unstd_lo, b_unstd_hi = [float(x) for x in res_raw.conf_int().loc[focal]]
        else:
            unit = ""
            b_unstd = b_unstd_lo = b_unstd_hi = np.nan

        raw_stats[label] = {
            "beta": beta,
            "se": se,
            "ci_low": ci_low,
            "ci_high": ci_high,
            "p": pval,
            "unique_r2": unique_r2,
        }

        reg_rows.append({
            "model": label,
            "tier": tier,
            "focal_predictor": focal,
            "n_analytic": int(res.nobs),
            "beta_std": round(beta, 4),
            "se_hc3": round(se, 4),
            "ci95_low": round(ci_low, 4),
            "ci95_high": round(ci_high, 4),
            "p_hc3": round(pval, 6),
            "p_holm_tier2": np.nan,
            "wald_chi2": np.nan,
            "wald_df": np.nan,
            "b_unstd_outcome_per_1SD_predictor": round(b_unstd, 4) if unit else np.nan,
            "b_unstd_ci95_low": round(b_unstd_lo, 4) if unit else np.nan,
            "b_unstd_ci95_high": round(b_unstd_hi, 4) if unit else np.nan,
            "outcome_unit": unit,
            "r2_total": round(float(res.rsquared), 4),
            "unique_r2_focal": round(unique_r2, 4),
            "vif_focal": round(vif, 3),
            "decision_rule_sesoi_010": "",
            "data_status": data_status,
        })

    # Dedicated row for the 2-df Joint IDS + REQ (reversed) -> BAT-12 Wald test
    res_joint = fitted["Joint_IDS_coef_on_BAT12"]
    wald = res_joint.wald_test("IDS_WorkIntensification_z = 0, REQ_NonDetachment_z = 0", use_f=False, scalar=True)
    joint_p = float(np.asarray(wald.pvalue).ravel()[0])
    joint_stat = float(np.asarray(wald.statistic).ravel()[0])
    red_joint = smf.ols(formula=f"BAT_12_z ~ {base_covs}", data=df.loc[res_joint.model.data.row_labels]).fit()
    joint_unique_r2 = float(res_joint.rsquared - red_joint.rsquared)

    raw_stats["Joint_IDS_REQ_Wald"] = {"p": joint_p, "unique_r2": joint_unique_r2}
    reg_rows.append({
        "model": "Joint_IDS_REQ_Wald",
        "tier": "Tier 2 Joint Omnibus (Holm-adjusted)",
        "focal_predictor": "IDS_WorkIntensification_z + REQ_NonDetachment_z (2-df Wald)",
        "n_analytic": int(res_joint.nobs),
        "beta_std": np.nan,
        "se_hc3": np.nan,
        "ci95_low": np.nan,
        "ci95_high": np.nan,
        "p_hc3": round(joint_p, 6),
        "p_holm_tier2": np.nan,
        "wald_chi2": round(joint_stat, 4),
        "wald_df": 2,
        "b_unstd_outcome_per_1SD_predictor": np.nan,
        "b_unstd_ci95_low": np.nan,
        "b_unstd_ci95_high": np.nan,
        "outcome_unit": "",
        "r2_total": round(float(res_joint.rsquared), 4),
        "unique_r2_focal": round(joint_unique_r2, 4),
        "vif_focal": np.nan,
        "decision_rule_sesoi_010": "Secondary omnibus (no beta SESOI verdict)",
        "data_status": data_status,
    })

    reg_df = pd.DataFrame(reg_rows).set_index("model")

    # Tier 2 Holm-Bonferroni (6 tests) using FULL-PRECISION unrounded p-values.
    # Individual coefficients in the joint model are NOT Holm-adjusted.
    tier2_family = {
        "P1_inc_PlusTechnoOverload": raw_stats["P1_inc_PlusTechnoOverload"]["p"],
        "PHQ8_Secondary_Outcome": raw_stats["PHQ8_Secondary_Outcome"]["p"],
        "Mech_IDS_Intensification": raw_stats["Mech_IDS_Intensification"]["p"],
        "Mech_REQ_Detachment": raw_stats["Mech_REQ_Detachment"]["p"],
        "Mech_BC_BoundaryControl": raw_stats["Mech_BC_BoundaryControl"]["p"],
        "Joint_IDS_REQ_Wald": raw_stats["Joint_IDS_REQ_Wald"]["p"],
    }
    holm_vals = holm_adjust(list(tier2_family.values()))
    holm_map = dict(zip(tier2_family.keys(), holm_vals))
    for k, v in holm_map.items():
        assert v >= tier2_family[k] - 1e-12, f"Holm invariant violated on {k}: {v} < {tier2_family[k]}"
        reg_df.loc[k, "p_holm_tier2"] = round(v, 6)

    # Full-precision H1, H2, and P1-inc SESOI verdicts (beta >= 0.10)
    h1_s = raw_stats["H1_Primary_BAT12"]
    h1_verdict = three_way_verdict(h1_s["beta"], h1_s["ci_low"], h1_s["ci_high"])
    h2_s = raw_stats["H2_Robustness_PlusBenefits"]
    if h1_verdict in ("Supported", "Inconclusive"):
        h2_verdict = three_way_verdict(h2_s["beta"], h2_s["ci_low"], h2_s["ci_high"])
    else:
        h2_verdict = "Not evaluated (H1 not supported)"
    p1_s = raw_stats["P1_inc_PlusTechnoOverload"]
    p1_beta_verdict = three_way_verdict(p1_s["beta"], p1_s["ci_low"], p1_s["ci_high"])

    reg_df.loc["H1_Primary_BAT12", "decision_rule_sesoi_010"] = h1_verdict
    reg_df.loc["H2_Robustness_PlusBenefits", "decision_rule_sesoi_010"] = h2_verdict
    reg_df.loc["P1_inc_PlusTechnoOverload", "decision_rule_sesoi_010"] = f"Secondary beta check: {p1_beta_verdict}"
    for m in reg_df.index:
        if reg_df.loc[m, "decision_rule_sesoi_010"] == "":
            reg_df.loc[m, "decision_rule_sesoi_010"] = "Secondary/Sensitivity (no SESOI verdict)"

    res_h2 = fitted["H2_Robustness_PlusBenefits"]
    ben_beta = float(res_h2.params["BEN_Total_z"])
    ben_ci_low, ben_ci_high = [float(x) for x in res_h2.conf_int().loc["BEN_Total_z"]]

    # H2/H1 attenuation ratio on common complete-case rows, raw BAT-12 outcome,
    # gated on the UNROUNDED common-row r1u 95% HC3 CI excluding 0.
    res_h1 = fitted["H1_Primary_BAT12"]
    common_idx = res_h1.model.data.row_labels.intersection(res_h2.model.data.row_labels)
    dfc = df.loc[common_idx]
    f_h1_u = f"BAT_12 ~ AIBC_z + {base_covs}"
    f_h2_u = f"BAT_12 ~ AIBC_z + BEN_Total_z + {base_covs}"
    r1u = smf.ols(f_h1_u, data=dfc).fit(cov_type="HC3")
    r2u = smf.ols(f_h2_u, data=dfc).fit(cov_type="HC3")
    b1_obs = float(r1u.params["AIBC_z"])
    b1_ci_low, b1_ci_high = [float(x) for x in r1u.conf_int().loc["AIBC_z"]]
    b2_obs = float(r2u.params["AIBC_z"])
    ratio_allowed = (b1_obs > 0.0) and (b1_ci_low > 0.0)
    ratio_obs = b2_obs / b1_obs if ratio_allowed else np.nan

    X1 = np.asarray(r1u.model.exog, dtype=float); y1 = np.asarray(r1u.model.endog, dtype=float)
    X2 = np.asarray(r2u.model.exog, dtype=float); y2 = np.asarray(r2u.model.endog, dtype=float)
    i1 = r1u.model.exog_names.index("AIBC_z"); i2 = r2u.model.exog_names.index("AIBC_z")
    rng_boot = np.random.default_rng(BOOTSTRAP_SEED)
    ratios = []
    n_boot = len(y1)
    n_skipped = 0
    for _ in range(BOOTSTRAP_N):
        idx = rng_boot.integers(0, n_boot, size=n_boot)
        b1 = np.linalg.lstsq(X1[idx], y1[idx], rcond=None)[0][i1]
        b2 = np.linalg.lstsq(X2[idx], y2[idx], rcond=None)[0][i2]
        if b1 <= 0:
            n_skipped += 1
            continue
        ratios.append(float(b2 / b1))
    if ratio_allowed and len(ratios) > 0:
        ratio_ci_low, ratio_ci_high = [float(x) for x in np.percentile(ratios, [2.5, 97.5])]
    else:
        ratio_ci_low = ratio_ci_high = np.nan

    # P1-inc unique R-squared CI derived from the SIGNED semipartial r bootstrap [L, U]
    # so intervals spanning 0 yield lower bound 0.0 instead of upwardly biased positive bounds.
    res_p1 = fitted["P1_inc_PlusTechnoOverload"]
    Xp = np.asarray(res_p1.model.exog, dtype=float); yp = np.asarray(res_p1.model.endog, dtype=float)
    names_p = res_p1.model.exog_names
    ip = names_p.index("AIBC_z")
    keep_red = [j for j in range(Xp.shape[1]) if j != ip]
    rng_p = np.random.default_rng(BOOTSTRAP_SEED + 1)
    ssp_boot = []
    for _ in range(BOOTSTRAP_N):
        idx = rng_p.integers(0, len(yp), size=len(yp))
        Xb, yb = Xp[idx], yp[idx]
        bf = np.linalg.lstsq(Xb, yb, rcond=None)[0]
        br = np.linalg.lstsq(Xb[:, keep_red], yb, rcond=None)[0]
        sst = float(((yb - yb.mean()) ** 2).sum())
        ssf = float(((yb - Xb @ bf) ** 2).sum())
        ssr = float(((yb - Xb[:, keep_red] @ br) ** 2).sum())
        ur2 = max(0.0, (ssr - ssf) / sst)
        ssp_boot.append(float(np.sign(bf[ip]) * np.sqrt(ur2)))

    p1_ur2 = p1_s["unique_r2"]
    p1_ssp = float(np.sign(p1_s["beta"]) * np.sqrt(max(p1_ur2, 0.0)))
    p1_ssp_lo, p1_ssp_hi = [float(x) for x in np.percentile(ssp_boot, [2.5, 97.5])]
    if p1_ssp_lo <= 0.0 <= p1_ssp_hi:
        p1_ur2_lo = 0.0
        p1_ur2_hi = max(p1_ssp_lo ** 2, p1_ssp_hi ** 2)
    else:
        p1_ur2_lo = min(p1_ssp_lo ** 2, p1_ssp_hi ** 2)
        p1_ur2_hi = max(p1_ssp_lo ** 2, p1_ssp_hi ** 2)

    if p1_ssp_lo > 0.0 and p1_ur2_lo >= SESOI_UNIQUE_R2:
        p1_ur2_note = "signed semipartial r > 0 and derived unique R2 CI lower bound >= .02"
    elif p1_ssp_hi < 0.0:
        p1_ur2_note = "signed semipartial r < 0 (opposite direction to prediction)"
    elif p1_ur2_hi < SESOI_UNIQUE_R2:
        p1_ur2_note = "derived unique R2 CI upper bound < .02"
    else:
        p1_ur2_note = "derived unique R2 CI overlaps .02"

    # Multiple imputation sensitivity (H1 scope; M = 20, Rubin's rules)
    cov_check_cols = [
        "BAT_12", "QWI_Workload", "NEUR_MiniIPIP", "JCTRL_Autonomy", "JINSEC_Insecurity",
        "HOURS_WK", "SUPERVISOR", "OCC_GROUP", "AI_INTENSITY", "AI_MANDATE", "AGE", "GENDER", "BlockOrder",
    ]
    miss_any = df[cov_check_cols].isna().any(axis=1)
    cov_miss_prop = float(miss_any.mean())
    mi_rows = []
    if cov_miss_prop > MI_TRIGGER_PROP:
        pooled = run_multiple_imputation(df, base_covs, "MI_H1_triggered")
        mi_rows.append(pooled)
        mi_status = f"Triggered: {100 * cov_miss_prop:.2f}% of analytic rows have H1 covariate/outcome missingness (> 2%)."
    else:
        mi_status = f"Not triggered: {100 * cov_miss_prop:.2f}% of analytic rows have H1 covariate/outcome missingness (<= 2%)."

    # Forced MI pipeline verification runs ONLY in synthetic mode (NEVER in main mode).
    # Injects missingness into continuous (HOURS_WK, QWI) AND nominal (OCC_GROUP) covariates.
    if mode == "synthetic":
        df_forced = df.copy()
        rng_mi = np.random.default_rng(MI_SEED)
        idx_m1 = rng_mi.choice(df_forced.index, size=max(1, int(round(0.05 * len(df_forced)))), replace=False)
        df_forced.loc[idx_m1, ["HOURS_WK", "HOURS_WK_z"]] = np.nan
        idx_m2 = rng_mi.choice(df_forced.index, size=max(1, int(round(0.03 * len(df_forced)))), replace=False)
        df_forced.loc[idx_m2, ["QWI_Workload", "QWI_Workload_z"]] = np.nan
        idx_m3 = rng_mi.choice(df_forced.index, size=max(1, int(round(0.04 * len(df_forced)))), replace=False)
        df_forced.loc[idx_m3, "OCC_GROUP"] = np.nan
        forced = run_multiple_imputation(df_forced, base_covs, "MI_H1_forced_synthetic_check_cont_and_categorical")
        mi_rows.append(forced)

    mi_df = pd.DataFrame(mi_rows) if mi_rows else pd.DataFrame(columns=["label", "estimate", "se", "ci_low", "ci_high", "df", "within_var", "between_var", "m"])
    mi_df["data_status"] = data_status
    mi_df.to_csv(out_dir / "mi_sensitivity.csv", index=False)

    r_aibc_ben = float(df["AIBC_z"].corr(df["BEN_Total_z"]))
    r_aibc_tech = float(df["AIBC_z"].corr(df["TECH_Overload_z"]))
    r_aibc_bat = float(df["AIBC_z"].corr(df["BAT_12_z"]))
    r_aibc_agents = float(df["AIBC_z"].corr(df["CONCURRENT_AGENTS_z"]))

    reg_df.reset_index().to_csv(out_dir / "regression_results.csv", index=False)

    # 4. Write markdown summary
    def fmt_ratio() -> str:
        if not ratio_allowed:
            return "not reported (common-row H1 unstandardized 95% CI does not exclude 0)"
        return (
            f"**{ratio_obs:.3f}**, 2,000-resample percentile bootstrap 95% CI = **[{ratio_ci_low:.3f}, {ratio_ci_high:.3f}]** "
            f"(descriptive only; unstandardized common-row slopes; {n_skipped} of {BOOTSTRAP_N} draws skipped because b1 <= 0)"
        )

    def row_line(m: str, name: str) -> str:
        r = reg_df.loc[m]
        extra = ""
        if not pd.isna(r["p_holm_tier2"]):
            extra = f", Holm-adjusted p = {r['p_holm_tier2']:.4f}"
        unstd = ""
        if isinstance(r["outcome_unit"], str) and r["outcome_unit"]:
            unstd = (
                f", unstandardized = {r['b_unstd_outcome_per_1SD_predictor']:.3f} {r['outcome_unit']} per 1 SD "
                f"[{r['b_unstd_ci95_low']:.3f}, {r['b_unstd_ci95_high']:.3f}]"
            )
        return (
            f"- **{name}:** standardized beta = **{r['beta_std']:.3f}**, 95% HC3 CI = **[{r['ci95_low']:.3f}, {r['ci95_high']:.3f}]**, "
            f"p = {r['p_hc3']:.4f}{extra}, unique R-squared = {r['unique_r2_focal']:.3f}, VIF = {r['vif_focal']:.2f}, N = {int(r['n_analytic'])}{unstd}."
        )

    mi_lines = "\n".join(
        f"- {r['label']}: pooled H1 beta = {r['estimate']:.3f}, SE = {r['se']:.3f}, 95% CI = [{r['ci_low']:.3f}, {r['ci_high']:.3f}] (M = {int(r['m'])}, Rubin's rules)."
        for r in mi_rows
    ) if mi_rows else "- No MI run required (missingness <= 2% in main mode)."

    banner = (
        "**WARNING: SIMULATED DATA (PRE-REGISTRATION PIPELINE TEST).**\n"
        "All numbers below were generated from 100% synthetic data to verify the pre-registered cleaning, psychometric, and OLS-HC3 regression pipeline prior to IRB approval and data collection. No human participant data are included."
        if mode == "synthetic"
        else "**MAIN STUDY ANALYSIS OUTPUT (REAL PARTICIPANT DATA).**"
    )
    run_tag = "Simulated" if mode == "synthetic" else "Main Study"

    summary_md = f"""# Analysis Pipeline Summary (v23 - Lean Validated Core | Mode: {mode})

{banner}

Primary predictor: **AI Intensification and Boundary-Erosion Composite (AIBC)**.

## 1. Exclusion Flow ({run_tag})
- Raw Qualtrics rows (including preview/test rows): **{n_start}**
- Final analytic sample: **N = {len(df)}** (median completion time: {median_dur / 60.0:.1f} min)
- Speeder cutoff: fixed **{speed_cutoff:.1f} s** ({ph}); not recomputed from the main sample.
- Full breakdown saved to `exclusion_flow.csv`; item-level missingness saved to `item_missingness.csv`.
- Matrix export tag reconciliation applied: {renamed_cols if renamed_cols else "none needed"}.

## 2. Primary and Secondary Regression Results (OLS with HC3 Robust SEs, {run_tag})
{row_line("H1_Primary_BAT12", "H1 (Primary, BAT-12 ~ AIBC + primary adjustment set)")} Three-way rule (SESOI = .10): **{h1_verdict}**.
{row_line("H2_Robustness_PlusBenefits", "H2 (Persistence after + Perceived AI Productivity Benefits)")} Three-way rule (SESOI = .10): **{h2_verdict}**.
  - **H2/H1 attenuation ratio (descriptive):** {fmt_ratio()}.
  - Perceived productivity benefits coefficient in H2: beta = {ben_beta:.3f}, 95% HC3 CI = [{ben_ci_low:.3f}, {ben_ci_high:.3f}].
  - Custom benefit-items structure diagnostic (6 items): mean within-TimeSaved r = {within_time:.3f}, within-NewCap r = {within_cap:.3f}, cross-subscale r = {cross_ben:.3f}; top 2 PCA eigenvalues = {eigvals_ben[0]:.2f}, {eigvals_ben[1]:.2f}.
  - Zero-order correlations: r(AIBC, BAT-12) = {r_aibc_bat:.3f}; r(AIBC, Benefits) = {r_aibc_ben:.3f}; r(AIBC, Techno-Overload) = {r_aibc_tech:.3f}; r(AIBC, concurrent agents count) = {r_aibc_agents:.3f} (descriptive only).
{row_line("P1_inc_PlusTechnoOverload", "P1-inc (Secondary, + Techno-Overload)")} Secondary beta check vs .10: **{p1_beta_verdict}**.
  - P1-inc unique R-squared = {p1_ur2:.4f}, signed-semipartial derived 95% CI = [{p1_ur2_lo:.4f}, {p1_ur2_hi:.4f}] (SESOI = .02; {p1_ur2_note}); signed semipartial r = {p1_ssp:.3f} [{p1_ssp_lo:.3f}, {p1_ssp_hi:.3f}].
{row_line("PHQ8_Secondary_Outcome", "PHQ-8 (Secondary Outcome)")}
{row_line("Mech_IDS_Intensification", "AIBC -> IDS Work Intensification (general 5-year convergent correlate)")}
{row_line("Mech_REQ_Detachment", "AIBC -> REQ Psychological Detachment")}
{row_line("Mech_BC_BoundaryControl", "AIBC -> Kossek Boundary Control")}
- **Joint IDS + REQ (reversed) -> BAT-12 (Omnibus 2-df Wald test):** chi-square(2) = {joint_stat:.2f}, p = {joint_p:.4f}, Holm-adjusted p = {holm_map['Joint_IDS_REQ_Wald']:.4f}, joint unique R-squared = {joint_unique_r2:.3f}.
{row_line("Joint_IDS_coef_on_BAT12", "  Joint model individual coef (unadjusted): IDS")}
{row_line("Joint_REQNonDet_coef_on_BAT12", "  Joint model individual coef (unadjusted): REQ reversed (non-detachment)")}
{row_line("Sens_H1_NoNeuroticism", "Sensitivity: H1 without Neuroticism")}
{row_line("Sens_H2_NoNeuroticism", "Sensitivity: H2 without Neuroticism")}
{row_line("Sens_H1_NoAIIntensity", "Sensitivity: H1 without AI use intensity")}
{row_line("Sens_H1_BAT9", "Sensitivity: Study-specific BAT-9 (excludes Cognitive Impairment items)")}
{row_line("Sens_H1_RetainStraightLiners", "Sensitivity: H1 retaining zero-variance BAT-12/AI straight-liners")}
{row_line("Exploratory_BlockOrder_MainEffect", "Exploratory order check: BlockOrder_B main effect in H1")}
{row_line("Exploratory_AIBC_x_BlockOrder", "Exploratory order check: AIBC x BlockOrder_B interaction")}

Tier 2 family for Holm-Bonferroni (6 tests): P1-inc, PHQ-8, AIBC -> IDS, AIBC -> REQ, AIBC -> Boundary Control, and the dedicated 2-df joint IDS + REQ-reversed -> BAT-12 Wald test (`Joint_IDS_REQ_Wald`).

## 3. Multiple Imputation Sensitivity (H1 Scope, 20 Imputations, Rubin's Rules)
- {mi_status}
{mi_lines}

## 4. Outputs Generated
- `exclusion_flow.csv`
- `item_missingness.csv`
- `descriptives_reliability.csv`
- `regression_results.csv`
- `mi_sensitivity.csv`
- `fig1_h1_h2_coefficients.png`
- `fig2_intensification_detachment_burnout.png`
"""
    (out_dir / "analysis_summary.md").write_text(summary_md, encoding="utf-8")

    # 5. Publication-grade charts (300 DPI, NaN-safe)
    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.grid": True,
        "grid.alpha": 0.25,
        "grid.linestyle": "--",
    })

    plot_models = [
        ("H1_Primary_BAT12", "H1: Primary (BAT-12)"),
        ("H2_Robustness_PlusBenefits", "H2: + AI Productivity Benefits"),
        ("P1_inc_PlusTechnoOverload", "P1-inc: + Techno-Overload"),
        ("PHQ8_Secondary_Outcome", "Secondary: PHQ-8 Depression"),
        ("Sens_H1_NoNeuroticism", "Sensitivity: No Neuroticism"),
        ("Sens_H1_BAT9", "Sensitivity: BAT-9 (No Cog.)"),
    ]
    fig, ax = plt.subplots(figsize=(8.6, 5.2), dpi=300)
    y_pos = np.arange(len(plot_models))[::-1]
    colors = ["#1f4e79", "#2b7bba", "#4c8c4a", "#7b52ab", "#888888", "#888888"]

    ax.axvspan(-SESOI_BETA, SESOI_BETA, color="#f2d7d5", alpha=0.55, label="SESOI Band [-0.10, +0.10]")
    ax.axvline(0.0, color="#333333", linewidth=1.0, linestyle="-")
    ax.axvline(SESOI_BETA, color="#b03a2e", linewidth=1.0, linestyle=":")

    max_hi = 0.0
    for (m_key, _), y, col in zip(plot_models, y_pos, colors):
        row = reg_df.loc[m_key]
        b, lo, hi = row["beta_std"], row["ci95_low"], row["ci95_high"]
        max_hi = max(max_hi, hi)
        ax.errorbar(b, y, xerr=[[b - lo], [hi - b]], fmt="o", color=col, ecolor=col, elinewidth=2.0, capsize=4, markersize=7)
        ax.text(hi + 0.015, y, f"{b:.2f} [{lo:.2f}, {hi:.2f}]", va="center", fontsize=8.8, color="#222222")

    ax.set_yticks(y_pos)
    ax.set_yticklabels([lbl for _, lbl in plot_models], fontsize=9.5)
    ax.set_xlabel("Standardized Regression Coefficient (Beta) with 95% HC3 Confidence Interval", fontsize=9.5)
    ax.set_xlim(-0.16, max(0.78, max_hi + 0.2))
    fig.suptitle(
        "Adjusted Association of the AIBC (AI Intensification and Boundary-Erosion Composite) with Burnout",
        fontsize=10.4, fontweight="bold", y=0.975,
    )
    if mode == "synthetic":
        fig.text(0.5, 0.915, "SIMULATED DATA - PRE-REGISTRATION PIPELINE TEST (NOT REAL PARTICIPANT DATA)",
                 ha="center", fontsize=9.2, fontweight="bold", color="#b03a2e")
    ax.legend(loc="lower left", frameon=True, fontsize=8.3, framealpha=0.92)
    ratio_txt = f"H2/H1 ratio = {ratio_obs:.2f} (95% boot CI [{ratio_ci_low:.2f}, {ratio_ci_high:.2f}])" if ratio_allowed else "H2/H1 ratio not reported (H1 condition not met)"
    fig.text(0.01, 0.01, f"{run_tag} analytic N = {len(df)} | OLS with HC3 SEs | {ratio_txt}", fontsize=8.0, color="#555555")
    fig.tight_layout(rect=[0, 0.04, 1, 0.89])
    fig.savefig(out_dir / "fig1_h1_h2_coefficients.png", dpi=300)
    plt.close(fig)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 5.0), dpi=300)
    ben_valid = df.dropna(subset=["BEN_Total", "AIBC_z", "BAT_12"])
    med_ben = ben_valid["BEN_Total"].median()
    high_ben = ben_valid["BEN_Total"] >= med_ben
    for mask, lbl, col in [
        (~high_ben, "Lower AI Benefits (< median)", "#5d6d7e"),
        (high_ben, "Higher AI Benefits (>= median)", "#1f618d"),
    ]:
        sub = ben_valid.loc[mask]
        if len(sub) >= 2:
            ax1.scatter(sub["AIBC_z"], sub["BAT_12"], alpha=0.48, s=26, color=col, label=lbl, edgecolors="none")
            xs = np.linspace(sub["AIBC_z"].min(), sub["AIBC_z"].max(), 80)
            slope, intercept = np.polyfit(sub["AIBC_z"], sub["BAT_12"], 1)
            ax1.plot(xs, intercept + slope * xs, color=col, linewidth=2.2)
    ax1.set_xlabel("AI Intensification and Boundary-Erosion Composite (AIBC, z-score)", fontsize=9.5)
    ax1.set_ylabel("Burnout (BAT-12 Mean, 1-5 Scale)", fontsize=9.5)
    ax1.set_title("A. AIBC vs. Burnout by AI Benefit Level", fontsize=10.5, fontweight="bold")
    ax1.legend(loc="upper left", frameon=True, fontsize=8.3)

    for col_name, lbl, col in [
        ("IDS_WorkIntensification_z", "Work Intensification (IDS, 5-year stem, z)", "#c0392b"),
        ("REQ_PsychDetachment_z", "Psychological Detachment (REQ, z)", "#1e8449"),
    ]:
        sub2 = df.dropna(subset=[col_name, "BAT_12"])
        if len(sub2) >= 2:
            ax2.scatter(sub2[col_name], sub2["BAT_12"], alpha=0.32, s=22, color=col, edgecolors="none")
            xs = np.linspace(sub2[col_name].min(), sub2[col_name].max(), 80)
            slope, intercept = np.polyfit(sub2[col_name], sub2["BAT_12"], 1)
            r_val = sub2[col_name].corr(sub2["BAT_12"])
            ax2.plot(xs, intercept + slope * xs, color=col, linewidth=2.4, label=f"{lbl} (r = {r_val:.2f})")
    ax2.set_xlabel("Validated Correlate Score (z-score)", fontsize=9.5)
    ax2.set_ylabel("Burnout (BAT-12 Mean, 1-5 Scale)", fontsize=9.5)
    ax2.set_title("B. Validated Correlates vs. Burnout", fontsize=10.5, fontweight="bold")
    ax2.legend(loc="upper left", frameon=True, fontsize=8.3)

    if mode == "synthetic":
        fig.suptitle("SIMULATED DATA - PRE-REGISTRATION PIPELINE TEST (NOT REAL PARTICIPANT DATA)",
                     fontsize=10.0, fontweight="bold", color="#b03a2e", y=0.97)
    else:
        fig.suptitle("AI Work Paradox Study (v23) - Main Study Visualizations",
                     fontsize=10.0, fontweight="bold", color="#1f4e79", y=0.97)
    fig.text(0.01, 0.01, f"{run_tag} analytic N = {len(df)}", fontsize=8.0, color="#555555")
    fig.tight_layout(rect=[0, 0.03, 1, 0.92])
    fig.savefig(out_dir / "fig2_intensification_detachment_burnout.png", dpi=300)
    plt.close(fig)

    ratio_print = f"{ratio_obs:.3f}" if ratio_allowed else "not reported"
    print(
        f"Analysis complete (mode={mode}). Analytic N = {len(df)}. "
        f"H1 beta = {h1_s['beta']:.3f} [{h1_s['ci_low']:.3f}, {h1_s['ci_high']:.3f}] ({h1_verdict}), "
        f"H2 beta = {h2_s['beta']:.3f} ({h2_verdict}), H2/H1 ratio = {ratio_print}."
    )


if __name__ == "__main__":
    main()
