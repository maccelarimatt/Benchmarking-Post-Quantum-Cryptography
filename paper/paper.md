---
title: "Benchmarking Post-Quantum Cryptography"
tags:
  - post-quantum cryptography
  - benchmarking
  - python
  - reproducibility
authors:
  - name: Matt Miller
    orcid: 0000-0002-1825-0097
    affiliation: 1
  - name: Additional Contributor
    orcid: 0000-0000-0000-0000
    affiliation: 1
affiliations:
  - name: Independent researcher
    index: 1
date: 2025-11-23
bibliography: paper.bib
---

# Summary

The `Benchmarking-Post-Quantum-Cryptography` project provides a unified,
scriptable workspace for evaluating classical and post-quantum key
encapsulation mechanisms (KEMs), signature algorithms, and hybrid workflows.
It layers a Typer-based CLI, a Flask GUI, reusable benchmarking libraries, and
automation helpers around vetted upstream implementations such as liboqs and
PQClean, letting researchers compare runtimes, bandwidth, and security margins
under reproducible conditions @liboqs @pqclean @typer @flask.

# Statement of Need

The transition to the NIST-selected post-quantum portfolio demands tools that
collect performance and security metrics across heterogeneous hardware while
remaining auditable by practitioners. Public datasets typically arrive as
static spreadsheets or single-purpose notebooks, and reproducing them requires
recreating bespoke harnesses. This repository contributes an extensible
framework where new KEMs or signature schemes register through a shared
adapter interface, inherit deterministic benchmarking scaffolding, and emit
machine-readable JSON summaries. Researchers can therefore validate competing
implementations, test configuration knobs (seeds, batch sizes, entropy
sources), and publish comparable plots without re-implementing plumbing.

# Software Description

## Implementation

The workspace splits into editable Python packages housed inside `libs/` and
application entry points under `apps/`. Core interfaces (`libs/core`) model a
generic `KEM`/`Signature` protocol, encode registry lookups, and expose helper
utilities for statistics, entropy analysis, and key sanity checks. Adapter
packages (e.g., `libs/adapters/liboqs`, `libs/adapters/native`, `libs/adapters/rsa`)
bridge the interfaces to specific providers such as liboqs or the optional
native C backend. The CLI (`apps/cli`) uses Typer to expose benchmark suites,
security estimators, and ACVP receivers, while `apps/gui` builds a Flask front
end for interactive demos, image-encryption walkthroughs, and entropy reports.

Automation scripts in `scripts/` provision liboqs, create the virtual
environment, and compile the native backend with a single command. Benchmark
helpers in `benchmarks/` recreate all published tables and figures, and data
bundles under `baselines/` and `Tested Benchmarks/` capture reference
measurements for systems such as Ryzen 5700X and MacBook Pro i9. Configuration
metadata (git commit, CPU info, timing resolution) is logged alongside each
run so reviewers can trace individual data points to the hardware and build
used to generate them.

## Functionality

Key capabilities include:

1. **Deterministic benchmarking** – runners fix seeds and report variance,
   peak memory, ciphertext sizes, and estimated quantum costs.
2. **Security estimation** – reusable models compute classical and quantum
   attack costs, detect invalid parameter sets, and compare results to NIST
   categories.
3. **GUI-driven demos** – an optional Flask interface lets educators walk
   through the image-encryption pipeline, entropy heat maps, and LLM-backed
   commentary for comparisons.
4. **Extensible adapters** – adding a new algorithm involves subclassing the
   shared adapter traits, registering it with the catalog, and (optionally)
   enabling native vector tests.

![Reproducible benchmarking pipeline](figures/benchmark_pipeline.png)

The included figure acts as a placeholder; regenerate it with the scripts in
`benchmarks/` when preparing the final submission.

# Quality Control

Automated quality gates mirror the expectations of the JOSS review checklist.
All Python packages share the same development dependency set
(`requirements-dev.txt`) and are exercised via `pytest`. Tests cover CLI
commands, security estimators, entropy tooling, runtime scaling, and GUI
utilities. Continuous integration can run these suites with and without
liboqs-backed vector tests by toggling the `--skip-liboqs` flag. Each benchmark
export embeds metadata hashes so reviewers can confirm that published tables
match reruns made from the tagged release.

# Acknowledgements

This work builds on upstream implementations and datasets provided by the
Open Quantum Safe project, the PQClean maintainers, the Typer and Flask
communities, and the researchers behind the standardized algorithms.

# References
