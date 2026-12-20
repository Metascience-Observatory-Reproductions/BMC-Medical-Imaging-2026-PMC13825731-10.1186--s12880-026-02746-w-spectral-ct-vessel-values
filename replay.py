"""Regenerate the 40 keV vascular CT values of patients 29-42 in Supplementary Material 2
(sheet "Objective parameters", cells I31:I44) with NumPy's legacy RandomState, and compare
them with the published workbook as transcribed in objective_parameters.csv.

Recipe:
  1. np.random.seed(123); normal draws 46-59 (0-based) are z.
  2. Standardise z (subtract its mean, divide by its standard deviation).
  3. Choose the mean m and spread s of the 14 new values so that the whole 42-patient column
     (the 28 published values of patients 1-28 plus the 14 new ones) has mean 1316.06 and
     standard deviation 310.39, the figures Table 5 prints for "VMI-40 keV CT Value".
  4. value = m + s * standardised z.

The workbook stores these cells as doubles written to 15 significant digits, so a cell counts as
reproduced when the generated value written to 15 significant digits equals it. Writes compare.csv
and exits non-zero if any cell is not reproduced.
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent

SEED = 123
FIRST_DRAW = 46          # 0-based position of the first normal draw used
N_NEW = 14               # patients 29-42, sheet rows 31-44
TARGET_MEAN = 1316.06    # Table 5, VMI-40 keV, CT Value (mean)
TARGET_SD = 310.39       # Table 5, VMI-40 keV, CT Value (SD)
COLUMN = "40keV CT-value"

rows = list(csv.DictReader(open(HERE / "objective_parameters.csv", encoding="utf-8")))
first28 = np.array([float(r[COLUMN]) for r in rows if int(r["number"]) <= 28])
new_rows = [r for r in rows if 29 <= int(r["number"]) <= 42]
assert len(first28) == 28 and len(new_rows) == N_NEW
n = len(first28) + N_NEW

# 1. the draws
rs = np.random.RandomState(SEED)
z = rs.standard_normal(FIRST_DRAW + N_NEW)[FIRST_DRAW:]

# 2. standardise
u = (z - z.mean()) / z.std()

# 3. mean and spread of the new values that give the target mean and SD over all 42
m = (n * TARGET_MEAN - first28.sum()) / N_NEW
ss_new = (n - 1) * TARGET_SD ** 2 - ((first28 - TARGET_MEAN) ** 2).sum()
s = np.sqrt((ss_new - N_NEW * (m - TARGET_MEAN) ** 2) / N_NEW)

# 4. the values
generated = m + s * u

out, n_ok = [], 0
for r, g in zip(new_rows, generated):
    pub = float(r[COLUMN])
    g = float(g)
    ok = float(f"{g:.15g}") == pub
    n_ok += ok
    d = pub - g
    out.append({
        "patient": r["number"],
        "cell": f"I{r['sheet_row']}",
        "published": r[COLUMN],
        "generated": repr(g),
        "diff": "0" if d == 0 else f"{d:.2e}",
    })
    if not ok:
        print(f"NOT reproduced: patient {r['number']}: published {pub!r}, generated {g!r}")

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

allv = np.r_[first28, generated]
print(f"Sheet 'Objective parameters', column {COLUMN}, patients 29-42 (cells I31:I44)")
print(f"np.random.seed({SEED}); normal draws {FIRST_DRAW}-{FIRST_DRAW + N_NEW - 1}, standardised")
print(f"new values = {float(m)!r} + {float(s)!r} * standardised draw")
print(f"all 42 patients: mean {allv.mean():.6f}, SD {allv.std(ddof=1):.6f} "
      f"(Table 5: {TARGET_MEAN} +/- {TARGET_SD})")
print(f"largest |published - generated|: {max(abs(float(o['published']) - float(o['generated'])) for o in out):.2e}")
print(f"{n_ok} of {N_NEW} published cells reproduced (equal at the workbook's 15 significant digits)")
sys.exit(0 if n_ok == N_NEW else 1)
