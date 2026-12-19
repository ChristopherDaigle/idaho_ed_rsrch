"""The estimator agrees with an independent implementation (linearmodels)."""

import numpy as np
import pytest
from linearmodels import panel as lm_panel

from idaho_ed import estimators
from idaho_ed import thesis2016


@pytest.mark.parametrize('table', list(thesis2016.TABLES))
def test_within_fe_matches_linearmodels(thesis_panel, table):
    outcome, regressors = thesis2016.TABLES[table]
    ours = estimators.within_fe(thesis_panel,
                                outcome,
                                regressors,
                                cluster='Dist')
    sample = thesis_panel.dropna(subset=[outcome, *regressors, 'cohort'])
    indexed = sample.set_index(['cohort', 'Yr'])
    model = lm_panel.PanelOLS(indexed[outcome],
                              indexed[regressors],
                              entity_effects=True)
    conventional = model.fit(cov_type='unadjusted')
    clustered = model.fit(cov_type='clustered',
                          clusters=indexed['Dist'].to_frame())
    np.testing.assert_allclose(ours.params[regressors],
                               conventional.params[regressors],
                               rtol=1e-8)
    np.testing.assert_allclose(ours.bse[regressors],
                               conventional.std_errors[regressors],
                               rtol=1e-8)
    assert ours.nobs == conventional.nobs
    # Small-sample corrections differ slightly between the two libraries.
    np.testing.assert_allclose(ours.bse_cluster[regressors],
                               clustered.std_errors[regressors],
                               rtol=0.01)
