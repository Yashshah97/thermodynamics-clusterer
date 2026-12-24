"""Demo for Thermodynamics Clustering Toolkit."""

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))

import thermodynamics_clusterer

print("Thermodynamics Clustering Toolkit", "v" + thermodynamics_clusterer.__version__)
print("modules:", [m for m in dir(thermodynamics_clusterer) if not m.startswith('_')])
