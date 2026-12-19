"""Builds the tidy panel in data/processed and its data dictionary.

Usage:
    python scripts/build_processed.py
"""

import sys

from idaho_ed import data
from idaho_ed import panel
from idaho_ed import paths


def main() -> None:
    """Rebuilds data/processed and docs/DATA_DICTIONARY.md."""
    bad = data.verify_all()
    if bad:
        sys.exit('Files changed or missing:\n  ' + '\n  '.join(bad))
    df = panel.build()
    paths.PROCESSED.mkdir(parents=True, exist_ok=True)
    out = paths.PROCESSED / panel.FILENAME
    df.to_csv(out, index=False, float_format='%.10g')
    (paths.DOCS / 'DATA_DICTIONARY.md').write_text(
        panel.dictionary_markdown(df), encoding='utf-8')
    print(f'Wrote {out.relative_to(paths.ROOT)} ({len(df):,} rows) and '
          'docs/DATA_DICTIONARY.md')


if __name__ == '__main__':
    main()
