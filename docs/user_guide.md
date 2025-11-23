# User Guide

This guide walks through the most common workflows supported by the
Benchmarking-Post-Quantum-Cryptography toolkit so reviewers and contributors
can validate functionality quickly.

## Prerequisites

- Python 3.11 or newer
- Git, CMake (>= 3.24), and optionally Ninja
- OpenSSL 3.x when compiling liboqs
- A virtual environment (`python -m venv .venv`)

Bootstrap the workspace in one step:

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\setup_dev.ps1
```

or on Unix-like systems:

```bash
bash scripts/setup_dev.sh
```

Activate `.venv` before running CLI or GUI commands.

## Running the CLI benchmark suite

1. List available algorithms:
   ```bash
   pqcbench list-algorithms --category kem
   ```
2. Run a deterministic benchmark for ML-KEM (Kyber) with JSON export:
   ```bash
   pqcbench bench kem --mechanism ml-kem-768 --trials 32 --output results/ml-kem-768.json
   ```
3. Compare multiple mechanisms and render aggregate metrics:
   ```bash
   python benchmarks/run_benchmarks.py --profile laptop-5700x --export-dir results/
   ```

Each export embeds metadata such as git commit, CPU name, and timing source.

## Security estimator and forensic tools

- Compute classical/quantum costs:
  ```bash
  pqcbench estimate-security --mechanism hqc-192 --attacker grover
  ```
- Inspect ciphertexts or keys captured by benchmarks:
  ```bash
  python tools/forensic_probe.py results/ml-kem-768.json --report reports/ml-kem-768.md
  ```

## GUI walkthrough

1. Ensure the environment variables in `scripts/env.example.sh` (or the
   PowerShell equivalent) are loaded so the native libraries resolve.
2. Start the development server:
   ```bash
   flask --app apps/gui/pqcbench_gui run --debug
   ```
3. Navigate to `http://127.0.0.1:5000/` to explore:
   - Image encryption demo (upload sample assets, encrypt with a selected KEM +
     symmetric mode).
   - Entropy dashboard (visualize randomness quality of ciphertext streams).
   - Optional LLM commentary panel (set `PQCBENCH_LLM_API_KEY` before launch).

## Reproducing publication figures

Scripts in `benchmarks/` regenerate every figure referenced in the paper. For
example, rebuild the benchmarking pipeline figure with:

```bash
python benchmarks/render_category_floor_graphs.py --input results/ --output paper/figures/benchmark_pipeline.png
```

Document the exact command you run when updating a figure so reviewers can
follow the same steps.

## Testing checklist

```bash
pytest -q
pqcbench run-tests --skip-liboqs        # drop the flag once liboqs is installed
cmake -S native -B native/build
cmake --build native/build --config Release
```

Running these commands before opening a pull request or tagging a release helps
ensure the toolkit passes the JOSS quality checks.
