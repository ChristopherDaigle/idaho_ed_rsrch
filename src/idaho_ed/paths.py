"""Locations of the repository's folders and key files.

Every module, script and test refers to files through these names, so moving a
folder means changing one line here.
"""

import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]

DATA = ROOT / 'data'
RAW = DATA / 'raw'
LEGACY = DATA / 'legacy'
PROCESSED = DATA / 'processed'
MANIFEST = DATA / 'MANIFEST.csv'

DOCS = ROOT / 'docs'
OUTPUTS = ROOT / 'outputs'
PAPERS = ROOT / 'papers'

THESIS_2016 = LEGACY / 'thesis_2016'
THESIS_2016_MATH = THESIS_2016 / 'isat_district_master_math_2016-03-26.dta'
THESIS_2016_ALL_SUBJECTS = (THESIS_2016 /
                            'isat_district_master_all_subjects_2016-03-26.dta')
THESIS_2016_PUBLISHED_VALUES = THESIS_2016 / 'published_values.csv'
THESIS_2016_PDF = PAPERS / 'daigle-2016-idaho-state-funding-thesis.pdf'
THESIS_2016_OUTPUTS = OUTPUTS / 'thesis_2016'
