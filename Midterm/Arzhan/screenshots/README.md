# Screenshot evidence - Step 2 and Step 5

These 14 screenshots show the executed notebooks open in VS Code. The images are cropped from original Windows screenshots to keep the relevant output in view. The results and code are unchanged. Open the notebooks or their HTML exports for the full output, including the tables that extend beyond one screen.

## UNSW-NB15 (main dataset)

| Screenshot | What it shows |
|---|---|
| [01 - Notebook](01_UNSW_notebook.png) | Project title, experiment scope, imports and fixed settings. |
| [13 - Source](13_UNSW_source.png) | Four raw CSV files, boundary duplicate checks and class counts for the full source. |
| [12 - Cleaning](12_UNSW_cleaning.png) | Class counts before and after cleaning, removed rows, and the final 353,444-flow cohort with 29 input features. |
| [11 - EDA](11_UNSW_eda.png) | Normal versus attack flows and individual attack categories. |
| [04 - Splits](04_UNSW_split.png) | Group and random train/validation/test partitions, class balance and split fingerprint. |
| [14 - Preprocessing](14_UNSW_preprocessing.png) | Training-only preprocessing, validation threshold selection and the shared Logistic Regression setup. |
| [03 - Leakage checks](03_UNSW_leakage.png) | Record IDs, endpoint-pair overlap, exact projected inputs and near-duplicate candidates across partitions. |
| [02 - Comparison](02_UNSW_metrics.png) | Measured group/random AP, F1, precision, recall, FPR, timing and confusion counts. |

Exact source tables: [file profile](../results/unsw/source_file_profile.csv), [full class counts](../results/unsw/full_class_counts.csv), [boundary checks](../results/unsw/boundary_checks.csv), [cleaning audit](../results/unsw/cleaning_audit.csv), [missing values](../results/unsw/missing_values.csv), [split counts](../results/unsw/split_counts.csv), [leakage checks](../results/unsw/leakage_checks.csv) and [metrics](../results/unsw/leakage_comparison.csv).

## HDFS_v1 (supplementary dataset)

| Screenshot | What it shows |
|---|---|
| [10 - Source](10_HDFS_source.png) | Input fingerprints, table sizes, normal/anomaly labels and dataset description. |
| [09 - Cleaning](09_HDFS_cleaning.png) | Cleaning checks, removal of unsuitable columns and the final 575,061-block dataset with 29 event-count features. |
| [08 - EDA](08_HDFS_eda.png) | Class imbalance, distinct event sequences and count vectors, mean event counts by class. |
| [07 - Splits](07_HDFS_split.png) | Group and random train/validation/test counts, anomaly percentages and split fingerprint. |
| [06 - Leakage checks](06_HDFS_leakage.png) | Block-ID overlap, exact sequence overlap, identical count vectors and near-duplicate candidates. |
| [05 - Comparison](05_HDFS_metrics.png) | Measured group/random AP, F1, precision, recall, FPR, timing and confusion counts. |

Exact source tables: [cleaning audit](../results/hdfs/cleaning_audit.csv), [split counts](../results/hdfs/split_counts.csv), [leakage checks](../results/hdfs/leakage_checks.csv) and [metrics](../results/hdfs/leakage_comparison.csv).

## What this covers

- Step 2: dataset descriptions, data quality and cleaning, exploratory analysis, class balance, train/validation/test splits and preprocessing.
- Step 5: random versus group split, overlap and duplicate checks, controlled Logistic Regression comparison and interpretation.
- For the team: model-ready split artifacts and instructions in [TEAM_HANDOFF.md](../TEAM_HANDOFF.md). The original raw datasets are not republished.
- HDFS identifies system anomalies, not confirmed attacks. UNSW-NB15 is the main intrusion detection experiment. The neural-model training and full SHAP analysis belong to the other team steps.
