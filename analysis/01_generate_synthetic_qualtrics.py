#!/usr/bin/env python3
"""
01_generate_synthetic_qualtrics.py

SIMULATED DATA (PRE-REGISTRATION PIPELINE TEST)
Generates:
1. data/synthetic_qualtrics_export.csv: realistic 3-row-header Qualtrics numeric
   CSV export (328 simulated rows, including 3 injected Preview/Test rows,
   yielding ~269 valid analytic rows after pre-registered exclusions).
2. data/preview_known_answer_test.csv: 4 known-answer preview rows, Qualtrics Preview
   export (Status = 1) covering PHQ-8 totals 0 and 24, all 4 PHQ levels (0-3),
   both binary values (0/1), numeric occupation/gender codes, both BlockOrders,
   and a refused-consent/ineligible row for --mode preview verification.

WARNING: Every observation in these generated CSVs is 100% synthetic. Never
treat or present these files as human participant data.
"""

from __future__ import annotations

import json
from pathlib import Path
import numpy as np
import pandas as pd

SEED = 20261226
N_RAW = 325

DATA_DIR = Path(__file__).resolve().parent / "data"
OUT_PATH = DATA_DIR / "synthetic_qualtrics_export.csv"
PREVIEW_OUT_PATH = DATA_DIR / "preview_known_answer_test.csv"


def likert_from_latent(
    rng: np.random.Generator,
    latent: np.ndarray,
    n_items: int,
    low: int = 1,
    high: int = 5,
    loading: float = 0.78,
    mean_shift: float = 0.0,
) -> np.ndarray:
    """Generate integer Likert items from a standardized latent factor."""
    n = len(latent)
    noise_sd = np.sqrt(max(1e-6, 1.0 - loading**2))
    out = np.zeros((n, n_items), dtype=float)
    center = (low + high) / 2.0
    scale = (high - low) / 4.0
    for j in range(n_items):
        item_bias = rng.normal(0.0, 0.15)
        cont = center + mean_shift + scale * (loading * latent + noise_sd * rng.normal(0.0, 1.0, n) + item_bias)
        out[:, j] = np.clip(np.rint(cont), low, high)
    return out


def wrap_qualtrics_headers(df: pd.DataFrame) -> pd.DataFrame:
    q_text = {}
    import_ids = {}
    for idx, col in enumerate(df.columns, start=1):
        if col == "SIMULATED_FLAG":
            q_text[col] = "SIMULATED DATA (PRE-REGISTRATION PIPELINE TEST) - NOT REAL PARTICIPANT DATA"
        elif col == "Duration (in seconds)":
            q_text[col] = "Duration (in seconds)"
        else:
            q_text[col] = f"[SIMULATED v23] {col}"
        import_ids[col] = json.dumps({"ImportId": f"QID{idx}_{col}"})
    header_df = pd.DataFrame([q_text, import_ids], columns=df.columns)
    return pd.concat([header_df, df], ignore_index=True)


def main() -> None:
    rng = np.random.default_rng(SEED)

    # Correlated latent drivers for N_RAW respondents
    # Order: [QWI, NEUR, JCTRL, JINSEC, BEN_TIME, BEN_CAP, TR_INT, TR_EXT, PA, OH, TECH]
    dim = 11
    corr = np.eye(dim)
    pairs = [
        (0, 1, 0.18),   # QWI - NEUR
        (0, 3, 0.15),   # QWI - JINSEC
        (0, 6, 0.30),   # QWI - TR_INT
        (0, 7, 0.38),   # QWI - TR_EXT
        (0, 8, 0.25),   # QWI - PA
        (0, 9, 0.24),   # QWI - OH
        (0, 10, 0.45),  # QWI - TECH
        (1, 3, 0.28),   # NEUR - JINSEC
        (1, 6, 0.18),   # NEUR - TR_INT
        (1, 9, 0.16),   # NEUR - OH
        (1, 10, 0.22),  # NEUR - TECH
        (2, 3, -0.25),  # JCTRL - JINSEC
        (2, 4, 0.22),   # JCTRL - BEN_TIME
        (2, 5, 0.24),   # JCTRL - BEN_CAP
        (4, 5, 0.62),   # BEN_TIME - BEN_CAP
        (4, 6, 0.34),   # BEN_TIME - TR_INT
        (4, 8, 0.30),   # BEN_TIME - PA
        (4, 9, 0.25),   # BEN_TIME - OH
        (5, 6, 0.36),   # BEN_CAP - TR_INT
        (5, 8, 0.35),   # BEN_CAP - PA
        (5, 9, 0.28),   # BEN_CAP - OH
        (6, 7, 0.56),   # TR_INT - TR_EXT
        (6, 8, 0.54),   # TR_INT - PA
        (6, 9, 0.52),   # TR_INT - OH
        (7, 8, 0.48),   # TR_EXT - PA
        (7, 9, 0.44),   # TR_EXT - OH
        (8, 9, 0.58),   # PA - OH
        (6, 10, 0.44),  # TR_INT - TECH
        (7, 10, 0.48),  # TR_EXT - TECH
        (8, 10, 0.46),  # PA - TECH
        (9, 10, 0.42),  # OH - TECH
    ]
    for i, j, r in pairs:
        corr[i, j] = r
        corr[j, i] = r

    eigvals, eigvecs = np.linalg.eigh(corr)
    eigvals = np.maximum(eigvals, 0.05)
    corr_pd = eigvecs @ np.diag(eigvals) @ eigvecs.T
    d = np.sqrt(np.diag(corr_pd))
    corr_pd = corr_pd / np.outer(d, d)

    lat = rng.multivariate_normal(np.zeros(dim), corr_pd, size=N_RAW)
    qwi_l, neur_l, jctrl_l, jinsec_l, btime_l, bcap_l, tr_int_l, tr_ext_l, pa_l, oh_l, tech_l = lat.T

    aibc_l = (0.5 * (tr_int_l + tr_ext_l) + pa_l + oh_l) / 3.0
    aibc_l = (aibc_l - aibc_l.mean()) / aibc_l.std()
    ben_l = 0.5 * (btime_l + bcap_l)
    ben_l = (ben_l - ben_l.mean()) / ben_l.std()

    ids_l = 0.52 * aibc_l + 0.38 * qwi_l + 0.12 * tech_l + rng.normal(0, 0.65, N_RAW)
    ids_l = (ids_l - ids_l.mean()) / ids_l.std()

    req_l = -0.48 * oh_l - 0.22 * aibc_l - 0.18 * qwi_l + 0.18 * jctrl_l + rng.normal(0, 0.68, N_RAW)
    req_l = (req_l - req_l.mean()) / req_l.std()

    bc_l = -0.40 * oh_l - 0.20 * tr_ext_l + 0.32 * jctrl_l + rng.normal(0, 0.72, N_RAW)
    bc_l = (bc_l - bc_l.mean()) / bc_l.std()

    # Context & demographics (numeric Qualtrics codes 1..K, matching numeric CSV export)
    hours_wk = np.clip(np.rint(44.5 + 4.5 * qwi_l + 2.5 * aibc_l + rng.normal(0, 5.0, N_RAW)), 30, 75).astype(int)
    supervisor = rng.binomial(1, 0.38, N_RAW)
    occ_group = rng.choice([1, 2, 3, 4, 5], size=N_RAW, p=[0.30, 0.24, 0.20, 0.14, 0.12])
    ai_intensity = np.clip(np.rint(3.6 + 0.7 * ben_l + 0.5 * pa_l + rng.normal(0, 0.7, N_RAW)), 1, 5).astype(int)
    concurrent_agents = np.clip(np.rint(2.2 + 1.3 * pa_l + rng.normal(0, 0.9, N_RAW)), 1, 8).astype(int)
    ai_mandate = rng.binomial(1, 0.32, N_RAW)
    age = np.clip(np.rint(rng.normal(37.5, 9.2, N_RAW)), 22, 66).astype(int)
    gender = rng.choice([1, 2, 3], size=N_RAW, p=[0.46, 0.51, 0.03])
    income = rng.choice([2, 3, 4, 5], size=N_RAW, p=[0.18, 0.27, 0.33, 0.22])
    remote = rng.choice([1, 2, 3], size=N_RAW, p=[0.42, 0.43, 0.15])
    block_order = rng.choice(["OrderA_AI_First", "OrderB_Outcomes_First"], size=N_RAW, p=[0.5, 0.5])

    bat_l = (
        0.31 * aibc_l
        + 0.27 * qwi_l
        + 0.30 * neur_l
        - 0.14 * jctrl_l
        + 0.16 * jinsec_l
        + 0.14 * tech_l
        - 0.06 * ben_l
        + 0.08 * ((hours_wk - hours_wk.mean()) / hours_wk.std())
        + rng.normal(0, 0.62, N_RAW)
    )
    bat_l = (bat_l - bat_l.mean()) / bat_l.std()

    phq_l = (
        0.21 * aibc_l
        + 0.15 * qwi_l
        + 0.42 * neur_l
        - 0.10 * jctrl_l
        + 0.16 * jinsec_l
        - 0.04 * ben_l
        + rng.normal(0, 0.68, N_RAW)
    )
    phq_l = (phq_l - phq_l.mean()) / phq_l.std()

    ben_time = likert_from_latent(rng, btime_l, 3, 1, 5, loading=0.80, mean_shift=0.75)
    ben_cap = likert_from_latent(rng, bcap_l, 3, 1, 5, loading=0.79, mean_shift=0.65)
    tr_int = likert_from_latent(rng, tr_int_l, 2, 1, 5, loading=0.82, mean_shift=0.35)
    tr_ext = likert_from_latent(rng, tr_ext_l, 2, 1, 5, loading=0.81, mean_shift=0.10)
    pa = likert_from_latent(rng, pa_l, 4, 1, 5, loading=0.80, mean_shift=0.15)
    oh = likert_from_latent(rng, oh_l, 4, 1, 5, loading=0.81, mean_shift=-0.10)
    ids = likert_from_latent(rng, ids_l, 5, 1, 5, loading=0.80, mean_shift=0.25)
    req = likert_from_latent(rng, req_l, 4, 1, 5, loading=0.83, mean_shift=-0.05)
    bc = likert_from_latent(rng, bc_l, 3, 1, 5, loading=0.80, mean_shift=0.05)
    bat = likert_from_latent(rng, bat_l, 12, 1, 5, loading=0.77, mean_shift=-0.15)
    phq = likert_from_latent(rng, phq_l, 8, 0, 3, loading=0.76, mean_shift=-0.45)
    qwi = likert_from_latent(rng, qwi_l, 5, 1, 5, loading=0.80, mean_shift=0.20)
    tech = likert_from_latent(rng, tech_l, 5, 1, 5, loading=0.81, mean_shift=-0.10)
    neur = likert_from_latent(rng, neur_l, 4, 1, 5, loading=0.78, mean_shift=-0.10)
    neur[:, 1] = 6.0 - neur[:, 1]
    neur[:, 3] = 6.0 - neur[:, 3]
    jctrl = likert_from_latent(rng, jctrl_l, 3, 1, 5, loading=0.79, mean_shift=0.30)
    jinsec = likert_from_latent(rng, jinsec_l, 2, 1, 5, loading=0.82, mean_shift=-0.35)

    pids = [f"SIM_PID_{i + 1:04d}" for i in range(N_RAW)]
    resp_ids = [f"R_SIM_{i + 1:05d}" for i in range(N_RAW)]
    durations = np.clip(np.rint(rng.lognormal(mean=np.log(900.0), sigma=0.24, size=N_RAW)), 420, 2400).astype(int)
    progress = np.full(N_RAW, 100, dtype=int)
    finished = np.ones(N_RAW, dtype=int)

    consent = np.ones(N_RAW, dtype=int)
    scr_us = np.ones(N_RAW, dtype=int)
    scr_ft = np.ones(N_RAW, dtype=int)
    scr_know = np.ones(N_RAW, dtype=int)
    scr_aifreq = rng.choice([3, 4, 5], size=N_RAW, p=[0.25, 0.45, 0.30])
    scr_pro = rng.choice([4, 5], size=N_RAW, p=[0.52, 0.48])
    scr_awci = rng.choice([4, 5], size=N_RAW, p=[0.55, 0.45])

    attn_1 = np.full(N_RAW, 4, dtype=int)
    attn_2 = np.full(N_RAW, 2, dtype=int)

    # Inject realistic exclusion cases:
    # 1. Duplicate PIDs: index 0 is an earlier INCOMPLETE attempt (Finished=0) for pid 10;
    #    index 1 is an earlier ROUTED SCREEN-OUT (Finished=1, SCR_PRO=2, BAT NaN) for pid 65;
    #    the tie-breaker must prefer the later eligible complete submission over both.
    pids[0] = pids[10]
    finished[0] = 0
    progress[0] = 40
    pids[1] = pids[65]
    finished[1] = 1
    scr_pro[1] = 2
    bat[1, :] = np.nan

    # 1b. Refused consent: index 2 (CONSENT = 0)
    consent[2] = 0

    # 2. Ineligible screener: 21 rows (indices 3..23)
    scr_ft[3:7] = 0
    scr_aifreq[7:14] = 1
    scr_pro[14:19] = 2
    scr_awci[19:24] = 2

    # 3. Incomplete primary (missing BAT-12 / AIBC): 6 rows (indices 24..29)
    bat[24:27, :] = np.nan
    pa[27:30, :] = np.nan
    progress[24:30] = 62
    finished[24:30] = 0

    # 4. Failed attention checks: 11 rows (indices 30..40)
    attn_1[30:36] = 2
    attn_2[36:41] = 5

    # 5. Speeders (< 344s placeholder cutoff): 8 rows (indices 41..48)
    durations[41:49] = rng.integers(140, 290, size=8)

    # 6. Straight-liners (zero variance across BAT-12 or AI behavioral items): 6 rows (indices 49..54)
    bat[49:52, :] = 1.0  # genuine-looking all-"Never" BAT-12 rows to exercise straight-liner sensitivity
    tr_int[52:55, :] = 3.0
    tr_ext[52:55, :] = 3.0
    pa[52:55, :] = 3.0
    oh[52:55, :] = 3.0

    # Tiny realistic sporadic item missingness (< 0.5%) in remaining valid rows
    for mat in [bat, ids, req, qwi, tech]:
        mask = rng.random(mat[55:].shape) < 0.003
        mat[55:][mask] = np.nan

    start_ts = pd.date_range("2027-04-12 09:00:00", periods=N_RAW, freq="4min")
    end_ts = start_ts + pd.to_timedelta(durations, unit="s")

    cols: dict[str, object] = {
        "StartDate": start_ts.strftime("%Y-%m-%d %H:%M:%S"),
        "EndDate": end_ts.strftime("%Y-%m-%d %H:%M:%S"),
        "Status": [0] * N_RAW,
        "Progress": progress,
        "Duration (in seconds)": durations,
        "Finished": finished,
        "ResponseId": resp_ids,
        "PROLIFIC_PID": pids,
        "STUDY_ID": ["SIM_STUDY_V23"] * N_RAW,
        "SESSION_ID": [f"SIM_SESS_{i + 1:04d}" for i in range(N_RAW)],
        "BlockOrder": block_order,
        "CONSENT": consent,
        "SCR_US": scr_us,
        "SCR_FT": scr_ft,
        "SCR_KNOW": scr_know,
        "SCR_AIFREQ": scr_aifreq,
        "SCR_PRO": scr_pro,
        "SCR_AWCI": scr_awci,
    }

    def add_items(prefix: str, arr: np.ndarray) -> None:
        for idx in range(arr.shape[1]):
            cols[f"{prefix}_{idx + 1}"] = arr[:, idx]

    add_items("BEN_TIME", ben_time)
    add_items("BEN_CAP", ben_cap)
    add_items("TR_INT", tr_int)
    add_items("TR_EXT", tr_ext)
    add_items("PA", pa)
    add_items("OH", oh)
    add_items("IDS", ids)
    add_items("REQ", req)
    add_items("BC", bc)
    add_items("BAT", bat)
    add_items("PHQ", phq)
    add_items("QWI", qwi)
    add_items("TECH", tech)
    add_items("NEUR", neur)
    add_items("JCTRL", jctrl)
    add_items("JINSEC", jinsec)

    cols.update({
        "HOURS_WK": hours_wk,
        "SUPERVISOR": supervisor,
        "OCC_GROUP": occ_group,
        "AI_INTENSITY": ai_intensity,
        "CONCURRENT_AGENTS": concurrent_agents,
        "AI_MANDATE": ai_mandate,
        "AGE": age,
        "GENDER": gender,
        "INCOME": income,
        "REMOTE": remote,
        "ATTN_1": attn_1,
        "ATTN_2": attn_2,
        "SIMULATED_FLAG": ["SIMULATED DATA (PRE-REGISTRATION PIPELINE TEST)"] * N_RAW,
    })

    df = pd.DataFrame(cols)
    df["TENURE"] = np.random.default_rng(SEED + 1).choice([1, 2, 3, 4], size=len(df), p=[0.15, 0.30, 0.30, 0.25])

    bat_rename = {}
    for sub, start in (("EX", 1), ("MD", 4), ("CI", 7), ("EI", 10)):
        for k in range(3):
            bat_rename[f"BAT_{start + k}"] = f"BAT_{sub}_{k + 1}"
    df = df.rename(columns=bat_rename)

    # Inject 3 Qualtrics Preview/Test rows (Status 1 or 2)
    preview_rows = df.iloc[[60, 61, 62]].copy()
    preview_rows["Status"] = [1, 1, 2]
    preview_rows["PROLIFIC_PID"] = ["SIM_PREVIEW_01", "SIM_PREVIEW_02", "SIM_TEST_03"]
    preview_rows["ResponseId"] = ["R_SIM_PREVIEW_01", "R_SIM_PREVIEW_02", "R_SIM_TEST_03"]
    df = pd.concat([preview_rows, df], ignore_index=True)

    DATA_DIR.mkdir(parents=True, exist_ok=True)
    wrap_qualtrics_headers(df).to_csv(OUT_PATH, index=False)
    print(f"Wrote {OUT_PATH} with {len(df)} simulated participant rows (+ 2 Qualtrics metadata rows).")

    # Build realistic 4-row known-answer preview export for --mode preview verification:
    # Row 0: Eligible Order A, PHQ all-0 (sum 0), binaries 0, OCC 1, GENDER 1
    # Row 1: Eligible Order B, PHQ all-3 (sum 24), binaries 1, OCC 5, GENDER 2
    # Row 2: Eligible Order A, PHQ mixed 1 & 2 (sum 12), OCC 3, GENDER 3
    # Row 3: Routed consent refusal (CONSENT = 0), ALL downstream fields blank (no leak)
    prev = df.iloc[[63, 64, 65, 66]].copy().reset_index(drop=True)
    prev["Status"] = [1, 1, 1, 1]
    prev["ResponseId"] = ["R_PREV_KNOWN_01", "R_PREV_KNOWN_02", "R_PREV_KNOWN_03", "R_PREV_REFUSAL_04"]
    prev["PROLIFIC_PID"] = ["PREV_PID_01", "PREV_PID_02", "PREV_PID_03", "PREV_PID_REFUSAL"]
    prev["BlockOrder"] = ["OrderA_AI_First", "OrderB_Outcomes_First", "OrderA_AI_First", np.nan]
    prev["CONSENT"] = [1, 1, 1, 0]
    prev["SCR_US"] = [1, 1, 1, np.nan]
    prev["SCR_FT"] = [1, 1, 1, np.nan]
    prev["SCR_KNOW"] = [1, 1, 1, np.nan]
    prev["SCR_AIFREQ"] = [4, 5, 3, np.nan]
    prev["SCR_PRO"] = [5, 4, 4, np.nan]
    prev["SCR_AWCI"] = [5, 4, 4, np.nan]
    prev["SUPERVISOR"] = [0, 1, 0, np.nan]
    prev["AI_MANDATE"] = [0, 1, 1, np.nan]
    prev["OCC_GROUP"] = [1, 5, 3, np.nan]
    prev["GENDER"] = [1, 2, 3, np.nan]
    prev["INCOME"] = [1, 5, 3, np.nan]
    prev["REMOTE"] = [1, 2, 3, np.nan]
    prev["TENURE"] = [1, 4, 3, np.nan]
    for i in range(1, 9):
        prev.loc[0, f"PHQ_{i}"] = 0
        prev.loc[1, f"PHQ_{i}"] = 3
        prev.loc[2, f"PHQ_{i}"] = 1 if i <= 4 else 2
    keep_meta = {"StartDate", "EndDate", "Status", "Progress", "Duration (in seconds)", "Finished", "ResponseId", "PROLIFIC_PID", "STUDY_ID", "SESSION_ID", "CONSENT", "SIMULATED_FLAG"}
    for c in prev.columns:
        if c not in keep_meta:
            prev.loc[3, c] = np.nan
    # QID21 is a TE/FORM question, which cannot carry ChoiceDataExportTags, so a real
    # Qualtrics export names its fields NUM_CONTEXT_1..3 (mapped back by 02_clean_and_analyze.py).
    prev = prev.rename(columns={"HOURS_WK": "NUM_CONTEXT_1", "CONCURRENT_AGENTS": "NUM_CONTEXT_2", "AGE": "NUM_CONTEXT_3"})
    wrap_qualtrics_headers(prev).to_csv(PREVIEW_OUT_PATH, index=False)
    print(f"Wrote {PREVIEW_OUT_PATH} with {len(prev)} realistic known-answer preview rows (3 eligible + 1 routed refusal).")


if __name__ == "__main__":
    main()
