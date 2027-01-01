# Midterm — Arzhan Akhayev (Step 2 + Step 5)

## Status

HDFS_v1 supplementary system-log experiment: executed and checked. UNSW-NB15 primary network-traffic experiment is pending data acquisition. This folder is not the complete team submission.

## Reproduce HDFS

Download `HDFS_v1.zip` from https://zenodo.org/records/8196385. Extract it. Set `HDFS_DATA_DIR` to the extracted `preprocessed` folder, or place those four CSVs in `data/hdfs/preprocessed` relative to the notebook. Use Python 3.10, pandas 2.3.3, numpy 2.2.6, scikit-learn 1.7.2, matplotlib, jupyter, nbconvert and joblib. Open `step2_step5_hdfs.ipynb`, restart the kernel and run all cells. The exact data fingerprints and split seed are recorded in `artifacts/hdfs/manifest.json`. The notebook creates the split indices and outputs; do not regenerate with a different seed or change the partition in Endterm.

The official class label comes from `anomaly_label.csv`. The preprocessed outcome fields `Label` and `Type` are not input features. `BlockId` and the ordered trace are not features for the event-count baseline.

## Alina: downstream model contract

`artifacts/hdfs/group_arrays.npz` (included in the private ZIP) contains the main unscaled count arrays: `X_train`, `y_train`, `X_validation`, `y_validation`, `X_test`, `y_test`, and `feature_names`. Use these exact arrays, fit preprocessing on `X_train` only, select the MLP threshold on validation only, then compare test metrics with the group row of `results/hdfs/leakage_comparison.csv`. Class 1 is an anomalous block. PR-AUC is average precision. The random split is an audit, not the main baseline. The grouped split deliberately disallows identical count vectors and identical event sequences crossing partitions. For GRU at Endterm, use the same sorted block IDs and the saved indices, then fit the sequence vocabulary only on train. The saved `split_indices.npz` indices refer to the notebook's cleaned, lexicographically sorted `BlockId` order.

## Files

- Executed notebook and standalone HTML with visible outputs.
- `results/hdfs`: cleaning audit, split class counts, overlap checks, metrics and the genuine generated charts.
- `artifacts/hdfs`: split indices, shared count arrays, trained Logistic Regression pipeline and source manifest (private ZIP only for binaries).

License notice for Loghub data: datasets are freely available for research or academic work provided users/distributors refer to https://github.com/logpai/loghub and cite the Loghub paper where applicable. Include the notice with copies of the data. See also the archive license at https://zenodo.org/records/8196385.

AI-use statement: ChatGPT/Codex assisted with code, design and language; results were verified by execution on the actual HDFS data and assertions. Every team member should review and understand the code before submission.
