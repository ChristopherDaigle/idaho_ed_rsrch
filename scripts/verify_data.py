"""Checks every file in data/MANIFEST.csv against its checksum.

Usage:
    python scripts/verify_data.py
"""

import sys

from idaho_ed import data


def main() -> None:
    """Exits non-zero if any file is missing or changed."""
    bad = data.verify_all()
    if bad:
        sys.exit('Changed or missing:\n  ' + '\n  '.join(bad))
    print(f'All {len(data.manifest())} files match data/MANIFEST.csv')


if __name__ == '__main__':
    main()
