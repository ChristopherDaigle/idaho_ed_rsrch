"""Adds files to data/MANIFEST.csv with their size and SHA-256 checksum.

Usage:
    python scripts/add_to_manifest.py PATH ORIGIN [PATH ORIGIN ...]

ORIGIN says where the file came from (for example its name in the 2016
archive, or "transcribed from papers/<file>"). A path already in the manifest
is refused: a changed source is added as a new file with a new name, never
overwritten.
"""

import csv
import pathlib
import sys

from idaho_ed import data
from idaho_ed import paths


def main(argv: list[str]) -> None:
    """Appends one manifest row for each (path, origin) pair.

    Args:
        argv: Alternating paths and origins from the command line.
    """
    if not argv or len(argv) % 2:
        sys.exit(__doc__)
    existing = data.manifest()
    rows = []
    for path_text, origin in zip(argv[::2], argv[1::2]):
        path = pathlib.Path(path_text).resolve()
        rel = path.relative_to(paths.ROOT).as_posix()
        if rel in existing:
            sys.exit(f'{rel} is already in the manifest')
        rows.append([rel, path.stat().st_size, data.sha256(path), origin])
    with open(paths.MANIFEST, 'a', newline='', encoding='utf-8') as f:
        csv.writer(f).writerows(rows)
    for row in rows:
        print(f'Added {row[0]}')


if __name__ == '__main__':
    main(sys.argv[1:])
