# Contributing

How work in this repository is written, checked and committed, so that it can be audited or handed off.

## Code style

- [Google Python Style Guide](https://google.github.io/styleguide/pyguide.html): 4-space indentation, 80-character lines, `import module` rather than names from modules, type annotations on functions, and Google-style docstrings (`Args:`, `Returns:`, `Raises:`) on every module, class and public function.
- Format with yapf and lint with pylint; both are configured in `pyproject.toml`:

  ```shell
  yapf -i -r src scripts tests
  pylint src scripts tests
  ```

  Lint should score 10/10. A disabled check carries a comment saying why.
- One intentional exception: `src/idaho_ed/thesis2016.py` keeps the variable names of `Math2.do` (for example `LInfStatePPE`) so each line can be compared with the do-file.

## Commits

[Udacity Git Commit Message Style Guide](https://udacity.github.io/git-styleguide/):

```
type: Subject in imperative mood, capitalized, no period, 50 characters or less

Body wrapped at 72 characters, explaining what changed and why rather
than how. Optional for small changes.
```

Types: `feat` (new feature), `fix` (bug fix), `docs` (documentation), `style` (formatting, no code change), `refactor` (restructuring, no behavior change), `test` (tests), `chore` (build, dependencies, configuration). Data additions use `feat` and name the source in the body.

Each commit makes one logical change and leaves the tests passing.

## Authorship

Every commit is authored and committed by **Christopher Daigle <pcjdaigle@gmail.com>**, with no co-author, sign-off or tool lines. In any clone used for this work:

```shell
git config user.name "Christopher Daigle"
git config user.email "pcjdaigle@gmail.com"
```

## Data

- Never edit a file under `data/raw`, `data/legacy` or `papers`. Add a new file with a new name and record it:

  ```shell
  python scripts/add_to_manifest.py PATH "where it came from"
  ```

  Then record its origin in `docs/PROVENANCE.md` and describe it in `docs/DATA_SOURCES.md`.
- Files under `data/processed` and `outputs` are generated. Rebuild them with the scripts; never edit them by hand. The tests fail if a committed output no longer matches a fresh run.

## Before every commit

```shell
python scripts/verify_data.py
python scripts/build_processed.py
python scripts/reproduce_thesis_2016.py
pytest
```
