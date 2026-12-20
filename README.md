# Reproducing data in "Optimal virtual monoenergetic energy level of dual-layer spectral CT angiography for coronary stenosis quantification in patients with calcified coronary plaques: a prospective study" with a random number generator

**Summary**

- In Supplementary Material 2 (sheet `Objective parameters`), the 40 keV vascular CT values of patients 29–42 (cells I31:I44) are reproduced, all 14 to the 15 significant digits the workbook stores, by NumPy's legacy generator after `np.random.seed(123)`: normal draws 46–59, standardised, then scaled so that the whole 42-patient column has mean 1316.06 and SD 310.39.
- Those two targets are the figures Table 5 prints for "VMI-40 keV" "CT Value" ("1316.06 ± 310.39"). The 28 values of patients 1–28 alone already give 1316.064 ± 310.393.
- The paper presents the sheet as patient measurements: "42 patients were included", and "All data generated or analysed during this study are included in this published article and its supplementary information files." It does not mention simulated or generated values.
- The other 17 measured columns of patients 29–42 (CT-fat, SD and CT value at 40–190 keV) are, like I31:I44, stored at full precision while patients 1–28 are stored to one decimal. For 70–160 keV, all 16 Table 5 mean ± SD pairs (SD, CT value, SNR, CNR) are matched by the 42-patient columns to within 1.3e-7. Six of these columns follow later blocks of the same seed-123 stream closely (r ≥ 0.9998) but not exactly; that adjustment is not reproduced here.
- The F values Table 5 prints for SD (27.492) and CT value (312.435) equal the one-way ANOVA F of patients 1–28 alone; all 42 patients give 33.455 and 479.105.

## Paper

Yuting Wen, Wanjiang Li, Xuelin Pan, Hangjia Hu, Xiaodi Zhang, Zhenlin Li. "Optimal virtual monoenergetic energy level of dual-layer spectral CT angiography for coronary stenosis quantification in patients with calcified coronary plaques: a prospective study". *BMC Medical Imaging* 26 (2026). DOI: [10.1186/s12880-026-02746-w](https://doi.org/10.1186/s12880-026-02746-w). Europe PMC: [PMC13825731](https://europepmc.org/article/PMC/PMC13825731).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** Open the article at [https://doi.org/10.1186/s12880-026-02746-w](https://doi.org/10.1186/s12880-026-02746-w) and download "Supplementary Material 2", the file `12880_2026_2746_MOESM2_ESM.xlsx` (also listed under Supplementary files at [Europe PMC, PMC13825731](https://europepmc.org/article/PMC/PMC13825731)). Open sheet `Objective parameters`. Row 1 names the image group (`40keV` spans columns G–K), row 2 the measure; column I is `40keV` `CT-value`. The reproduced cells are I31:I44, the rows numbered 29–42 in column A. `objective_parameters.csv` in this repository is a transcription of the whole sheet (rows 3–44, all 36 columns; the SNR and CNR columns of the VMI groups are Excel formulas, transcribed as the values Excel stored), so you can check it against the original.
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/BMC-Medical-Imaging-2026-PMC13825731-10.1186--s12880-026-02746-w-spectral-ct-vessel-values.git
   cd BMC-Medical-Imaging-2026-PMC13825731-10.1186--s12880-026-02746-w-spectral-ct-vessel-values
   ```
3. **Install.** You need Python 3. The replay uses NumPy's legacy `RandomState` (`np.random.seed`), whose stream has not changed between NumPy versions.
   ```
   pip install -r requirements.txt
   ```
4. **Run the replay.**
   ```
   python replay.py
   ```
   It prints:
   ```
   Sheet 'Objective parameters', column 40keV CT-value, patients 29-42 (cells I31:I44)
   np.random.seed(123); normal draws 46-59, standardised
   new values = 1316.0514285714287 + 310.3840282929966 * standardised draw
   all 42 patients: mean 1316.060000, SD 310.390000 (Table 5: 1316.06 +/- 310.39)
   largest |published - generated|: 4.77e-12
   14 of 14 published cells reproduced (equal at the workbook's 15 significant digits)
   ```
   Success is the last line `14 of 14 ...` and exit status 0. The script also writes `compare.csv`, with the published value, the generated value and their difference for every cell.
5. **Check it by hand, without this repository's code.** Paste into a Python session with NumPy:
   ```python
   import numpy as np
   np.random.seed(123)
   z = np.random.normal(size=60)[46:]          # normal draws 46-59
   u = (z - z.mean()) / z.std()                 # standardised
   for v in 1316.0514285714287 + 310.3840282929966 * u[:5]:
       print(f'{v:.15g}')
   ```
   It prints `1755.29455575692`, `1215.46139101109`, `1369.77193082924`, `1713.23540773958` and `749.931871218806`, which are cells I31, I32, I33, I34 and I35 (patients 29–33) of sheet `Objective parameters`. The two constants are the mean and spread worked out in `replay.py` from Table 5 and patients 1–28.

## Dataset

Supplementary Material 2 has three sheets: `stenosis` (stenosis per patient by CAG and by each image group), `Subjective scores` and `Objective parameters`. The last holds, for each of the 42 patients and each of seven image groups (conventional 120 kVp, and virtual monoenergetic images at 40, 70, 100, 130, 160 and 190 keV), the fat CT value (`CT-fat`), image noise (`SD`), vascular CT value (`CT-value`), `SNR` and `CNR`.

What the paper says these values are:

- Methods: "At the proximal normal vessel segment 10 mm from the plaque (avoiding lesions), ROI (3 mm²) was placed in the vascular lumen and anterior chest wall fat at the same level, with consistent size, shape, and position across all series" and "Image noise was defined as the standard deviation (SD) of ROI CT values".
- Abstract, Methods: "42 patients with clinical suspicion of coronary atherosclerosis who were underwent coronary CT angiography (CCTA) using dual-layer spectral CT and completed invasive coronary angiography (CAG) within four weeks were prospectively included."
- Results: "Finally, 42 patients were included".
- Table 5 caption: "Objective image quality parameters ( n = 42, x̄±s)".
- Statistical analysis: "Data were analyzed using IBM SPSS 23.0."
- Data availability: "All data generated or analysed during this study are included in this published article and its supplementary information files."

The article's only use of "simulate" is about the imaging technique ("VMIs simulate monochromatic X-ray beams across 40 ~ 200 keV", Discussion). We found no statement that any values were simulated, generated or imputed.

## Finding

```python
import numpy as np

# The 40 keV vascular CT values of patients 1-28, as printed in the sheet (cells I3:I30)
patients_1_to_28 = np.array([1267.4, 1075.9, 1324.2, 1891.9, 1704.1, 1651.3, 1223.3,
                             1064.4, 1723.8, 1662.5, 1197.4, 1309.1, 1065.2, 1330.6,
                             1320.1, 1128, 1173.3, 1013.8, 1016.9, 1292.5, 1362.1,
                             1137.4, 1061.6, 1255.8, 1073.5, 693.1, 1972.1, 1858.5])

# Table 5, "VMI-40 keV", "CT Value": 1316.06 +/- 310.39 for n = 42
target_mean = 1316.06
target_sd = 310.39
n_all = 42
n_new = 14

# Draws 0-45 of the stream: not found in any published cell
np.random.seed(123)
np.random.normal(size=46)

# Draws 46-59: one per new patient (patients 29-42), standardised to mean 0 and SD 1
z = np.random.normal(size=n_new)
u = (z - z.mean()) / z.std()

# Mean of the new values that makes the 42-patient mean equal target_mean
new_mean = (n_all * target_mean - patients_1_to_28.sum()) / n_new

# Spread of the new values that makes the 42-patient SD (n - 1) equal target_sd
ss_old = ((patients_1_to_28 - target_mean) ** 2).sum()
ss_new = (n_all - 1) * target_sd ** 2 - ss_old
new_sd = np.sqrt((ss_new - n_new * (new_mean - target_mean) ** 2) / n_new)

# The 40 keV CT values of patients 29-42 (cells I31:I44)
patients_29_to_42 = new_mean + new_sd * u

for patient, value in zip(range(29, 43), patients_29_to_42):
    print(patient, f"{value:.15g}")
```

- **What is reproduced:** the 14 cells I31:I44 (`40keV` `CT-value`, patients 29–42), every one equal to the generated value written to 15 significant digits; the largest difference is 4.77e-12 HU.
- **Distribution:** 14 standard normal draws, standardised, then placed at mean 1316.05 HU and spread 310.38 HU (population SD of the 14). Any `np.random.normal(loc, scale)` call gives the same result after standardising, so the original `loc` and `scale` cannot be recovered.
- **Stream positions:** draws 46–59 of the normal stream after `np.random.seed(123)`. Draws 0–45 are not found in any published cell.
- **The targets:** the mean and SD that the 14 values are scaled to hit are the two figures in Table 5's "VMI-40 keV" "CT Value" cell, and the 28 unrounded patients 1–28 are left as they are. The fit between the two summaries is exact: the 42-patient column gives 1316.06 and 310.39 to 6 decimals (`replay.py`).
- **The kit's constants.** The replay kit ("Generator details" below) uses the rounded straight-line form `1102.85267215 + 272.71833983 * z` of the same draws. Its values agree with the cells to within 1.4e-8 HU, inside the kit's tolerance but not at all 15 stored digits; `replay.py` uses the exact rescaling above, which agrees at all 15.
- **Not disclosed:** the paper does not say any values in the sheet were simulated or generated.

Running and checking it: see "How to reproduce".

## Published vs generated values

<table>
<tr><th rowspan="2">patient</th><th rowspan="2">cell</th><th colspan="3">40keV CT-value</th></tr>
<tr><th>published</th><th>generated (15 digits)</th><th>diff</th></tr>
<tr><td>29</td><td>I31</td><td>1755.29455575692</td><td>1755.29455575692</td><td>4.77e-12</td></tr>
<tr><td>30</td><td>I32</td><td>1215.46139101109</td><td>1215.46139101109</td><td>1.36e-12</td></tr>
<tr><td>31</td><td>I33</td><td>1369.77193082924</td><td>1369.77193082924</td><td>-2.27e-12</td></tr>
<tr><td>32</td><td>I34</td><td>1713.23540773958</td><td>1713.23540773958</td><td>-3.87e-12</td></tr>
<tr><td>33</td><td>I35</td><td>749.931871218806</td><td>749.931871218806</td><td>4.55e-13</td></tr>
<tr><td>34</td><td>I36</td><td>819.556076028588</td><td>819.556076028588</td><td>0</td></tr>
<tr><td>35</td><td>I37</td><td>1578.39497533781</td><td>1578.39497533781</td><td>-6.82e-13</td></tr>
<tr><td>36</td><td>I38</td><td>885.206327916424</td><td>885.206327916424</td><td>0</td></tr>
<tr><td>37</td><td>I39</td><td>1110.94783344375</td><td>1110.94783344375</td><td>0</td></tr>
<tr><td>38</td><td>I40</td><td>1394.47474809362</td><td>1394.47474809362</td><td>3.41e-12</td></tr>
<tr><td>39</td><td>I41</td><td>1345.76464046728</td><td>1345.76464046728</td><td>-6.82e-13</td></tr>
<tr><td>40</td><td>I42</td><td>1581.44231830155</td><td>1581.44231830155</td><td>3.41e-12</td></tr>
<tr><td>41</td><td>I43</td><td>1510.74225818833</td><td>1510.74225818833</td><td>2.27e-12</td></tr>
<tr><td>42</td><td>I44</td><td>1394.49566566702</td><td>1394.49566566702</td><td>-1.59e-12</td></tr>
</table>

Full-precision generated values are in `compare.csv`.

## Supporting observations

From `python checks.py`:

1. **Stored precision.** In the 18 measured VMI columns (CT-fat, SD and CT value at six energies), none of the 504 cells of patients 1–28 has more than 2 decimals (most have one); all 252 cells of patients 29–42 do (up to 14). The conventional-image columns have at most one decimal for all 42 patients.
2. **Fat CT values at 40 keV.** Patients 1–28 have −208.8 to −145.4 HU (all 28 negative). Patients 29–42 have +200.0000003546 to +246.4218261104 HU (all 14 positive), and two of them (patients 38 and 42) are 200.000000354645 and 200.000000415249. At every other energy all 42 patients have negative fat values.
3. **Table 5 recomputed.** Over all 42 patients, the sheet matches 19 of Table 5's 28 mean ± SD pairs at 2 decimals; patients 1–28 alone match 21. For 70, 100, 130 and 160 keV, all four 42-patient means and SDs (SD, CT value, SNR, CNR) lie within 1.3e-7 of the printed Table 5 figures, which are rounded to 2 decimals; 40 keV CT value is also exact. For conventional images, the 42-patient values do not match Table 5 (CT value 407.20 ± 69.95 against 407.59 ± 86.18), while patients 1–28 do for SD, CT value and SNR (407.589 ± 86.175). No subset matches Table 5's Conv CNR (46.01 ± 20.29; patients 1–28 give 42.724 ± 10.081) or 40 keV SNR and CNR.
4. **ANOVA F.** Table 5's F values for SD and CT value, 27.492 and 312.435, equal the one-way ANOVA F over the seven groups for patients 1–28 (27.492, 312.435). All 42 patients give 33.455 and 479.105. For SNR and CNR, neither subset gives Table 5's F (105.181, 87.706).
5. **Conventional images, patients 29–42.** These cells are stored to one decimal, but their spread is much smaller than in patients 1–28: CT value SD 2.229 against 86.175, image noise SD 0.491 against 1.921, CT-fat SD 3.416 against 9.372.
6. **Later blocks of the same stream.** The 70, 100 and 130 keV CT value and CT-fat columns of patients 29–42 each follow a block of 14 consecutive normal draws of the seed-123 stream: CT value at draws 88, 132 and 178, CT-fat at draws 102, 146 and 192 (block starts), with Pearson r from 0.999837 to 0.999999. The best other block start (0–545) reaches |r| 0.813 at most. The straight-line fits leave residuals of 0.14–0.43 HU, so these cells are **not** reproduced. The 70 and 130 keV SD columns correlate less closely with draws 74 and 164 (r 0.895 and 0.906), the blocks just before each CT value block.
7. **Rounding.** All 14 reproduced cells carry exactly 15 significant digits, the most Excel stores.

## No figure comparison

The objective parameters are summarised only in Table 5; no figure of the article plots them, so there is no figure overlay.

## Not explained

- **Draws 0–45.** Not found in any cell of the sheet. Draws 32–45 and 60–73 would fit the per-energy layout seen at 70–130 keV (SD, CT value, CT-fat), but the 40 keV SD and CT-fat columns of patients 29–42 correlate only weakly with them (r 0.303 and −0.483; observation 6 in `checks.py`).
- **The other 17 full-precision columns of patients 29–42.** At 70–130 keV, the CT value and CT-fat columns follow the seed-123 blocks listed in observation 6 with residuals of 0.14–0.43 HU. Together with SD, these columns give Table 5's means and SDs to within 1.3e-7, including SNR and CNR, which are ratios of the cells. One adjustment fitted to several targets at once (for example a numerical optimisation) would produce this pattern, but we have not reproduced one. These cells are not counted as reproduced.
- **160 and 190 keV, and 40 keV CT-fat and SD.** No block of the seed-123 stream (starts 0–545) correlates with these columns above |r| 0.906 (observation 6). The 160 keV columns still give the four Table 5 means and SDs to within 1.3e-7; the 190 keV columns and the 40 keV SD, SNR and CNR columns do not.
- **The 40 keV fat values near +200 HU** (observation 2) are unexplained; a lower bound of 200 in an adjustment step would produce values like these, but we have not shown this.
- **Conventional-image columns of patients 29–42** (one decimal, narrow spread). Not linked to any generator. A CPU `rngdetect screen` of these columns stopped at its 600-second limit on a shared machine without a result, so they remain unscreened (see Open checks).

## Open checks

- Screen the conventional-image columns of patients 29–42 (CT-fat, SD, CT value, SNR, CNR) to completion.
- Whether Table 5 and the text were computed from 28 or 42 patients: observations 3 and 4 fit 28 for most figures.
- Whether the `stenosis` and `Subjective scores` sheets also differ between patients 1–28 and 29–42; they are stored at two decimals and as integer scores and were not screened beyond the original run.
- Supplementary Material 1 (`12880_2026_2746_MOESM1_ESM.docx`) was not examined.
- No earlier version of this study (thesis, preprint or conference abstract) was searched for.

## Status

- Found with `rngdetect` version 0.6.1 (PMC Open Access supplementary-spreadsheet screen, 2026-12-20).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | 12880_2026_2746_MOESM2_ESM.xlsx [Objective parameters] I31:I44 | `np.random.seed(123)`, then `np.random.normal(1102.85267215, 272.71833983, 60)` | — | 46–59 | 14 of 14 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this document |
| `objective_parameters.csv` | transcription of sheet `Objective parameters` of Supplementary Material 2 (rows 3–44, all columns; `sheet_row` is the Excel row) |
| `replay.py` | regenerates cells I31:I44 with NumPy and compares them with the transcription; writes `compare.csv` |
| `compare.csv` | patient, cell, published, generated, diff for the 14 reproduced cells |
| `checks.py` | precision and sign patterns, Table 5 and its F values recomputed, correlations with later stream blocks |
| `requirements.txt` | `numpy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding). "This work is supported by 1·3·5 project for disciplines of excellence, West China Hospital, Sichuan University(ZYGD23024)."
