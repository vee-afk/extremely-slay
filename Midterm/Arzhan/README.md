# Midterm - Arzhan Akhayev (CS-2427)

**Explainable Deep Learning for Cyber Threat Detection** - Step 2 (data and splits) and Step 5 (leakage audit).

Both independent dataset experiments have been executed and their outputs checked. UNSW-NB15 is the primary intrusion-detection experiment; HDFS_v1 is supplementary log-anomaly detection. This is Arzhan's contribution, not the complete team submission.

## Reproduce

Use Python 3.10 and `pip install -r requirements.txt`. Open the notebooks from this directory.

- UNSW-NB15: obtain the original four raw flow CSVs and feature definition CSV from the [dataset](https://doi.org/10.26190/5d7ac5b1e8485) or [mirror](https://www.kaggle.com/datasets/mrwellsdavid/unsw-nb15). Set `UNSW_ARCHIVE` to the downloaded archive path, or put the archive at `data/unsw/archive.zip`. Run `step2_step5_unsw.ipynb`. The notebook profiles the entire raw source and models a fixed 400,000-row cohort before cleaning (353,444 retained).
- HDFS_v1: download `HDFS_v1.zip` from [Loghub](https://zenodo.org/records/8196385), extract it and set `HDFS_DATA_DIR` to the extracted preprocessed folder, or use `data/hdfs/preprocessed`. Run `step2_step5_hdfs.ipynb`. All 575,061 labelled blocks are used.

Run `python verify_artifacts.py` from this folder after cloning the repository or extracting the ZIP to check the frozen partitions, validation thresholds, saved group models and test predictions against the results tables. If running the notebooks from scratch, use `python verify_artifacts.py --recreate-hdfs` to recreate the supplementary HDFS prediction CSV if it is missing. This does not change the splits, models or reported metrics.

Source fingerprints, software versions, seeds, feature contract and split hashes are in `artifacts/*/manifest.json`. Do not change the group partitions for later team work. Each notebook also has a standalone HTML export with the stored executed outputs.

## Results (Logistic Regression leakage audit)

| Dataset | Group AP | Random AP | Group F1 | Random F1 |
|---|---:|---:|---:|---:|
| UNSW-NB15 | 0.976697 | 0.955570 | 0.934103 | 0.910757 |
| HDFS_v1 | 0.986154 | 0.991426 | 0.986595 | 0.987853 |

PR-AUC means average precision (AP). Thresholds were selected on validation, never on test. Neither dataset's difference is a causal estimate of leakage because the test examples differ between protocols. The primary benchmark is the group split.

## Files and handoff

- `step2_step5_unsw.ipynb`, `step2_step5_hdfs.ipynb`: executed notebooks.
- `*_report_section.md`: report sections for Step 2 and Step 5.
- `TEAM_HANDOFF.md`: model-ready data interface and instructions.
- `REPRODUCIBILITY_CHECK.md`: independent rerun checks and matched metrics.
- `results/`: data profiling, class counts, cleaning, split counts, overlap checks, metrics, plots and group test predictions.
- `artifacts/`: model-ready matrices, labels, saved split indices, fitted Logistic Regression models and manifests for both datasets. These files are also in GitHub, so the team can start Step 3 and Step 6 without rerunning Step 2.
- `screenshots/`: 14 genuine Windows screenshots from the executed notebooks in VS Code, cropped to the relevant content. See the [evidence index](screenshots/README.md).

HDFS system-anomaly labels are not verified cyberattack labels. The derived HDFS artifacts are provided for research and academic work subject to the Loghub source terms: credit the [Loghub repository](https://github.com/logpai/loghub) and cite the Loghub paper by Zhu et al. (ISSRE 2023) and Xu et al. (SOSP 2009). The source license notice is available on the [Loghub data record](https://zenodo.org/records/8196385). Preserve this attribution when sharing the artifacts. UNSW-NB15 is used for academic research, with credit to N. Moustafa and J. Slay and the [original dataset](https://doi.org/10.26190/5d7ac5b1e8485). Raw source files, raw IP addresses and timestamps are not included. For Endterm sequence work, obtain the original source data using the links above.
