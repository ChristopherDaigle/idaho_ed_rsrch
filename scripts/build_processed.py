"""Build data/processed and its data dictionary from the committed sources.

    python scripts/build_processed.py
"""
from idaho_ed import data, panel, paths


def main() -> None:
    bad = data.verify_all()
    if bad:
        raise SystemExit("Files changed or missing:\n  " + "\n  ".join(bad))
    df = panel.build()
    paths.PROCESSED.mkdir(parents=True, exist_ok=True)
    out = paths.PROCESSED / panel.FILENAME
    df.to_csv(out, index=False, float_format="%.10g")
    (paths.DOCS / "DATA_DICTIONARY.md").write_text(panel.dictionary_markdown(df))
    print(f"wrote {out.relative_to(paths.ROOT)} ({len(df):,} rows) and docs/DATA_DICTIONARY.md")


if __name__ == "__main__":
    main()
