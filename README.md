
# Generalized Grover Search

An independent project investigating Grover's quantum search
algorithm, its mathematical properties, and its implementation
using Qiskit.

## Objectives

- Implement generalized Grover search with multiple marked states.
- Derive and verify theoretical success probabilities.
- Analyze oracle query complexity and quantum gate complexity.
- Conduct reproducible computational experiments.
- Develop mathematical correctness proofs.

## Project layout

| Path | Purpose |
| --- | --- |
| `grover_search/` | Importable Python package for reusable research code. |
| `tests/` | Automated tests using Python’s standard-library `unittest`. |
| `experiments/` | Runnable Python modules for reproducible experiments. |
| `notebooks/` | Interactive exploration and preliminary analysis. |
| `results/` | Outputs from experiments, such as data and figures. |
| `report/` | LaTeX source for the technical report. |

`hello_quantum.py` is the existing Qiskit demonstration. `AGENTS.md` records
the project's research and coding guidelines. `.gitignore` excludes local
environments, editor settings, caches, and common LaTeX build artifacts.
`requirements.txt` is reserved for Python dependencies and is currently empty.

## Running Python from the repository root

Use the existing `.venv` and run commands from the repository root. The
top-level `grover_search` package is then on Python's import path. Run experiments
with `-m` so they can import the package by name.

```bash
.venv/bin/python -m unittest discover -s tests
.venv/bin/python -m experiments.check_imports
```

## Project Status

Currently under development.
