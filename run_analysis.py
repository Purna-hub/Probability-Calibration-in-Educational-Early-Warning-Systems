#!/usr/bin/env python
"""Execute analysis.ipynb in place using only the pinned packages.

    python run_analysis.py [notebook.ipynb]

Outputs are written to results/ and figs/ next to the notebook. Runtime is
roughly 10-40 minutes depending on the machine.
"""
import sys
from pathlib import Path

import nbformat
from nbclient import NotebookClient

nb_path = Path(sys.argv[1] if len(sys.argv) > 1 else "analysis.ipynb").resolve()
if not nb_path.exists():
    sys.exit(f"notebook not found: {nb_path}")

nb = nbformat.read(nb_path, as_version=4)
for cell in nb.cells:
    if cell.cell_type == "code":
        cell.outputs = []
        cell.execution_count = None

client = NotebookClient(nb, timeout=9000, kernel_name="python3",
                        resources={"metadata": {"path": str(nb_path.parent)}},
                        allow_errors=False)
try:
    client.execute()
finally:
    nbformat.write(nb, nb_path)

print(f"executed {nb_path.name}; results in "
      f"{nb_path.parent / 'results'} and {nb_path.parent / 'figs'}")
