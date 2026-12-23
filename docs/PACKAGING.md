# Packaging and Release Checklist

This project is dependency-free pure Python (standard library only), packaged
with `pyproject.toml` (setuptools backend, src layout, console script
`tmp-platform`). This checklist is the release gate: a version is not done
until every box below passes on a clean checkout.

## 1. Version and metadata sync
- [ ] `version` in `pyproject.toml` bumped (SemVer: breaking API/CLI change =
      major, new feature = minor, fix = patch).
- [ ] `CHANGELOG.md` has a dated entry for exactly that version.
- [ ] README description, `pyproject.toml` description, and the GitHub repo
      About text say the same thing in one sentence.
- [ ] `requires-python` still matches the oldest Python the test suite
      actually ran on — never claim a floor that was not tested.

## 2. Clean-room install proof
Run in a fresh virtual environment, from the built artifacts — not from the
source tree — so missing package data cannot hide:

```bash
python -m pip install --upgrade build
python -m build            # produces dist/*.tar.gz (sdist) and dist/*.whl
python -m venv /tmp/tm-venv
/tmp/tm-venv/bin/pip install dist/*.whl
/tmp/tm-venv/bin/tmp-platform --help
```

- [ ] Wheel installs with zero third-party dependencies pulled in.
- [ ] `tmp-platform --help` exits 0 and lists the documented commands.
- [ ] A smoke run over `examples/` completes: import a TMX-like file, run a
      fuzzy match, enforce the glossary, and print the leverage report.

## 3. Test gate
- [ ] Full test suite green on the minimum and the current Python version.
- [ ] New behaviour shipped with tests in the same commit — no "tests later".
- [ ] No test depends on network access, wall-clock time, or file ordering.

## 4. Artifact hygiene
- [ ] sdist contains: `src/`, `tests/`, `examples/`, `docs/`, `README.md`,
      `CHANGELOG.md`, `LICENSE`, `pyproject.toml`.
- [ ] sdist/wheel contain no caches (`__pycache__`, `.pytest_cache`), no
      local databases, no credentials, no absolute local paths.
- [ ] File names are lowercase, no spaces, descriptive — a stranger can guess
      what each module does from its name alone.

## 5. Release notes = evidence
Each GitHub release states, in this order:
1. What changed (user-visible behaviour first, internals last).
2. How it was verified (exact test command and result, Python versions).
3. Compatibility: what breaks, what is deprecated, migration steps if any.
4. Known limitations — stated plainly, with scope (for example which TMX
   features are intentionally not supported).

## 6. After release
- [ ] Tag `vX.Y.Z` points at the exact commit the artifacts were built from.
- [ ] README quickstart re-run verbatim from a clean clone; fix any step
      that no longer works before announcing.
- [ ] Issues/PR templates still ask for: version, Python version, minimal
      reproduction input, expected vs. actual output.
