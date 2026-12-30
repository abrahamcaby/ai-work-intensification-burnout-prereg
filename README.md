# Productivity Gains, Work Intensification, Boundary Erosion, and Burnout Among Knowledge Workers Who View AI Favorably: Draft Pre-Registration Materials (Not Yet Registered)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25733976.svg)](https://doi.org/10.5281/zenodo.25733976)

**Author:** Aby Abraham

**Archived versions (concept DOI, resolves to the latest version):** [doi.org/10.5281/zenodo.25733976](https://doi.org/10.5281/zenodo.25733976)

**Status:** Draft pre-registration materials; not yet registered. Registration on OSF is planned after the timing pilot. IRB review pending; no participant data collected.

> **Simulated data notice:** All data in this repository, and all tables, figures, and results derived from them, are **100% simulated pre-registration pipeline test data**. They were created only to test the analysis pipeline before data collection. They contain no real participant responses and should not be interpreted as findings about AI use or burnout.

This repository holds the protocol, draft preregistration, survey prototype, and analysis code for the AI Work Paradox Study (v23, Lean Validated Core). The materials are drafts and have not yet been registered. After the timing pilot, a preregistration is planned on OSF, which will link to this repository.

## AI Assistance

Aby Abraham designed and directed this study. AI tools assisted under his direction and were used to cross-check one another: Grok Bot (literature verification, modeling, survey build, analysis pipeline, and adversarial design review), with OpenAI Codex and Anthropic Claude Code independently reviewing the survey file and analysis code. All hypotheses, final item wording, and methodological decisions are his. AI never generates or alters participant data. Full statement: [preregistration draft, section 25](docs/preregistration_draft_v23.md).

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
| [analysis/](analysis/README.md) | Code, requirements, simulated data, and simulated outputs |

## Reproducing the Simulated Pipeline Test

The pipeline was tested with Python 3.13.5. Run the following commands from the root of the repository:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r analysis/requirements.txt

python analysis/01_generate_synthetic_qualtrics.py
python analysis/02_clean_and_analyze.py --mode synthetic
python analysis/02_clean_and_analyze.py --mode preview --input analysis/data/preview_known_answer_test.csv
```

- The generator creates two simulated datasets in Qualtrics export format: `analysis/data/synthetic_qualtrics_export.csv` and the known-answer file `analysis/data/preview_known_answer_test.csv`.
- `--mode synthetic` runs the full cleaning and analysis pipeline and writes simulated results to `analysis/output/`. In the included simulated dataset, 328 rows yield 269 analytic rows.
- `--mode preview` checks the structure and coding of a Qualtrics preview export and writes a validation report to `analysis/output_preview/`; it does not fit regression models. To check another Qualtrics preview export, pass its path to `--input`.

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

## Ethics

Institutional Review Board (IRB) exempt or expedited review will be obtained before recruiting human participants. Participation will require informed consent, and the survey is configured to anonymize responses.

## License

- **Code:** [MIT License](LICENSE), Copyright (c) 2026 Aby Abraham. GitHub's license label reflects this code license only.
- **Text, documentation, and original survey materials** ([details](LICENSE-DOCUMENTATION.md)): [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/).
- **Third-party validated scales:** These remain under their owners' terms. They are cited only and are not covered by the licenses above.

## How to Cite

```text
Abraham, A. (2026). Productivity Gains, Work Intensification, Boundary Erosion, and Burnout Among Knowledge Workers Who View AI Favorably: Draft Pre-Registration Materials (Not Yet Registered) (Version 0.2.1-draft) [Pre-registration materials]. https://doi.org/10.5281/zenodo.25733976
```

Machine-readable citation metadata are available in [CITATION.cff](CITATION.cff).
