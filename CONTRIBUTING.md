# Contributing to Benchmarking-Post-Quantum-Cryptography

Thanks for helping improve the benchmarking toolkit. This document outlines the
recommended workflow so changes stay reproducible and reviewers can verify
results quickly.

## Code of Conduct

Please read and follow the [Code of Conduct](CODE_OF_CONDUCT.md). By
participating you agree to uphold it in all project spaces.

## Getting set up

1. Install Python 3.11+ plus Git, CMake (>= 3.24), and Ninja (optional but
   recommended).
2. Clone the repository and run the bootstrapper:
   ```powershell
   powershell -ExecutionPolicy Bypass -File .\scripts\setup_dev.ps1
   ```
   or on Unix-like systems:
   ```bash
   bash scripts/setup_dev.sh
   ```
3. Activate the virtual environment (`.venv`) and ensure `pip install -r requirements-dev.txt`
   completed without errors.

## Development workflow

1. Fork the repository and create a feature branch from `main`.
2. Make focused commits. If you touch benchmarking baselines or documentation,
   include a short note describing how to reproduce the change.
3. Keep pull requests scoped (new adapters, benchmarking scripts, docs, etc.)
   and follow the template (if present) so reviewers know what to expect.

## Coding style and checks

- Follow the existing module layout under `libs/`, `apps/`, and `benchmarks/`.
- Use type hints where feasible and keep imports sorted.
- Add succinct docstrings or inline comments when behavior is not obvious.
- Run linters/formatters you introduce via pre-commit hooks or `tox` but avoid
  forcing contributors into new tooling without discussion.

## Testing

Before submitting a pull request:

```bash
pytest -q
pqcbench run-tests --skip-liboqs   # enable liboqs once installed locally
```

If you modify the native backend, also run:

```bash
cmake -S native -B native/build -DPQCBENCH_ENABLE_LIBOQS_TESTS=ON
cmake --build native/build
pytest -q native/tests
```

Document any additional manual validation (e.g., rerunning `benchmarks/`
scripts or regenerating figures) in your pull request body.

## Documentation and data

- Update the relevant README under `libs/`, `apps/`, or `docs/` whenever you add
  a new feature.
- For benchmark updates, commit regenerated CSV/JSON artifacts inside
  `results/` **only** if they are required for reproducibility; otherwise keep
  large data files out of Git and describe how to reproduce them.
- Keep the `paper/` folder in sync with user-facing docs so the JOSS paper
  reflects the state of the repository at release time.

## Questions

Open a GitHub discussion or issue if you need clarification before starting a
large change. Thanks for contributing!
