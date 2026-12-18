"""The 2016 master agrees with the public source files it was built from."""
import numpy as np
import pandas as pd
import pytest

from idaho_ed import panel, sources


@pytest.fixture(scope="module")
def tidy():
    return panel.build()


def test_isat_outcomes_match_state_files(tidy):
    raw = sources.isat_district().rename(columns={"Dist #": "district_id", "Grade": "grade"})
    m = tidy.merge(raw, on=["district_id", "year", "grade"], how="left", validate="one_to_one")
    for ours, theirs in [("pct_proficient", "All P"), ("pct_advanced", "All A"),
                         ("pct_basic", "All B"), ("pct_below_basic", "All BB"),
                         ("scale_score", "All SS"), ("n_tested", "All Tested")]:
        a, b = m[ours], m[theirs]
        assert (a.isna() == b.isna()).all(), ours
        assert np.allclose(a.dropna(), b.dropna(), atol=1e-4), ours


@pytest.mark.parametrize("fy", list(sources.YEARS))
def test_finance_matches_sde_all_funds(tidy, fy):
    d = tidy[(tidy.year == fy) & tidy.revenue_state.notna()].drop_duplicates("district_id")
    rev = sources.sde_finance(fy, "all_rev")
    exp = sources.sde_finance(fy, "all_exp")
    ada = next(c for c in exp.columns if "Average Daily Attendance" in c)
    rev = rev[["district_id", "State Sources", "Federal Sources", "Taxes", "Other Local Sources"]]
    m = d.merge(rev, on="district_id", how="inner").merge(
        exp[["district_id", "Total Expenditures", ada]], on="district_id", how="inner")
    # Known exception: district 477 in FY2012 reports other local revenue as -29;
    # the master has +29. Logged in docs/DATA_SOURCES.md.
    m = m[~((m.district_id == 477) & (fy == 2012))]
    assert len(m) == len(d) - int(fy == 2012 and 477 in set(d.district_id))
    pairs = [("revenue_state", "State Sources"), ("revenue_federal", "Federal Sources"),
             ("revenue_taxes", "Taxes"), ("revenue_other_local", "Other Local Sources"),
             ("expenditure_total", "Total Expenditures"),
             ("ada", ada)]
    for ours, theirs in pairs:
        both = m[[ours, theirs]].apply(pd.to_numeric, errors="coerce").dropna()
        assert np.isclose(both[ours], both[theirs], rtol=1e-6, atol=0.5).all(), (fy, ours)
