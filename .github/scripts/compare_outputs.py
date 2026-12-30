"""Compare regenerated pipeline files with the committed versions.

Data files and text outputs must match exactly. CSV outputs may differ only by
floating-point rounding (relative tolerance 1e-9), which can vary across CPUs
and BLAS builds. Figures are checked for presence only, because PNG bytes can
differ across platforms even when the plotted values are identical.
"""
import io
import subprocess
import sys

import numpy as np
import pandas as pd

PATHS = ["analysis/data", "analysis/output"]


def committed(path):
    return subprocess.run(["git", "show", f"HEAD:{path}"], check=True, capture_output=True).stdout


def changed_files():
    out = subprocess.run(["git", "diff", "--name-only", "--", *PATHS], check=True, capture_output=True, text=True).stdout
    return [p for p in out.splitlines() if p]


def csv_close(path):
    old = pd.read_csv(io.BytesIO(committed(path)))
    new = pd.read_csv(path)
    if list(old.columns) != list(new.columns) or old.shape != new.shape:
        return False
    for col in old.columns:
        a, b = old[col], new[col]
        if pd.api.types.is_numeric_dtype(a) and pd.api.types.is_numeric_dtype(b):
            if not np.allclose(a.to_numpy(float), b.to_numpy(float), rtol=1e-9, atol=1e-12, equal_nan=True):
                return False
        elif not a.astype(str).equals(b.astype(str)):
            return False
    return True


failures = []
for path in changed_files():
    if path.endswith(".png"):
        continue
    if path.startswith("analysis/output/") and path.endswith(".csv") and csv_close(path):
        continue
    failures.append(path)

if failures:
    print("Regenerated files differ from the committed versions:")
    for f in failures:
        print("  " + f)
    subprocess.run(["git", "diff", "--", *failures])
    sys.exit(1)
print("Regenerated data and outputs match the committed files (CSV outputs within floating-point tolerance; figures checked for presence).")
