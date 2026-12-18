"""The tidy panel that analyses and articles read.

One row per district, grade and year (mathematics, all students). Each column is
declared once below with its thesis name, units and meaning; the CSV in
data/processed and docs/DATA_DICTIONARY.md are both generated from this list.
"""
from __future__ import annotations

from dataclasses import dataclass

import pandas as pd

from . import paths

VERSION = "0.1.0"
FILENAME = "idaho_math_district_grade_year_2007_2013.csv"


@dataclass(frozen=True)
class Column:
    name: str
    source: str          # column in the built thesis panel
    units: str
    description: str
    thesis_name: str = ""


COLUMNS = [
    # Identifiers
    Column("district_id", "Dist", "id", "Idaho district or charter number as reported by the State Department of Education", "dist"),
    Column("year", "Yr", "year", "Spring test year (2007 = spring 2007, fiscal year 2007)", "Yr"),
    Column("grade", "Grade", "grade", "Grade tested (3 to 12; see docs/DECISIONS.md on grades 11 and 12)", "Grade"),
    Column("cohort_id", "cohort", "id", "District and class moving up one grade a year (Math2.do lines 13 to 22)", "cohort"),
    # Outcomes, all students
    Column("n_tested", "alltested", "students", "Students tested in the cell", "alltested"),
    Column("scale_score", "allss", "ISAT scale", "Mean ISAT scale score", "allss"),
    Column("pct_below_basic", "allbb", "percent", "Share scoring below basic", "allbb"),
    Column("pct_basic", "allb", "percent", "Share scoring basic", "allb"),
    Column("pct_proficient", "allp", "percent", "Share scoring proficient (the thesis's base outcome, AllP)", "allp"),
    Column("pct_advanced", "alla", "percent", "Share scoring advanced", "alla"),
    Column("pct_proficient_or_advanced", "Pass", "percent", "Proficient plus advanced (the thesis's Pass)", "Pass"),
    # District finance, nominal dollars, fiscal year
    Column("expenditure_total", "AnnExp", "dollars", "Total expenditures, all funds (SDE finance workbook)", "annualexpenditure"),
    Column("revenue_taxes", "Tax", "dollars", "Revenue from local taxes, all funds (SDE finance workbook)", "taxes"),
    Column("revenue_other_local", "OthLcl", "dollars", "Revenue from other local sources, all funds (SDE finance workbook)", "otherlocalsources"),
    Column("revenue_state", "State", "dollars", "Revenue from state sources, all funds (SDE finance workbook)", "statesources"),
    Column("revenue_federal", "Fed", "dollars", "Revenue from federal sources, all funds (SDE finance workbook)", "federalsources"),
    Column("revenue_other", "othersources", "dollars", "Revenue from other sources, all funds (SDE finance workbook)", "othersources"),
    Column("ada", "Mem", "students", "Average daily attendance from the SDE finance workbook: full-term in every year except 2011, which uses first-reporting-period ADA (the workbook's only 2011 figure). The per-pupil denominator throughout the thesis, where it is named membership (Mem)", "membership"),
    # Controls
    Column("four_day_week", "Day", "0/1", "District on a four-day school week", "dayweeks"),
    Column("frl_count", "FRL", "students", "Students eligible for free or reduced-price lunch", "frlnumber"),
    Column("saipe_population", "estimatedtotalpopulationofthesch", "people", "Census SAIPE estimated total population of the district", ""),
    Column("saipe_children_5_17", "estimatedpopulation517childrenin", "people", "Census SAIPE estimated population aged 5 to 17", ""),
    Column("saipe_poverty_5_17", "Pov", "people", "Census SAIPE estimated related children 5 to 17 in poverty", "povestimatednumberofrelevantchil"),
    # Built as in the thesis (2013 dollars, divided by ADA, which the thesis calls membership)
    Column("cpi_to_2013", "InfInd13", "ratio", "Multiplier to 2013 dollars from the CPI values typed in Math2.do", "InfInd13"),
    Column("state_ppe_real", "InfStatePPE", "2013 dollars per ADA student", "State revenue (all funds) per ADA student", "InfStatePPE"),
    Column("log_state_ppe_real", "LInfStatePPE", "log", "Log of state_ppe_real (the thesis's main regressor)", "LInfStatePPE"),
    Column("federal_ppe_real", "InfFedPPE", "2013 dollars per ADA student", "Federal revenue (all funds) per ADA student", "InfFedPPE"),
    Column("log_federal_ppe_real", "LInfFedPPE", "log", "Log of federal_ppe_real; missing when federal revenue is zero", "LInfFedPPE"),
    Column("local_ppe_real", "InfLclPPE", "2013 dollars per ADA student", "Expenditure minus state and federal revenue, per ADA student (the thesis's residual definition of local)", "InfLclPPE"),
    Column("log_local_ppe_real", "LInfLclPPE", "log", "Log of local_ppe_real; missing when not positive", "LInfLclPPE"),
    Column("total_ppe_real", "InfTotPPE", "2013 dollars per ADA student", "Expenditure (all funds) per ADA student", "InfTotPPE"),
    Column("frl_share", "FRLProp", "ratio", "frl_count / ada; can exceed 1 because attendance is smaller than enrollment", "FRLProp"),
    Column("poverty_share", "Pov517Prop", "ratio", "saipe_poverty_5_17 / ada; can exceed 1", "Pov517Prop"),
    Column("log_state_ppe_real_lag1", "L1LInfStatePPE", "log", "Same cohort's log_state_ppe_real one year earlier", "L1.LInfStatePPE"),
    Column("log_state_ppe_real_lag2", "L2LInfStatePPE", "log", "Two years earlier", "L2.LInfStatePPE"),
    Column("log_state_ppe_real_lag3", "L3LInfStatePPE", "log", "Three years earlier", "L3.LInfStatePPE"),
]


def build() -> pd.DataFrame:
    """Build the tidy panel from the 2016 master in double precision."""
    from .data import load_thesis_2016_master
    from .thesis2016 import build_panel

    b = build_panel(load_thesis_2016_master("math"), stata_float=False)
    out = pd.DataFrame({c.name: b[c.source] for c in COLUMNS})
    # Columns stored in single precision in the source are written at that precision
    # (1.8, not 1.799999952).
    for name in out.columns:
        if out[name].dtype == "float32":
            out[name] = out[name].to_numpy().astype(str).astype(float)
    # Recompute the sum from the cleaned parts, so 83.9 is not written as 83.899994.
    out["pct_proficient_or_advanced"] = (out["pct_proficient"] + out["pct_advanced"]).round(6)
    for c in ["district_id", "year", "grade", "cohort_id"]:
        out[c] = out[c].astype(int)
    return out.sort_values(["district_id", "grade", "year"]).reset_index(drop=True)


def load() -> pd.DataFrame:
    """Read the committed tidy panel (fast; no rebuild)."""
    return pd.read_csv(paths.PROCESSED / FILENAME)


def dictionary_markdown(df: pd.DataFrame) -> str:
    lines = [
        "# Data dictionary: " + FILENAME, "",
        f"Version {VERSION}. One row per district, grade and year; mathematics; all students. "
        f"{len(df):,} rows, {df['district_id'].nunique()} districts, years "
        f"{df['year'].min()} to {df['year'].max()}. Generated by `scripts/build_processed.py` "
        "from `src/idaho_ed/panel.py`; do not edit by hand.", "",
        "| Column | Units | Description | Thesis name | Non-missing | Min | Max |",
        "|---|---|---|---|---|---|---|",
    ]
    for c in COLUMNS:
        s = df[c.name]
        nn = int(s.notna().sum())
        lo = "" if nn == 0 else f"{s.min():.6g}"
        hi = "" if nn == 0 else f"{s.max():.6g}"
        lines.append(f"| `{c.name}` | {c.units} | {c.description} | {c.thesis_name} | {nn:,} | {lo} | {hi} |")
    return "\n".join(lines) + "\n"
