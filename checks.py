"""Consistency checks on Supplementary Material 2, sheet "Objective parameters"
(transcribed in objective_parameters.csv), and on Table 5 of the article.

Needs only NumPy. Prints numbered observations.
"""

import csv
import math
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "objective_parameters.csv", encoding="utf-8")))
GROUPS = ["Conv", "40keV", "70keV", "100keV", "130keV", "160keV", "190keV"]
VMI = GROUPS[1:]
MEASURED = ["CT-fat", "SD", "CT-value"]
first = [r for r in rows if int(r["number"]) <= 28]
last = [r for r in rows if int(r["number"]) >= 29]


def col(rs, key):
    return np.array([float(r[key]) for r in rs])


def decimals(text):
    return len(text.split(".")[1]) if "." in text else 0


# Table 5 of the article: (mean, SD) of SD, CT Value, SNR, CNR, n = 42
T5 = {
    "Conv": [(12.27, 1.92), (407.59, 86.18), (33.97, 8.87), (46.01, 20.29)],
    "40keV": [(12.53, 3.33), (1316.06, 310.39), (110.71, 44.02), (125.41, 48.13)],
    "70keV": [(9.35, 1.44), (428.54, 92.72), (46.93, 12.69), (57.91, 14.07)],
    "100keV": [(8.75, 1.27), (216.93, 43.41), (25.27, 6.01), (34.54, 7.21)],
    "130keV": [(8.59, 1.27), (145.33, 28.88), (17.23, 4.06), (26.22, 5.14)],
    "160keV": [(8.52, 1.28), (113.99, 23.83), (13.65, 3.38), (22.41, 4.42)],
    "190keV": [(8.49, 2.46), (97.86, 21.89), (11.79, 3.16), (20.41, 4.19)],
}
T5_F = {"SD": 27.492, "CT-value": 312.435, "SNR": 105.181, "CNR": 87.706}
STATS = ["SD", "CT-value", "SNR", "CNR"]

print("1. Stored precision of the measured VMI columns (CT-fat, SD, CT-value; 6 energies x 3 = 18 columns)")
for label, rs in [("patients 1-28", first), ("patients 29-42", last)]:
    cells = [r[f"{g} {q}"] for r in rs for g in VMI for q in MEASURED]
    n_long = sum(decimals(c) > 2 for c in cells)
    print(f"   {label}: {len(cells)} cells, {n_long} with more than 2 decimals, "
          f"most decimals {max(decimals(c) for c in cells)}")
conv = [r[f"Conv {q}"] for r in rows for q in MEASURED]
print(f"   Conv CT-fat/SD/CT-value, all 42 patients: most decimals {max(decimals(c) for c in conv)}")

print("\n2. 40 keV CT-fat (anterior chest wall fat, HU)")
a, b = col(first, "40keV CT-fat"), col(last, "40keV CT-fat")
print(f"   patients 1-28: {a.min():.1f} to {a.max():.1f}, {int((a < 0).sum())} of 28 negative")
print(f"   patients 29-42: {b.min():.10f} to {b.max():.10f}, {int((b > 0).sum())} of 14 positive, "
      f"{int((b - 200 < 1e-6).sum())} within 1e-6 of 200 ({', '.join(repr(float(v)) for v in b[b - 200 < 1e-6])})")
for g in VMI[1:]:
    x = col(rows, f"{g} CT-fat")
    print(f"   {g} CT-fat, all 42 patients: {x.min():.1f} to {x.max():.1f}")

print("\n3. Table 5 recomputed from the sheet (mean +/- SD, n-1). Columns: Table 5 | all 42 | patients 1-28 | patients 29-42")
match42 = match28 = exact42 = total = 0
for g in GROUPS:
    for q, (m, s) in zip(STATS, T5[g]):
        x = col(rows, f"{g} {q}")
        p, n = x[:28], x[28:]
        ok42 = round(x.mean(), 2) == m and round(x.std(ddof=1), 2) == s
        ok28 = round(p.mean(), 2) == m and round(p.std(ddof=1), 2) == s
        ex42 = abs(x.mean() - m) < 1e-6 and abs(x.std(ddof=1) - s) < 1e-6
        total += 1
        match42 += ok42
        match28 += ok28
        exact42 += ex42
        print(f"   {g:7s} {q:8s} {m:>8} +/- {s:<6} | {x.mean():.8f} +/- {x.std(ddof=1):.8f}{' =' if ok42 else '  '}"
              f" | {p.mean():.3f} +/- {p.std(ddof=1):.3f}{' =' if ok28 else '  '}"
              f" | {n.mean():.3f} +/- {n.std(ddof=1):.3f}")
print(f"   '=' marks a pair equal to Table 5 at 2 decimals: all 42 patients {match42} of {total} pairs; "
      f"patients 1-28 alone {match28} of {total} pairs")
print(f"   pairs where the 42-patient mean and SD both lie within 1e-6 of the Table 5 figures: {exact42} of {total}")
for g in GROUPS:
    x = [col(rows, f"{g} {q}") for q in STATS]
    exact = [abs(v.mean() - m) < 1e-6 and abs(v.std(ddof=1) - s) < 1e-6 for v, (m, s) in zip(x, T5[g])]
    worst = max(max(abs(v.mean() - m), abs(v.std(ddof=1) - s)) for v, (m, s) in zip(x, T5[g]))
    print(f"   {g:7s}: {sum(exact)} of 4 statistics within 1e-6; largest |sheet - Table 5| {worst:.2e}")


def anova_f(groups):
    allv = np.concatenate(groups)
    k, n = len(groups), len(allv)
    ssb = sum(len(v) * (v.mean() - allv.mean()) ** 2 for v in groups)
    ssw = sum(((v - v.mean()) ** 2).sum() for v in groups)
    return (ssb / (k - 1)) / (ssw / (n - k))


print("\n4. One-way ANOVA F across the 7 groups (Table 5 row 'F')")
for q in STATS:
    f42 = anova_f([col(rows, f"{g} {q}") for g in GROUPS])
    f28 = anova_f([col(first, f"{g} {q}") for g in GROUPS])
    print(f"   {q:8s} Table 5 {T5_F[q]:8.3f} | all 42 {f42:8.3f} | patients 1-28 {f28:8.3f}")

print("\n5. Conventional (Conv) columns: spread of patients 29-42 against patients 1-28 (SD, n-1)")
for q in MEASURED + ["SNR", "CNR"]:
    p, n = col(first, f"Conv {q}"), col(last, f"Conv {q}")
    print(f"   Conv {q:8s} patients 1-28 {p.std(ddof=1):7.3f} | patients 29-42 {n.std(ddof=1):7.3f}")

print("\n6. Patients 29-42 against blocks of 14 consecutive normal draws after np.random.seed(123)")
print("   (straight-line fit value = a + b*z; Pearson r; largest residual; best |r| at any other start 0-545)")
z_all = np.random.RandomState(123).standard_normal(560)
BLOCKS = [("40keV CT-value", 46), ("70keV SD", 74), ("70keV CT-value", 88), ("70keV CT-fat", 102),
          ("100keV CT-value", 132), ("100keV CT-fat", 146), ("130keV SD", 164),
          ("130keV CT-value", 178), ("130keV CT-fat", 192)]
for key, start in BLOCKS:
    y = col(last, key)
    z = z_all[start:start + 14]
    A = np.vstack([np.ones(14), z]).T
    coef = np.linalg.lstsq(A, y, rcond=None)[0]
    resid = np.max(np.abs(A @ coef - y))
    r = np.corrcoef(y, z)[0, 1]
    other = max(abs(np.corrcoef(y, z_all[k:k + 14])[0, 1]) for k in range(546) if k != start)
    print(f"   {key:16s} draws {start:3d}-{start + 13:3d}: a = {coef[0]:9.3f}, b = {coef[1]:8.3f}, r = {r:.6f}, "
          f"largest residual {resid:.2e}; best other |r| {other:.3f}")
for key in ["Conv CT-fat", "Conv SD", "Conv CT-value", "40keV CT-fat", "40keV SD", "100keV SD",
            "160keV CT-fat", "160keV SD", "160keV CT-value", "190keV CT-fat", "190keV SD", "190keV CT-value"]:
    y = col(last, key)
    rs_ = [abs(np.corrcoef(y, z_all[k:k + 14])[0, 1]) for k in range(546)]
    k = int(np.argmax(rs_))
    print(f"   {key:16s} best |r| {rs_[k]:.3f} (draws {k}-{k + 13})")
print("   40 keV columns at the block starts the 70-130 keV layout (SD, CT value, CT-fat) would imply:")
for key, start in [("40keV SD", 32), ("40keV CT-fat", 60)]:
    y = col(last, key)
    print(f"   {key:16s} draws {start:3d}-{start + 13:3d}: r = {np.corrcoef(y, z_all[start:start + 14])[0, 1]:.3f}")

print("\n7. Rounding of the 40 keV CT-value cells of patients 29-42")
cells = [r["40keV CT-value"] for r in last]
sig = [len(c.replace(".", "").replace("-", "").lstrip("0")) for c in cells]
print(f"   significant digits stored: {min(sig)} to {max(sig)} (Excel keeps at most 15)")
