"""Check every file in data/MANIFEST.csv against its checksum.

    python scripts/verify_data.py
"""
from idaho_ed import data

bad = data.verify_all()
if bad:
    raise SystemExit("Changed or missing:\n  " + "\n  ".join(bad))
print(f"All {len(data.manifest())} files match data/MANIFEST.csv")
