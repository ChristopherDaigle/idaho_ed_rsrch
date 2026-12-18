"""The rebuilt pipeline must reproduce every printed number in the 2016 thesis,
except the print slips listed in idaho_ed.reproduce.KNOWN_SLIPS."""
import pytest

from idaho_ed.reproduce import compare


@pytest.fixture(scope="module")
def comparison():
    return compare()


def test_all_values_compared(comparison):
    assert len(comparison) == 177


def test_every_difference_is_explained(comparison):
    unexplained = comparison[(comparison.grade == "differs") & (comparison.known_slip == "")]
    assert unexplained.empty, unexplained.to_string()


def test_every_listed_slip_is_real(comparison):
    listed = comparison[comparison.known_slip != ""]
    # A listed slip that now matches exactly would mean the note is stale.
    stale = listed[(listed.grade == "exact") & ~((listed.table == "6.5") & (listed.item == "fit"))]
    assert stale.empty, stale.to_string()


def test_main_coefficients(comparison):
    c = comparison.set_index(["table", "item", "stat"])["reproduced"]
    assert c[("6.4", "LInfStatePPE", "coef")] == pytest.approx(24.52106, abs=1e-5)
    assert c[("6.3", "LInfStatePPE", "coef")] == pytest.approx(20.89238, abs=1e-5)
