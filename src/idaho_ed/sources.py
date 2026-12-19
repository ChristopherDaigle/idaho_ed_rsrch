"""Readers for the raw source files in data/raw.

Excel files are read with the calamine engine, which pandas recommends for
both .xls and .xlsx.

One function per source. Each returns the source's own values with minimal
reshaping (renamed keys, numeric types), so a test can compare it with the 2016
master column by column. Nothing here imputes, corrects or filters values
beyond what the docstring says.
"""

import re

import pandas as pd

from idaho_ed import data
from idaho_ed import paths

YEARS = range(2007, 2014)

SDE_FINANCE = (paths.RAW / 'finance' /
               'sde_revenues_expenditures_fy2004_2014.xlsx')
COMPILATION = paths.RAW / 'finance' / 'schoolfinance_2014-08-07.xlsx'
KIDS_COUNT_FRL = paths.RAW / 'finance' / 'frl_by_district.csv'

# Sheet name prefixes in the SDE finance workbook, by short name.
SDE_SHEETS = {
    'all_rev': 'All Funds Rev',
    'all_exp': 'All Funds Expd',
    'mo_rev': 'M&O Fund Rev',
    'mo_exp': 'M&O Fund Expd',
}

# Kids Count district names that do not match an SDE name after normalization,
# mapped by hand to the SDE district number. Each entry is a spelling error in
# the source file.
KIDS_COUNT_NAME_FIXES = {
    'BRUNEAGRANDVIEWJOINT': 365,  # Source spells it "Brunea"; SDE: Bruneau.
}


def _name_key(name: str) -> str:
    """Normalizes a district name: upper case, letters and digits only.

    Args:
        name: A district name.

    Returns:
        The normalized key.
    """
    return re.sub(r'[^A-Z0-9]', '', str(name).upper())


def isat_district(subject: str | None = 'Mathematics') -> pd.DataFrame:
    """Reads the SDE ISAT results by district, spring 2007 to 2013.

    Args:
        subject: Subject to keep, as spelled in the files, or None for all.

    Returns:
        The yearly files stacked, with a `year` column added. Suppressed
        cells are missing.
    """
    frames = []
    for year in YEARS:
        path = (paths.RAW / 'isat' / 'district' /
                f'isat_district_spring{year}.csv')
        data.verify(path)
        frame = pd.read_csv(path, low_memory=False)
        frame.insert(0, 'year', year)
        frames.append(frame)
    out = pd.concat(frames, ignore_index=True)
    if subject is not None:
        out = out[out['Subject'] == subject]
    numeric = [c for c in out.columns if c not in ('Admin ID', 'Subject')]
    out[numeric] = out[numeric].apply(pd.to_numeric, errors='coerce')
    return out.reset_index(drop=True)


def sde_finance(fiscal_year: int, sheet: str = 'all_rev') -> pd.DataFrame:
    """Reads one fiscal-year sheet of the SDE finance workbook.

    Args:
        fiscal_year: Fiscal year, 2004 to 2014.
        sheet: One of the keys of SDE_SHEETS.

    Returns:
        One row per district with the sheet's own column names, plus
        `fiscal_year`, `district_id` and `district_name`. Total and blank
        rows are dropped.

    Raises:
        KeyError: The workbook has no such sheet.
    """
    data.verify(SDE_FINANCE)
    prefix = f'FY{fiscal_year} {SDE_SHEETS[sheet]}'
    with pd.ExcelFile(SDE_FINANCE, engine='calamine') as book:
        names = [s for s in book.sheet_names if s.startswith(prefix)]
    if not names:
        raise KeyError(prefix)
    raw = pd.read_excel(SDE_FINANCE,
                        sheet_name=names[0],
                        header=None,
                        engine='calamine')
    first = raw.iloc[:, 0].astype(str).str.strip()
    header_row = int(first[first.str.startswith('School District')].index[0])
    columns = [
        str(c).strip() if pd.notna(c) else f'_blank{i}'
        for i, c in enumerate(raw.iloc[header_row])
    ]
    columns[1], columns[2] = 'district_id', 'district_name'
    body = raw.iloc[header_row + 1:].copy()
    body.columns = columns
    body = body[pd.to_numeric(body['district_id'], errors='coerce').notna()]
    body['district_id'] = body['district_id'].astype(float).astype(int)
    body = body.drop(
        columns=[c for c in body.columns if c.startswith('_blank')])
    body.insert(0, 'fiscal_year', fiscal_year)
    return body.drop_duplicates('district_id').reset_index(drop=True)


def sde_district_names() -> pd.DataFrame:
    """Lists every district number and name in the SDE workbook, FY2004 to 2014.

    Returns:
        One row per distinct (district_id, district_name) pair.
    """
    frames = [
        sde_finance(y, 'all_rev')[['district_id', 'district_name']]
        for y in range(2004, 2015)
    ]
    return pd.concat(frames).drop_duplicates().reset_index(drop=True)


def saipe(year: int) -> pd.DataFrame:
    """Reads the Idaho rows of a Census SAIPE school district file.

    The district number is the trailing number of the Census district name
    (for example "Aberdeen School District 58").

    Args:
        year: Estimate year, 2006 to 2013.

    Returns:
        One row per Idaho district with `district_id`, `year`, `census_name`,
        `population`, `population_5_17` and `poverty_5_17`.
    """
    path = paths.RAW / 'census_saipe' / f'saipe_school_districts_{year}.xls'
    data.verify(path)
    raw = pd.read_excel(path, header=None, skiprows=3, engine='calamine')
    raw = raw[raw[0] == 'ID'].iloc[:, :7]
    raw.columns = [
        'state', 'state_fips', 'census_lea', 'census_name', 'population',
        'population_5_17', 'poverty_5_17'
    ]
    out = raw[['census_name', 'population', 'population_5_17', 'poverty_5_17']]
    out = out.assign(
        district_id=raw['census_name'].str.extract(r'(\d+)\s*$')[0].astype(int),
        year=year)
    for column in ['population', 'population_5_17', 'poverty_5_17']:
        out[column] = pd.to_numeric(out[column])
    return out.reset_index(drop=True)


def kids_count_frl() -> pd.DataFrame:
    """Reads Kids Count counts of students eligible for free or reduced lunch.

    School year 2006-2007 is given `year` 2007, matching the spring test year.
    District names are matched to SDE district numbers by normalized name, with
    the hand fixes in KIDS_COUNT_NAME_FIXES. The statewide rows are dropped.

    Returns:
        One row per district and year with `district_id`, `year`,
        `kids_count_name` and `frl_count`.

    Raises:
        ValueError: A district name cannot be matched to a district number.
    """
    data.verify(KIDS_COUNT_FRL)
    raw = pd.read_csv(KIDS_COUNT_FRL)
    raw = raw[(raw['DataFormat'] == 'Number') & (raw['Location'] != 'Idaho')]
    lookup = {
        _name_key(r.district_name): r.district_id
        for r in sde_district_names().itertuples()
    }
    lookup.update(KIDS_COUNT_NAME_FIXES)
    keys = raw['Location'].map(_name_key)
    unmatched = sorted(set(keys) - set(lookup))
    if unmatched:
        raise ValueError(f'Unmatched Kids Count names: {unmatched}')
    return pd.DataFrame({
        'district_id': keys.map(lookup).astype(int),
        'year': raw['TimeFrame'].str[-4:].astype(int),
        'kids_count_name': raw['Location'],
        'frl_count': pd.to_numeric(raw['Data'], errors='coerce'),
    }).reset_index(drop=True)


def compilation() -> pd.DataFrame:
    """Reads the 2014 district-year finance compilation.

    Returns:
        The file's rows with `district_id` and `year` renamed; other columns
        keep their names (including '4DAY WEEKS').
    """
    data.verify(COMPILATION)
    raw = pd.read_excel(COMPILATION, engine='calamine')
    return raw.rename(columns={
        'District Number': 'district_id',
        'Year': 'year'
    })
