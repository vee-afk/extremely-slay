# Alina and Aray - Midterm handoff

## Start here

From GitHub, clone the repository (or use Code > Download ZIP), then open `Midterm/Arzhan`. All matrices, labels, saved split indices, trained Logistic Regression models and group test predictions needed for the Midterm are present. Install dependencies with `pip install -r requirements.txt` and run `python verify_artifacts.py` to check the handoff.

Alina can start the MLP and baseline error analysis using the files below without downloading the full raw datasets. Aray can use the report sections and result plots. Only the Endterm sequential model work needs the original source archives; their links are in the README.

## One split per dataset

Use the group partitions for Step 3 and Step 6. The random partitions are only Step 5's controlled comparison. Use separate models for the two datasets, not a merged feature matrix. Report AP (average precision), F1, precision, recall and FPR. Select thresholds on validation only; record timing, model configuration and confusion matrix, and evaluate test once for final comparison. The model-specific test scores cannot be directly compared across datasets.

## Primary UNSW-NB15 model

```python
from pathlib import Path
import numpy as np
from scipy.sparse import load_npz
a = Path("artifacts/unsw")
X_train = load_npz(a/"X_train.npz")
X_val = load_npz(a/"X_validation.npz")
X_test = load_npz(a/"X_test.npz")
labels = np.load(a/"group_labels.npz", allow_pickle=False)
y_train, y_val, y_test = [labels[k] for k in ("y_train", "y_validation", "y_test")]
feature_names = labels["feature_names"]
```

The downloaded matrices are CSR sparse arrays with 159 features. They already use training-fitted median imputation, standardization and one-hot encoding. Do not fit a new preprocessor across all rows. Convert only a batch to dense float32 before PyTorch training when needed. For explanations, keep transformed feature names and use only training background samples. The label arrays include record IDs for all three partitions. `results/unsw/group_test_predictions.csv.gz` joins the Logistic Regression predictions by `record_id` and records attack category. Use its group test row of `leakage_comparison.csv` for baseline AP 0.976697.

## Supplementary HDFS_v1 model

```python
import numpy as np
d = np.load("artifacts/hdfs/group_arrays.npz", allow_pickle=False)
X_train, y_train = d["X_train"], d["y_train"]
X_val, y_val = d["X_validation"], d["y_validation"]
X_test, y_test = d["X_test"], d["y_test"]
feature_names = d["feature_names"]
```

These are unscaled raw event-count arrays with 29 features. Fit StandardScaler on train only for any MLP. For Endterm GRU, obtain the same four original preprocessed HDFS CSVs, use exactly the saved split indices in the lexicographically sorted BlockId order and fit the sequence vocabulary on train only. For an appropriate sequential intrusion model on UNSW, retain the fixed endpoint-pair split and reconstruct chronological flows from the same source/record IDs; do not treat unrelated feature columns as time steps. HDFS test Logistic Regression predictions are in `results/hdfs/group_test_predictions.csv.gz`, keyed by sorted_block_index (the stable cleaned BlockId sort order; join via the original sorted table). Baseline group AP 0.986154.

## Error analysis and report

Inspect at least 15 real model errors as required, report false positives and false negatives, note probability, actual class/category, and likely explanation using the features and SHAP. Use the CSVs only for the held-out group test set; do not tune the model from these errors. For a later model improvement, keep the test split frozen and tune on validation.

Aray can integrate the two report sections plus the plots under `results/`. HDFS is evidence for system anomalies, not labelled attacks. UNSW is the primary security experiment. The model and explanation stage is not yet complete.
