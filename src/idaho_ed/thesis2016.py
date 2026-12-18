"""The 2016 thesis pipeline, rebuilt in Python from Math2.do.

Each step cites the line of data/legacy/thesis_2016/Math2.do it follows.
Nothing here corrects the thesis; corrections belong in later pipelines so that
this one keeps reproducing the published tables.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

# Monthly CPI values exactly as typed in Math2.do (2013 is the base year).
CPI_MONTHLY = {
    2007: [206.7, 207.5, 207.8, 207.1, 206.3, 206.2, 207.79, 208.995, 210.778, 212.036, 213.063, 212.68],
    2008: [212.542, 212.406, 212.92, 213.917, 214.904, 214.733, 215.739, 216.339, 218.533, 219.437, 221.009, 223.04],
    2009: [223.867, 222.823, 222.132, 221.034, 217.113, 214.685, 215.923, 217.095, 217.357, 217.91, 218.567, 219.865],
    2010: [219.484, 219.884, 220.294, 220.447, 219.728, 219.307, 219.989, 220.179, 220.809, 221.202, 221.417, 221.147],
    2011: [221.331, 221.523, 221.384, 221.708, 221.671, 222.081, 223.149, 224.431, 226.558, 227.837, 228.516, 228.075],
    2012: [227.805, 228.222, 229.147, 229.195, 228.771, 228.117, 228.98, 229.995, 232.039, 232.561, 233.053, 232.701],
    2013: [231.893, 233.001, 234.083, 234.966, 233.206, 232.029, 232.759, 234.595, 235.511, 235.488, 235.979, 236.227],
}

RENAME = {
    "year": "Yr", "dist": "Dist", "grade": "Grade", "membership": "Mem", "dayweeks": "Day",
    "frlnumber": "FRL", "statesources": "State", "federalsources": "Fed",
    "annualexpenditure": "AnnExp", "taxes": "Tax", "otherlocalsources": "OthLcl",
    "povestimatednumberofrelevantchil": "Pov",
}


def inflation_index() -> dict[int, float]:
    """Multiply a year's dollars by this to express them in 2013 dollars."""
    annual = {y: sum(v) / 12 for y, v in CPI_MONTHLY.items()}
    return {y: annual[2013] / a for y, a in annual.items()}


def cohort_id(d: pd.DataFrame) -> pd.Series:
    """Cohort identifier (Math2.do lines 13 to 22).

    A cohort is a district and the class that reaches a given grade in a given
    year; it moves up one grade a year. The id is unique across districts.
    """
    c = (d["grade"] - d["year"]) + 2005
    c = c.where(c >= 1, 11 - c)
    n_dist = d.groupby("dist", sort=False).ngroup() + 1
    return c + (n_dist - 1) * int(c.max())


def _stata_float(x: pd.Series) -> pd.Series:
    """Round to single precision, as Stata's `gen` stores a new variable by default."""
    return x.astype(np.float32).astype(np.float64)


def _stata_log(x: pd.Series) -> pd.Series:
    """Natural log with Stata's rule: zero or negative input gives missing."""
    return np.log(x.where(x > 0))


def build_panel(master: pd.DataFrame, stata_float: bool = True) -> pd.DataFrame:
    """Build the thesis variables.

    stata_float=True stores each built variable in single precision, as Math2.do's
    `gen` commands did; this is what makes the printed digits reproduce. Use False
    for new work.
    """
    f = _stata_float if stata_float else (lambda x: x)
    d = master.copy().sort_values(["dist", "year", "grade"], kind="stable").reset_index(drop=True)
    d["cohort"] = cohort_id(d)
    d = d.rename(columns=RENAME)

    d["InfInd13"] = f(d["Yr"].map(inflation_index()))
    d["AnnInfExp"] = f(d["AnnExp"] * d["InfInd13"])
    for k in ["State", "Fed", "Tax", "OthLcl"]:
        d["Inf" + k] = f(d[k] * d["InfInd13"])

    # Per-pupil amounts divide by Mem, which is average daily attendance (see docs/DATA_SOURCES.md).
    d["InfStatePPE"] = f(d["InfState"] / d["Mem"])
    d["LInfStatePPE"] = f(_stata_log(d["InfStatePPE"]))
    d["InfFedPPE"] = f(d["InfFed"] / d["Mem"])
    d["LInfFedPPE"] = f(_stata_log(d["InfFedPPE"]))
    d["InfTotPPE"] = f(d["AnnInfExp"] / d["Mem"])
    d["LInfTotPPE"] = f(_stata_log(d["InfTotPPE"]))
    # Local = expenditure minus state and federal revenue (the thesis's residual definition).
    d["Lcl"] = f(d["AnnExp"] - (d["State"] + d["Fed"]))
    d["InfLclPPE"] = f(d["Lcl"] * d["InfInd13"] / d["Mem"])
    d["LInfLclPPE"] = f(_stata_log(d["InfLclPPE"]))

    d["FRLProp"] = f(d["FRL"] / d["Mem"])
    d["Pov517Prop"] = f(d["Pov"] / d["Mem"])
    d["Pass"] = f(d["alla"] + d["allp"])       # advanced + proficient, percent
    d["Fail"] = f(d["allb"] + d["allbb"])

    # Lags follow Stata's L. operator: the same cohort's value in the previous calendar year.
    d = d.sort_values(["cohort", "Yr"]).reset_index(drop=True)
    g = d.groupby("cohort")
    for L in range(1, 6):
        lag = g["LInfStatePPE"].shift(L)
        ok = g["Yr"].shift(L) == d["Yr"] - L
        d[f"L{L}LInfStatePPE"] = lag.where(ok)
    return d


# The thesis models, by table: (outcome, regressors).
TABLES = {
    "6.1": ("allp", ["LInfStatePPE", "FRLProp", "Day"]),
    "6.2": ("allp", ["LInfStatePPE", "LInfLclPPE", "FRLProp", "Day"]),
    "6.3": ("Pass", ["LInfStatePPE", "LInfLclPPE", "FRLProp", "Day"]),
    "6.4": ("Pass", ["LInfStatePPE", "LInfLclPPE", "LInfFedPPE", "FRLProp", "Day"]),
    "6.5": ("Pass", ["LInfStatePPE", "LInfLclPPE", "FRLProp", "Day",
                     "L1LInfStatePPE", "L2LInfStatePPE", "L3LInfStatePPE"]),
    "6.6": ("Pass", ["LInfStatePPE", "LInfLclPPE", "LInfFedPPE", "FRLProp", "Day",
                     "L1LInfStatePPE", "L2LInfStatePPE", "L3LInfStatePPE"]),
}
