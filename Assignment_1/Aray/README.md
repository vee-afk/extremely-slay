# Assignment 1 — Tasks 1 and 2 (Data Audit, Cleaning and Leakage-Free Splits)

Part of Aray Nurdillayeva ([nurdillayevaaray](https://github.com/nurdillayevaaray)).

## Files

| File | What it is |
|---|---|
| `Task1_Data_Audit.ipynb` | Task 1: loads the 8 CSV files and audits them (no fixing) |
| `Task2_Cleaning_Splits.ipynb` | Task 2: drops columns, repairs values, deduplicates, splits 70/15/15, fits preprocessing on train, checks overlap, saves manifest |
| `a1_common.py` | Shared code for both notebooks (loading, hashing, seed, paths) |
| `ANSWERS_Task1_Task2.md` | Answers to the questions of Task 1 and Task 2 |
| `results/task1/` | Audit results: audit table, label distribution per day (csv + figure), duplicates, NaN/Inf/negative per column, issues per day and per label |
| `results/task2/` | Split results: dedup steps, rows per label before/after, split sizes and label counts, overlap check, `split_manifest.csv.gz`, fitted `preprocess.joblib`, `feature_names.csv`, `split_info.json` |
| `artifacts/` | `train.npz`, `val.npz`, `test.npz` for Tasks 3–6 (**not in git**, created by Task 2). Alina and Arzhan load them from `../Aray/artifacts/` |

## Data path

The dataset is **not** in the repository. Download `MachineLearningCSV.zip` and `MachineLearningCSV.md5`
from the official CIC-IDS2017 page and put them here:

```
Assignment_1/Aray/data/MachineLearningCSV.zip
Assignment_1/Aray/data/MachineLearningCSV.md5
Assignment_1/Aray/data/MachineLearningCSV/MachineLearningCVE/*.pcap_ISCX.csv   (unpacked, 8 files)
```

Task 1 checks the MD5 of the zip automatically.

## Run order and commands

Run from the `Assignment_1/Aray` folder, in this order (Task 2 creates the files used by Tasks 3–6):

```
pip install pandas numpy scikit-learn matplotlib joblib torch jupyter nbconvert
cd Assignment_1/Aray
jupyter nbconvert --to notebook --execute --inplace Task1_Data_Audit.ipynb
jupyter nbconvert --to notebook --execute --inplace Task2_Cleaning_Splits.ipynb
```

Or open them in Jupyter / VS Code and use *Run All*.

Load the prepared data in later tasks:

```python
d = np.load("artifacts/train.npz")   # X, y, label, day, row_id
```

## Seeds

`SEED = 42` (in `a1_common.py`) for `random`, NumPy and every scikit-learn `random_state`.
`SAMPLE_FRAC = 1.0`, so the full dataset is used (2,830,743 rows).

## Versions

Python 3.10.11, pandas 2.3.3, numpy 2.2.6, scikit-learn 1.7.2, matplotlib 3.10.9, joblib 1.6.0, torch 2.12.0+cpu.

## Hardware and run time

Laptop, Intel Core i5-1235U, 8 GB RAM, CPU only, Windows 11.

| Notebook | Time |
|---|---|
| Task 1 | about 1.5 min |
| Task 2 | about 4 min |

The full data needs about 1 GB RAM as float32. If the computer has less memory, set `SAMPLE_FRAC` in
`a1_common.py` lower (for example 0.3) and write it in the report.

## Main results

| | Value |
|---|---|
| Raw rows / features | 2,830,743 / 78 |
| Exact duplicate rows | 331,200 (11.7%) |
| BENIGN vs attack conflicts | 719 vectors, 7,144 rows |
| Rows after cleaning and dedup | 2,199,160 |
| Train / val / test | 1,539,412 / 329,874 / 329,874 |
| Features for models | 64 |
| Overlap train&val / train&test / val&test | 0 / 0 / 0 |
