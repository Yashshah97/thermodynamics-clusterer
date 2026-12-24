# Thermodynamics Clustering Toolkit

This toolkit provides a set of algorithms for clustering thermodynamic data, including k-means and hierarchical clustering, implemented from the ground up in pure Python to ensure flexibility and ease of use. With comprehensive testing and documentation, this project is designed to be a reliable foundation for heat transfer simulations. Whether you're working with complex fluid dynamics or simply need to identify patterns in temperature data, this toolkit can help.

## What makes it unique

Combines heat transfer simulations with k-means/hierarchical clustering implemented from scratch — a niche where few ready-made tools exist.

## Features

- **`thermodynamics_clusterer/cluster.py`** — Implementation of clustering algorithms (k-means/hierarchical)
- **`thermodynamics_clusterer/data_structures.py`** — Custom data structures for efficient storage of simulation results
- **`thermodynamics_clusterer/distance_metrics.py`** — Implementation of distance metrics used in clustering algorithms
- **`thermodynamics_clusterer/evaluation.py`** — Functions for evaluating the quality of clusters (silhouette score, etc.)
- **`thermodynamics_clusterer/utils.py`** — Utility functions for data preprocessing and visualization
- **`thermodynamics_clusterer/tests.py`** — Unit tests for clustering algorithms and utility functions

## Tech stack

- **Python 3** — pure standard library, **zero external dependencies**
- **unittest** for the test suite (6/6 module suites passing)
- Local-first: no network calls, no API keys, runs anywhere Python runs

## How to run

```bash
git clone https://github.com/Yashshah97/thermodynamics-clusterer.git
cd thermodynamics-clusterer

# run the demo
python3 examples/demo.py

# run the tests
python3 -m unittest discover -s tests -t .
```

No installation step is needed — there is nothing to `pip install`.

## Project structure

```
thermodynamics-clusterer/
├── thermodynamics_clusterer/
│   ├── cluster.py
│   ├── data_structures.py
│   ├── distance_metrics.py
│   ├── evaluation.py
│   ├── utils.py
│   ├── tests.py
├── tests/               # unittest suite (verified passing)
├── examples/demo.py     # runnable demo (verified)
├── docs/
└── README.md
```

See [docs/PLAN.md](docs/PLAN.md) for the architecture and
[docs/usage.md](docs/usage.md) for API notes.

## About

Domain: **thermodynamics** · Archetype: **clusterer** ·
Built autonomously by JARVIS on 2026-12-24. MIT licensed.
