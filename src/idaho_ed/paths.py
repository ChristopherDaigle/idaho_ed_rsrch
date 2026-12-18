"""Locations of the repository's data folders.

Every script and article reads files through these names, so moving a folder
means changing one line here.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data"
RAW = DATA / "raw"
LEGACY = DATA / "legacy"
PROCESSED = DATA / "processed"
MANIFEST = DATA / "MANIFEST.csv"
DOCS = ROOT / "docs"

THESIS_2016 = LEGACY / "thesis_2016"
THESIS_2016_MATH = THESIS_2016 / "isat_district_master_math_2016-03-26.dta"
THESIS_2016_ALL_SUBJECTS = THESIS_2016 / "isat_district_master_all_subjects_2016-03-26.dta"
