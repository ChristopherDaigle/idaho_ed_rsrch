"""Readers for the raw source files in data/raw.

These are the starting point for rebuilding the panel from public sources
(Stage 2 in docs/PLAN.md). Today they are used to check that the 2016 master
agrees with its sources.
"""
from __future__ import annotations

import pandas as pd

from . import paths
from .data import verify

YEARS = range(2007, 2014)
SDE_FINANCE = paths.RAW / "finance" / "sde_revenues_expenditures_fy2004_2014.xlsx"

# Workbook sheet name prefixes, by short name.
SDE_SHEETS = {
    "all_rev": "All Funds Rev",
    "all_exp": "All Funds Expd",
    "mo_rev": "M&O Fund Rev",
    "mo_exp": "M&O Fund Expd",
}


def isat_district(subject: str | None = "Mathematics") -> pd.DataFrame:
    """State ISAT district results, spring 2007 to 2013, one file per year.

    Returns the files stacked with a `year` column. Suppressed cells are missing.
    """
    frames = []
    for y in YEARS:
        path = paths.RAW / "isat" / "district" / f"isat_district_spring{y}.csv"
        verify(path)
        f = pd.read_csv(path, low_memory=False)
        f.insert(0, "year", y)
        frames.append(f)
    out = pd.concat(frames, ignore_index=True)
    if subject is not None:
        out = out[out["Subject"] == subject]
    num = [c for c in out.columns if c not in ("Admin ID", "Subject")]
    out[num] = out[num].apply(pd.to_numeric, errors="coerce")
    return out.reset_index(drop=True)


def sde_finance(fy: int, sheet: str = "all_rev") -> pd.DataFrame:
    """One fiscal-year sheet of the State Department of Education finance workbook.

    Columns are taken from the sheet's header row; `district_id` comes from the
    second column. Totals and blank rows are dropped.
    """
    verify(SDE_FINANCE)
    prefix = f"FY{fy} {SDE_SHEETS[sheet]}"
    names = [s for s in pd.ExcelFile(SDE_FINANCE).sheet_names if s.startswith(prefix)]
    if not names:
        raise KeyError(prefix)
    t = pd.read_excel(SDE_FINANCE, sheet_name=names[0], header=None)
    first = t.iloc[:, 0].astype(str).str.strip()
    hdr = int(first[first.str.startswith("School District")].index[0])
    cols = [str(c).strip() if pd.notna(c) else f"_blank{i}" for i, c in enumerate(t.iloc[hdr])]
    cols[1], cols[2] = "district_id", "district_name"
    body = t.iloc[hdr + 1:].copy()
    body.columns = cols
    body = body[pd.to_numeric(body["district_id"], errors="coerce").notna()]
    body["district_id"] = body["district_id"].astype(float).astype(int)
    body = body.drop(columns=[c for c in body.columns if c.startswith("_blank")])
    body.insert(0, "fiscal_year", fy)
    return body.drop_duplicates("district_id").reset_index(drop=True)
