"""Every column the thesis uses agrees with the public source it came from.

Each test joins the 2016 master to a raw source file by district number and
year and requires the values to be equal. Together they trace the master's
outcomes, finance, attendance and controls back to data/raw.
"""

import numpy as np
import pandas as pd
import pytest

from idaho_ed import sources

# District 477 in FY2012 reports other local revenue as -29 in the SDE
# workbook; the master has +29. Logged in docs/DATA_SOURCES.md.
KNOWN_FINANCE_EXCEPTION = (477, 2012)


def _assert_equal(left, right, label, atol=0.0):
    """Asserts two aligned Series agree, including where values are missing."""
    left = pd.to_numeric(left, errors='coerce').reset_index(drop=True)
    right = pd.to_numeric(right, errors='coerce').reset_index(drop=True)
    assert (left.isna() == right.isna()).all(), f'{label}: missing differ'
    both = left.notna()
    assert np.allclose(left[both], right[both], rtol=0, atol=atol), label


def test_isat_outcomes_match_state_files(master):
    raw = sources.isat_district().rename(columns={
        'Dist #': 'dist',
        'Grade': 'grade'
    })
    merged = master.merge(raw,
                          on=['dist', 'year', 'grade'],
                          how='left',
                          validate='one_to_one')
    for ours, theirs in [('allp', 'All P'), ('alla', 'All A'),
                         ('allb', 'All B'), ('allbb', 'All BB'),
                         ('allss', 'All SS'), ('alltested', 'All Tested')]:
        _assert_equal(merged[ours], merged[theirs], ours, atol=1e-4)


@pytest.mark.parametrize('year', list(sources.YEARS))
def test_finance_matches_sde_all_funds(district_years, year):
    master = district_years[(district_years['year'] == year) &
                            district_years['statesources'].notna()]
    revenue = sources.sde_finance(year, 'all_rev')[[
        'district_id', 'State Sources', 'Federal Sources', 'Taxes',
        'Other Local Sources'
    ]]
    spending = sources.sde_finance(year, 'all_exp')
    attendance = next(
        c for c in spending.columns if 'Average Daily Attendance' in c)
    merged = master.merge(revenue, left_on='dist', right_on='district_id')
    merged = merged.merge(
        spending[['district_id', 'Total Expenditures', attendance]],
        on='district_id')
    assert len(merged) == len(master)
    if year == KNOWN_FINANCE_EXCEPTION[1]:
        merged = merged[merged['dist'] != KNOWN_FINANCE_EXCEPTION[0]]
    for ours, theirs in [('statesources', 'State Sources'),
                         ('federalsources', 'Federal Sources'),
                         ('taxes', 'Taxes'),
                         ('otherlocalsources', 'Other Local Sources'),
                         ('annualexpenditure', 'Total Expenditures'),
                         ('membership', attendance)]:
        _assert_equal(merged[ours], merged[theirs], f'{year} {ours}', atol=0.5)


def test_2011_attendance_is_first_reporting_period():
    for year in sources.YEARS:
        spending = sources.sde_finance(year, 'all_exp')
        attendance = [
            c for c in spending.columns
            if c.endswith('Average Daily Attendance (ADA)') or
            c.endswith('Average Daily Attendance (ADA)**')
        ]
        assert len(attendance) == 1, (year, attendance)
        expected = 'First Reporting Period' if year == 2011 else 'Full-Term'
        assert attendance[0].startswith(expected), (year, attendance[0])


def test_census_saipe_matches_same_year_file(district_years):
    census = pd.concat([sources.saipe(y) for y in sources.YEARS])
    master = district_years.dropna(subset=['estimatedtotalpopulationofthesch'])
    merged = master.merge(census,
                          left_on=['dist', 'year'],
                          right_on=['district_id', 'year'],
                          how='left',
                          validate='one_to_one')
    for ours, theirs in [('estimatedtotalpopulationofthesch', 'population'),
                         ('estimatedpopulation517childrenin',
                          'population_5_17'),
                         ('povestimatednumberofrelevantchil', 'poverty_5_17')]:
        _assert_equal(merged[ours], merged[theirs], ours)


def test_free_lunch_counts_match_kids_count(district_years):
    lunch = sources.kids_count_frl()
    master = district_years.dropna(subset=['frlnumber'])
    merged = master.merge(lunch,
                          left_on=['dist', 'year'],
                          right_on=['district_id', 'year'],
                          how='left',
                          validate='one_to_one')
    _assert_equal(merged['frlnumber'], merged['frl_count'], 'frlnumber')


def test_four_day_week_matches_compilation(district_years):
    compiled = sources.compilation()
    master = district_years.dropna(subset=['dayweeks'])
    merged = master.merge(compiled,
                          left_on=['dist', 'year'],
                          right_on=['district_id', 'year'],
                          how='left',
                          validate='one_to_one')
    _assert_equal(merged['dayweeks'], merged['4DAY WEEKS'], 'dayweeks')
