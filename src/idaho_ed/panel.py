"""The tidy panel that analyses and articles read.

One row per district, grade and year (mathematics, all students). Each column is
declared once below with its thesis name, units and meaning; the CSV in
data/processed and docs/DATA_DICTIONARY.md are both generated from this list.
"""
import dataclasses

import pandas as pd

from idaho_ed import paths

VERSION = "0.1.0"
FILENAME = "idaho_math_district_grade_year_2007_2013.csv"


@dataclasses.dataclass(frozen=True)
class Column:
    """One column of the tidy panel.

    Attributes:
        name: Column name in the tidy panel.
        source: Column in the built thesis panel it is taken from.
        units: Units, in words.
        description: What the column measures and where it comes from.
        thesis_name: Name in the 2016 master or Math2.do, if any.
    """
    name: str
    source: str
    units: str
    description: str
    thesis_name: str = ''


COLUMNS = [
    Column(
        name='district_id',
        source='Dist',
        units='id',
        description=('Idaho district or charter number as reported by the '
                     'State Department of Education'),
        thesis_name='dist',
    ),
    Column(
        name='year',
        source='Yr',
        units='year',
        description='Spring test year (2007 = spring 2007, fiscal year 2007)',
        thesis_name='Yr',
    ),
    Column(
        name='grade',
        source='Grade',
        units='grade',
        description=('Grade tested (3 to 12; see docs/DECISIONS.md on grades '
                     '11 and 12)'),
        thesis_name='Grade',
    ),
    Column(
        name='cohort_id',
        source='cohort',
        units='id',
        description=('District and class moving up one grade a year (Math2.do '
                     'lines 13 to 22)'),
        thesis_name='cohort',
    ),
    Column(
        name='n_tested',
        source='alltested',
        units='students',
        description='Students tested in the cell',
        thesis_name='alltested',
    ),
    Column(
        name='scale_score',
        source='allss',
        units='ISAT scale',
        description='Mean ISAT scale score',
        thesis_name='allss',
    ),
    Column(
        name='pct_below_basic',
        source='allbb',
        units='percent',
        description='Share scoring below basic',
        thesis_name='allbb',
    ),
    Column(
        name='pct_basic',
        source='allb',
        units='percent',
        description='Share scoring basic',
        thesis_name='allb',
    ),
    Column(
        name='pct_proficient',
        source='allp',
        units='percent',
        description=("Share scoring proficient (the thesis's base outcome, "
                     'AllP)'),
        thesis_name='allp',
    ),
    Column(
        name='pct_advanced',
        source='alla',
        units='percent',
        description='Share scoring advanced',
        thesis_name='alla',
    ),
    Column(
        name='pct_proficient_or_advanced',
        source='Pass',
        units='percent',
        description="Proficient plus advanced (the thesis's Pass)",
        thesis_name='Pass',
    ),
    Column(
        name='expenditure_total',
        source='AnnExp',
        units='dollars',
        description='Total expenditures, all funds (SDE finance workbook)',
        thesis_name='annualexpenditure',
    ),
    Column(
        name='revenue_taxes',
        source='Tax',
        units='dollars',
        description=('Revenue from local taxes, all funds (SDE finance '
                     'workbook)'),
        thesis_name='taxes',
    ),
    Column(
        name='revenue_other_local',
        source='OthLcl',
        units='dollars',
        description=('Revenue from other local sources, all funds (SDE finance'
                     ' workbook)'),
        thesis_name='otherlocalsources',
    ),
    Column(
        name='revenue_state',
        source='State',
        units='dollars',
        description=('Revenue from state sources, all funds (SDE finance '
                     'workbook)'),
        thesis_name='statesources',
    ),
    Column(
        name='revenue_federal',
        source='Fed',
        units='dollars',
        description=('Revenue from federal sources, all funds (SDE finance '
                     'workbook)'),
        thesis_name='federalsources',
    ),
    Column(
        name='revenue_other',
        source='othersources',
        units='dollars',
        description=('Revenue from other sources, all funds (SDE finance '
                     'workbook)'),
        thesis_name='othersources',
    ),
    Column(
        name='ada',
        source='Mem',
        units='students',
        description=('Average daily attendance from the SDE finance workbook: '
                     'full-term in every year except 2011, which uses first-'
                     "reporting-period ADA (the workbook's only 2011 figure). "
                     'The per-pupil denominator throughout the thesis, where '
                     'it is named membership (Mem)'),
        thesis_name='membership',
    ),
    Column(
        name='four_day_week',
        source='Day',
        units='0/1',
        description='District on a four-day school week',
        thesis_name='dayweeks',
    ),
    Column(
        name='frl_count',
        source='FRL',
        units='students',
        description='Students eligible for free or reduced-price lunch',
        thesis_name='frlnumber',
    ),
    Column(
        name='saipe_population',
        source='estimatedtotalpopulationofthesch',
        units='people',
        description='Census SAIPE estimated total population of the district',
        thesis_name='',
    ),
    Column(
        name='saipe_children_5_17',
        source='estimatedpopulation517childrenin',
        units='people',
        description='Census SAIPE estimated population aged 5 to 17',
        thesis_name='',
    ),
    Column(
        name='saipe_poverty_5_17',
        source='Pov',
        units='people',
        description=('Census SAIPE estimated related children 5 to 17 in '
                     'poverty'),
        thesis_name='povestimatednumberofrelevantchil',
    ),
    Column(
        name='cpi_to_2013',
        source='InfInd13',
        units='ratio',
        description=('Multiplier to 2013 dollars from the CPI values typed in '
                     'Math2.do'),
        thesis_name='InfInd13',
    ),
    Column(
        name='state_ppe_real',
        source='InfStatePPE',
        units='2013 dollars per ADA student',
        description='State revenue (all funds) per ADA student',
        thesis_name='InfStatePPE',
    ),
    Column(
        name='log_state_ppe_real',
        source='LInfStatePPE',
        units='log',
        description="Log of state_ppe_real (the thesis's main regressor)",
        thesis_name='LInfStatePPE',
    ),
    Column(
        name='federal_ppe_real',
        source='InfFedPPE',
        units='2013 dollars per ADA student',
        description='Federal revenue (all funds) per ADA student',
        thesis_name='InfFedPPE',
    ),
    Column(
        name='log_federal_ppe_real',
        source='LInfFedPPE',
        units='log',
        description=('Log of federal_ppe_real; missing when federal revenue is'
                     ' zero'),
        thesis_name='LInfFedPPE',
    ),
    Column(
        name='local_ppe_real',
        source='InfLclPPE',
        units='2013 dollars per ADA student',
        description=('Expenditure minus state and federal revenue, per ADA '
                     "student (the thesis's residual definition of local)"),
        thesis_name='InfLclPPE',
    ),
    Column(
        name='log_local_ppe_real',
        source='LInfLclPPE',
        units='log',
        description='Log of local_ppe_real; missing when not positive',
        thesis_name='LInfLclPPE',
    ),
    Column(
        name='total_ppe_real',
        source='InfTotPPE',
        units='2013 dollars per ADA student',
        description='Expenditure (all funds) per ADA student',
        thesis_name='InfTotPPE',
    ),
    Column(
        name='frl_share',
        source='FRLProp',
        units='ratio',
        description=('frl_count / ada; can exceed 1 because attendance is '
                     'smaller than enrollment'),
        thesis_name='FRLProp',
    ),
    Column(
        name='poverty_share',
        source='Pov517Prop',
        units='ratio',
        description='saipe_poverty_5_17 / ada; can exceed 1',
        thesis_name='Pov517Prop',
    ),
    Column(
        name='log_state_ppe_real_lag1',
        source='L1LInfStatePPE',
        units='log',
        description="Same cohort's log_state_ppe_real one year earlier",
        thesis_name='L1.LInfStatePPE',
    ),
    Column(
        name='log_state_ppe_real_lag2',
        source='L2LInfStatePPE',
        units='log',
        description='Two years earlier',
        thesis_name='L2.LInfStatePPE',
    ),
    Column(
        name='log_state_ppe_real_lag3',
        source='L3LInfStatePPE',
        units='log',
        description='Three years earlier',
        thesis_name='L3.LInfStatePPE',
    ),
]


def build() -> pd.DataFrame:
    """Builds the tidy panel from the 2016 master in double precision.

    Returns:
        One row per district, grade and year, with the columns in COLUMNS.
    """
    # Imported here to avoid a circular import.
    from idaho_ed import data  # pylint: disable=import-outside-toplevel
    from idaho_ed import thesis2016  # pylint: disable=import-outside-toplevel

    b = thesis2016.build_panel(data.load_thesis_2016_master('math'),
                               stata_float=False)
    out = pd.DataFrame({c.name: b[c.source] for c in COLUMNS})
    # Columns stored in single precision in the source are written at that
    # precision
    # (1.8, not 1.799999952).
    for name in out.columns:
        if out[name].dtype == "float32":
            out[name] = out[name].to_numpy().astype(str).astype(float)
    # Recompute the sum from the cleaned parts, so 83.9 is not written as
    # 83.899994.
    out["pct_proficient_or_advanced"] = (out["pct_proficient"] +
                                         out["pct_advanced"]).round(6)
    for c in ["district_id", "year", "grade", "cohort_id"]:
        out[c] = out[c].astype(int)
    return out.sort_values(["district_id", "grade",
                            "year"]).reset_index(drop=True)


def load() -> pd.DataFrame:
    """Reads the committed tidy panel without rebuilding it.

    Returns:
        The DataFrame saved in data/processed.
    """
    return pd.read_csv(paths.PROCESSED / FILENAME)


def dictionary_markdown(df: pd.DataFrame) -> str:
    """Renders the data dictionary for the tidy panel.

    Args:
        df: The tidy panel, as returned by build().

    Returns:
        Markdown text with one row per column.
    """
    lines = [
        "# Data dictionary: " + FILENAME,
        "",
        f"Version {VERSION}. One row per district, grade and year; "
        "mathematics; all students. "
        f"{len(df):,} rows, {df['district_id'].nunique()} districts, years "
        f"{df['year'].min()} to {df['year'].max()}. Generated by "
        "`scripts/build_processed.py` "
        "from `src/idaho_ed/panel.py`; do not edit by hand.",
        "",
        "| Column | Units | Description | Thesis name | Non-missing | Min "
        "| Max |",
        "|---|---|---|---|---|---|---|",
    ]
    for c in COLUMNS:
        s = df[c.name]
        nn = int(s.notna().sum())
        lo = "" if nn == 0 else f"{s.min():.6g}"
        hi = "" if nn == 0 else f"{s.max():.6g}"
        lines.append(
            f"| `{c.name}` | {c.units} | {c.description} | {c.thesis_name} "
            f"| {nn:,} | {lo} | {hi} |")
    return "\n".join(lines) + "\n"
