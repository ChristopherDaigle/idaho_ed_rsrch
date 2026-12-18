# Decisions

A running log. Each entry records what was decided, by whom, and why. Open items wait for Chris.

## Made

| Date | Decision | Why |
|---|---|---|
| 2026-12-15 | Python only | One language keeps the methods comparable; the aim is to show the statistics, not the tooling |
| 2026-12-18 | This repository is separate from the quantchris.com site repository | Data and code will outgrow a site page; the site cites releases of this repository |
| 2026-12-18 | The 2016 master and do-file are kept unchanged in `data/legacy` and reproduced exactly | The published tables must stay reproducible; corrections go in new pipelines |
| 2026-12-18 | Raw files keep a manifest of SHA-256 checksums and are never edited | Any change to a source is visible and deliberate |

## Open (for Chris)

1. **Grades in the main sample.** Proposed: grades 3 to 8 and 10 as the primary sample (tested every year in every district), grade 9 included if results do not depend on it, grades 11 and 12 reported separately. Grades 11 and 12 look like students retesting for graduation, so they are a selected group, not a cohort.
2. **Exposure measure for the two-populations design.** Proposed: each district's reliance on state money before the cut, averaged over FY2007 to FY2009, with the drop in 2010 as the shock. A first pass, dividing state revenue by total expenditure, runs from about 31 to 104 percent (median 71) across 132 districts; dividing by total revenue is the cleaner definition and should replace it. Check power before committing: the median cut in real state funding per ADA student ran 18 to 23 percent across reliance quarters, not in a neat order.
3. **All funds or general fund.** The thesis used all-funds revenue. The general (M&O) fund is closer to what pays for teaching. Proposed: all funds for reproducing the thesis; general fund as the primary measure in new work, with all funds as a check.
4. **Per-pupil denominator.** The thesis divides by ADA. Dividing by tested counts reverses the sign of the thesis result, because tested counts are grade-cell sizes, not district size. Proposed: keep ADA, use full-term ADA for 2011 if it can be found, and test enrollment as an alternative.
5. **Unit and fixed effects.** Proposed for new work: one row per district, grade and year, with district (or district by grade) effects and grade-by-year effects, clustered by district. This replaces the cohort design, whose grade drift was confounded with the timing of the cut.
