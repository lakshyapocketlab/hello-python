# Contributing

```bash
python -m venv .venv
.venv/bin/pip install -e ".[dev]"
.venv/bin/ruff format . && .venv/bin/ruff check .
.venv/bin/mypy
.venv/bin/pytest          # enforces 100% line and branch coverage
```

- Every method must be tested for both `Hello` and `AsyncHello` (see `tests/test_resources.py`).
- `_resources_async.py` mirrors `_resources_sync.py`; change both together.
- Request building lives in `_specs.py`, shared by both clients.
- Keep Python 3.9 compatibility and `httpx` as the only runtime dependency.
- Update `CHANGELOG.md` for user-visible changes.

By contributing you agree your work is licensed under the MIT License.

## Refreshing the CI lock files

CI installs from hash-pinned files in `requirements/`. Dependabot cannot update these multi-Python
locks, so refresh them with [uv](https://docs.astral.sh/uv/) every few weeks and after a dependency
change in `pyproject.toml`:

```bash
uv pip compile pyproject.toml --extra dev --universal --python-version 3.9 --generate-hashes -U -o requirements/dev.txt
uv pip compile pyproject.toml --python-version 3.13 --generate-hashes -U -o requirements/runtime.txt
```
