"""Check every notebook in the repository: valid format, no outputs, no huge files.

Run from the repository root:  python scripts/validate_notebooks.py
Exit code 1 if a problem is found (used by the automatic check on pull requests).
"""

import sys
from pathlib import Path

import nbformat

ROOT = Path(__file__).resolve().parent.parent
MAX_NOTEBOOK_MB = 5
DATA_SUFFIXES = {".fits", ".fit", ".asdf", ".h5", ".hdf5", ".npy", ".npz"}

problems = []
notebooks = sorted(p for p in ROOT.rglob("*.ipynb")
                   if ".ipynb_checkpoints" not in p.parts and "data" not in p.parts)

for nb_path in notebooks:
    rel = nb_path.relative_to(ROOT)
    try:
        nb = nbformat.read(nb_path, as_version=4)
        nbformat.validate(nb)
    except Exception as exc:  # noqa: BLE001
        problems.append(f"{rel}: not a valid notebook ({exc})")
        continue
    with_output = [i for i, c in enumerate(nb.cells)
                   if c.cell_type == "code" and (c.get("outputs") or c.get("execution_count"))]
    if with_output:
        problems.append(f"{rel}: outputs not cleared in {len(with_output)} cell(s) "
                        "(VS Code: '...' > Clear All Outputs)")
    size_mb = nb_path.stat().st_size / 1e6
    if size_mb > MAX_NOTEBOOK_MB:
        problems.append(f"{rel}: {size_mb:.1f} MB, larger than {MAX_NOTEBOOK_MB} MB")
    print(f"checked {rel}")

for p in ROOT.rglob("*"):
    if p.suffix.lower() in DATA_SUFFIXES and ".git" not in p.parts and "data" not in p.parts:
        problems.append(f"{p.relative_to(ROOT)}: data file in the repository; download it in the notebook instead")

if problems:
    print("\nProblems found:")
    for msg in problems:
        print("  -", msg)
    sys.exit(1)
print(f"\nAll {len(notebooks)} notebook(s) OK.")
