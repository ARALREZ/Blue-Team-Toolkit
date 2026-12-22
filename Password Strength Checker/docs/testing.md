# Testing

## Unit tests

The unit test suite lives in `tests/unit/` and covers:

- Password rules.
- Password evaluation.
- Input validation.
- Strength scoring.
- Common-password detection.

## Integration tests

The integration test suite lives in `tests/integration/` and covers the
end-to-end interaction between rules, evaluation and scoring.

## Running the tests

The project uses the Python standard library `unittest` framework.

```bash
python -m unittest discover -s tests -v
```

## Running quality checks

The project uses `ruff` (lint and format) and `mypy` (static type checking).

```bash
ruff check .
ruff format --check .
mypy password_checker
```

The same checks are executed by the GitHub Actions CI workflow
(`.github/workflows/ci.yml`).
