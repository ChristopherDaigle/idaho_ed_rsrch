"""The numbers printed in the 2016 thesis, and a check against the PDF itself.

data/legacy/thesis_2016/published_values.csv holds one row per number printed
in Tables 5.5 and 6.1 to 6.6: the table, row and statistic, the number exactly
as printed, the PDF page it is printed on, and, where the printed number is a
print slip, an explanation. `check_against_pdf` confirms that every number in
the file appears on its stated page of papers/, so the transcription can be
audited without retyping anything.
"""

import pandas as pd
import pypdf

from idaho_ed import data
from idaho_ed import paths


def load() -> pd.DataFrame:
    """Loads the published values.

    Returns:
        A DataFrame with columns table, row, statistic, printed (the text as
        printed), pdf_page and print_slip (empty when the number is not a
        slip).
    """
    data.verify(paths.THESIS_2016_PUBLISHED_VALUES)
    return pd.read_csv(paths.THESIS_2016_PUBLISHED_VALUES,
                       dtype={
                           'table': str,
                           'printed': str
                       },
                       keep_default_na=False)


def pdf_page_text() -> list[str]:
    """Extracts the text of every page of the published thesis PDF.

    Returns:
        A list of strings; element i is the text of page i + 1.
    """
    data.verify(paths.THESIS_2016_PDF)
    reader = pypdf.PdfReader(paths.THESIS_2016_PDF)
    return [page.extract_text() or '' for page in reader.pages]


def check_against_pdf() -> pd.DataFrame:
    """Finds published values that do not appear on their stated PDF page.

    Returns:
        The rows of `load()` whose printed text is not found on pdf_page.
    """
    values = load()
    pages = pdf_page_text()
    found = [
        row.printed in pages[int(row.pdf_page) - 1]
        for row in values.itertuples()
    ]
    return values[[not f for f in found]]


def last_digit_unit(printed: str) -> float:
    """Returns one unit in the last printed digit of a number.

    Trailing zeros after the decimal point are ignored, because some numbers in
    the thesis are padded with zeros that Stata did not print (1.5221400).

    Args:
        printed: The number as printed, as text.

    Returns:
        For example 0.001 for '3.142' and 1.0 for '5669'.
    """
    if '.' not in printed:
        return 1.0
    decimals = printed.split('.')[1].rstrip('0')
    return 10.0**-len(decimals)
