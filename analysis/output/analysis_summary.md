# Analysis Pipeline Summary (v23 - Lean Validated Core | Mode: synthetic)

**WARNING: SIMULATED DATA (PRE-REGISTRATION PIPELINE TEST).**
All numbers below were generated from 100% synthetic data to verify the pre-registered cleaning, psychometric, and OLS-HC3 regression pipeline prior to IRB approval and data collection. No human participant data are included.

Primary predictor: **AI Intensification and Boundary-Erosion Composite (AIBC)**.

## 1. Exclusion Flow (Simulated)
- Raw Qualtrics rows (including preview/test rows): **328**
- Final analytic sample: **N = 269** (median completion time: 14.3 min)
- Speeder cutoff: fixed **344.0 s** (placeholder, to be locked from timing pilot); not recomputed from the main sample.
- Full breakdown saved to `exclusion_flow.csv`; item-level missingness saved to `item_missingness.csv`.
- Matrix export tag reconciliation applied: none needed.

## 2. Primary and Secondary Regression Results (OLS with HC3 Robust SEs, Simulated)
- **H1 (Primary, BAT-12 ~ AIBC + primary adjustment set):** standardized beta = **0.408**, 95% HC3 CI = **[0.286, 0.530]**, p = 0.0000, unique R-squared = 0.081, VIF = 2.05, N = 269, unstandardized = 0.317 BAT-12 points per 1 SD [0.222, 0.413]. Three-way rule (SESOI = .10): **Supported**.
- **H2 (Persistence after + Perceived AI Productivity Benefits):** standardized beta = **0.412**, 95% HC3 CI = **[0.287, 0.536]**, p = 0.0000, unique R-squared = 0.083, VIF = 2.05, N = 269, unstandardized = 0.320 BAT-12 points per 1 SD [0.224, 0.417]. Three-way rule (SESOI = .10): **Supported**.
  - **H2/H1 attenuation ratio (descriptive):** **1.009**, 2,000-resample percentile bootstrap 95% CI = **[0.975, 1.057]** (descriptive only; unstandardized common-row slopes; 0 of 2000 draws skipped because b1 <= 0).
  - Perceived productivity benefits coefficient in H2: beta = -0.086, 95% HC3 CI = [-0.198, 0.026].
  - Custom benefit-items structure diagnostic (6 items): mean within-TimeSaved r = 0.537, within-NewCap r = 0.524, cross-subscale r = 0.334; top 2 PCA eigenvalues = 3.07, 1.07.
  - Zero-order correlations: r(AIBC, BAT-12) = 0.557; r(AIBC, Benefits) = 0.275; r(AIBC, Techno-Overload) = 0.542; r(AIBC, concurrent agents count) = 0.591 (descriptive only).
- **P1-inc (Secondary, + Techno-Overload):** standardized beta = **0.373**, 95% HC3 CI = **[0.240, 0.507]**, p = 0.0000, Holm-adjusted p = 0.0000, unique R-squared = 0.058, VIF = 2.42, N = 269, unstandardized = 0.291 BAT-12 points per 1 SD [0.187, 0.395]. Secondary beta check vs .10: **Supported**.
  - P1-inc unique R-squared = 0.0576, signed-semipartial derived 95% CI = [0.0232, 0.0978] (SESOI = .02; signed semipartial r > 0 and derived unique R2 CI lower bound >= .02); signed semipartial r = 0.240 [0.152, 0.313].
- **PHQ-8 (Secondary Outcome):** standardized beta = **0.168**, 95% HC3 CI = **[0.028, 0.308]**, p = 0.0184, Holm-adjusted p = 0.0184, unique R-squared = 0.014, VIF = 2.05, N = 269, unstandardized = 0.745 PHQ-8 points per 1 SD [0.125, 1.365].
- **AIBC -> IDS Work Intensification (general 5-year convergent correlate):** standardized beta = **0.504**, 95% HC3 CI = **[0.381, 0.627]**, p = 0.0000, Holm-adjusted p = 0.0000, unique R-squared = 0.124, VIF = 2.05, N = 269.
- **AIBC -> REQ Psychological Detachment:** standardized beta = **-0.488**, 95% HC3 CI = **[-0.625, -0.351]**, p = 0.0000, Holm-adjusted p = 0.0000, unique R-squared = 0.117, VIF = 2.05, N = 269.
- **AIBC -> Kossek Boundary Control:** standardized beta = **-0.413**, 95% HC3 CI = **[-0.556, -0.271]**, p = 0.0000, Holm-adjusted p = 0.0000, unique R-squared = 0.084, VIF = 2.05, N = 269.
- **Joint IDS + REQ (reversed) -> BAT-12 (Omnibus 2-df Wald test):** chi-square(2) = 25.92, p = 0.0000, Holm-adjusted p = 0.0000, joint unique R-squared = 0.050.
- **  Joint model individual coef (unadjusted): IDS:** standardized beta = **0.141**, 95% HC3 CI = **[0.016, 0.265]**, p = 0.0272, unique R-squared = 0.011, VIF = 1.72, N = 269.
- **  Joint model individual coef (unadjusted): REQ reversed (non-detachment):** standardized beta = **0.209**, 95% HC3 CI = **[0.102, 0.316]**, p = 0.0001, unique R-squared = 0.029, VIF = 1.49, N = 269.
- **Sensitivity: H1 without Neuroticism:** standardized beta = **0.442**, 95% HC3 CI = **[0.301, 0.584]**, p = 0.0000, unique R-squared = 0.096, VIF = 2.03, N = 269, unstandardized = 0.344 BAT-12 points per 1 SD [0.234, 0.454].
- **Sensitivity: H2 without Neuroticism:** standardized beta = **0.446**, 95% HC3 CI = **[0.302, 0.590]**, p = 0.0000, unique R-squared = 0.098, VIF = 2.03, N = 269, unstandardized = 0.347 BAT-12 points per 1 SD [0.235, 0.459].
- **Sensitivity: H1 without AI use intensity:** standardized beta = **0.356**, 95% HC3 CI = **[0.249, 0.464]**, p = 0.0000, unique R-squared = 0.077, VIF = 1.64, N = 269, unstandardized = 0.277 BAT-12 points per 1 SD [0.194, 0.361].
- **Sensitivity: Study-specific BAT-9 (excludes Cognitive Impairment items):** standardized beta = **0.397**, 95% HC3 CI = **[0.271, 0.523]**, p = 0.0000, unique R-squared = 0.077, VIF = 2.05, N = 269, unstandardized = 0.305 BAT-9 points per 1 SD [0.208, 0.402].
- **Sensitivity: H1 retaining zero-variance BAT-12/AI straight-liners:** standardized beta = **0.341**, 95% HC3 CI = **[0.214, 0.467]**, p = 0.0000, unique R-squared = 0.059, VIF = 1.97, N = 276, unstandardized = 0.275 BAT-12 points per 1 SD [0.173, 0.377].
- **Exploratory order check: BlockOrder_B main effect in H1:** standardized beta = **-0.111**, 95% HC3 CI = **[-0.288, 0.067]**, p = 0.2216, unique R-squared = 0.003, VIF = 1.07, N = 269.
- **Exploratory order check: AIBC x BlockOrder_B interaction:** standardized beta = **0.146**, 95% HC3 CI = **[-0.020, 0.311]**, p = 0.0850, unique R-squared = 0.005, VIF = 2.02, N = 269.

Tier 2 family for Holm-Bonferroni (6 tests): P1-inc, PHQ-8, AIBC -> IDS, AIBC -> REQ, AIBC -> Boundary Control, and the dedicated 2-df joint IDS + REQ-reversed -> BAT-12 Wald test (`Joint_IDS_REQ_Wald`).

## 3. Multiple Imputation Sensitivity (H1 Scope, 20 Imputations, Rubin's Rules)
- Not triggered: 0.00% of analytic rows have H1 covariate/outcome missingness (<= 2%).
- MI_H1_forced_synthetic_check_cont_and_categorical: pooled H1 beta = 0.400, SE = 0.062, 95% CI = [0.278, 0.521] (M = 20, Rubin's rules).

## 4. Outputs Generated
- `exclusion_flow.csv`
- `item_missingness.csv`
- `descriptives_reliability.csv`
- `regression_results.csv`
- `mi_sensitivity.csv`
- `fig1_h1_h2_coefficients.png`
- `fig2_intensification_detachment_burnout.png`
