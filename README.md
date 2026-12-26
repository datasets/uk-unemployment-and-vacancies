UK unemployment was 4.7% in August to October 2026, down from 5.2% the winter before, which was the highest since 2015 outside the pandemic. Employers have fewer vacancies: about 700,000 in September to November 2026, down from a peak of 1.3 million in 2022. In August to October 2026 there were 2.4 unemployed people for every vacancy, against about one in mid-2022. This dataset gives the monthly figures from the Office for National Statistics (ONS): the unemployment rate and number of unemployed since 1971, youth unemployment since 1992, the employment and inactivity rates for ages 16 to 64, and vacancies since 2001.

## What stands out

- **Unemployment rose for three years, then eased.** It fell to 3.6% in mid-2022, the lowest since 1974, rose to 5.2% in October to December 2025, and was 4.7% in August to October 2026: about 1.7 million people. The 1980s peak was 11.9% (3.3 million people) in 1984; after the 2008 crash it reached 8.5% in 2011.
- **Vacancies are back below their pre-pandemic level.** There were 704,000 in September to November 2026, against 808,000 just before the pandemic and 1.3 million at the 2022 peak. The month before they were at 695,000, the lowest since 2014 outside the pandemic.
- **2.4 unemployed people per vacancy** in August to October 2026. In mid-2022 there were briefly more vacancies than unemployed people (0.98 per vacancy in May to July 2022). The ratio is now back where it was before the 2008 crash (2.4 in 2007); its peak was 5.9 in late 2011.
- **Youth unemployment is up from 9.3% to 14.9%.** The rate for ages 16 to 24 was 14.9% in August to October 2026, against 9.3% in mid-2022, the lowest since the series began in 1992. The peak was 22.5% in late 2011.
- **Employment is about a point below its record.** 75.3% of people aged 16 to 64 were in work, against a record 76.5% just before the pandemic; 20.9% were economically inactive (neither in work nor unemployed: not looking for work, or not able to start), against a low of 20.3%.

## Stories from this data

- [Why did job openings at the UK’s smallest firms drop 40%?](https://datahub.io/blog/uk-jobs-market): Vacancies at the UK’s smallest firms fell 40% from late 2025 to October 2026.

## Data

`data/labour-market-monthly.csv`: one row per rolling three-month period, from January to March 1971 to September to November 2026 (669 rows). Columns:

- `period_end`, `period`: the last day of the period and its three months (for example `Aug-Oct 2026`). Each row is a three-month average, so consecutive rows overlap by two months; compare a period with the one three months earlier, not the row before.
- `unemployment_rate`, `unemployed_thousands`: ages 16 and over, from 1971.
- `youth_unemployment_rate`: ages 16 to 24, from 1992.
- `employment_rate_16_64`, `inactivity_rate_16_64`: shares of everyone aged 16 to 64.
- `vacancies_thousands`: from April to June 2001. Vacancies come a month earlier than the other series, so the last row has vacancies only.
- `unemployed_per_vacancy`: unemployed people divided by vacancies, computed here.

All figures are seasonally adjusted. Blank means ONS has no estimate for that period.

## Caveats

- **The unemployment rate is a share of people in the labour force**, employed or unemployed, not of the whole population. People who have stopped looking for work are inactive, not unemployed.
- **Small changes are within the survey's margin of error.** ONS gives an approximate 95% margin of 0.3 percentage points either way for a quarter-on-quarter change in the unemployment rate. The fall from May to July 2026 to August to October 2026 is about that size: ONS puts it at 0.3 points from unrounded figures (4.9% to 4.7% in the rounded rates here).
- **Labour Force Survey figures for mid-2023 and 2024 are less reliable.** Response to the survey fell sharply after the pandemic and has since recovered, but ONS says "some volatility remains, particularly for estimates for mid-2023 and throughout 2024". ONS is reweighting the series back to 2011, so these figures will be revised.
- **Unemployed people and vacancies come from different surveys** (households for unemployment, businesses for vacancies), so the ratio is a guide, not a count of who could fill which job.

## Source and licence

Office for National Statistics, labour market statistics (dataset LMS), release of 15 December 2026, retrieved 23 December 2026 from the ONS time series pages: [unemployment rate MGSX](https://www.ons.gov.uk/employmentandlabourmarket/peoplenotinwork/unemployment/timeseries/mgsx/lms), [unemployed MGSC](https://www.ons.gov.uk/employmentandlabourmarket/peoplenotinwork/unemployment/timeseries/mgsc/lms), [youth unemployment rate MGWY](https://www.ons.gov.uk/employmentandlabourmarket/peoplenotinwork/unemployment/timeseries/mgwy/lms), [employment rate LF24](https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/employmentandemployeetypes/timeseries/lf24/lms), [inactivity rate LF2S](https://www.ons.gov.uk/employmentandlabourmarket/peoplenotinwork/economicinactivity/timeseries/lf2s/lms) and [vacancies AP2Y](https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/employmentandemployeetypes/timeseries/ap2y/lms). Background: [Labour market overview, UK: December 2026](https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/employmentandemployeetypes/bulletins/uklabourmarket/december2026).

Licence: [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). The [ONS terms and conditions](https://www.ons.gov.uk/help/terms-conditions) say: "Most content on this website is subject to Crown copyright protection and is published under the Open Government Licence (OGL)." Credit: Source: Office for National Statistics licensed under the Open Government Licence v.3.0. Contains public sector information licensed under the Open Government Licence v3.0.

Changes made here: the six series are joined into one table, ONS's middle-month labels are turned into periods, and unemployed per vacancy is computed.

## Upkeep

Frozen snapshot of the 15 December 2026 ONS release, retrieved 23 December 2026. ONS publishes new figures every month (the next on 19 January 2027) and revises earlier ones; this copy does not update. The source files, with their checksums, are kept in the repository's `archive/` folder, and `scripts/build.py` rebuilds the table from them.
