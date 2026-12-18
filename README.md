# State funding and student achievement in Idaho

Data, code and checks for my research on Idaho's cut to state school funding after 2008 and what it did to student achievement. It began as my 2016 Boise State honors thesis (mentor Dr. Christine Loucks) and a 2018 follow-up at UConn, and it continues here with new questions and methods. The research questions and the plan are in [`docs/PLAN.md`](docs/PLAN.md).

## What is here

| Path | Contents |
|---|---|
| `data/raw/` | Public source files: ISAT results by district (Idaho SDE), district finance (Idaho SDE), Census SAIPE poverty estimates. Never edited. |
| `data/legacy/thesis_2016/` | The district master and Stata do-file exactly as the 2016 thesis used them |
| `data/processed/` | The tidy panel: one row per district, grade and year, 2007 to 2013 (mathematics) |
| `data/MANIFEST.csv` | Every source file with its SHA-256 checksum |
| `docs/` | [Plan](docs/PLAN.md), [data sources](docs/DATA_SOURCES.md), [data dictionary](docs/DATA_DICTIONARY.md), [decisions](docs/DECISIONS.md), [thesis reproduction report](docs/REPRODUCTION_THESIS_2016.md) |
| `src/idaho_ed/` | The Python package: loaders, source readers, the thesis pipeline, estimators |
| `scripts/` | One entry point per output |
| `tests/` | Checks that the data match their sources and that the thesis tables reproduce |

## Quick start

```shell
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
python scripts/verify_data.py          # every source file matches its checksum
python scripts/build_processed.py      # rebuild data/processed and the data dictionary
python scripts/reproduce_thesis_2016.py
pytest
```

In Python:

```python
from idaho_ed import panel, data

df = panel.load()                       # the tidy panel
thesis = data.load_thesis_2016_panel()  # the 2016 master with the thesis variables built
```

Without installing anything, the tidy panel is a plain CSV: `data/processed/idaho_math_district_grade_year_2007_2013.csv`, documented column by column in `docs/DATA_DICTIONARY.md`.

## Where things stand

- **The 2016 thesis reproduces.** All 177 numbers printed in its Tables 5.5 and 6.1 to 6.6 were rebuilt from the original files. 160 agree to the last printed digit; each of the other 17 is a print slip or a header block from a different run, listed in the report.
- **The master agrees with the public sources** for test results, revenue, expenditure and attendance. What the thesis calls membership is average daily attendance, and its revenue figures are all-funds totals. Details and known issues are in `docs/DATA_SOURCES.md`.
- **Next:** rebuild the panel from the raw files alone, then the 2018 follow-up.

## Citing

Cite the release you used (for example `v0.1.0`), so the numbers can be traced to the exact files. See `CITATION.cff`.

## License

Code: MIT (see `LICENSE`). The source data are public records from the Idaho State Department of Education and the U.S. Census Bureau and remain subject to their terms.
