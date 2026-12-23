# Fact check: uk-unemployment-and-vacancies

Claims to check: the README lede, "What stands out" and caveats, the `description`, and the two `views` (titles and labels) against `data/labour-market-monthly.csv` and the ONS files in `archive/`.

Rebuild from the archive: `python3 scripts/build.py` (must leave `data/` unchanged: `git diff --stat data/`).

Independent cross-checks against the live ONS pages (values may have been revised after 15 December 2026): MGSX "2026 SEP" (August to October 2026) = 4.7; "2025 NOV" = 5.2; "1984 APR" = 11.9. AP2Y "2026 OCT" (September to November 2026) = 704; "2022 MAY" = 1294. MGWY "2026 SEP" = 14.9.

Claims not in the data: the ±0.3-point sampling margin on the quarterly change in the unemployment rate (ONS dataset A11, Labour Force Survey sampling variability, December 2026); the quote on volatility in mid-2023 and 2024 (ONS Labour market overview, December 2026, section on LFS quality); the licence quote (`archive/ons-terms-and-conditions.html`).
