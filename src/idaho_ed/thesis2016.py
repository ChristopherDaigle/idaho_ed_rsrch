"""The 2016 thesis pipeline, rebuilt in Python from Math2.do.

Each step cites the lines of data/legacy/thesis_2016/Math2.do it follows.
Nothing here corrects the thesis: this module exists to reproduce the published
tables, so corrections belong in later pipelines.

Variable names (LInfStatePPE and so on) are kept exactly as in Math2.do, an
intentional exception to the naming rules in CONTRIBUTING.md, so that every
line can be compared with the do-file.
"""

import numpy as np
import pandas as pd

# Monthly CPI values exactly as typed in Math2.do; 2013 is the base year.
CPI_MONTHLY = {
    2007: [
        206.7, 207.5, 207.8, 207.1, 206.3, 206.2, 207.79, 208.995, 210.778,
        212.036, 213.063, 212.68
    ],
    2008: [
        212.542, 212.406, 212.92, 213.917, 214.904, 214.733, 215.739, 216.339,
        218.533, 219.437, 221.009, 223.04
    ],
    2009: [
        223.867, 222.823, 222.132, 221.034, 217.113, 214.685, 215.923, 217.095,
        217.357, 217.91, 218.567, 219.865
    ],
    2010: [
        219.484, 219.884, 220.294, 220.447, 219.728, 219.307, 219.989, 220.179,
        220.809, 221.202, 221.417, 221.147
    ],
    2011: [
        221.331, 221.523, 221.384, 221.708, 221.671, 222.081, 223.149, 224.431,
        226.558, 227.837, 228.516, 228.075
    ],
    2012: [
        227.805, 228.222, 229.147, 229.195, 228.771, 228.117, 228.98, 229.995,
        232.039, 232.561, 233.053, 232.701
    ],
    2013: [
        231.893, 233.001, 234.083, 234.966, 233.206, 232.029, 232.759, 234.595,
        235.511, 235.488, 235.979, 236.227
    ],
}

# Master column names and the names Math2.do gives them.
RENAME = {
    'year': 'Yr',
    'dist': 'Dist',
    'grade': 'Grade',
    'membership': 'Mem',
    'dayweeks': 'Day',
    'frlnumber': 'FRL',
    'statesources': 'State',
    'federalsources': 'Fed',
    'annualexpenditure': 'AnnExp',
    'taxes': 'Tax',
    'otherlocalsources': 'OthLcl',
    'povestimatednumberofrelevantchil': 'Pov',
}

# The thesis models, by table: (outcome, regressors). DO_FILE_LINES gives the
# Math2.do line that runs each one.
TABLES = {
    '6.1': ('allp', ['LInfStatePPE', 'FRLProp', 'Day']),
    '6.2': ('allp', ['LInfStatePPE', 'LInfLclPPE', 'FRLProp', 'Day']),
    '6.3': ('Pass', ['LInfStatePPE', 'LInfLclPPE', 'FRLProp', 'Day']),
    '6.4':
        ('Pass', ['LInfStatePPE', 'LInfLclPPE', 'LInfFedPPE', 'FRLProp',
                  'Day']),
    '6.5': ('Pass', [
        'LInfStatePPE', 'LInfLclPPE', 'FRLProp', 'Day', 'L1LInfStatePPE',
        'L2LInfStatePPE', 'L3LInfStatePPE'
    ]),
    '6.6': ('Pass', [
        'LInfStatePPE', 'LInfLclPPE', 'LInfFedPPE', 'FRLProp', 'Day',
        'L1LInfStatePPE', 'L2LInfStatePPE', 'L3LInfStatePPE'
    ]),
}

# Table 6.6 is not in Math2.do: no line runs its model (federal revenue plus
# three lags), so it was most likely run interactively.
DO_FILE_LINES = {
    '5.5': 460,
    '6.1': 787,
    '6.2': 788,
    '6.3': 789,
    '6.4': 790,
    '6.5': 791,
    '6.6': None,
}

# Variables summarized in Table 5.5, as named in the panel. Math2.do line 460
# lists Pov and FRL, but the printed table shows, and reproduces from, the
# proportions Pov517Prop and FRLProp.
TABLE_5_5_VARIABLES = ['allp', 'LInfStatePPE', 'Pov517Prop', 'FRLProp', 'Day']


def inflation_index() -> dict[int, float]:
    """Computes the multiplier that converts a year's dollars to 2013 dollars.

    Returns:
        A dict mapping each year to the 2013 annual-average CPI divided by
        that year's.
    """
    annual = {year: sum(v) / 12 for year, v in CPI_MONTHLY.items()}
    return {year: annual[2013] / a for year, a in annual.items()}


def cohort_id(master: pd.DataFrame) -> pd.Series:
    """Builds the cohort identifier (Math2.do lines 13 to 22).

    A cohort is a district and the class that reaches a given grade in a given
    year; it moves up one grade a year. The id is unique across districts.

    Args:
        master: The master file, sorted by district, year and grade.

    Returns:
        A Series of integer cohort ids aligned with `master`.
    """
    cohort = (master['grade'] - master['year']) + 2005
    cohort = cohort.where(cohort >= 1, 11 - cohort)
    district_number = master.groupby('dist', sort=False).ngroup() + 1
    return cohort + (district_number - 1) * int(cohort.max())


def _stata_float(values: pd.Series) -> pd.Series:
    """Rounds to single precision, as Stata's `gen` stores a new variable."""
    return values.astype(np.float32).astype(np.float64)


def _stata_log(values: pd.Series) -> pd.Series:
    """Takes the natural log; a non-positive input is missing, as in Stata."""
    return np.log(values.where(values > 0))


def build_panel(master: pd.DataFrame, stata_float: bool = True) -> pd.DataFrame:
    """Builds the thesis variables from the master file.

    Follows Math2.do: cohort (lines 13-22), inflation index (181-202), 2013
    dollars (203-214), per-pupil amounts (345-366), local (369-372), proportions
    (377, 380), outcomes (427, 429). Lags follow the xtset at line 159.

    Args:
        master: The master file from data.load_thesis_2016_master().
        stata_float: If True, store each built variable in single precision as
            Math2.do's `gen` commands did. This is what makes the printed digits
            reproduce. Use False for new work.

    Returns:
        The master with the thesis variables added, sorted by cohort and year.
    """
    f = _stata_float if stata_float else (lambda x: x)
    d = master.sort_values(['dist', 'year', 'grade'], kind='stable')
    d = d.reset_index(drop=True).rename(columns=RENAME)
    # Built variables are collected in `v` and attached in one step at the
    # end; each line reads its inputs from the master (d) or from v.
    v = {
        'cohort':
            cohort_id(
                master.sort_values(['dist', 'year', 'grade'],
                                   kind='stable').reset_index(drop=True))
    }

    # Dollars in 2013 terms (lines 181-214).
    v['InfInd13'] = f(d['Yr'].map(inflation_index()))
    v['AnnInfExp'] = f(d['AnnExp'] * v['InfInd13'])
    for source in ['State', 'Fed', 'Tax', 'OthLcl']:
        v['Inf' + source] = f(d[source] * v['InfInd13'])

    # Per-pupil amounts (lines 345-366). Mem is average daily attendance
    # (docs/DATA_SOURCES.md).
    v['InfStatePPE'] = f(v['InfState'] / d['Mem'])
    v['LInfStatePPE'] = f(_stata_log(v['InfStatePPE']))
    v['InfFedPPE'] = f(v['InfFed'] / d['Mem'])
    v['LInfFedPPE'] = f(_stata_log(v['InfFedPPE']))
    v['InfTotPPE'] = f(v['AnnInfExp'] / d['Mem'])
    v['LInfTotPPE'] = f(_stata_log(v['InfTotPPE']))
    # Local is expenditure minus state and federal revenue, the thesis's
    # residual definition (lines 369-372).
    v['Lcl'] = f(d['AnnExp'] - (d['State'] + d['Fed']))
    v['InfLclPPE'] = f(v['Lcl'] * v['InfInd13'] / d['Mem'])
    v['LInfLclPPE'] = f(_stata_log(v['InfLclPPE']))

    # Controls (lines 377, 380) and outcomes (lines 427, 429).
    v['FRLProp'] = f(d['FRL'] / d['Mem'])
    v['Pov517Prop'] = f(d['Pov'] / d['Mem'])
    v['Pass'] = f(d['alla'] + d['allp'])  # Advanced plus proficient, percent.
    v['Fail'] = f(d['allb'] + d['allbb'])
    d = pd.concat([d, pd.DataFrame(v)], axis=1)

    # Lags follow Stata's L. operator on the panel xtset at line 159: the same
    # cohort's value in the previous calendar year, missing if that year is
    # absent.
    d = d.sort_values(['cohort', 'Yr']).reset_index(drop=True)
    by_cohort = d.groupby('cohort')
    lags = {}
    for lag in range(1, 6):
        previous = by_cohort['LInfStatePPE'].shift(lag)
        consecutive = by_cohort['Yr'].shift(lag) == d['Yr'] - lag
        lags[f'L{lag}LInfStatePPE'] = previous.where(consecutive)
    return pd.concat([d, pd.DataFrame(lags)], axis=1)
