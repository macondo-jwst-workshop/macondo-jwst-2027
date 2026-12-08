"""Check that all packages needed by the tutorials can be imported.

Run from the repository root:  python scripts/check_environment.py
"""

import importlib
import sys

PACKAGES = [
    "numpy", "scipy", "matplotlib", "pandas", "astropy",
    "astroquery", "photutils", "specutils", "tqdm",
]
OPTIONAL = ["jwst"]

failed = []
print(f"Python {sys.version.split()[0]}")
for name in PACKAGES + OPTIONAL:
    try:
        mod = importlib.import_module(name)
        print(f"  OK       {name:12s} {getattr(mod, '__version__', '')}")
    except ImportError:
        tag = "optional" if name in OPTIONAL else "MISSING "
        print(f"  {tag} {name}")
        if name not in OPTIONAL:
            failed.append(name)

if failed:
    print("\nMissing packages:", ", ".join(failed))
    print("Activate the environment (conda activate macondo-jwst) or run: pip install -r requirements.txt")
    sys.exit(1)
print("\nAll required packages are installed. You are ready for the Macondo JWST School!")
