"""Panel estimators written out step by step so every number can be traced.

`within_fe` matches Stata's `xtreg y x, fe`: the within transformation, with
conventional standard errors on N - groups - k degrees of freedom and the
within, between and overall R-squared that Stata reports. Passing `cluster`
adds a cluster-robust variance with Stata's small-sample factor. The test
suite checks these results against an independent library (linearmodels).
"""

import dataclasses

import numpy as np
import pandas as pd
from scipy import stats


@dataclasses.dataclass
class FEResult:  # pylint: disable=too-many-instance-attributes
    """Results of a within (fixed effects) regression.

    Attributes:
        outcome: Name of the dependent variable.
        regressors: Names of the regressors, in order.
        nobs: Number of observations used.
        ngroups: Number of groups (fixed effects).
        df_resid: Residual degrees of freedom, N - groups - k.
        params: Coefficients, indexed by regressor.
        bse: Conventional standard errors.
        const: Constant as Stata reports it (mean of y minus mean of x times b).
        sigma_e: Standard deviation of the idiosyncratic error.
        sigma_u: Standard deviation of the estimated group effects.
        rho: Share of variance due to the group effects.
        r2_within: Within R-squared.
        r2_between: Between R-squared (squared correlation of group means).
        r2_overall: Overall R-squared (squared correlation of fitted and
            actual values).
        fvalue: F statistic for all coefficients being zero.
        bse_cluster: Cluster-robust standard errors, if requested.
        nclusters: Number of clusters, if requested.
    """
    outcome: str
    regressors: list
    nobs: int
    ngroups: int
    df_resid: int
    params: pd.Series
    bse: pd.Series
    const: float
    sigma_e: float
    sigma_u: float
    rho: float
    r2_within: float
    r2_between: float
    r2_overall: float
    fvalue: float
    bse_cluster: pd.Series = None
    nclusters: int = None

    @property
    def tvalues(self) -> pd.Series:
        """Coefficients divided by conventional standard errors."""
        return self.params / self.bse

    @property
    def pvalues(self) -> pd.Series:
        """Two-sided p-values on df_resid degrees of freedom."""
        p = 2 * stats.t.sf(np.abs(self.tvalues), self.df_resid)
        return pd.Series(p, index=self.params.index)

    @property
    def pvalues_cluster(self) -> pd.Series:
        """Two-sided p-values for the clustered errors, on clusters - 1 df."""
        t = self.params / self.bse_cluster
        p = 2 * stats.t.sf(np.abs(t), self.nclusters - 1)
        return pd.Series(p, index=self.params.index)

    def coefficient_table(self) -> pd.DataFrame:
        """Tabulates the coefficients.

        Returns:
            One row per regressor with coef, se, t and p, plus se_cluster and
            p_cluster when clustered errors were requested.
        """
        out = pd.DataFrame({
            'coef': self.params,
            'se': self.bse,
            't': self.tvalues,
            'p': self.pvalues,
        })
        if self.bse_cluster is not None:
            out['se_cluster'] = self.bse_cluster
            out['p_cluster'] = self.pvalues_cluster
        return out


def within_fe(df: pd.DataFrame,
              outcome: str,
              regressors: list[str],
              group: str = 'cohort',
              cluster: str | None = None) -> FEResult:
    """Fits a within (fixed effects) regression as Stata's `xtreg, fe` does.

    Rows with a missing outcome, regressor or group are dropped (listwise).

    Args:
        df: Data with one row per observation.
        outcome: Name of the dependent variable.
        regressors: Names of the regressors.
        group: Name of the group (fixed effect) identifier.
        cluster: Name of a cluster identifier for robust standard errors, or
            None.

    Returns:
        An FEResult.
    """
    # One local per quantity in the formulas, so each step can be checked.
    # pylint: disable=too-many-locals
    # Columns are converted to double precision first: some master columns
    # are stored in single precision, and averaging those directly gives
    # results that vary in the last digits between installations.
    sample = df.dropna(subset=[outcome, *regressors, group]).astype(
        {c: float for c in [outcome, *regressors]})
    groups = sample.groupby(group)
    y = sample[outcome].to_numpy(float)
    x = sample[regressors].to_numpy(float)
    y_within = y - groups[outcome].transform('mean').to_numpy(float)
    x_within = x - np.column_stack(
        [groups[r].transform('mean').to_numpy(float) for r in regressors])

    nobs, ngroups, k = len(sample), sample[group].nunique(), len(regressors)
    xtx_inv = np.linalg.inv(x_within.T @ x_within)
    b = xtx_inv @ x_within.T @ y_within
    resid = y_within - x_within @ b
    df_resid = nobs - ngroups - k
    s2 = resid @ resid / df_resid

    fitted = x @ b
    const = y.mean() - x.mean(axis=0) @ b
    group_effect = (pd.Series(y - fitted, index=sample.index).groupby(
        sample[group]).mean() - const)
    sigma_u = float(np.std(group_effect.to_numpy(float), ddof=1))
    means = pd.DataFrame({
        'y': y,
        'fitted': fitted,
        'g': sample[group].to_numpy()
    }).groupby('g').mean()

    result = FEResult(
        outcome=outcome,
        regressors=list(regressors),
        nobs=nobs,
        ngroups=ngroups,
        df_resid=df_resid,
        params=pd.Series(b, index=regressors),
        bse=pd.Series(np.sqrt(np.diag(s2 * xtx_inv)), index=regressors),
        const=float(const),
        sigma_e=float(np.sqrt(s2)),
        sigma_u=sigma_u,
        rho=sigma_u**2 / (sigma_u**2 + s2),
        r2_within=float(1 - (resid @ resid) / (y_within @ y_within)),
        r2_between=float(np.corrcoef(means['fitted'], means['y'])[0, 1]**2),
        r2_overall=float(np.corrcoef(fitted, y)[0, 1]**2),
        fvalue=float((b @ np.linalg.inv(xtx_inv) @ b) / k / s2),
    )
    if cluster is not None:
        clusters = sample[cluster].to_numpy()
        meat = np.zeros((k, k))
        for c in np.unique(clusters):
            score = x_within[clusters == c].T @ resid[clusters == c]
            meat += np.outer(score, score)
        nclusters = len(np.unique(clusters))
        factor = (nclusters / (nclusters - 1)) * ((nobs - 1) / (nobs - k))
        v_cluster = factor * xtx_inv @ meat @ xtx_inv
        result.bse_cluster = pd.Series(np.sqrt(np.diag(v_cluster)),
                                       index=regressors)
        result.nclusters = nclusters
    return result


def xtsum(df: pd.DataFrame,
          variable: str,
          group: str = 'cohort') -> dict[str, float]:
    """Computes overall, between and within statistics as Stata's xtsum does.

    Args:
        df: Data with one row per observation.
        variable: Name of the variable to summarize.
        group: Name of the group identifier.

    Returns:
        A dict with N, n, mean, sd_overall, sd_between and sd_within.
    """
    sample = df[[group, variable]].dropna().astype({variable: float})
    x = sample[variable].to_numpy(float)
    mean = x.mean()
    group_means = sample.groupby(group)[variable].mean()
    within = (
        x - sample.groupby(group)[variable].transform('mean').to_numpy(float) +
        mean)
    # numpy rather than pandas for the standard deviations: pandas can route
    # them through optional libraries that change the last digit.
    return {
        'N': len(x),
        'n': len(group_means),
        'mean': mean,
        'sd_overall': float(np.std(x, ddof=1)),
        'sd_between': float(np.std(group_means.to_numpy(float), ddof=1)),
        'sd_within': float(np.sqrt(((within - mean)**2).sum() / (len(x) - 1))),
    }
