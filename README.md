# Productivity Gains, Work Intensification, Boundary Erosion, and Burnout Among Knowledge Workers Who View AI Favorably: Draft Pre-Registration Materials (Not Yet Registered)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25733976.svg)](https://doi.org/10.5281/zenodo.25733976)
[![Pipeline checks](https://github.com/abrahamcaby/ai-work-intensification-burnout-prereg/actions/workflows/pipeline.yml/badge.svg)](https://github.com/abrahamcaby/ai-work-intensification-burnout-prereg/actions/workflows/pipeline.yml)

**Author:** Aby Abraham

**Archived versions (concept DOI, resolves to the latest version):** [doi.org/10.5281/zenodo.25733976](https://doi.org/10.5281/zenodo.25733976)

**Status:** Draft pre-registration materials; not yet registered. Registration on OSF is planned after the timing pilot. IRB review pending; no participant data collected.

> **Simulated data notice:** The simulated datasets in this repository, and all tables, figures, and results derived from them, are **100% simulated pre-registration pipeline test data**. They were created only to test the analysis pipeline before data collection. The repository also includes one Qualtrics preview export of 4 researcher-entered test responses (see [Preview Test Export](#preview-test-export)); it contains no participant responses. None of these files should be interpreted as findings about AI use or burnout.

This repository holds the protocol, draft preregistration, survey prototype, and analysis code for the AI Work Paradox Study (v23, Lean Validated Core). The materials are drafts and have not yet been registered. After the timing pilot, a preregistration is planned on OSF, which will link to this repository.

## AI Assistance

Aby Abraham designed and directed this study. AI tools assisted under his direction and were used to cross-check one another: Grok Bot (literature verification, modeling, survey build, analysis pipeline, and adversarial design review), with OpenAI Codex and Anthropic Claude Code independently reviewing the survey file and analysis code. All hypotheses, final item wording, and methodological decisions are his. On December 28, 2026, Aby Abraham reviewed, rewrote, and finalized the survey items, and he approved all methodological decisions. Citations and DOIs were checked against Crossref records by AI tools under Aby Abraham's direction, and the analysis outputs were checked for reproducibility across independent reruns by those tools and by the automated GitHub Actions workflow. Aby Abraham reviewed the materials before release. AI never generates or alters participant data. Full statement: [preregistration draft, section 25](docs/preregistration_draft_v23.md).

## Aims and Hypotheses

This planned cross-sectional online survey aims to examine whether AI-related work intensification and boundary erosion are associated with burnout among employed US knowledge workers who view AI favorably. In the survey, "AI" means modern AI tools and agents, covering both generative AI assistants and agentic AI workflows and agents. The following hypotheses, quoted from the [draft preregistration](docs/preregistration_draft_v23.md), are associational, and their final wording remains pending confirmation. **H1 (Primary Test):** Among employed US knowledge workers who view AI favorably and use it comfortably at work, higher scores on the AI Intensification and Boundary-Erosion Composite (AIBC: unit-weighted mean of standardized time-refill, parallel AI orchestration, and off-hours AI prompting sub-scores) will be positively associated with burnout (BAT-12 total score), after adjusting for the primary adjustment set (general workload [QWI], negative affectivity, job control, job insecurity, weekly hours, supervisory role, occupation group, AI use intensity, AI mandate, age, gender, and block order). **H2 (Persistence Robustness Check, Conditional on H1):** After additionally adjusting for perceived AI productivity benefits (6 custom items informed by Davis, 1989; unvalidated), AIBC will remain positively associated with BAT-12 above the smallest effect size of interest (standardized beta >= .10).

H2 is read as a covariate-adjustment robustness check, not a mediation or trade-off test, and receives a verdict only if H1 is supported or inconclusive. The planned survey takes approximately 15 minutes, with survey block orders randomized 1:1. The primary analytic target is N = 270 retained valid responses, preceded by a separate timing pilot of N = 40. Further details are in the [study protocol](docs/protocol_v23.md).

## Repository Contents

| Path | Description |
|---|---|
| [docs/protocol_v23.md](docs/protocol_v23.md) | Study aim, hypotheses, design, measures, analysis plan, and review gates |
| [docs/preregistration_draft_v23.md](docs/preregistration_draft_v23.md) | Draft preregistration, including item wording and analysis decisions |
| [survey/ai_paradox_v23_prototype.qsf](survey/ai_paradox_v23_prototype.qsf) | Qualtrics survey prototype; consent text and several validated-scale items remain placeholders pending approvals and permissions |
| [survey/scale_anchor_scoring_key_v23.json](survey/scale_anchor_scoring_key_v23.json) | Response anchors and scoring key |
| [survey/QUALTRICS_IMPORT_GUIDE.md](survey/QUALTRICS_IMPORT_GUIDE.md) | Instructions for importing and verifying the survey in Qualtrics |
| [analysis/](analysis/README.md) | Code, requirements, simulated data, simulated outputs, and the de-identified researcher test preview export |
| [CODEBOOK.md](CODEBOOK.md) | Codebook of exported variables, response codes, recodes, reverse scoring, and scale scoring rules |
| [CHANGELOG.md](CHANGELOG.md) | Changes in each released version |

## Reproducing the Simulated Pipeline Test

The pipeline was tested with Python 3.13.5. Run the following commands from the root of the repository:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r analysis/requirements.txt

python analysis/01_generate_synthetic_qualtrics.py
python analysis/02_clean_and_analyze.py --mode synthetic
python analysis/02_clean_and_analyze.py --mode preview --input analysis/data/preview_known_answer_test.csv
python analysis/02_clean_and_analyze.py --mode preview --input analysis/data/qualtrics_preview_export_researcher_test_deidentified.csv
```

The same steps can be run as a single command from the repository root (Linux, macOS, or Git Bash):

```bash
python3 -m venv .venv && . .venv/bin/activate && pip install -r analysis/requirements.txt && python analysis/01_generate_synthetic_qualtrics.py && python analysis/02_clean_and_analyze.py --mode synthetic && python analysis/02_clean_and_analyze.py --mode preview --input analysis/data/preview_known_answer_test.csv && python analysis/02_clean_and_analyze.py --mode preview --input analysis/data/qualtrics_preview_export_researcher_test_deidentified.csv
```

The [pipeline checks workflow](.github/workflows/pipeline.yml) runs these steps on every push and pull request.

- The generator creates two simulated datasets in Qualtrics export format: `analysis/data/synthetic_qualtrics_export.csv` and the known-answer file `analysis/data/preview_known_answer_test.csv`.
- `--mode synthetic` runs the full cleaning and analysis pipeline and writes simulated results to `analysis/output/`. In the included simulated dataset, 328 rows yield 269 analytic rows.
- `--mode preview` checks the structure and coding of a Qualtrics preview export and writes a validation report to `analysis/output_preview/`; it does not fit regression models. To check another Qualtrics preview export, pass its path to `--input`. Each preview run overwrites the previous preview report, so run the deposited export last if both are checked.

A third mode, `--mode main`, is reserved for future main-study data. It refuses to run until the speeder cutoff has been locked using the timing pilot. See the [analysis README](analysis/README.md) for details on each mode.

## Measures

Citations below are those given in [Section 4.2 of the protocol](docs/protocol_v23.md). Permissions for validated scales will be confirmed before fielding.

| Measure | Items | Citation |
|---|---:|---|
| AI Intensification and Boundary-Erosion Composite (AIBC; primary predictor; custom items, unvalidated): time-refill (4), parallel AI orchestration (4), and off-hours AI prompting (4) | 12 | Custom items for this study |
| Perceived AI Productivity Benefits (H2 covariate; custom items informed by Davis, 1989; unvalidated) | 6 | Davis (1989), *MIS Quarterly*, 13(3), 319-340, [doi:10.2307/249008](https://doi.org/10.2307/249008) |
| Burnout Assessment Tool (BAT-12; primary outcome) | 12 | Schaufeli, Desart, & De Witte (2020), *Int. J. Environ. Res. Public Health*, 17(24), 9495, [doi:10.3390/ijerph17249495](https://doi.org/10.3390/ijerph17249495) |
| Patient Health Questionnaire (PHQ-8; secondary outcome) | 8 | Kroenke et al. (2009), [doi:10.1016/j.jad.2008.06.026](https://doi.org/10.1016/j.jad.2008.06.026) |
| Intensification of Job Demands Scale (IDS), Work Intensification Subscale | 5 | Kubicek, Paškvan, & Korunka (2015), *Eur. J. Work Organ. Psychol.*, 24(6), 898-913, [doi:10.1080/1359432X.2014.979160](https://doi.org/10.1080/1359432X.2014.979160) |
| Recovery Experience Questionnaire (REQ), Psychological Detachment Subscale | 4 | Sonnentag & Fritz (2007), *J. Occup. Health Psychol.*, 12(3), 204-221, [doi:10.1037/1076-8998.12.3.204](https://doi.org/10.1037/1076-8998.12.3.204) |
| Boundary Control Scale | 3 | Kossek et al. (2012), *J. Vocat. Behav.*, 81(1), 112-128, [doi:10.1016/j.jvb.2012.04.003](https://doi.org/10.1016/j.jvb.2012.04.003) |
| Quantitative Workload Inventory (QWI) | 5 | Spector & Jex (1998), [doi:10.1037/1076-8998.3.4.356](https://doi.org/10.1037/1076-8998.3.4.356) |
| Techno-Overload Subscale | 5 | Ragu-Nathan et al. (2008), [doi:10.1287/isre.1070.0165](https://doi.org/10.1287/isre.1070.0165) |
| Negative affectivity control: Mini-IPIP Neuroticism | 4 | Donnellan, Oswald, Baird, & Lucas (2006), *Psychological Assessment*, 18(2), 192-203, [doi:10.1037/1040-3590.18.2.192](https://doi.org/10.1037/1040-3590.18.2.192) (public-domain IPIP items) |
| Job control: reduced Work Design Questionnaire (WDQ) autonomy items | 3 | Morgeson & Humphrey (2006), *Journal of Applied Psychology*, 91(6), 1321-1339, [doi:10.1037/0021-9010.91.6.1321](https://doi.org/10.1037/0021-9010.91.6.1321) |
| Job insecurity: 2-item subset of the 4-item Job Insecurity Scale (De Witte, 2000) | 2 | De Witte (2000), as evaluated by Vander Elst, De Witte, & De Cuyper (2014; online 2013), *European Journal of Work and Organizational Psychology*, 23(3), 364-380, [doi:10.1080/1359432X.2012.745989](https://doi.org/10.1080/1359432X.2012.745989) |

AIBC is the unit-weighted mean of the standardized time-refill, parallel AI, and off-hours AI sub-scores. The survey also includes eligibility questions, attention checks, and work context and demographic questions.

## Scale Permissions

The table lists each validated instrument used in the survey prototype. Custom items written for this study (the AIBC items, the perceived AI productivity benefits items, and the screeners) are not third-party instruments. Citations are those given in [Section 4.2 of the protocol](docs/protocol_v23.md). Terms were checked on December 29, 2026, on the publisher or author page linked in the table; where no terms could be verified there, the table says "To be confirmed with authors." No scale permissions are documented in this repository.

| Instrument | Source | Terms or license | Permission status | Items in the QSF |
|---|---|---|---|---|
| Burnout Assessment Tool (BAT-12) | Schaufeli, Desart, & De Witte (2020), [doi:10.3390/ijerph17249495](https://doi.org/10.3390/ijerph17249495) | [burnoutassessmenttool.be](https://burnoutassessmenttool.be/) states that the BAT is non-proprietary and may be used free of charge without asking the authors for permission, that the instrument may not be modified, and that Schaufeli, Desart, & De Witte (2020) must be cited | Not yet requested | Placeholders (subscale labels), not official wording |
| Patient Health Questionnaire (PHQ-8) | Kroenke et al. (2009), [doi:10.1016/j.jad.2008.06.026](https://doi.org/10.1016/j.jad.2008.06.026) | [phqscreeners.com](https://www.phqscreeners.com/select-screener) states that no permission is required to reproduce, translate, display, or distribute the PHQ screeners | Not yet requested (the site states no permission is required) | Placeholders, not official wording |
| Intensification of Job Demands Scale (IDS), Work Intensification subscale | Kubicek, Paškvan, & Korunka (2015), [doi:10.1080/1359432X.2014.979160](https://doi.org/10.1080/1359432X.2014.979160) | To be confirmed with authors | Not yet requested | Placeholders |
| Recovery Experience Questionnaire (REQ), Psychological Detachment subscale | Sonnentag & Fritz (2007), [doi:10.1037/1076-8998.12.3.204](https://doi.org/10.1037/1076-8998.12.3.204) | To be confirmed with authors | Not yet requested | Placeholders |
| Boundary Control Scale | Kossek et al. (2012), [doi:10.1016/j.jvb.2012.04.003](https://doi.org/10.1016/j.jvb.2012.04.003) | To be confirmed with authors | Not yet requested | Placeholders |
| Quantitative Workload Inventory (QWI) | Spector & Jex (1998), [doi:10.1037/1076-8998.3.4.356](https://doi.org/10.1037/1076-8998.3.4.356) | [paulspector.com](https://paulspector.com/assessments/pauls-no-cost-assessments/conditions-for-using-these-assessments/) grants free use of the assessments in its no-cost section in return for sharing results; copies may be reproduced if attribution is given to the source and the copyright notice is included | Not yet requested | Placeholders |
| Techno-Overload subscale | Ragu-Nathan et al. (2008), [doi:10.1287/isre.1070.0165](https://doi.org/10.1287/isre.1070.0165) | To be confirmed with authors | Not yet requested | Placeholders |
| Mini-IPIP Neuroticism | Donnellan, Oswald, Baird, & Lucas (2006), [doi:10.1037/1040-3590.18.2.192](https://doi.org/10.1037/1040-3590.18.2.192) | [ipip.ori.org](https://ipip.ori.org/newPermission.htm) states that the IPIP has been placed in the public domain, so permission is granted for any person to use IPIP items for any purpose | Public domain; permission not required | Reproduced (4 items) |
| Work Design Questionnaire (WDQ), autonomy items (reduced set) | Morgeson & Humphrey (2006), [doi:10.1037/0021-9010.91.6.1321](https://doi.org/10.1037/0021-9010.91.6.1321) | The [author's WDQ page](http://www.morgeson.com/wdq.html) states that the site makes the original WDQ available for research purposes only | Not yet requested | Placeholders; exact items to be finalized |
| Job Insecurity Scale (2-item subset) | De Witte (2000), as evaluated by Vander Elst, De Witte, & De Cuyper (2014), [doi:10.1080/1359432X.2012.745989](https://doi.org/10.1080/1359432X.2012.745989) | To be confirmed with authors | Not yet requested | Placeholders; exact items to be finalized |

## Preview Test Export

`analysis/data/qualtrics_preview_export_researcher_test_deidentified.csv` is the Qualtrics preview export of 4 test responses entered by the researcher on December 28, 2026, to check the survey and the preview validator. It contains no participant responses. The Qualtrics `ResponseId` values have been blanked. The export contains no IP address, location, name, email, or user agent fields, and the embedded identifiers are test values (`TEST001` to `TEST004`, `TESTSTUDY`, and `TESTSESS001` to `TESTSESS004`). It passes `--mode preview`.

## Ethics

Institutional Review Board (IRB) exempt or expedited review will be obtained before recruiting human participants. Participation will require informed consent, and the survey is configured to anonymize responses.

## License

- **Code:** [MIT License](LICENSE), Copyright (c) 2026 Aby Abraham. GitHub's license label reflects this code license only.
- **Text, documentation, and original survey materials** ([details](LICENSE-DOCUMENTATION.md)): [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/).
- **Third-party validated scales:** These remain under their owners' terms. They are cited only and are not covered by the licenses above.

## How to Cite

```text
Abraham, A. (2026). Productivity Gains, Work Intensification, Boundary Erosion, and Burnout Among Knowledge Workers Who View AI Favorably: Draft Pre-Registration Materials (Not Yet Registered) (Version 0.2.2-draft) [Pre-registration materials]. https://doi.org/10.5281/zenodo.25733976
```

Machine-readable citation metadata are available in [CITATION.cff](CITATION.cff).
