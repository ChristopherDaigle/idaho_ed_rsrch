"""Loading files with a checksum check on every read.

Every file under data/ and papers/ is listed in data/MANIFEST.csv with its
SHA-256 checksum. The loaders refuse to read a file that is missing from the
manifest or whose contents have changed.

Typical use:

    from idaho_ed import data
    master = data.load_thesis_2016_master()
    panel = data.load_thesis_2016_panel()
"""

import csv
import functools
import hashlib
import pathlib

import pandas as pd

from idaho_ed import paths


@functools.lru_cache(maxsize=1)
def manifest() -> dict[str, dict[str, str]]:
    """Reads data/MANIFEST.csv.

    Returns:
        A dict mapping each repository-relative path to its manifest row.
    """
    with open(paths.MANIFEST, newline='', encoding='utf-8') as f:
        return {row['path']: row for row in csv.DictReader(f)}


def sha256(path: pathlib.Path) -> str:
    """Computes the SHA-256 checksum of a file.

    Args:
        path: Path to the file.

    Returns:
        The hexadecimal digest.
    """
    digest = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            digest.update(chunk)
    return digest.hexdigest()


def verify(path: pathlib.Path) -> None:
    """Checks one file against the manifest.

    Args:
        path: Path to a file inside the repository.

    Raises:
        KeyError: The file is not listed in the manifest.
        ValueError: The file's checksum differs from the manifest.
    """
    rel = pathlib.Path(path).resolve().relative_to(paths.ROOT).as_posix()
    row = manifest().get(rel)
    if row is None:
        raise KeyError(f'{rel} is not listed in data/MANIFEST.csv')
    if sha256(path) != row['sha256']:
        raise ValueError(
            f'{rel} does not match its checksum in data/MANIFEST.csv')


def verify_all() -> list[str]:
    """Checks every file in the manifest.

    Returns:
        A list of the paths that are missing or whose checksum differs.
    """
    bad = []
    for rel, row in manifest().items():
        path = paths.ROOT / rel
        if not path.exists() or sha256(path) != row['sha256']:
            bad.append(rel)
    return bad


def load_thesis_2016_master(subject: str = 'math') -> pd.DataFrame:
    """Loads the district master file exactly as the 2016 thesis read it.

    Args:
        subject: 'math' for the file Math2.do opens, 'all' for every subject.

    Returns:
        A DataFrame with one row per district, grade and year.
    """
    path = {
        'math': paths.THESIS_2016_MATH,
        'all': paths.THESIS_2016_ALL_SUBJECTS,
    }[subject]
    verify(path)
    return pd.read_stata(path)


def load_thesis_2016_panel() -> pd.DataFrame:
    """Loads the 2016 master with the thesis variables built as in Math2.do.

    Returns:
        The DataFrame returned by thesis2016.build_panel.
    """
    # Imported here to avoid a circular import.
    from idaho_ed import thesis2016  # pylint: disable=import-outside-toplevel
    return thesis2016.build_panel(load_thesis_2016_master('math'))
