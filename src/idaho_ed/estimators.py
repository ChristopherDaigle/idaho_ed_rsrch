"""Estimators written out in full so every number can be traced.

`within_fe` matches Stata's `xtreg y x, fe`: the within transformation, with
conventional standard errors on N - groups - k degrees of freedom, and the
within, between and overall R-squared that Stata reports. Passing `cluster`
adds a cluster-robust variance with Stata's small-sample factor.
"""
from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
import pandas as pd
from scipy import stats


@dataclass
class FEResult:
    outcome: str
    regressors: list[str]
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
    bse_cluster: pd.Series | None = None
    nclusters: int | None = None
    sample: pd.DataFrame = field(repr=False, default=None)

    @property
    def tvalues(self) -> pd.Series:
        return self.params / self.bse

    @property
    def pvalues(self) -> pd.Series:
        return pd.Series(2 * stats.t.sf(np.abs(self.tvalues), self.df_resid), index=self.params.index)

    @property
    def pvalues_cluster(self) -> pd.Series:
        t = self.params / self.bse_cluster
        return pd.Series(2 * stats.t.sf(np.abs(t), self.nclusters - 1), index=self.params.index)

    def table(self) -> pd.DataFrame:
        out = pd.DataFrame({"coef": self.params, "se": self.bse, "t": self.tvalues, "p": self.pvalues})
        if self.bse_cluster is not None:
            out["se_cluster"] = self.bse_cluster
            out["p_cluster"] = self.pvalues_cluster
        return out


def within_fe(d: pd.DataFrame, y: str, xs: list[str], group: str = "cohort",
              cluster: str | None = None) -> FEResult:
    s = d.dropna(subset=[y, *xs, group]).copy()
    g = s.groupby(group)
    Y = s[y].to_numpy(float)
    X = s[xs].to_numpy(float)
    Yd = Y - g[y].transform("mean").to_numpy(float)
    Xd = X - np.column_stack([g[x].transform("mean").to_numpy(float) for x in xs])

    n, G, k = len(s), s[group].nunique(), len(xs)
    XtX_inv = np.linalg.inv(Xd.T @ Xd)
    b = XtX_inv @ Xd.T @ Yd
    e = Yd - Xd @ b
    df = n - G - k
    s2 = e @ e / df
    V = s2 * XtX_inv

    xb = X @ b
    const = Y.mean() - X.mean(0) @ b
    u = (pd.Series(Y - xb, index=s.index).groupby(s[group]).transform("mean") - const)
    sigma_u = float(np.std(u.groupby(s[group]).first().to_numpy(float), ddof=1))
    means = pd.DataFrame({"y": Y, "xb": xb, "g": s[group].to_numpy()}).groupby("g").mean()

    res = FEResult(
        outcome=y, regressors=list(xs), nobs=n, ngroups=G, df_resid=df,
        params=pd.Series(b, index=xs), bse=pd.Series(np.sqrt(np.diag(V)), index=xs),
        const=float(const), sigma_e=float(np.sqrt(s2)), sigma_u=sigma_u,
        rho=sigma_u**2 / (sigma_u**2 + s2),
        r2_within=float(1 - (e @ e) / (Yd @ Yd)),
        r2_between=float(np.corrcoef(means.xb, means.y)[0, 1] ** 2),
        r2_overall=float(np.corrcoef(xb, Y)[0, 1] ** 2),
        fvalue=float((b @ np.linalg.inv(XtX_inv) @ b) / k / s2),
        sample=s,
    )
    if cluster is not None:
        cl = s[cluster].to_numpy()
        meat = np.zeros((k, k))
        for c in np.unique(cl):
            m = cl == c
            sc = Xd[m].T @ e[m]
            meat += np.outer(sc, sc)
        nc = len(np.unique(cl))
        fac = (nc / (nc - 1)) * ((n - 1) / (n - k))
        Vc = fac * XtX_inv @ meat @ XtX_inv
        res.bse_cluster = pd.Series(np.sqrt(np.diag(Vc)), index=xs)
        res.nclusters = nc
    return res


def xtsum(d: pd.DataFrame, var: str, group: str = "cohort") -> dict:
    """Overall, between and within summary statistics, as Stata's xtsum reports."""
    s = d[[group, var]].dropna()
    x = s[var].to_numpy(float)
    m = x.mean()
    gm = s.groupby(group)[var].mean()
    within = x - s.groupby(group)[var].transform("mean").to_numpy(float) + m
    return {
        "N": len(x), "n": len(gm), "mean": m,
        # numpy, not pandas: pandas may use bottleneck when installed, which changes the last digit
        "sd_overall": float(np.std(x, ddof=1)), "sd_between": float(np.std(gm.to_numpy(float), ddof=1)),
        "sd_within": np.sqrt(((within - m) ** 2).sum() / (len(x) - 1)),
    }
