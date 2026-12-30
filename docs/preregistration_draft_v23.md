# OSF Preregistration Draft (v23 - Lean Validated Core)

**STATUS: DRAFT ONLY (NOT YET REGISTERED).**
Wording update: Aby Abraham finalized and approved all 18 custom AI items and the AWCI screener item on December 28, 2026.
Revision note (December 28, 2026): Aby approved five item revisions and the IDS timeframe decision.
Pending: (1) confirmation of the final wording of H1/H2, (2) confirmation of validated scale permissions, (3) IRB approval, and (4) the N = 40 timing pilot.
**Registration:** OSF preregistration to be filed after the pilot; it will link to this repository.
**Survey Prototype Status:** The QSF was imported into Qualtrics, and a 4-response preview export passed `--mode preview` schema validation on December 28, 2026 (deposited in this repository as `analysis/data/qualtrics_preview_export_researcher_test_deidentified.csv`, with ResponseId values blanked).
**Date Drafted:** December 26, 2026 (America/New_York)
**Author:** Aby Abraham

---

## Study Information

### 1. Title
Productivity Gains, Work Intensification, Boundary Erosion, and Burnout Among Knowledge Workers Who View AI Favorably: Draft Pre-Registration Materials (Not Yet Registered)

### 2. Authors
Aby Abraham (Sole author and Principal Investigator).

### 3. Description
Generative and agentic artificial intelligence (AI) tools are widely adopted by knowledge workers to save time and expand capabilities. In the survey, "AI" is defined as modern AI tools and agents, covering both generative AI assistants and agentic AI workflows and agents. Yet emerging qualitative and industry accounts suggest that freed capacity may be refilled by unspoken internal and workplace expectations, while managing parallel AI workflows and initiating low-friction off-hours prompts may erode psychological detachment and presence. This planned cross-sectional study, which is to be preregistered on OSF after the timing pilot, aims to test whether a composite of three AI-related behavioral patterns (freed-time refill, parallel AI thread/agent orchestration, and off-hours AI prompting) is positively associated with burnout (BAT-12) among employed US knowledge workers who view AI favorably, after adjusting for general workload and key job and person covariates, and whether that association remains positively associated with burnout above beta = .10 after additionally adjusting for perceived AI productivity benefits.

### 4. Hypotheses
All hypotheses are strictly associational (cross-sectional design):
- **H1 (Primary Test; code alias `P1`):** Among employed US knowledge workers who view AI favorably and use it comfortably at work, higher scores on the AI Intensification and Boundary-Erosion Composite (AIBC: unit-weighted mean of standardized time-refill, parallel AI orchestration, and off-hours AI prompting sub-scores) will be positively associated with burnout (BAT-12 total score), after adjusting for the primary adjustment set (general workload [QWI], negative affectivity, job control, job insecurity, weekly hours, supervisory role, occupation group, AI use intensity, AI mandate, age, gender, and block order). The count of concurrent AI chats, workflows, or agents is excluded from the primary adjustment set to avoid overcontrol, because PA_1 measures the same behavior; it is kept as a descriptive context and Tier 3 subgroup variable.
- **H2 (Persistence Robustness Check, Conditional on H1):** After additionally adjusting for perceived AI productivity benefits (6 custom items informed by Davis, 1989; unvalidated), AIBC will remain positively associated with BAT-12 above the smallest effect size of interest (standardized beta >= .10). *(Wording aligned with the coded three-way SESOI verdict; pending PI confirmation.)* H2 is read as a covariate-adjustment robustness check, not a mediation or trade-off test, and receives a verdict only if H1 is supported or inconclusive. The H2/H1 attenuation ratio is reported descriptively only.
- **Secondary Checks (Tier 2; Holm-Bonferroni correction applied across this family of 6 tests):**
  - **P1-inc:** The AIBC to BAT-12 association after additionally adjusting for Techno-overload (Ragu-Nathan et al., 2008).
  - **PHQ-8:** The H1 model with depressive symptoms (PHQ-8 total) as outcome.
  - **Convergent and Mechanism Anchors:** Adjusted associations of AIBC with validated IDS Work Intensification (general 5-year convergent correlate; expected positive), REQ Psychological Detachment (expected negative), and Kossek Boundary Control (expected negative).
  - **Joint IDS + REQ Model:** Joint association of IDS Work Intensification and REQ Psychological Detachment (reversed, as non-detachment) with BAT-12, tested with a joint Wald test that both coefficients are zero.

---

## Design Plan

### 5. Study Type
Observational study (single-wave cross-sectional online survey; no experimental manipulation of AI use).

### 6. Blinding
No treatment blinding applies. To reduce demand characteristics and thesis-guessing, participants are randomized 1:1 to counterbalanced survey block orders.

### 7. Is There Any Additional Blinding in This Study?
Not applicable. The analysis pipeline (`analysis/`) is written and verified on explicitly simulated data prior to any human data collection.

### 8. Study Design
Single-wave online questionnaire (~15.0 minutes median target; verified in an N = 40 timing pilot before main launch).
- **Block Counterbalancing (`BlockOrder`):** Randomized 1:1 after consent and eligibility screening:
  - **Order A:** AI Gains + Past-Month AI Behaviors -> Validated Mechanism Anchors (IDS, REQ, Boundary Control) -> Outcomes (BAT-12, PHQ-8) -> Controls & Demographics.
  - **Order B:** Outcomes (BAT-12, PHQ-8) -> Validated Mechanism Anchors (IDS, REQ, Boundary Control) -> AI Gains + Past-Month AI Behaviors -> Controls & Demographics.
- Within-block item order is randomized where appropriate for multi-item Likert scales.
- **Attention checks:** ATTN_1 is placed inside the Validated Mechanism Anchors block, which is the middle block in both orders; ATTN_2 is placed in the later controls block.

### 9. Randomization
Simple 1:1 block-order randomization implemented in Qualtrics Survey Flow (BlockRandomizer) and logged in embedded data variable `BlockOrder`.

---

## Sampling Plan

### 10. Existing Data
Registration prior to main-study data collection. Prior to main-study OSF freeze, a separate N = 40 human timing pilot will be run to lock `PILOT_SPEEDER_CUTOFF_SEC`, eligibility incidence, and the funding ceiling; before freezing on OSF, this field will be updated to disclose the exact pilot dates, who inspected pilot timing/clarity data (no main-study outcomes analyzed), and confirmation that all pilot PIDs are excluded from main recruitment. Currently, zero human participant data exist; all datasets in `analysis/data/` are synthetic test datasets explicitly labeled `SIMULATED DATA (PRE-REGISTRATION PIPELINE TEST)`.

### 11. Explanation of Existing Data
Not applicable (no real participant data exist).

### 12. Data Collection Procedures
- **Primary Sample (Sample 1):** Employed US adults (18+, full-time >= 30 hrs/week in knowledge/professional/technical/managerial work) recruited via Prolific (or CloudResearch Connect), stratified by knowledge-work occupation, supervisory/professional role, and income brackets where pool size permits. Eligible participants must use AI for work at least several times per week (`SCR_AIFREQ` >= 3) and meet the locked thresholds for favorable AI attitude (single item "Overall, I view AI favorably as a part of my work."; `SCR_PRO` >= 4) and AI work comfort/competence (single item "I feel comfortable and competent using AI in my work.", rated 1 = Strongly disagree to 5 = Strongly agree; `SCR_AWCI` >= 4). Compensated at $12/hr (~$3.00 for 15 minutes).
- **Eligibility Screening:** Eligibility screening is planned in two stages. The recruitment platform has not yet been chosen (Prolific or CloudResearch Connect). First, the chosen platform's prescreen filters will limit access to the survey using the basic eligibility criteria that the platform supports, such as residing in the United States and being employed full-time. Second, respondents who give informed consent (QID1; FL_12 ends the survey at FL_13 if consent is not given) complete the in-survey Qualtrics screener. This screener rechecks US residence and age 18 or older, full-time employment, and knowledge work (QID2), and applies the study-specific criteria: AI use for work at least several times per week (QID4; SCR_AIFREQ >= 3), favorable attitude toward AI (QID5; SCR_PRO >= 4), and comfort and competence using AI at work (QID5; SCR_AWCI >= 4). If any criterion is not met or any screener answer is missing, branch FL_4 ends the survey at FL_5 before the main survey, and the respondent does not receive the completion code. Compensation for respondents who are screened out will follow the chosen platform's policy and will be specified in the IRB materials and preregistration before launch.
- **Timing Pilot:** N = 40 eligible respondents recruited first to verify median completion time, item clarity, and eligibility incidence before freezing the main survey and funding ceiling.
- **Sample 2 is not part of this registration.** A possible purposive replication sample (N = 60 to 80) is deferred to a separate future Phase 2 with its own IRB review and, if pursued, its own registration. It is excluded here so the initial IRB submission can remain in the exempt category.

### 13. Sample Size
- **Primary analytic target:** **N = 270** retained valid responses (Sample 1), plus N = 40 separate timing pilot responses.
- **No secondary sample in this registration:** the possible Sample 2 replication is deferred to a separate future Phase 2.

### 14. Sample Size Rationale
Precision and power planning: at N = 270 retained post-quality analytic responses with ~15 covariates in OLS regression, 80% power for the point-null (H0: beta = 0) is achieved around standardized beta ~ .17 to .18, and the 95% CI half-width is approximately .11 to .13. Clearing the planned SESOI verdict (95% CI lower bound >= .10) typically requires an observed standardized beta around .21 to .23; true effects between .10 and .18 will often classify as Inconclusive. This sample size is planned within a fixed independent-research budget.

### 15. Stopping Rule
A fixed recruitment funding ceiling is locked after the N = 40 timing pilot. Data collection stops when N = 270 retained analytic responses are reached or the fixed funding ceiling is exhausted, whichever comes first. No post-hoc top-up recruitment is permitted after outcomes are inspected.

---

## Variables

### 16. Manipulated Variables
Survey block order (`BlockOrder`: Order A vs. Order B) is randomized 1:1 to control order effects and reduce thesis-guessing. No substantive predictor is manipulated.

### 17. Measured Variables
All validated scale permissions will be confirmed prior to fielding. Aby Abraham finalized and approved all 18 custom AI items and the AWCI screener item on December 28, 2026; the finalized wording is listed below.

**Survey wording finalized by Aby Abraham on December 28, 2026, including five revisions he approved later that day (`BEN_TIME_1`, `TR_INT_2`, `PA_4`, `OH_3`, `OH_4`).**

- **Top-of-survey AI definition:** At the start of the survey, "AI" is defined once as modern AI tools and agents, covering both generative AI assistants (such as ChatGPT, Claude, and Copilot) and agentic AI workflows and agents. Individual items therefore say "AI" rather than repeating "generative AI". The definition is shown immediately after informed consent.
- **Block 1 screener, AWCI (AI work comfort/competence):** "I feel comfortable and competent using AI in my work." (1 = Strongly disagree to 5 = Strongly agree; eligible if >= 4)
- **Block 1 screener, PRO (favorable attitude):** "Overall, I view AI favorably as a part of my work." (1 = Strongly disagree to 5 = Strongly agree; eligible if >= 4)
- **Block 2: Perceived AI Productivity Benefits (6 custom items informed by Davis, 1989; unvalidated; 1 = Strongly disagree to 5 = Strongly agree):**
  - `BEN_TIME_1`: "Using AI consistently saves me time on routine work tasks."
  - `BEN_TIME_2`: "AI helps me finish my work noticeably faster than I was able to without it."
  - `BEN_TIME_3`: "AI frees up multiple hours in my typical workweek that used to go to manual work."
  - `BEN_CAP_1`: "AI enables me to take on types of work I could not realistically do on my own before."
  - `BEN_CAP_2`: "Using AI improves the quality or depth of what I can produce at work."
  - `BEN_CAP_3`: "AI expands the range of problems I am able to solve in my role."
- **Block 3A: Freed Time Refilled (TR; 4 items, past month, 1 = Never to 5 = Very often):**
  - `TR_INT_1`: "When AI saved you time on a task in the past month, how often did you replace that time with specific other work?"
  - `TR_INT_2`: "In the past month, how often did you set higher daily or weekly output goals for yourself because you had AI available?" *(captures repeatable goal-setting attributed by the respondent to AI availability)*
  - `TR_EXT_1`: "In the past month, how often was time you saved using AI absorbed by additional requests or higher output expectations from your workplace?"
  - `TR_EXT_2`: "In the past month, how often did you feel an expectation at work, whether stated directly or unspoken, to deliver more because AI tools are available?"
- **Block 3B: Parallel AI Thread / Agent Orchestration (PA; 4 items, past month, 1 = Never to 5 = Very often):**
  - `PA_1`: "In the past month, how often did you run or monitor multiple AI chats, workflows, or agents at the same time?"
  - `PA_2`: "In the past month, how often did you switch back and forth between several active AI-assisted workstreams within the same hour?"
  - `PA_3`: "In the past month, how often did managing parallel AI outputs feel like supervising several unfinished tasks at once?"
  - `PA_4`: "In the past month, how often did you jump from one AI-assisted project to another before finishing or refining the first one?"
- **Block 3C: Off-Hours AI Prompting & Presence Erosion (OH; 4 items, past month, 1 = Never to 5 = Very often):**
  - `OH_1`: "In the past month, how often did you send a quick prompt or kick off an AI work task outside your regular work hours?"
  - `OH_2`: "In the past month, how often did you check on or follow up with an AI work task during meals, family time, or personal downtime?"
  - `OH_3`: "In the past month, how often did you use your phone or computer to start or adjust an AI work task while off the clock?"
  - `OH_4`: "In the past month, how often did you check on an AI work task running in the background after your workday ended?"

- **Primary Outcome:**
  - **Burnout (BAT-12):** Schaufeli, Desart, & De Witte (2020, doi:10.3390/ijerph17249495), 12 items, 1 to 5 scale; mean score. Subscale export tags: items 1-3 Exhaustion (`BAT_EX_1..3`), 4-6 Mental Distance (`BAT_MD_1..3`), 7-9 Cognitive Impairment (`BAT_CI_1..3`), 10-12 Emotional Impairment (`BAT_EI_1..3`). Sensitivity: BAT-9 = Exhaustion + Mental Distance + Emotional Impairment, excluding `BAT_CI_1..3`.
- **Secondary Outcome:**
  - **Depressive Symptoms (PHQ-8):** Kroenke et al. (2009, doi:10.1016/j.jad.2008.06.026), 8 items, 0 to 3 scale (Qualtrics recodes exported 1-4 values to 0-3; the script asserts all values <= 3); sum score (0 to 24), pro-rated if at most 1 item is missing.
- **Primary Predictor (AI Intensification and Boundary-Erosion Composite, AIBC; 12 custom behavioral items, past month; wording finalized December 28, 2026):**
  - **Time-Refill (TR, 4 items):** 2 internal self-driven + 2 external/workplace refill items (1 to 5).
  - **Parallel AI Orchestration (PA, 4 items):** Past-month frequency of managing concurrent AI chats/workflows/agents (1 to 5).
  - **Off-Hours AI Prompting (OH, 4 items):** Past-month frequency of initiating/checking AI tasks off the clock or during meals/family time (1 to 5).
  - **Composite:** Unit-weighted mean of z-scored TR, PA, and OH, then standardized (`AIBC_z`).
- **H2 Covariate:**
  - **Perceived AI Productivity Benefits (6 items; wording finalized December 28, 2026):** Custom items informed by the perceived usefulness construct of Davis (1989, doi:10.2307/249008), unvalidated; 3 time-saved items + 3 new-capability items (1 to 5).
- **Validated Mechanism Anchors:**
  - **IDS Work Intensification (general convergent correlate):** Kubicek, Paškvan, & Korunka (2015, doi:10.1080/1359432X.2014.979160), 5 items (1 to 5). The official "In the last five years..." stem is kept unchanged, with a note asking respondents in their current job for less than five years to answer about the time since they started. Because of this 5-year stem, IDS is treated as a general work-intensification convergent correlate rather than a past-month mechanism.
  - **REQ Psychological Detachment:** Sonnentag & Fritz (2007, doi:10.1037/1076-8998.12.3.204), 4 items (1 to 5).
  - **Boundary Control:** Kossek et al. (2012, doi:10.1016/j.jvb.2012.04.003), 3 items (1 to 5).
- **Primary Adjustment Covariates:**
  - **General Workload (QWI):** Spector & Jex (1998, doi:10.1037/1076-8998.3.4.356), 5 items.
  - **Negative Affectivity:** Mini-IPIP Neuroticism, Donnellan, Oswald, Baird, & Lucas (2006, doi:10.1037/1040-3590.18.2.192), 4 items on the official 1 = Very Inaccurate to 5 = Very Accurate scale. Locked mapping: `NEUR_1` = item 4 (+), `NEUR_2` = item 9 (R), `NEUR_3` = item 14 (+), `NEUR_4` = item 19 (R); reverse-scoring 6 - x applied to `NEUR_2` and `NEUR_4`.
  - **Job Control:** 3 reduced WDQ autonomy items, Morgeson & Humphrey (2006, doi:10.1037/0021-9010.91.6.1321).
  - **Job Insecurity:** 2-item subset of the 4-item Job Insecurity Scale (De Witte, 2000), as evaluated by Vander Elst, De Witte, & De Cuyper (2014, doi:10.1080/1359432X.2012.745989).
  - **Context & Demographics:** Weekly work hours, supervisory role, occupation group, AI use intensity, concurrent agent count (descriptive / Tier 3 only, not in the primary adjustment set), organizational AI mandate, age, gender, income bracket, tenure, remote/hybrid status, and `BlockOrder`. Job tenure in the current job (`QID35`) is recorded as 1 = "Less than 1 year", 2 = "1 to 2 years", 3 = "3 to 4 years", and 4 = "5 or more years". The categories "3 to 4 years" and "5 or more years" replace the earlier "3 to 5 years" and "More than 5 years", allowing respondents with less than 5 years in their current job to be distinguished.
- **Incremental Validity Control (P1-inc):**
  - **Techno-Overload:** Ragu-Nathan et al. (2008, doi:10.1287/isre.1070.0165), 5 items.


**Recall-window summary:**

| Measure | Recall window / stem | Role |
|---|---|---|
| Screener AI frequency, PRO, AWCI | Current / general | Eligibility |
| Perceived AI productivity benefits (6 custom items) | General current agreement | H2 covariate |
| TR, PA, OH (AIBC) | Past month | Primary predictor |
| IDS Work Intensification | Official "In the last five years..." stem, with note for <5-year tenure | General convergent correlate |
| REQ Psychological Detachment | General off-job time | Mechanism anchor |
| Kossek Boundary Control | General current | Mechanism anchor |
| BAT-12 | General current frequency | Primary outcome |
| PHQ-8 | Past 2 weeks | Secondary outcome |
| QWI, Techno-overload, Job Control, Job Insecurity | General current | Covariates |
| Mini-IPIP Neuroticism | "As you generally are now" | Covariate |
| Work context and demographics | Current | Covariates / descriptive |

### 18. Indices
Multi-item scales are scored as the mean of answered items (PHQ-8 as sum, pro-rated if at most 1 item is missing, i.e., >= 7/8 answered) provided at least 75% of items in the scale are answered. AIBC is the standardized mean of the three standardized behavioral sub-scores (TR, PA, OH), requiring all three sub-scores present.

---

## Analysis Plan

### 19. Statistical Models
- **H1 (Primary):** OLS regression of z-scored BAT-12 total on z-scored AIBC and the primary adjustment set, using **HC3 heteroskedasticity-consistent standard errors** and 95% CIs.
- **H2 (Persistence Robustness Check):** Adds z-scored Perceived AI Productivity Benefits to the H1 model (OLS with HC3 SEs). Reports H1 beta, H2 beta, benefits beta, and the **H2/H1 attenuation ratio** (descriptive only), computed from unstandardized slopes (outcome in raw BAT-12 points, predictor `AIBC_z`) on the common complete-case rows of H1 and H2, with a 2,000-resample percentile bootstrap 95% CI (fixed random seed; gated on the unrounded common-row H1 slope > 0 and its unrounded 95% HC3 CI excluding 0; bootstrap draws with b1 <= 0 are excluded and counted).
- **P1-inc (Secondary):** Adds z-scored Techno-Overload to the H1 model; reports standardized beta (with secondary SESOI check against .10), signed semipartial r with 2,000-resample percentile bootstrap 95% CI [L, U], derived unique R-squared 95% CI (0 if L <= 0 <= U, else [min(L^2, U^2), max(L^2, U^2)]), VIF, and AIBC-Techno-Overload correlation.
- **PHQ-8 (Secondary):** H1 specification with z-scored PHQ-8 total as dependent variable.
- **Joint IDS + REQ model (Tier 2):** BAT-12 regressed on IDS Work Intensification and REQ non-detachment plus the primary adjustment set; dedicated 2-df omnibus Wald test (`Joint_IDS_REQ_Wald`) enters the 6-test Holm-Bonferroni family, while individual IDS and REQ-reversed coefficients are reported unadjusted.
- **Sensitivities:** (a) No-negative-affectivity models for H1 and H2 (excluding Mini-IPIP Neuroticism), (b) study-specific BAT-9 (excluding the 3 cognitive-impairment items, `BAT_CI_1..3`), (c) H1 without AI use intensity, (d) H1 retaining otherwise-eligible zero-variance BAT-12/AI straight-liners (`Sens_H1_RetainStraightLiners`), (e) complete-case vs. H1 multiple imputation (20 imputations by chained equations with coherent single-variable categorical reconstruction, pooled with Rubin's rules) if > 2% of analytic rows have H1 covariate/outcome missingness.
- **Unstandardized slopes:** Fitted directly on raw outcomes (`BAT_12`, `BAT_9`, `PHQ_8`) with HC3 SEs on the exact model rows (points per 1 SD of AIBC).
- **Custom benefit-items structure diagnostic:** Reports within-TimeSaved, within-NewCap, and cross-subscale mean inter-item correlations plus top 2 PCA eigenvalues on the 6 custom benefit items.

### 20. Transformations
Continuous predictors and outcomes are z-scored (mean 0, SD 1) in the analytic sample so regression slopes represent standardized beta coefficients. Numeric Qualtrics category codes (1..K) for occupation group, gender, income, remote status, and tenure are mapped to canonical labels in `02_clean_and_analyze.py`. Job tenure in the current job (`QID35`) is recorded as 1 = "Less than 1 year", 2 = "1 to 2 years", 3 = "3 to 4 years", and 4 = "5 or more years". The categories "3 to 4 years" and "5 or more years" replace the earlier "3 to 5 years" and "More than 5 years", allowing respondents with less than 5 years in their current job to be distinguished. `BlockOrder` is strictly validated against `OrderA_AI_First` and `OrderB_Outcomes_First`; missing or invalid values become `NaN` (never silently coded as Order A).

### 21. Inference Criteria
**One three-way decision rule** (SESOI = standardized beta of .10), evaluated using full-precision unrounded CIs, applied to H1 and reused for H2 (conditional on H1 not being "Not supported"):
- **Supported:** Point estimate > 0 and lower bound of 95% HC3 CI >= .10.
- **Not supported:** Entire 95% HC3 CI lies within [-.10, .10].
- **Inconclusive:** All other cases (including CIs that exclude 0 but overlap values below .10).

For P1-inc, both standardized beta (relative to .10) and signed-semipartial-derived unique R-squared 95% CI (relative to .02) are evaluated separately. Tier 2 tests (P1-inc, PHQ-8, AIBC to IDS, AIBC to REQ, AIBC to Boundary Control, and the dedicated 2-df `Joint_IDS_REQ_Wald` omnibus test) are labeled secondary, and Holm-Bonferroni adjusted p-values are computed from full-precision unrounded p-values across this family of 6 tests. Exploratory Tier 3 models report point estimates and 95% CIs only.

### 22. Data Exclusion
Planned exclusions applied sequentially and documented in `exclusion_flow.csv`:
0.5. Remove Qualtrics Preview and Test rows (`Status` = 1 or 2).
0.75. Remove rows with missing or blank `PROLIFIC_PID`.
1. Duplicate `PROLIFIC_PID`: because Qualtrics marks routed screen-outs as `Finished = 1`, rank eligible complete submissions (`Finished == 1`, consented, eligible, >= 75% BAT-12 answered) ahead of routed screen-outs or incomplete attempts, keeping the earliest `StartDate` within the highest tier.
1.5. No affirmative informed consent (`CONSENT != 1`).
2. Ineligible per screener (US adult, full-time, knowledge work, AI frequency < 3, PRO < 4, or AWCI < 4).
3. Incomplete primary predictor (AIBC) or primary outcome (BAT-12).
4. Failed either of 2 instructed-response attention checks.
5. Speeding: completion time below a fixed cutoff equal to 40% of the median duration in the N = 40 timing pilot (`PILOT_SPEEDER_CUTOFF_SEC`, locked before main launch and never recomputed from the main sample; `--mode main` refuses to run while the placeholder flag is True).
6. Straight-lining: zero variance (SD = 0) across all 12 BAT-12 items or across all 12 AI behavioral items (with a sensitivity model retaining otherwise-eligible straight-liners).

### 23. Missing Data
Scale scores require >= 75% answered items (PHQ-8: >= 7/8). Primary pipeline reports complete-case OLS alongside an H1 multiple-imputation sensitivity check (20 imputations by chained equations, pooled with Rubin's rules) if > 2% of analytic rows have H1 covariate/outcome missingness. Item-level missingness is exported for every scale item in `item_missingness.csv`.

### 24. Exploratory Analyses
Tier 3 descriptive/exploratory analyses (CIs only, no hypothesis tests): individual behavioral sub-scores (TR internal, TR external, PA, OH), split perceived-benefit sub-scores (time-saved vs. new-capability), BAT-12 subscales, descriptive subgroup splits (cells with n < 40 reported descriptively only), concurrent agent count as a descriptive context variable, and block-order checks (both the `BlockOrder_B` main effect in H1 and the `AIBC_z * BlockOrder_B` interaction are exported in `regression_results.csv`).

---

## Other

### 25. Other / AI Assistance Disclosure & Ethics
- **Ethics & Privacy:** Institutional Review Board (IRB) exempt or expedited review will be obtained before recruiting human participants. Informed consent (`QID1`) is a standalone first block with `ForceResponse = ON` and an affirmative `NotSelected` screen-out branch (`FL_12`), followed by the AI definition and forced-response screeners (`FL_4`). `02_clean_and_analyze.py` requires `CONSENT == 1`. Qualtrics IP/location anonymization (`"AnonymizeResponse": "Yes"`) is enabled in the QSF and verified in Survey Options -> Security before launch. Prolific payment IDs (`PROLIFIC_PID`, `STUDY_ID`, `SESSION_ID`) are stored separately from the de-identified public OSF dataset, stripped before any public release, and never uploaded to public repositories or external AI tools; partial responses (`+1 week`) and refusals follow the IRB-approved retention/deletion schedule. The debrief states that the survey is not a clinical assessment or diagnosis and lists the 988 Lifeline, Crisis Text Line (text HOME to 741741), SAMHSA National Helpline (1-800-662-4357), and PI/IRB contacts. The optional Sample 2 raffle is not part of the initial IRB submission.
- **Conflict of Interest:** This is a self-funded study. The Principal Investigator, Aby Abraham, is employed part-time as Director of AI Adoption at Spej. Spej provides no funding for this study and has no access to the data and no editorial control over the hypotheses, analyses, interpretation, or manuscript.
- **Common-Method Variance:** No marker variable is included, to protect the 15-minute clock; randomized block order, separation of AI behavior and outcome blocks, and distributed attention checks are used instead, and single-source limitations will be stated.
- **AI Assistance Disclosure:** This study was designed and directed by Aby Abraham with assistance from several AI tools. Grok Bot assisted with literature and citation verification, power and budget modeling, drafting placeholder survey items (subsequently rewritten and finalized by Aby Abraham on December 28, 2026), building the Qualtrics survey file, and writing and testing the pre-registration synthetic-data analysis pipeline. A separate Grok Bot instance configured as an adversarial review panel critiqued the design and items. OpenAI Codex and Anthropic Claude Code were used to independently cross-check the survey file and analysis code and to help implement corrections. All AI output was reviewed by Aby Abraham, and all research hypotheses, final item wording, methodological decisions, interpretation, and manuscript wording remain his responsibility. AI is never used to generate or alter participant data, and participant data are never entered into external AI tools. On December 28, 2026, Aby Abraham reviewed, rewrote, and finalized the survey items, and he approved all methodological decisions. Citations and DOIs were checked against Crossref records by AI tools under Aby Abraham's direction, and the analysis outputs were checked for reproducibility across independent reruns by those tools and by the automated GitHub Actions workflow. Aby Abraham reviewed the materials before release.
- **Deviations:** Any post-registration changes will be logged transparently in a timestamped deviation log with the OSF preregistration.
