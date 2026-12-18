"""Values as printed in the 2016 thesis, Tables 5.5 and 6.1 to 6.6.

Kept as text so each comparison uses the precision the paper printed.
Rows: variable -> (coef, se, t). Fit statistics are keyed by name.
"""

TABLES = {
    "6.1": {
        "rows": {
            "LInfStatePPE": ("5.4860604", "1.5221400", "3.60"),
            "FRLProp": ("-16.5313000", "3.1912840", "-5.18"),
            "Day": ("0.8947665", "0.8109103", "-1.10"),
        },
        "const": "1.5731040",
        "fit": {"nobs": "5669", "ngroups": "1428", "df_resid": "4238", "fvalue": "22.42",
                "r2_overall": "0.0156", "r2_between": "0.0017", "r2_within": "0.0021"},
    },
    "6.2": {
        "rows": {
            "LInfStatePPE": ("5.190941", "1.532907", "3.39"),
            "LInfLclPPE": ("-0.0452202", "0.3016837", "-0.15"),
            "FRLProp": ("-16.98962", "3.202287", "-5.31"),
            "Day": ("-0.8409242", "0.811265", "-1.04"),
        },
        "const": "4.684278",
        "fit": {"nobs": "5625", "ngroups": "1426", "df_resid": "4195", "fvalue": "16.54",
                "r2_overall": "0.0015", "r2_between": "0.0011", "r2_within": "0.0155"},
    },
    "6.3": {
        "rows": {
            "LInfStatePPE": ("20.89238", "2.03559", "10.26"),
            "LInfLclPPE": ("0.1963097", "0.4006081", "0.49"),
            "FRLProp": ("-45.84493", "4.252341", "-10.78"),
            "Day": ("-2.15597", "1.077285", "-2.00"),
        },
        "const": "-85.4883",
        "fit": {"nobs": "5625", "ngroups": "1426", "df_resid": "4195", "fvalue": "93.77",
                "r2_overall": "0.0447", "r2_between": "0.0092", "r2_within": "0.0821"},
    },
    "6.4": {
        "rows": {
            "LInfStatePPE": ("24.52106", "2.124847", "11.54"),
            "LInfLclPPE": ("0.42782", "0.4011502", "1.07"),
            "LInfFedPPE": ("3.95728", "0.691932", "5.72"),
            "FRLProp": ("-49.71876", "4.290168", "-11.59"),
            "Day": ("-1.921514", "1.074019", "-1.79"),
        },
        "const": "-145.5756",
        "fit": {"nobs": "5625", "ngroups": "1426", "df_resid": "4194", "fvalue": "82.13",
                "r2_overall": "0.0435", "r2_between": "0.0095", "r2_within": "0.0892"},
    },
    "6.5": {
        "rows": {
            "LInfStatePPE": ("14.6107", "4.312496", "3.39"),
            "LInfLclPPE": ("-0.6712446", "0.8068757", "-0.83"),
            "FRLProp": ("-16.02595", "9.650636", "-1.66"),
            "Day": ("1.100977", "2.228671", "0.49"),
            "L1LInfStatePPE": ("10.23436", "3.802487", "0.69"),
            "L2LInfStatePPE": ("23.31958", "3.716551", "6.27"),
            "L3LInfStatePPE": ("28.60319", "4.41477", "6.48"),
        },
        "const": "-587.6762",
        "fit": {"nobs": "2004", "ngroups": "728", "df_resid": "1268", "fvalue": "25.07",
                "r2_overall": "0.0434", "r2_between": "0.539", "r2_within": "0.1366",
                "sigma_u": "33.133606", "sigma_e": "12.530601", "rho": "0.87487291"},
    },
    "6.6": {
        "rows": {
            "LInfStatePPE": ("13.212", "4.325421", "3.05"),
            "LInfLclPPE": ("-0.3287455", "0.8127518", "-0.04"),
            "LInfFedPPE": ("4.668755", "1.582473", "2.95"),
            "FRLProp": ("-12.7407", "9.685467", "-1.32"),
            "Day": ("1.825257", "2.235405", "0.82"),
            "L1LInfStatePPE": ("3.735841", "4.384374", "0.85"),
            "L2LInfStatePPE": ("20.59383", "3.81868", "5.39"),
            "L3LInfStatePPE": ("27.46948", "4.418074", "6.22"),
        },
        "const": "-523.3763",
        "fit": {"nobs": "1993", "ngroups": "727", "df_resid": "1258", "fvalue": "22.72",
                "r2_overall": "0.39", "r2_between": "0.0242", "r2_within": "0.1263",
                "sigma_u": "19.79828", "sigma_e": "12.642966", "rho": "0.71033016"},
    },
}

# Table 5.5 (xtsum). The thesis labels: AllP, LogInfStatePPE, PovProp, FRLProp, Day.
TABLE_5_5 = {
    "allp": {"N": "6780", "n": "1803", "mean": "39.90792", "sd_overall": "11.74975",
             "sd_between": "9.563374", "sd_within": "8.572127"},
    "LInfStatePPE": {"N": "8101", "n": "1958", "mean": "8.808011", "sd_overall": "0.3070856",
                     "sd_between": "0.3122593", "sd_within": "0.0993597"},
    "Pov517Prop": {"N": "7148", "n": "1654", "mean": "0.2374386", "sd_overall": "0.1015368",
                   "sd_between": "0.0928692", "sd_within": "0.0516076"},
    "FRLProp": {"N": "6848", "n": "1577", "mean": "0.5289006", "sd_overall": "0.1449145",
                "sd_between": "0.1409663", "sd_within": "0.0484852"},
    "Day": {"N": "7156", "n": "1662", "mean": "0.2135271", "sd_overall": "0.4098253",
            "sd_between": "0.37924", "sd_within": "0.1908344"},
}


def last_digit(printed: str) -> float:
    """One unit in the last printed digit. Trailing zeros are ignored, because the
    paper pads some numbers with zeros that Stata did not print (1.5221400)."""
    if "." not in printed:
        return 1.0
    decimals = printed.split(".")[1].rstrip("0")
    return 10.0 ** -len(decimals)
