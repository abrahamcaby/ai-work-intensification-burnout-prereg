# Changelog

All notable changes to these draft pre-registration materials are listed here. The study has not yet been registered. All simulated data in this repository are pipeline test data and are not study findings.

## Unreleased

- The automated output check now compares CSV outputs within floating-point tolerance (relative 1e-9) and checks figures for presence, because last-digit rounding and PNG bytes can differ across machines.
- The AI assistance disclosures now state that citation checks and reproducibility reruns were done by AI tools under Aby Abraham's direction and by the automated workflow.

## v0.2.2-draft (December 29, 2026)

- Added a scale permissions table to the README, listing each validated instrument, its source, the terms verified on the publisher or author page (or "To be confirmed with authors"), the permission status, and whether items are reproduced or placeholders.
- Documented the pinned requirements in `analysis/requirements.txt`, added a one-command quick start in the README, and a GitHub Actions workflow that regenerates the simulated data and runs `--mode synthetic` and `--mode preview` on every push and pull request, with a status badge in the README.
- Deposited the Qualtrics preview export of 4 researcher-entered test responses from December 28, 2026, with the `ResponseId` values blanked, so the preview validation can be checked. It contains no participant responses.
- Added `CODEBOOK.md`, describing every exported variable, its QID, item text or placeholder, response codes, recodes, reverse scoring, and scale scoring rules.
- Replaced the co-author planning note in the draft preregistration with sole-author wording.
- Added statements to the AI assistance disclosures describing what was reviewed and checked.
- Made the survey description in the QSF independent of the recruitment platform.
- Updated the version to 0.2.2-draft in the citation metadata.

## v0.2.1-draft (December 29, 2026)

- Clarified that the analysis rules, exclusions, and pipeline are planned for pre-registration.
- Made the participant debrief's completion-code wording independent of the recruitment platform.
- Added a consistent statement across the draft preregistration, protocol, and survey guide on compensation for screened-out respondents.
- No hypotheses, analysis methods, or numerical results changed.

## v0.2.0-draft (December 29, 2026)

- Removed an internal setup note from the participant debrief and documented a single completion-code location.
- Updated titles, the repository status, and archive metadata to identify these materials as drafts that are not yet registered.
- Harmonized the description of the two-stage eligibility screening procedure with the survey file.
- Softened wording in the protocol to describe the planned single-wave survey and its possible relevance more accurately.
- Added an AI assistance disclosure to the protocol and included the expanded AI disclosures in this release.
- Corrected a stale survey-flow reference, the preview-file row count, and the documentation of the attenuation-ratio rule; documented the current job-tenure categories and both licenses.
- Switched citation and README links to the concept DOI, which resolves to the latest archived version.

## v0.1.0-prereg (December 28, 2026)

- First public release of the protocol, draft preregistration, survey prototype, and analysis code.
- Titles and descriptions used "Pre-Registered" wording, although the study had not been registered.
- Superseded by v0.2.0-draft, which identifies the materials as drafts that are not yet registered.
