# Provenance

Retrieved 2026-12-12 with plain HTTPS GETs (no key or login) from the ONS time series CSV generator, `https://www.ons.gov.uk/generator?format=csv&uri=/employmentandlabourmarket/<topic>/timeseries/<cdid>/lms`. Each file is stored byte for byte as `<cdid>.csv`; `sources.json` records each URL, size, SHA-256 and the ONS release date. All six files carry "Release date 17-11-2026" and "Next release 15 December 2026". The ONS labour market statistics (LMS) release of 17 November 2026 is the upstream version.

| File | ONS series | Notes |
|---|---|---|
| `mgsx.csv` | MGSX unemployment rate, 16+, SA | Labour Force Survey (LFS) |
| `mgsc.csv` | MGSC unemployed, 16+, thousands, SA | LFS |
| `mgwy.csv` | MGWY unemployment rate, 16-24, SA | LFS, from 1992 |
| `lf24.csv` | LF24 employment rate, 16-64, SA | LFS |
| `lf2s.csv` | LF2S economic inactivity rate, 16-64, SA | LFS |
| `ap2y.csv` | AP2Y vacancies, thousands, SA | Vacancy Survey, from 2001 |
| `ons-terms-and-conditions.html` | ONS terms and conditions | Open Government Licence statement; `<script>` blocks emptied |

Each CSV holds annual, quarterly and monthly rows. The build keeps the monthly rows, which are rolling three-month averages labelled by their middle month (`2026 AUG` = July to September 2026), and turns the label into the period. Not used: ONS series AP2Z (vacancies per 100 jobs), which ONS marks "superseded by N4JE".

`scripts/build.py` joins the six series on the period, computes unemployed per vacancy and checks that the first period is January to March 1971, periods are unique, rates are between 0 and 100 and vacancies are within 300,000 to 1.5 million.
