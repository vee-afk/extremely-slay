# Explainable Deep Learning for Cyber Threat Detection
**Alina Belonossova · CS-2427 · Midterm · Steps 3 and 6**

We tested whether a small multilayer perceptron (MLP) ranked attacks above benign traffic more reliably than logistic regression (LR) on unseen endpoint pairs. We used UNSW-NB15 for intrusion detection and HDFS for a separate analysis of system anomalies. HDFS labels did not establish that attacks had occurred.

## Test results

| Dataset | Model | AP | F1 | Precision | Recall | FPR | Fit (s) | ms / 1,000 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| UNSW | LR | 0.976660 | 0.933975 | 0.880299 | 0.994621 | 0.011235 | 2.489578 | 0.034604 |
| UNSW | MLP | 0.991007 | 0.942313 | 0.923096 | 0.962346 | 0.006660 | 3.499179 | 0.225945 |
| HDFS | LR | 0.986155 | 0.986595 | 0.978723 | 0.994595 | 0.000300 | 1.112658 | 0.055251 |
| HDFS | MLP | 0.999878 | 0.993544 | 0.999316 | 0.987838 | 0.000009 | 2.966649 | 0.140991 |

We chose the MLP by validation AP on both datasets. On UNSW-NB15, it reduced false alarms by 215 but missed 126 more attacks than LR. On HDFS, it reduced false alarms from 32 to one but missed ten more anomalies. These differences motivated a closer comparison of recall at fixed false-alarm rates.

![Precision and recall on the test partitions](results/PR.png)

## Error analysis

We reviewed 20 UNSW flows and 15 HDFS blocks. We used a training background of 32 examples for SHAP. The category tables covered all errors, while the feature rankings described the reviewed cases.

![Feature contributions for reviewed errors](results/SHAP.png)

## Experiment records

[The notebook](Alina_Midterm.ipynb) used the frozen Step 2 files from the included `data/unsw/` and `data/hdfs/` directories. The recorded run used Python 3.12, SHAP 0.54.1 and seed 42. The LR refit differed from the Step 5 reference on one UNSW prediction and matched every HDFS decision. [The metrics table](results/metrics.csv) included the thresholds and confusion counts for this run.

## Data sources

- [UNSW-NB15](https://doi.org/10.26190/5d7ac5b1e8485)
- [Loghub HDFS v1](https://zenodo.org/records/8196385)
