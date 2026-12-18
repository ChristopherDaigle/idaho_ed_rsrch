"""Loading data, with a checksum check on every file that is read.

Typical use:

    from idaho_ed import data
    raw = data.load_thesis_2016_master()          # the file the 2016 thesis used
    panel = data.load_thesis_2016_panel()         # with the thesis variables built
"""
from __future__ import annotations

import csv
import hashlib
from functools import lru_cache
from pathlib import Path

import pandas as pd

from . import paths


@lru_cache(maxsize=1)
def manifest() -> dict[str, dict]:
    """The MANIFEST as {repo-relative path: row}."""
    with open(paths.MANIFEST, newline="") as f:
        return {r["path"]: r for r in csv.DictReader(f)}


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def verify(path: Path) -> None:
    """Raise if a source file is missing from the MANIFEST or has changed."""
    rel = Path(path).resolve().relative_to(paths.ROOT).as_posix()
    row = manifest().get(rel)
    if row is None:
        raise KeyError(f"{rel} is not listed in data/MANIFEST.csv")
    if sha256(path) != row["sha256"]:
        raise ValueError(f"{rel} does not match its checksum in data/MANIFEST.csv")


def verify_all() -> list[str]:
    """Check every file in the MANIFEST; return the paths that fail."""
    bad = []
    for rel, row in manifest().items():
        p = paths.ROOT / rel
        if not p.exists() or sha256(p) != row["sha256"]:
            bad.append(rel)
    return bad


def load_thesis_2016_master(subject: str = "math") -> pd.DataFrame:
    """The district master file exactly as the 2016 thesis read it.

    subject="math" is the file Math2.do opens; subject="all" holds every subject.
    """
    path = {"math": paths.THESIS_2016_MATH, "all": paths.THESIS_2016_ALL_SUBJECTS}[subject]
    verify(path)
    return pd.read_stata(path)


def load_thesis_2016_panel() -> pd.DataFrame:
    """The 2016 master with the thesis variables built as Math2.do builds them."""
    from .thesis2016 import build_panel

    return build_panel(load_thesis_2016_master("math"))
