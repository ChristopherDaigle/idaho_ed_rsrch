# State funding and student achievement in Idaho

Data, code and checks for my research on Idaho's cut to state school funding after 2008 and what it did to student achievement. It began as my 2016 Boise State honors thesis (mentor Dr. Christine Loucks) and a 2018 follow-up at UConn, and it continues here with new questions and methods. The research questions and the plan are in [`docs/PLAN.md`](docs/PLAN.md).

## What is here

| Path | Contents |
|---|---|
| `data/raw/` | Public source files: ISAT results by district (Idaho SDE), district finance (Idaho SDE), Census SAIPE poverty estimates. Never edited. |
| `data/legacy/thesis_2016/` | The district master and Stata do-file exactly as the 2016 thesis used them |
| `data/processed/` | The tidy panel: one row per district, grade and year, 2007 to 2013 (mathematics) |
| `data/MANIFEST.csv` | Every file with its SHA-256 checksum and origin |
| `papers/` | The published 2016 thesis and 2018 paper |
| `outputs/thesis_2016/` | The thesis tables recomputed from the data: one CSV per table, the same tables in the thesis layout (`tables.md`), and a line-by-line comparison with print (`comparison.csv`) |
| `docs/` | [Plan](docs/PLAN.md), [data sources](docs/DATA_SOURCES.md), [provenance](docs/PROVENANCE.md), [data dictionary](docs/DATA_DICTIONARY.md), [decisions](docs/DECISIONS.md), [thesis reproduction report](docs/REPRODUCTION_THESIS_2016.md) |
| `src/idaho_ed/` | The Python package: loaders, source readers, the thesis pipeline, estimators |
| `scripts/` | One entry point per output |
| `tests/` | Checks that every file is intact, the master matches its sources, the estimator matches an independent library, the printed values match the PDF, and the outputs are current |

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

## How to audit it

Every link from a source file to a published number is checked by a test, and `docs/PROVENANCE.md` lists each link with the test that guards it. In short:

1. `data/MANIFEST.csv` fixes every source file by checksum.
2. `tests/test_sources.py` ties every column the thesis uses to its public source, district by district and year by year.
3. `src/idaho_ed/thesis2016.py` rebuilds the thesis variables, citing the `Math2.do` line for each step; `tests/test_estimators.py` checks the estimator against linearmodels.
4. `outputs/thesis_2016/tables.md` shows each recomputed regression; `comparison.csv` lines every number up with the printed thesis, whose transcription `tests/test_published.py` checks against the PDF page by page.

## Where things stand

- **The 2016 thesis reproduces from its data.** Of the 177 numbers printed in Tables 5.5 and 6.1 to 6.6, 160 agree with the recomputed tables to the last printed digit, and each of the other 17 is a print slip or the Table 6.5 header block, which comes from a different run. All are listed in `docs/REPRODUCTION_THESIS_2016.md`.
- **Every column the thesis uses is traced to a public source** (ISAT results, SDE finance, Census SAIPE, Kids Count lunch counts, the four-day-week flag). What the thesis calls membership is average daily attendance, and its revenue figures are all-funds totals. Details and the one known discrepancy are in `docs/DATA_SOURCES.md` and `docs/PROVENANCE.md`.
- **Next:** rebuild the panel from the raw files alone, then the 2018 follow-up.

## Contributing

Code follows the Google Python Style Guide and commits follow the Udacity commit message style; see `CONTRIBUTING.md`.

## Citing

Cite the release you used (for example `v0.1.0`), so the numbers can be traced to the exact files. See `CITATION.cff`.

## License

Code: MIT (see `LICENSE`). The source data are public records from the Idaho State Department of Education and the U.S. Census Bureau and remain subject to their terms.
