# Plan

## What this repository is for

One home for the data, code and checks behind the Idaho school-funding research: the 2016 Boise State honors thesis, the 2018 UConn follow-up, and the new work. Every analysis and every article reads from the same files, through the same loaders, so a number on the site can always be traced back to a source file and a line of code.

## The questions

1. **Core:** did Idaho's cut to state school funding lower student achievement, and by how much per dollar?
2. **Two populations:** every district faced the same statewide cut at the same time. Did districts that relied more on state money before the cut lose more ground than districts that relied less? This exposure design is how question 1 is answered credibly.
3. **Mechanisms:** how did districts absorb the cut (local levies, federal stimulus money, four-day weeks)?
4. **Stability:** does the direction of the effect hold across grades, years and student groups?
5. **Recovery:** when funding returned after 2013, did achievement return?

## Stages

| Stage | What | Status |
|---|---|---|
| 0 | Reproduce the 2016 thesis from its own files | Done: 177 printed values, checked against the PDF, compared with tables computed from the data; every difference explained (`docs/REPRODUCTION_THESIS_2016.md`) |
| 1 | Organize the data: sources with checksums, a tidy panel, a data dictionary, tests that tie the master to public sources | Done: every column the thesis uses is traced to a source file (`docs/PROVENANCE.md`) |
| 2 | Rebuild the panel from `data/raw` alone, without the 2016 master, and show it matches | Next |
| 3 | Reproduce the 2018 paper (needs `ISATMetrics2.dta` and `DaigleProjectDo.do`) | Waiting for files |
| 4 | Analysis panel v1: grades, outcomes and the exposure measure fixed by decision (`docs/DECISIONS.md`) | After stage 2 |
| 5 | The papers and the practical essay, each with its own script that writes its tables and figures | After stage 4 |
| 6 | Extensions: post-2013 recovery, subgroups, school level | Later |

## Layout

```
data/
  MANIFEST.csv          every source file with its checksum and origin
  raw/                  public source files, never edited
  legacy/thesis_2016/   the 2016 master and do-file, never edited
  processed/            built by scripts; committed so articles can cite a version
papers/                 the published thesis and 2018 paper
outputs/thesis_2016/    reproduced tables, generated and committed
docs/                   plan, sources, provenance, decisions, data dictionary, reproduction report
src/idaho_ed/           the package: paths, loaders, source readers, pipelines, estimators
scripts/                one entry point per output
tests/                  reproduction and source checks
```

Later stages add `analysis/<paper>/` folders, each with a script that reads the processed panel and writes its own tables and figures into `outputs/<paper>/`.

## Conventions

- **Raw files are read-only.** Every change happens in code.
- **One source of truth per column.** Each processed column is declared once in `src/idaho_ed/panel.py` with its units and meaning; the dictionary is generated from it.
- **Reproduce before changing.** Anything that alters a published number is a new pipeline or a new option, never an edit to the old one, so the published numbers stay reproducible.
- **Tests guard the joins.** A change that breaks agreement with the sources or with the printed tables fails the tests.
- **Python only**, with dependencies listed in `pyproject.toml`.

## How the site will reference this work

- Each version of the processed data is a tagged release (for example `v0.1.0`). An article names the release it used, so its numbers stay reproducible after the data moves on.
- An article links to the file at that tag, the data dictionary, and the script that made each figure.
- Figure data for the site is a small extract, copied into the site repository at build time with the release noted beside it, so pages do not depend on GitHub at load time. How the site stores and loads those extracts is a decision for the site chat.
- A DOI through Zenodo can be added once the first paper is public.
