"""Shared fixtures."""

import pandas as pd
import pytest

from idaho_ed import data
from idaho_ed import panel


@pytest.fixture(scope='session')
def master() -> pd.DataFrame:
    """Loads the 2016 master.

    Returns:
        One row per district, grade and year.
    """
    return data.load_thesis_2016_master()


@pytest.fixture(scope='session')
def district_years(master: pd.DataFrame) -> pd.DataFrame:
    """Reduces the 2016 master to one row per district and year.

    Args:
        master: The master fixture.

    Returns:
        The first row of each district and year.
    """
    return master.drop_duplicates(['dist', 'year']).reset_index(drop=True)


@pytest.fixture(scope='session')
def thesis_panel() -> pd.DataFrame:
    """Builds the thesis variables on the 2016 master.

    Returns:
        The DataFrame from data.load_thesis_2016_panel().
    """
    return data.load_thesis_2016_panel()


@pytest.fixture(scope='session')
def tidy() -> pd.DataFrame:
    """Rebuilds the tidy panel from source.

    Returns:
        The DataFrame from panel.build().
    """
    return panel.build()
