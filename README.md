# Research protocol and data templates: Innovation disclosure and firm value in Saudi non-financial listed firms (2019–2025)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24694620.svg)](https://doi.org/10.5281/zenodo.24694620)

**Author:** Rabia Bousbia Laiche (ORCID [0000-0002-0150-4310](https://orcid.org/0000-0002-0150-4310)), University of El Oued, Algeria
**Version:** 0.1.0, pre-data (30 November 2026)

## Status

This package is a **research design**. The firm database and the coded reports have **not yet been collected**. The package contains no observations of any company and no estimation results. It publishes the protocol so that the measurement choices are fixed and documented before the data are seen:
- the coding manual;
- the initial lexicon;
- the quality rubric;
- the database templates;
- the processing and estimation code.

Every component of the pipeline is tested on clearly labelled synthetic data (`*_SYNTHETIC*`). The synthetic numbers are random and must never be reported as findings.

## Design in brief

- **Population.** Non-financial firms listed on the Saudi Main Market in any part of 2019–2025. The panel is unbalanced, and firms that delisted are kept.
- **Firm value.** Firm value is Q = (MVE + TL) / TA at the end of year *t*. This is a stated approximation, not replacement-cost Tobin's Q.
- **Disclosure measures.** Two measures are taken from the report of year *t−1*:
  - intensity ID = 100 × innovation sentences / narrative sentences;
  - quality QUAL = (sum of six dimension scores of 0/1/2) / 12.
- **Timing.** The t−1 report must have been public before the end of year *t*.
- **Controls.** All controls are lagged: SIZE, ROA, LEV, CASH and LENGTH.
- **Estimation.**
  - Two-way (firm and year) fixed effects, with standard errors clustered by firm.
  - Results are reported before and after winsorising continuous financial variables at the 1st/99th percentiles.
  - Both models are estimated on a common sample.
- **Pre-specified robustness checks.**
  - term frequency per 1,000 words as an alternative intensity measure;
  - the share of verifiable sentences as an alternative quality measure;
  - re-estimation without the largest firm and without the energy sector;
  - market-to-book as an alternative outcome, for positive book equity only;
  - sector × year effects where the sample allows.

## Structure

```
protocol/
  coding_manual.md        sentence definition, scoring rules, validation procedure
  lexicon_v0.1.csv        candidate terms by category with acceptance rules (to be locked after training)
  quality_rubric.csv      six dimensions, 0/1/2 scoring
data_templates/
  firm_year_template.csv          firm-year fields: identifiers, report timing, counts, scores, financials, sources, audit trail
  sentence_coding_template.csv    sentence-level coding sheet with double-coding fields
  variable_definitions.csv
code/
  extract_sentences.py    PDF → sentences → lexicon candidates (file names <tadawul_code>_<year>.pdf)
  compute_measures.py     firm-year panel with ID, QUAL, Q, controls and one-year lags (no look-ahead)
  estimate_panel.py       two-way FE, firm-clustered SE, raw and winsorised, common sample
  validation_metrics.py   precision / recall / F1, Cohen's kappa (with sklearn_free.py)
  make_synthetic_panel.py, run_pipeline_test.py   SYNTHETIC pipeline test
raw_reports/              place annual-report PDFs here (not redistributed)
test_outputs/             outputs of the synthetic test
```

## Run

```bash
pip install -r requirements.txt
python code/run_pipeline_test.py                                          # synthetic end-to-end test
python code/extract_sentences.py raw_reports data/sentences_candidates.csv   # once reports are collected
python code/compute_measures.py data/firm_year.csv data/panel.csv
python code/estimate_panel.py data/panel.csv results
```

## Sources to be used

The following sources will be used. Annual reports are cited and linked, not redistributed.
- annual reports and board reports from company websites and Saudi Exchange (Tadawul) announcements;
- prices and shares outstanding from the Saudi Exchange;
- accounting items from the audited statements.

## Use of AI tools

Claude (Anthropic) was used to help draft the protocol, translate it from Arabic and write the code. The author reviewed and verified all content.

## Licence

- Code: MIT (`LICENSE`).
- Protocol, templates and documentation: CC BY 4.0.
