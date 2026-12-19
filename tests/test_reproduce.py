"""The thesis tables reproduce, and the committed outputs are current."""

import numpy as np
import pandas as pd
import pytest

from idaho_ed import reproduce


@pytest.fixture(scope='module')
def results(thesis_panel: pd.DataFrame) -> pd.DataFrame:
    """Reproduces every table.

    Args:
        thesis_panel: The thesis panel fixture.

    Returns:
        The long table from reproduce.results_long.
    """
    models, summary = reproduce.run_tables(thesis_panel)
    return reproduce.results_long(models, summary)


@pytest.fixture(scope='module')
def comparison(results: pd.DataFrame) -> pd.DataFrame:
    """Compares the reproduced values with the printed ones.

    Args:
        results: The results fixture.

    Returns:
        The DataFrame from reproduce.compare.
    """
    return reproduce.compare(results)


def test_every_printed_value_is_compared(comparison):
    assert len(comparison) == 177


def test_every_difference_has_an_explanation(comparison):
    unexplained = comparison[(comparison['grade'] == 'differs') &
                             (comparison['print_slip'] == '')]
    assert unexplained.empty, unexplained.to_string()


def test_every_explanation_is_needed(comparison):
    # A slip note on a value that matches exactly would be stale. The Table
    # 6.5 fit block is excepted: it is from another run as a whole, and one of
    # its numbers happens to be close.
    noted = comparison[comparison['print_slip'] != '']
    stale = noted[(noted['grade'] == 'exact') & ~((noted['table'] == '6.5') &
                                                  (noted['row'] == 'fit'))]
    assert stale.empty, stale.to_string()


def test_committed_outputs_match_a_fresh_run(results):
    committed = reproduce.read_outputs().set_index(
        ['table', 'row', 'statistic'])['value']
    fresh = results.set_index(['table', 'row', 'statistic'])['value']
    assert set(committed.index) == set(fresh.index)
    np.testing.assert_allclose(committed[fresh.index], fresh, rtol=1e-9)
