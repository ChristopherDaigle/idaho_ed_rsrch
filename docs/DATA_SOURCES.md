# Data sources

Every file under `data/raw`, `data/legacy` and `papers` is listed in `data/MANIFEST.csv` with its size, SHA-256 checksum and origin (for source files, the name in the 2016 working archive). `python scripts/verify_data.py` checks them all; the loaders in `src/idaho_ed` check each file again when they read it. Files are never edited in place. A corrected or newer version is added beside the old one with a new name and a new manifest row.

## Raw sources (`data/raw`)

| Folder | What it is | Source | Years |
|---|---|---|---|
| `isat/district` | ISAT results by district, grade and subject, for all students and by subgroup: scale score, number tested, and shares below basic, basic, proficient, advanced | Idaho State Department of Education (SDE), public data files, downloaded November 14, 2014 | Spring 2007 to 2013 |
| `isat/state` | The same results for the state as a whole | SDE | Spring 2007 to 2013 |
| `finance/sde_revenues_expenditures_fy2004_2014.xlsx` | Revenue by source and expenditure by function for every district and charter, for all funds and for the general (M&O) fund, with average daily attendance | SDE finance office, provided by email | FY2004 to FY2014 |
| `finance/schoolfinance_2014-08-07.xlsx` | A district-year compilation with expenditure, transportation, membership, four-day-week flag and free or reduced-price lunch counts | Compiled from SDE data and provided in 2014 (organization to confirm) | 2007 to 2013 |
| `finance/four_day_week_schools.xls` | Districts planning a four-day week, by school year | Provided with the compilation above | 2009-10 to 2011-12 |
| `finance/frl_by_district.csv` | Children receiving free or reduced-price lunch | Provided with the compilation above (state rows at the top; district coverage to confirm) | 2005-06 onward |
| `census_saipe` | Small Area Income and Poverty Estimates for school districts: total population, population aged 5 to 17, and related children 5 to 17 in poverty (national files) | U.S. Census Bureau, SAIPE | 2006 to 2013 |

## Legacy files (`data/legacy/thesis_2016`)

The district master and do-file exactly as the 2016 thesis used them. They are kept so the published tables can always be reproduced (`docs/REPRODUCTION_THESIS_2016.md`).

| File | What it is |
|---|---|
| `isat_district_master_math_2016-03-26.dta` | Mathematics rows of the master, 8,350 rows: one per district, grade and year, with outcomes, finance and controls merged on. This is the file `Math2.do` opens. |
| `isat_district_master_all_subjects_2016-03-26.dta` | The same master for every subject |
| `isat_district_master_2016-03-23.csv` | The CSV saved three days earlier |
| `Math2.do` | The Stata do-file behind the thesis results chapter. Lines 787 to 791 run the models of Tables 6.1 to 6.5; Table 6.6's model is not in the file |
| `published_values.csv` | Every number printed in thesis Tables 5.5 and 6.1 to 6.6, with its PDF page and any print-slip note; checked against `papers/` by `tests/test_published.py` |

## How the master relates to the raw sources (checked in `tests/test_sources.py`)

- **Test results** equal the SDE district files exactly for all 8,350 rows, including which cells are suppressed.
- **Revenue** (taxes, other local, state, federal) equals the SDE workbook's **All Funds** revenue sheet for the same fiscal year, in every year. It does not match the general (M&O) fund sheet. All funds includes facilities and debt service, which matters for what "state funding" measures.
- **Expenditure** equals the All Funds total expenditures for the same fiscal year.
- **The thesis's "membership" is average daily attendance (ADA)** from the same workbook, not enrollment. Every per-pupil figure in the thesis is per student in ADA. In FY2011 the workbook reports only first-reporting-period ADA, and the master uses it; every other year is full-term ADA. Relative to the neighboring years, the 2011 figures run about 2 percent lower, which raises 2011 per-pupil amounts by about 2 percent.
- **Year** means the spring test year and the fiscal year that ends that June (spring 2010 tests, FY2010 money).
- **Census poverty and population** equal the SAIPE file for the same year.
- **Free or reduced lunch counts** equal the Kids Count file, where school year 2006-2007 maps to 2007.
- **The four-day-week flag** equals the 2014 compilation's "4DAY WEEKS" column for the same year.

So every column the thesis uses is traced to a file in `data/raw`. Where each file came from is in `docs/PROVENANCE.md`.

## Known data issues

- District 477, FY2012: other local revenue is -29 in the SDE workbook and +29 in the master.
- State revenue exceeds total expenditure in 18 district-years. Revenue and spending in one year need not match (reserves, timing), but these cells should be checked before any share-of-budget measure is built.
- The free or reduced-price lunch share and the poverty share divide counts by ADA, so they can exceed 1.
- Coverage differs by variable. Of 158 district IDs, 147 ever have finance data. The controls cover fewer: about 105 to 108 districts a year for lunch counts and about 112 to 115 for Census poverty and the four-day-week flag, mostly because charters lack them. This is why the thesis regressions use about 107 districts.
- Grade 9 has no results in 2008 and 2009. Grades 11 and 12 appear from 2008 for 13 to 59 districts a year with pass rates near 25 percent, which suggests students retesting for the graduation requirement (to confirm).
- The Census 2013 file had a second copy marked "conflicted copy" in the 2016 archive that is not identical; `USSD13.xls` is the one kept here.

## Published papers (`papers`)

The 2016 thesis and the 2018 paper as published on quantchris.com. The thesis PDF differs from the "FINAL" draft in the 2016 archive (different checksum); the published copy is the one kept here and checked against.

## Not in this repository

Kept in the private 2016 archive, not here: thesis drafts and advisor comments, the coauthored course paper, the Idaho Reading Indicator work (a separate project), the school-level files (to be added if a school-level question is taken up), and intermediate masters from 2015.
