"""Compare the rebuilt 2016 pipeline with every printed number in Tables 5.5 and 6.1 to 6.6."""
from __future__ import annotations

import pandas as pd

from . import thesis2016
from .estimators import within_fe, xtsum
from .thesis2016_printed import TABLE_5_5, TABLES, last_digit

# Known differences, each explained in docs/REPRODUCTION_THESIS_2016.md.
KNOWN_SLIPS = {
    ("6.1", "LInfStatePPE", "coef"): "digits transposed in print (5.4806 printed as 5.4861)",
    ("6.1", "Day", "coef"): "sign dropped in print; the printed t (-1.10) is negative",
    ("6.1", "fit", "r2_overall"): "overall and within R-squared swapped in print",
    ("6.1", "fit", "r2_within"): "overall and within R-squared swapped in print",
    ("6.3", "LInfStatePPE", "se"): "digit dropped in print (2.035559 printed as 2.03559)",
    ("6.5", "L1LInfStatePPE", "t"): "printed 0.69; coefficient over se is 2.69",
    ("6.6", "LInfLclPPE", "t"): "printed -0.04; coefficient over se is -0.40",
    ("6.6", "fit", "r2_overall"): "printed 0.39 for 0.0390",
}
# Table 6.5's fit block (N, groups, F, R-squared, sigma) belongs to a different run.
SLIP_65_FIT = "fit block of Table 6.5 comes from a different run (8 regressors, N 2004)"


def compare(panel: pd.DataFrame | None = None) -> pd.DataFrame:
    if panel is None:
        from .data import load_thesis_2016_panel
        panel = load_thesis_2016_panel()
    rows = []

    def add(table, item, stat, printed, value):
        unit = last_digit(printed)
        diff = abs(float(printed) - value)
        if diff <= 0.5 * unit + 1e-12:
            grade = "exact"
        elif diff <= 1.5 * unit:
            grade = "last digit"      # one unit in the last printed digit (rounding)
        else:
            grade = "differs"
        note = KNOWN_SLIPS.get((table, item, stat), "")
        if table == "6.5" and item == "fit":
            note = SLIP_65_FIT
        rows.append({"table": table, "item": item, "stat": stat, "printed": printed,
                     "reproduced": value, "grade": grade, "known_slip": note})

    for var, p in TABLE_5_5.items():
        r = xtsum(panel, var)
        for stat, printed in p.items():
            add("5.5", var, stat, printed, r[stat])

    for table, (y, xs) in thesis2016.TABLES.items():
        res = within_fe(panel, y, xs)
        p = TABLES[table]
        for var, (c, s, t) in p["rows"].items():
            add(table, var, "coef", c, res.params[var])
            add(table, var, "se", s, res.bse[var])
            add(table, var, "t", t, res.tvalues[var])
        add(table, "const", "coef", p["const"], res.const)
        for stat, printed in p["fit"].items():
            add(table, "fit", stat, printed, float(getattr(res, stat)))
    return pd.DataFrame(rows)
