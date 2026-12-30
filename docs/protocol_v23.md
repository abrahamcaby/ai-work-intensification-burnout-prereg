# Study Protocol v23: Lean Validated Core - Productivity Gains, Work Intensification, Boundary Erosion, and Burnout Among Knowledge Workers Who View Generative and Agentic AI Favorably

**Version:** v23 (Lean Validated Core)
**Date:** December 26, 2026 (America/New_York)
**Principal Investigator / First Author:** Aby Abraham
**Status:** Draft protocol. Aby Abraham finalized and approved all 18 custom AI items and the AWCI screener item on December 28, 2026, and approved five item revisions and the IDS timeframe decision later that day. The protocol still awaits confirmation of the final wording of H1/H2, confirmation of validated scale permissions, and IRB approval before preregistration or data collection.
**Planned Sample:** N = 270 retained valid responses, preceded by a separate timing pilot of N = 40. An optional purposive replication sample (Sample 2) is deferred to a separate future Phase 2 and is not part of the initial IRB package or this preregistration.
**Registration:** OSF preregistration to be filed after the pilot; it will link to this repository.
**Survey Prototype Status:** The QSF was imported into Qualtrics, and a 4-response preview export passed `--mode preview` schema validation on December 28, 2026 (deposited in this repository as `analysis/data/qualtrics_preview_export_researcher_test_deidentified.csv`, with ResponseId values blanked).

---

## 0. Plain-Language Summary

*Scope note:* In this protocol, "AI" refers to modern AI tools and agents, covering both generative AI assistants and agentic AI workflows and agents, matching the definition shown to participants immediately after consent.

Many skilled knowledge workers who like generative AI report that it genuinely saves them time and lets them take on tasks that were previously out of reach. Yet instead of translating into more rest or freedom, that freed capacity often gets refilled by unspoken internal standards and workplace expectations. At the same time, managing several parallel AI chats or agents and being able to launch hours of work from a phone in seconds during dinner or evening hours can make it harder to mentally switch off from work. This study tests whether a composite of these three AI-related work intensification and boundary-erosion patterns is associated with higher burnout (BAT-12) among employed US knowledge workers who view AI favorably, after adjusting for general workload and other job and person covariates, and whether that association remains positively associated with burnout above beta = .10 after also adjusting for reported AI productivity gains. The goal is to offer preliminary, transparent evidence that may be of interest to workers and researchers, and possibly to clinical mental health counselors; the study is not intended to provide clinical guidance.

---

## 1. Theoretical Frame and Contribution

### 1.1 Theoretical Anchors
- **Autonomy Paradox (Mazmanian, Orlikowski, & Yates, 2013, *Organization Science*, 24(5), 1337-1357, doi:10.1287/orsc.1120.0806):** Tools adopted to increase individual flexibility and control can evolve into collective and internalized norms of escalated availability and work volume.
- **Attention Residue (Leroy, 2009, *Organizational Behavior and Human Decision Processes*, 109(2), 168-181, doi:10.1016/j.obhdp.2009.04.002):** Rapid switching across unfinished parallel tasks leaves cognitive residue that taxes working memory and increases mental fatigue.
- **Recovery and Psychological Detachment (Sonnentag & Fritz, 2007, *Journal of Occupational Health Psychology*, 12(3), 204-221, doi:10.1037/1076-8998.12.3.204):** Failing to mentally disengage from work during off-hours blocks recovery and is closely linked to exhaustion.
- **Absent Presence and Boundary Control (Kossek et al., 2012, *Journal of Vocational Behavior*, 81(1), 112-128, doi:10.1016/j.jvb.2012.04.003; Roberts & David, 2016, *Computers in Human Behavior*, 54, 134-141, doi:10.1016/j.chb.2015.07.058):** Low-friction mobile prompting allows workers to trigger substantial AI work during family or leisure time, eroding presence even without an external message from a supervisor.

### 1.2 Relationship to 2025 to 2026 Literature
- **Peer-reviewed context:** Fang, Han, & Ma (2026, *Frontiers in Psychology*, 17, doi:10.3389/fpsyg.2026.1922281) systematically reviewed 43 peer-reviewed empirical studies (20 measuring burnout or an established burnout dimension, and 23 examining mechanisms, moderators, proxy outcomes, measurement, or implementation conditions). They concluded that AI is not inherently harmful or beneficial and that its associations with burnout depend on its functional role, implementation, and employee appraisal: assistive AI was generally associated with lower burnout or exhaustion in randomized and pre-post healthcare studies, whereas monitoring and algorithmic-control exposures were associated with greater burnout or related psychosocial strain in observational studies. They also identified gaps such as the lack of longitudinal designs and AI-specific measurement. The present study does not attribute any further claim to this review.
- **Working papers and practitioner studies (not peer-reviewed psychology):** Ranganathan & Ye (Feb 2026, *Harvard Business Review*) observed qualitatively in a ~200-person technology firm that voluntary AI use led to faster pace, broader scope, and longer hours. Bedard, Kropp, Hsu, Karaman, Hawes, & Kellerman (Mar 2026, BCG / *Harvard Business Review*) reported "AI brain fry" among workers overseeing multiple AI outputs (N = 1,488). Jiang, Park, Xiao, & Zhang (Feb 2025, NBER Working Paper 33536, doi:10.3386/w33536) found longer workdays and reduced leisure in US time-diary data in occupations with higher AI exposure.
- **Intended contribution of this study:** A planned single-wave cross-sectional survey aims to examine associations between custom AI work-behavior items (the 12 AIBC items, which are unvalidated) and burnout in an online panel of US knowledge workers who view AI favorably, alongside validated occupational health scales (BAT-12, PHQ-8, IDS Work Intensification, REQ Psychological Detachment, Kossek Boundary Control), while adjusting for general workload (QWI), negative affectivity, job control, job insecurity, and techno-overload.

---

## 2. Hypotheses, Estimands, and Decision Rules

All wording of hypotheses remains subject to Aby Abraham's final approval before OSF registration. Because this is a one-wave cross-sectional study, every hypothesis is stated in strictly **associational** terms.

### 2.1 Primary Predictor Construct (AI Intensification and Boundary-Erosion Composite, AIBC)
To keep H1 a single planned primary test without multiplicity across three separate behavioral facets, the primary predictor (**AI Intensification and Boundary-Erosion Composite**, standardized `AIBC_z`; renamed on December 28, 2026, so that the predictor name does not reuse "strain", which describes the outcome) is the unit-weighted mean of the three standardized AI behavioral sub-scores:
1. **AI Time-Refill (TR, 4 items, past month; wording finalized December 28, 2026):** 2 internal self-driven refill items + 2 external workplace refill items (covering expectations stated directly or unspoken).
2. **Parallel AI Thread / Agent Orchestration (PA, 4 items, past month; wording finalized December 28, 2026):** Concrete past-month frequency and intensity of managing concurrent AI chats, workflows, or agents.
3. **Off-Hours AI Prompting (OH, 4 items, past month; wording finalized December 28, 2026):** Concrete past-month frequency of initiating or checking AI tasks during meals, family time, evenings, or days off.

Each behavioral sub-score is equally weighted inside AIBC. Validated anchor scales serve as (a) convergent/mechanism anchors in Tier 2/Tier 3 analyses: REQ Psychological Detachment and Kossek Boundary Control are treated as mechanism anchors, while IDS Work Intensification, whose official items use a 5-year change stem, is treated as a general work-intensification convergent correlate rather than a past-month mechanism and (b) parallel validated-scale checks confirming whether the paradox pattern holds on established occupational health instruments.

### 2.2 Proposed Hypotheses for Pre-Registration
- **H1 (Tier 1, Primary Test; alias `P1` in code):** Among employed US knowledge workers who view AI favorably and use it comfortably at work, higher scores on the AI Intensification and Boundary-Erosion Composite (AIBC: time-refill, parallel AI thread/agent orchestration, and off-hours AI prompting) will be positively associated with burnout (BAT-12 total score), after adjusting for the pre-specified primary adjustment set (general workload [QWI], negative affectivity, job control, job insecurity, weekly work hours, supervisory role, occupation group, AI use intensity, AI mandate, age, gender, and block order). The count of concurrent AI chats, workflows, or agents is deliberately excluded from the primary adjustment set because PA_1 measures the same behavior, so adjusting for it would partial out part of the exposure (overcontrol); it is retained as a descriptive context variable and Tier 3 subgroup variable.
- **H2 (Tier 1b, Persistence Robustness Check on H1, Conditional on H1):** After additionally adjusting for perceived AI productivity benefits (6 custom items informed by Davis, 1989, covering time-saved and new-capability gains; unvalidated), AIBC will remain positively associated with BAT-12 above the smallest effect size of interest (standardized beta >= .10). *(Wording aligned with the coded three-way SESOI verdict; pending PI confirmation.)* H2 is a covariate-adjustment robustness check, not a mediation or trade-off test, and is assigned a verdict only if H1 is supported or inconclusive. Both H1 and H2 slopes are reported, and the **H2/H1 attenuation ratio** (descriptive only, computed from unstandardized common-row slopes with 2,000-resample percentile bootstrap 95% CI) is reported only when the unrounded common-row H1 slope is positive and its 95% HC3 CI excludes 0.
- **Secondary Checks (Tier 2, labeled secondary; Holm-Bonferroni correction applied across this family of 6 tests):**
  - **P1-inc (Incremental Validity Beyond Techno-Overload):** H1 model plus Techno-overload (Ragu-Nathan et al., 2008, 5 items), reporting standardized beta (with secondary SESOI check against .10), signed semipartial r with 2,000-resample percentile bootstrap 95% CI [L, U], derived unique R-squared 95% CI (0 if [L, U] spans 0, else [min(L^2, U^2), max(L^2, U^2)]), VIF, and the AIBC-techno-overload correlation.
  - **PHQ-8 Secondary Outcome:** H1 model with depressive symptoms (PHQ-8 total) as the outcome.
  - **Validated Convergent and Mechanism Links:** Adjusted associations of AIBC with IDS Work Intensification (general 5-year convergent correlate; expected positive), REQ Psychological Detachment (expected negative), and Kossek Boundary Control (expected negative), plus the joint association of IDS and REQ (reversed, as non-detachment) with BAT-12, tested with a joint Wald test that both coefficients are zero.
- **Exploratory / Descriptive (Tier 3, CIs only, no hypothesis tests):** Separate adjusted associations for the three behavioral sub-scores (TR internal vs. TR external, PA, OH), split perceived-benefit sub-scores (time-saved vs. new-capability), BAT-12 subscales, BAT-9 sensitivity (excluding the 3 cognitive-impairment items), and no-negative-affectivity sensitivity.

### 2.3 Effect Size Definition and Three-Way Decision Rule
- **Effect size:** Standardized regression coefficient (beta: SD change in BAT-12 per 1 SD change in AIBC, holding covariates constant, from OLS with HC3 heteroskedasticity-consistent standard errors). Smallest effect size of interest (SESOI) is **beta = .10** (and unique R-squared = .02 for P1-inc). Unstandardized slopes (BAT-12 or PHQ-8 points per 1 SD of AIBC) are also reported for interpretability.
- **One three-way decision rule (applied to H1 and reused for H2 conditional on H1):**
  - **Supported:** The point estimate is positive and the lower limit of the 95% HC3 CI is **>= .10**.
  - **Not supported:** The 95% HC3 CI lies entirely within **[-.10, .10]**.
  - **Inconclusive:** Anything else (including a CI that excludes 0 but includes values below .10). "Inconclusive" is never treated as evidence of a zero association.
- **Operating characteristics note:** At N = 270 with ~15 covariates, 80% power for the point-null hypothesis (H0: beta = 0) is achieved around standardized beta ~ .17 to .18, and the 95% CI half-width is roughly .11 to .13. Consequently, clearing the planned SESOI verdict (95% CI lower bound >= .10) typically requires an observed beta around .21 to .23, and true effects near .10 to .18 will frequently classify as Inconclusive. Both benchmarks are stated transparently in advance.

---

## 3. Design, Sampling Frame, and Recruitment

### 3.1 Study Design
- **Design:** Cross-sectional, single-wave online survey (~15.0 minutes main; ~16.0 minutes pilot with 1 minute of timing/clarity feedback).
- **Anti-bias block counterbalancing:** After consent and eligibility screening, participants are randomized 1:1 (stored in embedded data `BlockOrder`) to:
  - **Order A:** AI Productivity Gains & Past-Month AI Behaviors -> Validated Mechanism Anchors (IDS, REQ, Boundary Control) -> Outcomes (BAT-12, PHQ-8) -> Controls & Demographics.
  - **Order B:** Outcomes (BAT-12, PHQ-8) -> Validated Mechanism Anchors (IDS, REQ, Boundary Control) -> AI Productivity Gains & Past-Month AI Behaviors -> Controls & Demographics.
- **Why this structure:** Separating AI gains and past-month behavioral frequency items from burnout/detachment ratings, and counterbalancing their order, reduces demand characteristics and thesis-guessing. Two instructed-response attention checks are distributed across the survey: ATTN_1 sits inside the Validated Mechanism Anchors block, which is the middle block in both Order A and Order B, and ATTN_2 sits in the later controls block.

### 3.2 Eligibility Criteria (Screener)
To focus recruitment on the intended population, the study screens for frequent, favorable, comfortable AI knowledge workers (planning assumption of roughly 15% to 25% eligibility, to be checked in the timing pilot) and measures concurrent agents/threads as a continuous descriptive variable. For context, recent sources report that 38.2% of employed US adults aged 18-64 used generative AI for work in Q4 2026 (Bick, Blandin, & Deming, Real-Time Population Survey, FRED series RPSGENAIUSAGESHAREWORK, https://fred.stlouisfed.org/series/RPSGENAIUSAGESHAREWORK), that 32% of US employees used AI in their role a few times a week or more in Q3 2026 (Gallup, survey of August 5-19, 2026, https://www.gallup.com/workplace/716585/ai-changing-employees-spend-time-work.aspx), and that "Frontier Professionals", the most advanced AI users who use agents for multi-step workflows and build multi-agent systems, were 16% of the AI users Microsoft surveyed (Microsoft, 2026 Work Trend Index Annual Report, https://aka.ms/2026WorkTrendIndexAnnualReportPDF). These figures describe AI use in general and do not directly estimate this study's eligibility rate.
1. Age 18 or older, residing in the United States.
2. Employed full-time (30+ hours/week) in knowledge, professional, technical, creative, analytical, or managerial work.
3. Uses AI tools for work at least several times per week (`SCR_AIFREQ` >= 3, locked).
4. **PRO (favorable attitude toward AI):** A single agreement item, "Overall, I view AI favorably as a part of my work." Eligible if `SCR_PRO` >= 4 (Agree or Strongly agree; locked).
5. **AWCI (AI work comfort/competence):** "I feel comfortable and competent using AI in my work." (Wording finalized by Aby Abraham on December 28, 2026.) Rated on a 1 = Strongly disagree to 5 = Strongly agree scale. Eligible if `SCR_AWCI` >= 4 (Agree or Strongly agree; locked).

*Honest generalization limit:* Because eligibility selects on favorable attitude (PRO) and comfort (AWCI), those variables act as potential colliders in the DAG (Rohrer, 2018, doi:10.1177/2515245917745629). Results generalize only to employed US knowledge workers who view AI favorably and use it comfortably, not to reluctant users or the general US workforce.

### 3.3 Honest Sampling Strategy (Stratified Hybrid Option)
- **No claim of national representativeness:** The study uses a stratified online panel sample rather than a probability-based panel, and it makes no claim of national representativeness. For context, NSF's TESS program states that it "has suspended operations and is not accepting new proposals" (https://tessexperiments.org/, accessed December 28, 2026).
- **Primary Sample (Sample 1, N = 270 retained + N = 40 timing pilot):** Prolific (participant compensation of $12/hr; or CloudResearch Connect), stratified by full-time US knowledge-work occupation, managerial/professional role, and income brackets where pool size permits. Framed honestly as a stratified online panel sample, to be preregistered before main data collection (Landers & Behrend, 2015, doi:10.1017/iop.2015.13; Peer et al., 2022, doi:10.3758/s13428-021-01694-3; Douglas et al., 2023, doi:10.1371/journal.pone.0279720).
- **Possible Future Phase 2 (not part of the initial IRB package or OSF registration): Purposive Replication Sample (Sample 2, N = 60 to 80).** A later, separately reviewed phase could recruit a purposive sample via controlled invite links on LinkedIn, alumni networks, and professional AI communities. It is excluded from the initial IRB submission and from this OSF registration so that the initial review can remain in the exempt category. If pursued later, it would need its own IRB review, and any raffle email collection would be kept separate and unlinked from survey responses, because identifiable contact data linked to mental health scores could move the review to expedited review. A Sample 2 analysis would use a reduced model with about 3 covariates, because N = 60 to 80 cannot support the full primary adjustment set.

---

## 4. Measures, Verified Citations, and Clock (~15.0 Minutes)

### 4.1 Block List and Estimated Timing

| Block | Measure / Content | Items | Est. Min | Status / Permissions |
|---|---|---:|---:|---|
| 1. Consent & Screener | Informed consent (first screen), AI definition, US adult, full-time, knowledge work, AI frequency, PRO, AWCI | ~9 | 1.3 | Custom screener; IRB approval required |
| 2. AI Gains (custom, informed by Davis, 1989) | Perceived productivity benefits: 3 time-saved + 3 new-capability | 6 | 0.7 | Custom items informed by the perceived usefulness construct of Davis (1989, doi:10.2307/249008); unvalidated; wording finalized by Aby Abraham on December 28, 2026 |
| 3. AI Paradox Behaviors | Time-refill (4: 2 internal, 2 external), Parallel AI threads/agents (4), Off-hours prompting (4); past month | 12 | 1.5 | Custom behavioral items; wording finalized by Aby Abraham on December 28, 2026; unvalidated |
| 4. Validated Mechanisms | IDS Work Intensification (5), ATTN_1 attention check, REQ Psych. Detachment (4), Kossek Boundary Control (3) | 13 | 1.5 | Validated scales (DOIs below); **confirm author/publisher permissions before fielding** |
| 5. Primary & Secondary Outcomes | BAT-12 (12), PHQ-8 (8; no self-harm item; support resources in debrief) | 20 | 2.0 | Validated scales (DOIs below); confirm terms |
| 6. Core Controls | QWI (5), Techno-overload (5), Mini-IPIP Neuroticism (4, own accuracy-scale matrix), Job Control (3), Job Insecurity (2), ATTN_2 | 20 | 2.3 | Validated controls; **confirm permissions before fielding** |
| 7. Work & AI Context | Weekly hours, supervisory role, occupation, AI intensity, concurrent agents (numeric), mandate | 6 | 1.0 | Factual context items |
| 8. Demographics & Debrief | Age, gender, income bracket, job tenure (see note below), remote/hybrid, debrief | 6 | 1.0 | Standard demographics |
| **Sum of planned blocks** | | **~94** | **~11.7** | **Working clock planned at 15.0 min main (16.0 min pilot)** to account for realistic reading/grid pace |


Job tenure in the current job (`QID35`) is recorded as 1 = "Less than 1 year", 2 = "1 to 2 years", 3 = "3 to 4 years", and 4 = "5 or more years". The categories "3 to 4 years" and "5 or more years" replace the earlier "3 to 5 years" and "More than 5 years", allowing respondents with less than 5 years in their current job to be distinguished.

### 4.1a Recall Windows by Measure

| Measure | Recall window / stem | Role |
|---|---|---|
| Screener AI frequency, PRO, AWCI | Current / general | Eligibility |
| Perceived AI productivity benefits (6 custom items) | General current agreement | H2 covariate |
| Time-refill (TR), Parallel AI (PA), Off-hours AI (OH): AIBC | Past month | Primary predictor |
| IDS Work Intensification | Official "In the last five years..." change stem (Kubicek et al., 2015), with a note for respondents in their current job less than 5 years | General work-intensification convergent correlate (not a past-month mechanism) |
| REQ Psychological Detachment | General off-job time (official stem) | Mechanism anchor |
| Kossek Boundary Control | General current | Mechanism anchor |
| BAT-12 | General current frequency | Primary outcome |
| PHQ-8 | Past 2 weeks | Secondary outcome |
| QWI, Techno-overload, Job Control, Job Insecurity | General current (official stems) | Covariates |
| Mini-IPIP Neuroticism | "As you generally are now" | Covariate |
| Work context and demographics | Current | Covariates / descriptive |

### 4.2 Validated Scales and Verified DOIs (Permissions to Confirm Before Fielding)
*Note: Confirm author/publisher reuse permissions before launching the pilot.*

1. **Burnout Assessment Tool (BAT-12; Primary Outcome):** Schaufeli, Desart, & De Witte (2020), *Int. J. Environ. Res. Public Health*, 17(24), 9495, `doi:10.3390/ijerph17249495`. 12 items, 5-point frequency scale (1 = never to 5 = always). Primary score: BAT-12 total mean. Subscales and export tags: items 1-3 Exhaustion (`BAT_EX_1..3`), 4-6 Mental Distance (`BAT_MD_1..3`), 7-9 Cognitive Impairment (`BAT_CI_1..3`), 10-12 Emotional Impairment (`BAT_EI_1..3`). When inserting official BAT-12 wording, map items by subscale content (not raw row number), because the English short-form stars and Manual Table 33 present Cognitive and Emotional Impairment in different orders. Sensitivity: study-specific BAT-9 = Exhaustion + Mental Distance + Emotional Impairment, excluding the 3 cognitive-impairment items (`BAT_CI_1..3`).
2. **Patient Health Questionnaire (PHQ-8; Secondary Outcome):** Kroenke et al. (2009), `doi:10.1016/j.jad.2008.06.026`. 8 items, 4-point frequency scale (0 = not at all to 3 = nearly every day); the Qualtrics prototype recodes exported values from 1-4 to 0-3, and the analysis script asserts that all PHQ-8 values are <= 3. Sum 0-24, pro-rated if at most 1 item is missing. Omits the self-harm item; the debrief includes the 988 Lifeline, Crisis Text Line, and SAMHSA National Helpline, plus a statement that the survey is not a clinical assessment.
3. **Intensification of Job Demands Scale (IDS), Work Intensification Subscale:** Kubicek, Paškvan, & Korunka (2015), *Eur. J. Work Organ. Psychol.*, 24(6), 898-913, `doi:10.1080/1359432X.2014.979160`. 5 items, 5-point scale (1 = no, not at all to 5 = yes, completely). The official items begin "In the last five years..."; this stem is kept unchanged (decision approved December 28, 2026), with a brief note asking respondents who have been in their current job for less than five years to answer about the time since they started. IDS is therefore labeled a general work-intensification convergent correlate, not a past-month mechanism. Confirm author/publisher permission before fielding.
4. **Recovery Experience Questionnaire (REQ), Psychological Detachment Subscale:** Sonnentag & Fritz (2007), *J. Occup. Health Psychol.*, 12(3), 204-221, `doi:10.1037/1076-8998.12.3.204` (APA). 4 items, 5-point Likert (1 = I do not agree at all to 5 = I fully agree). Confirm APA/author permission terms before fielding.
5. **Boundary Control Scale:** Kossek et al. (2012), *J. Vocat. Behav.*, 81(1), 112-128, `doi:10.1016/j.jvb.2012.04.003` (Elsevier). 3 items, 5-point Likert. Confirm publisher/author terms before fielding.
6. **Quantitative Workload Inventory (QWI; Primary Workload Control):** Spector & Jex (1998), `doi:10.1037/1076-8998.3.4.356`. 5 items, 5-point calendar-frequency scale (1 = Less than once per month or never to 5 = Several times per day). Confirm free academic use, attribution, copyright notice, and result-sharing terms before fielding.
7. **Techno-Overload Subscale (Incremental Validity Control):** Ragu-Nathan et al. (2008), `doi:10.1287/isre.1070.0165`. 5 items, 5-point Likert. Confirm permission before fielding.
8. **Negative Affectivity Control:** Mini-IPIP Neuroticism, Donnellan, Oswald, Baird, & Lucas (2006), *Psychological Assessment*, 18(2), 192-203, `doi:10.1037/1040-3590.18.2.192`. 4 items administered in their own matrix on the official accuracy scale (1 = Very Inaccurate to 5 = Very Accurate). Locked item-to-tag mapping: `NEUR_1` = Mini-IPIP item 4 ("Have frequent mood swings", +), `NEUR_2` = item 9 ("Am relaxed most of the time", reverse-keyed), `NEUR_3` = item 14 ("Get upset easily", +), `NEUR_4` = item 19 ("Seldom feel blue", reverse-keyed). Public-domain IPIP items.
9. **Job Control & Job Insecurity Controls:** Reduced Work Design Questionnaire (WDQ) autonomy items, Morgeson & Humphrey (2006), *Journal of Applied Psychology*, 91(6), 1321-1339, `doi:10.1037/0021-9010.91.6.1321` (3 items; confirm APA terms). Job insecurity: 2-item subset of the 4-item Job Insecurity Scale (De Witte, 2000), as psychometrically evaluated by Vander Elst, De Witte, & De Cuyper (2014; online 2013), *European Journal of Work and Organizational Psychology*, 23(3), 364-380, `doi:10.1080/1359432X.2012.745989`; the 2-item subset is a reduction of the validated 4-item scale and is reported as such. Exact WDQ autonomy facet/items, exact 2 JIS items, reverse keys, and written permissions remain open to finalize before the pilot.
10. **Perceived AI Productivity Benefits (H2 Covariate; custom items informed by Davis, 1989; unvalidated):** Davis (1989), *MIS Quarterly*, 13(3), 319-340, `doi:10.2307/249008`. Six custom items (wording finalized by Aby Abraham on December 28, 2026) informed by Davis's perceived usefulness construct, splitting time-saved gains (3 items) and new-capability gains (3 items). Only `BEN_TIME_2` closely tracks a Davis item, so the block is not described as adapted from Davis (1989). Reliability (alpha, and omega if feasible) and factor structure of the two 3-item sub-facets will be reported.

### 4.3 Custom AI Items: Final Wording Approved by Aby Abraham (December 28, 2026)

*Aby Abraham finalized and approved all 18 custom AI items and the AWCI screener item on December 28, 2026. Later the same day, he approved five revisions (`BEN_TIME_1`, `TR_INT_2`, `PA_4`, `OH_3`, `OH_4`) that keep each item focused on one observable behavior and avoid overlap with burnout or psychological detachment items. The wording below includes those approved revisions.*

**Top-of-survey AI definition:** At the start of the survey, "AI" is defined once as modern AI tools and agents, covering both generative AI assistants (such as ChatGPT, Claude, and Copilot) and agentic AI workflows and agents. Individual items therefore say "AI" rather than repeating "generative AI". The definition is shown immediately after informed consent.

**Block 1 screener, AWCI (AI work comfort/competence):** "I feel comfortable and competent using AI in my work." (1 = Strongly disagree to 5 = Strongly agree; eligible if >= 4)

**Block 2: Perceived AI Productivity Benefits (6 custom items informed by Davis, 1989; unvalidated; 1 = Strongly disagree to 5 = Strongly agree)**
- *Time-Saved Gains (3 items):*
  1. `BEN_TIME_1`: "Using AI consistently saves me time on routine work tasks."
  2. `BEN_TIME_2`: "AI helps me finish my work noticeably faster than I was able to without it."
  3. `BEN_TIME_3`: "AI frees up multiple hours in my typical workweek that used to go to manual work."
- *New-Capability Gains (3 items):*
  4. `BEN_CAP_1`: "AI enables me to take on types of work I could not realistically do on my own before."
  5. `BEN_CAP_2`: "Using AI improves the quality or depth of what I can produce at work."
  6. `BEN_CAP_3`: "AI expands the range of problems I am able to solve in my role."

**Block 3A: Freed Time Refilled (TR; 4 items, past month, 1 = Never to 5 = Very often)**
- *Internal / Self-Driven Refill (2 items):*
  1. `TR_INT_1`: "When AI saved you time on a task in the past month, how often did you replace that time with specific other work?"
  2. `TR_INT_2`: "In the past month, how often did you set higher daily or weekly output goals for yourself because you had AI available?" *(Note: captures repeatable goal-setting attributed by the respondent to AI availability, rather than purely unattributed behavior.)*
- *External / Workplace Refill (2 items):*
  3. `TR_EXT_1`: "In the past month, how often was time you saved using AI absorbed by additional requests or higher output expectations from your workplace?"
  4. `TR_EXT_2`: "In the past month, how often did you feel an expectation at work, whether stated directly or unspoken, to deliver more because AI tools are available?"

**Block 3B: Parallel AI Thread / Agent Orchestration (PA; 4 items, past month, 1 = Never to 5 = Very often)**
  1. `PA_1`: "In the past month, how often did you run or monitor multiple AI chats, workflows, or agents at the same time?"
  2. `PA_2`: "In the past month, how often did you switch back and forth between several active AI-assisted workstreams within the same hour?"
  3. `PA_3`: "In the past month, how often did managing parallel AI outputs feel like supervising several unfinished tasks at once?"
  4. `PA_4`: "In the past month, how often did you jump from one AI-assisted project to another before finishing or refining the first one?"

**Block 3C: Off-Hours AI Prompting & Presence Erosion (OH; 4 items, past month, 1 = Never to 5 = Very often)**
  1. `OH_1`: "In the past month, how often did you send a quick prompt or kick off an AI work task outside your regular work hours?"
  2. `OH_2`: "In the past month, how often did you check on or follow up with an AI work task during meals, family time, or personal downtime?"
  3. `OH_3`: "In the past month, how often did you use your phone or computer to start or adjust an AI work task while off the clock?"
  4. `OH_4`: "In the past month, how often did you check on an AI work task running in the background after your workday ended?"

---

## 5. Analysis Plan (Planned for OSF Pre-Registration Before Main Data Collection)

1. **Scoring and Missing Data:** Reverse-score negatively keyed items (e.g., REQ Detachment when computing non-detachment, reverse-keyed Mini-IPIP items). Scale scores require at least 75% answered items. AIBC requires all 3 behavioral sub-scores present (each computed if at least 3 of 4 items are answered). Remaining item-level missingness handled via complete-case primary check alongside sensitivity multiple imputation (20 imputations) in the main study.
2. **Planned Quality Exclusions for Pre-Registration (applied sequentially):**
   - Qualtrics Preview or Test rows (`Status` = 1 or 2) removed first. Duplicate `PROLIFIC_PID` (rank eligible complete submissions ahead of routed Finished=1 screen-outs or incomplete attempts, keeping earliest StartDate).
   - Ineligible per screener (not full-time US knowledge worker, AI use below threshold, or below PRO/AWCI thresholds).
   - Incomplete primary predictor (AIBC) or primary outcome (BAT-12).
   - Failed either of 2 instructed-response attention checks.
   - Speeders: completion time below a fixed cutoff equal to 40% of the median duration in the N = 40 timing pilot (`PILOT_SPEEDER_CUTOFF_SEC`, locked before main launch; not recomputed from the main sample).
   - Straight-liners: zero variance across the 12 BAT-12 items or across the 12 AI behavioral items.
3. **Primary Model (H1 / P1):** OLS regression of z-scored BAT-12 total on z-scored AIBC and the primary adjustment set (QWI, Mini-IPIP Neuroticism, Job Control, Job Insecurity, weekly hours, supervisory role, occupation group, AI intensity, mandate, age, gender, BlockOrder; concurrent agents excluded to avoid overcontrol), using **HC3 robust standard errors** and 95% CIs.
4. **Robustness Model (H2):** Adds z-scored Perceived Productivity Benefits (6 custom benefit items informed by Davis, 1989) to the H1 model. Reports H1 beta, H2 beta, benefits beta, **H2/H1 attenuation ratio** with percentile bootstrap 95% CI (2,000 resamples, fixed seed; descriptive only; computed from unstandardized slopes on the common complete-case rows of H1 and H2, with raw BAT-12 as the outcome and `AIBC_z` as the predictor; reported only when the unrounded common-row H1 slope is greater than 0 and the unrounded lower bound of its 95% HC3 CI is greater than 0), VIFs, and zero-order correlations.
5. **Secondary & Sensitivity Models:**
   - **P1-inc:** H1 + Techno-overload (5 items); reports beta, squared semipartial correlation (unique R-squared), VIF, and correlation between AIBC and Techno-overload.
   - **PHQ-8:** H1 model with z-scored PHQ-8 total as outcome.
   - **No-negative-affectivity sensitivity:** H1 and H2 without Mini-IPIP Neuroticism (reported alongside primary models; neither is labeled automatically conservative).
   - **No-AI-intensity sensitivity:** H1 without AI use intensity, because AI intensity could be an upstream confounder or a proxy for the exposure.
   - **Multiple imputation:** 20 imputations with Rubin's rules if more than 2% of analytic rows have covariate missingness.
   - **Tier 2 multiplicity:** Holm-Bonferroni adjusted p-values across the 6 Tier 2 tests.
   - **BAT-9 sensitivity:** H1 excluding the 3 cognitive-impairment items of BAT-12 (`BAT_CI_1..3`, items 7-9).
   - **Causal-language rule:** Strictly associational language ("was associated with", "higher scores went with"). No causal verbs ("caused", "led to", "drove") and no claim of national representativeness or verified "high performer" status.

---

### 5.6 Limitations Noted in Advance
- **Common-method variance:** No marker variable is included, to protect the 15-minute clock. To limit common-method and order effects, the survey uses randomized block order (`BlockOrder`, reported as a covariate and tested for order effects), separates the AI behavior blocks from the outcome blocks with the validated mechanism block between them, and distributes attention checks. Results will be described with honest single-source, cross-sectional limitation language.
- **Custom items:** The 12 AIBC behavioral items and 6 perceived-benefit items are custom and unvalidated; the study is an associational study using preliminary custom behavioral items, not a validated scale.
- **IDS timeframe:** IDS uses a 5-year change stem, so it is interpreted as a general convergent correlate.

## 6. Survey Platform and Stopping Rule

*Eligibility screening:* Eligibility screening is planned in two stages. The recruitment platform has not yet been chosen (Prolific or CloudResearch Connect). First, the chosen platform's prescreen filters will limit access to the survey using the basic eligibility criteria that the platform supports, such as residing in the United States and being employed full-time. Second, respondents who give informed consent (QID1; FL_12 ends the survey at FL_13 if consent is not given) complete the in-survey Qualtrics screener. This screener rechecks US residence and age 18 or older, full-time employment, and knowledge work (QID2), and applies the study-specific criteria: AI use for work at least several times per week (QID4; SCR_AIFREQ >= 3), favorable attitude toward AI (QID5; SCR_PRO >= 4), and comfort and competence using AI at work (QID5; SCR_AWCI >= 4). If any criterion is not met or any screener answer is missing, branch FL_4 ends the survey at FL_5 before the main survey, and the respondent does not receive the completion code. Compensation for respondents who are screened out will follow the chosen platform's policy and will be specified in the IRB materials and preregistration before launch.

*Survey platform note:* The Qualtrics prototype contains 29 question objects and is planned to display an on-screen completion code in the End-of-Survey message of `FL_11` (Complete), rather than using end-of-survey redirects. Qualtrics Free Accounts cap total recorded responses at 500 per user, including screened-out and deleted responses. Because the planned N = 270 main plus N = 40 pilot equals 310 eligible completions, and screener eligibility is expected to be roughly 15% to 25%, platform prescreening on basic criteria is intended to reduce the number of ineligible respondents who enter Qualtrics. Screen-outs in the Qualtrics screener still count toward this cap. The timing pilot will be used to assess the remaining in-survey screen-out rate and whether a licensed Qualtrics account or another survey platform is needed.

*Stopping rule:* Recruitment stops when N = 270 retained analytic responses (post-quality analytic N) are reached or the fixed recruitment ceiling set at the pilot gate is reached, whichever comes first. No post-hoc top-up recruitment after outcomes are inspected.

---

## 7. Steps Before Registration

Before this protocol is preregistered or submitted to IRB:
1. **Aby wording review:** Complete. Aby Abraham finalized and approved all 18 custom items (6 custom benefit items informed by Davis, 1989; 12 AI behavioral items) and the AWCI screener item on December 28, 2026, and approved five item revisions later that day. Still open: confirm final wording of H1/H2.
2. **Scale permissions:** Confirm author/publisher permissions for IDS (Kubicek et al., 2015), REQ (Sonnentag & Fritz, 2007), Kossek Boundary Control (2012), QWI (Spector & Jex, 1998), Techno-overload (Ragu-Nathan et al., 2008), Mini-IPIP (public domain), WDQ items, and the Job Insecurity Scale.
3. **Survey prototype check:** The QSF was imported into Qualtrics, and a 4-response preview export passed `--mode preview` schema validation on December 28, 2026 (deposited in this repository as `analysis/data/qualtrics_preview_export_researcher_test_deidentified.csv`, with ResponseId values blanked).
4. **IRB & CITI:** Complete CITI Social & Behavioral Research training and obtain IRB determination before recruiting any human participants.

---

## 8. Conflict of Interest Disclosure

This is a self-funded study. The Principal Investigator, Aby Abraham, is employed part-time as Director of AI Adoption at Spej. Spej provides no funding for this study and has no access to the data and no editorial control over the hypotheses, analyses, interpretation, or manuscript. This potential conflict of interest is disclosed here and in the OSF preregistration.

---

## 9. AI Assistance Disclosure

This study was designed and directed by Aby Abraham with assistance from several AI tools. Grok Bot assisted with literature and citation verification, power and budget modeling, drafting placeholder survey items (subsequently rewritten and finalized by Aby Abraham on December 28, 2026), building the Qualtrics survey file, and writing and testing the pre-registration synthetic-data analysis pipeline. A separate Grok Bot instance configured as an adversarial review panel critiqued the design and items. OpenAI Codex and Anthropic Claude Code were used to independently cross-check the survey file and analysis code and to help implement corrections. All AI output was reviewed by Aby Abraham, and all research hypotheses, final item wording, methodological decisions, interpretation, and manuscript wording remain his responsibility. AI is never used to generate or alter participant data, and participant data are never entered into external AI tools. On December 28, 2026, Aby Abraham reviewed, rewrote, and finalized the survey items, and he approved all methodological decisions. Citations and DOIs were checked against Crossref records by AI tools under Aby Abraham's direction, and the analysis outputs were checked for reproducibility across independent reruns by those tools and by the automated GitHub Actions workflow. Aby Abraham reviewed the materials before release.
