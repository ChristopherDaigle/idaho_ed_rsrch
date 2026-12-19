# Provenance

Where every file came from, how it reached this repository, and what checks tie it to the results. The aim is that anyone can follow any number in a paper back to a source file, and any source file back to where it was obtained, without having to trust anyone's word for a step that can be checked.

## The chain from source to published number

| Link | What guarantees it | Where |
|---|---|---|
| Source file is the one obtained | SHA-256 checksum recorded when the file entered the repository; checked on every read | `data/MANIFEST.csv`, `idaho_ed.data.verify` |
| 2016 master agrees with the sources | Every column the thesis uses is joined to its source by district and year and required to be equal | `tests/test_sources.py` |
| Thesis variables are built as in the do-file | Each step of `thesis2016.build_panel` cites the `Math2.do` lines it follows | `src/idaho_ed/thesis2016.py` |
| Estimates are computed correctly | The estimator is checked against an independent library (linearmodels) on every table | `tests/test_estimators.py` |
| Reproduced tables are current | Committed outputs must equal a fresh run | `tests/test_reproduce.py` |
| Printed numbers are transcribed correctly | Every transcribed number must appear on its stated page of the published PDF | `tests/test_published.py` |
| Reproduced and printed numbers agree | Every difference must carry a written explanation, and every explanation must be needed | `tests/test_reproduce.py`, `outputs/thesis_2016/comparison.csv` |

Run `pytest` to check every link at once.

## What the tests establish about the 2016 master

Every column the thesis uses agrees exactly with a public source file in `data/raw`, by district and year:

| Master column(s) | Source | Year mapping | Rows checked |
|---|---|---|---|
| Test results (`allp`, `alla`, `allb`, `allbb`, `allss`, `alltested`) | SDE ISAT district files | Spring test year | 8,350 (all) |
| Revenue (`statesources`, `federalsources`, `taxes`, `otherlocalsources`) | SDE finance workbook, All Funds revenue sheets | Fiscal year ending that June | Every district-year with finance data, one exception (below) |
| `annualexpenditure` | SDE finance workbook, All Funds expenditure sheets | Same | Same |
| `membership` | SDE finance workbook, average daily attendance (full-term; first reporting period in FY2011) | Same | Same |
| Census poverty and population | Census SAIPE school district files | Same estimate year | 801 |
| `frlnumber` | Kids Count free or reduced lunch counts | School year ending in that spring (2006-2007 is 2007) | 751 |
| `dayweeks` | 2014 compilation, column "4DAY WEEKS" | Same year | 802 |

The one exception: district 477 in FY2012 reports other local revenue as -29 in the SDE workbook, and the master has +29. Among the columns the thesis uses, it is the only value that differs from its source.

So every value the thesis relies on can be found in a public source, apart from that one sign. The master's other columns (results by student subgroup, other finance detail) are not yet checked; they come from the same files, and a test for each can be added the same way. What remains to establish is how the master was assembled (the merge steps), which Stage 2 of the plan does by rebuilding it from `data/raw` with code.

## Where each source came from

The "archive date" is the file's last-modified date as preserved in the 2016 working archive. It mostly reflects when the file was copied into the archive, not when it was first obtained.

| File(s) | Origin | How obtained | Archive date | To complete (Chris) |
|---|---|---|---|---|
| `raw/isat/district/*`, `raw/isat/state/*` | Idaho State Department of Education, ISAT results data files | Public download; district file names carry the date 11142014 (November 14, 2014) | 2016-01-12 | Download page or request route |
| `raw/finance/sde_revenues_expenditures_fy2004_2014.xlsx` | Idaho State Department of Education, finance office | Provided by SDE staff by email; the original README in the 2016 archive names the contact | 2016-02-22 | Whether to name the contact; date received; any request terms |
| `raw/finance/schoolfinance_2014-08-07.xlsx` | Compiled from SDE data, with the lunch and four-day files below incorporated | Provided by a contact in 2014; the original README names the person | 2016-01-12 | Organization and role of the contact; how the compilation was made |
| `raw/finance/frl_by_district.csv` | Free or reduced lunch counts by district, in the export format of the KIDS COUNT Data Center | Provided by the same contact | 2016-03-24 | Confirm the source and whether it can be re-downloaded |
| `raw/finance/four_day_week_schools.xls` | Lists of districts planning a four-day week, 2007-08 to 2011-12 | Provided by the same contact | 2016-03-24 | Original publisher |
| `raw/census_saipe/*` | U.S. Census Bureau, Small Area Income and Poverty Estimates, school district files | Public download from the Census SAIPE school district page | 2016-03-24 (2013: 2016-03-27) | None |
| `legacy/thesis_2016/*.dta`, `*.csv` | The district master assembled for the thesis | Built by Chris in 2015 and 2016 | 2016-03-27 | How the merge was done (Excel, Stata, by hand) |
| `legacy/thesis_2016/Math2.do` | The thesis do-file | Written by Chris | 2016-06-22 | None |
| `papers/*.pdf` | The published thesis and 2018 paper | Copied from quantchris.com | | None |
| `legacy/thesis_2016/published_values.csv` | Numbers printed in the thesis tables | Transcribed in 2026 from `papers/daigle-2016-idaho-state-funding-thesis.pdf` and checked against it by test | | None |

## Rules that keep the chain intact

- A source file is never edited. A corrected or newer version is added beside it under a new name with its own manifest row (`scripts/add_to_manifest.py` refuses to overwrite).
- Every change to data or results goes through code in `src/` or `scripts/`, so the history of each number is in the commit log.
- Every commit is authored and committed by Christopher Daigle (see `CONTRIBUTING.md`).
