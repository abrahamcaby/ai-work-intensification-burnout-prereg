# Qualtrics Import and Testing Guide (v23)

**Survey file:** `survey/ai_paradox_v23_prototype.qsf` (29 question objects, on-screen completion code planned for the FL_11 End-of-Survey message, no end-of-survey redirects)
**Scale anchor and scoring key:** `survey/scale_anchor_scoring_key_v23.json`

The survey file in this repository is a shareable copy. Qualtrics account identifiers (survey ID, owner ID, creator ID, and brand ID) have been replaced with neutral placeholders, and Qualtrics assigns new identifiers when the file is imported. The questions, blocks, survey flow, and survey options are unchanged.

## Platform Notes

- **Question count:** The survey uses 29 question objects, within the 30-question limit of Qualtrics Free Accounts. Related items are grouped into matrices and form fields (for example, the three Yes/No screeners form one matrix, `QID2`), without dropping any measure.
- **Completion codes:** End-of-survey redirects are not used. The on-screen completion code (`REPLACE_COMPLETION_CODE`) is to be displayed only in the End-of-Survey message of `FL_11` (Complete), which participants reach after submitting the debrief (`QID22`). Participants copy this code into the recruitment platform.
- **Eligibility screening:** Eligibility screening is planned in two stages. The recruitment platform has not yet been chosen (Prolific or CloudResearch Connect). First, the chosen platform's prescreen filters will limit access to the survey using the basic eligibility criteria that the platform supports, such as residing in the United States and being employed full-time. Second, respondents who give informed consent (QID1; FL_12 ends the survey at FL_13 if consent is not given) complete the in-survey Qualtrics screener. This screener rechecks US residence and age 18 or older, full-time employment, and knowledge work (QID2), and applies the study-specific criteria: AI use for work at least several times per week (QID4; SCR_AIFREQ >= 3), favorable attitude toward AI (QID5; SCR_PRO >= 4), and comfort and competence using AI at work (QID5; SCR_AWCI >= 4). If any criterion is not met or any screener answer is missing, branch FL_4 ends the survey at FL_5 before the main survey, and the respondent does not receive the completion code. Compensation for respondents who are screened out will follow the chosen platform's policy and will be specified in the IRB materials and preregistration before launch.
- **Response cap:** Qualtrics Free Accounts cap total recorded responses at 500 per user, including deleted and screened-out responses. Because the planned N = 270 main plus N = 40 pilot equals 310 eligible completions, platform prescreening on basic criteria is intended to reduce the number of ineligible respondents who enter Qualtrics. Screen-outs in the Qualtrics screener still count toward this cap. The timing pilot will be used to assess the remaining in-survey screen-out rate and whether a licensed Qualtrics account or another survey platform is needed.
- **Other free-account limits:** Free accounts do not include Qualtrics quotas, built-in screen-out tracking, ballot-box-stuffing prevention, bot detection, custom HTML/JS, or removal of the "powered by Qualtrics" end banner. Survey Flow branch logic, the Block Randomizer, Embedded Data, and numeric CSV exports are supported. Duplicate `PROLIFIC_PID` handling is enforced in `02_clean_and_analyze.py`.

## Numeric Form Fields (`QID21`)

**Export column names:** without export tags, Qualtrics exports the three fields of `QID21` as `NUM_CONTEXT_1` (weekly hours), `NUM_CONTEXT_2` (concurrent AI chats, workflows, or agents), and `NUM_CONTEXT_3` (age). `02_clean_and_analyze.py` renames them to `HOURS_WK`, `CONCURRENT_AGENTS`, and `AGE` automatically. Each field accepts numbers only.

**Optional ranges:** the intended ranges are not stored in the QSF. To have Qualtrics enforce them, open `QID21`, use the form field validation settings, and set whole numbers: hours 0 to 100, concurrent AI 0 to 30, age 18 to 99. Either way, `02_clean_and_analyze.py` sets out-of-range values to missing and reports the counts (preview mode fails its range check if any are found).

## Step 1: Import the `.qsf` File into Qualtrics
1. Log in to Qualtrics.
2. Click **Create new project**, then **Survey**, then **Get started**.
3. Give the project a name (for example, `AI Work Paradox v23`), choose **Import a QSF file**, select `survey/ai_paradox_v23_prototype.qsf`, and click **Create project**.

## Step 2: Verify Consent, Eligibility, Randomization, Recodes, and Privacy
Open **Survey Flow** and **Survey Options** and confirm each element:
1. **Embedded Data (top of flow):** Confirm `PROLIFIC_PID`, `STUDY_ID`, `SESSION_ID`, and `BlockOrder` are present.
2. **Standalone consent first:** Confirm `QID1` (informed consent) is on its own first block with **Force Response = ON**, followed by branch `FL_12` that ends the survey whenever `QID1` Choice 1 ("Yes, I consent to participate") is **Not Selected**, so that neither "No" nor a blank submission reaches the AI definition, screeners, BAT-12, or PHQ-8.
3. **Affirmative eligibility branch:** Confirm `QID23` (AI definition) and all three screener objects (`QID2` Yes/No matrix, `QID4` AI frequency, `QID5` PRO/AWCI matrix) have **Force Response = ON**, and that branch `FL_4` uses **Not Selected** logic requiring US adult = Yes, full-time = Yes, knowledge work = Yes, `SCR_AIFREQ` >= 3, `SCR_PRO` >= 4, and `SCR_AWCI` >= 4.
4. **Block Randomizer (1:1 counterbalancing):** Confirm `FL_6` is set to **Randomly present 1 of the following elements** with **Evenly Present Elements** checked:
   - *Order A:* `BlockOrder = OrderA_AI_First`, then AI Gains and Behaviors, Validated Mechanisms (with `ATTN_1`), and Outcomes.
   - *Order B:* `BlockOrder = OrderB_Outcomes_First`, then Outcomes, Validated Mechanisms (with `ATTN_1`), and AI Gains and Behaviors.
5. **Numeric recode values:** Confirm PHQ-8 (`QID15`) recodes to **0, 1, 2, 3**; `CONSENT` (`QID1`) and `SCR_BIN` (`QID2`) recode to **1 = Yes, 0 = No**; `WORK_BIN` (`QID26`) recodes to **0 = No, 1 = Yes**; and nominal categories (`OCC_GROUP`, `GENDER`, `INCOME`, `REMOTE`, `TENURE`) export as numeric codes `1..K` (mapped to labels in `02_clean_and_analyze.py`). Job tenure in the current job (`QID35`) is recorded as 1 = "Less than 1 year", 2 = "1 to 2 years", 3 = "3 to 4 years", and 4 = "5 or more years". The categories "3 to 4 years" and "5 or more years" replace the earlier "3 to 5 years" and "More than 5 years", allowing respondents with less than 5 years in their current job to be distinguished.
6. **IP anonymization and privacy:** In **Survey Options**, under **Security**, verify **Anonymize responses** is **ON** (`"AnonymizeResponse": "Yes"` is set in the QSF) so IP addresses and location data are not recorded. Confirm partial-response handling (`+1 week`) matches the IRB application.
7. **On-screen completion code:** The imported QSF uses default endings, so the completion-code message must be set up in Qualtrics before any real pilot. Create an End-of-Survey message that displays the live completion code from the chosen recruitment platform in place of `REPLACE_COMPLETION_CODE`, and attach it only to `FL_11` (Complete), without a redirect. Do not display the completion code in the debrief (`QID22`) or on the consent exit (`FL_13`) or the eligibility screen-out (`FL_5`). If screening inside Qualtrics requires a separate screen-out code, attach that separate code only to `FL_5`. In Preview, confirm that only the completed path shows the completion code.
8. **End-of-survey flags (optional):** If the account supports them, the end-of-survey elements can be flagged (for example, Screened-Out for `FL_13` and `FL_5`, Complete for `FL_11`). Qualtrics Free Accounts may not offer this option. It is not required, because the analysis script classifies consent refusals, screen-outs, and completions from the exported responses.

## Step 3: Replace Remaining Placeholders Before Any Live Fielding
- **Custom items:** All 18 custom AI items and the AWCI screener item are in Aby Abraham's finalized wording.
- **Validated scale items and official anchors:** Official stems and anchors are set in the QSF for BAT-12 (1 = Never to 5 = Always), PHQ-8 ("Over the last 2 weeks...", 0 to 3), QWI (calendar frequencies, from Less than once per month or never to Several times per day), REQ (1 = I do not agree at all to 5 = I fully agree; confirm middle-point presentation against the original published scale copy), and Mini-IPIP Neuroticism (1 = Very Inaccurate to 5 = Very Accurate; public-domain items already inserted).
- Replace every `[CONFIRM PERMISSION]` or `[CONFIRM TERMS]` placeholder only after written permissions or terms are confirmed. For **BAT-12**, map items by subscale content (`BAT_EX`, `BAT_MD`, `BAT_CI`, `BAT_EI`), not raw row number, because the English short form and Manual Table 33 present CI and EI in different orders. The exact WDQ autonomy items and the two Job Insecurity Scale items (plus reverse keys) remain to be finalized before the pilot.
- Insert the IRB-approved consent text in `QID1`, and fill the PI email and IRB contact placeholders in `QID22`.

## Step 4: Run a Known-Answer Preview Export Test (`--mode preview`)
1. Click **Preview** in Qualtrics and submit known-answer preview responses covering:
   - Order A, Consent = Yes, eligible, **all-0 PHQ-8** (expected sum = 0), `SUPERVISOR = 0`, `AI_MANDATE = 0`, `OCC_GROUP = 1`, `GENDER = 1`.
   - Order B, Consent = Yes, eligible, **all-3 PHQ-8** (expected sum = 24), `SUPERVISOR = 1`, `AI_MANDATE = 1`, `OCC_GROUP = 5`, `GENDER = 2`.
   - A refused or blank consent path, or an ineligible screener path, and PHQ-8 responses at levels 1 and 2, so that all four PHQ-8 levels (0, 1, 2, 3) are confirmed.
2. Export CSV (**Data & Analysis**, **Export Data**, **CSV**, **Use numeric values**).
3. Run the preview validator from the repository root (it exits without running OLS):
   ```bash
   python analysis/02_clean_and_analyze.py --mode preview --input /path/to/preview_export.csv
   ```
4. Confirm `analysis/output_preview/preview_validation_report.json` reports `"preview_validation_passed": true`.

## Status
The QSF was imported into Qualtrics, and a 4-response preview export passed `--mode preview` schema validation on December 28, 2026. A de-identified copy of this preview export, with the Qualtrics `ResponseId` values blanked, is included as `analysis/data/qualtrics_preview_export_researcher_test_deidentified.csv`. It contains researcher-entered test responses only. The other data files in this repository are 100% simulated pre-registration pipeline test data.
