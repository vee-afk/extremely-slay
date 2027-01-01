"""Check the frozen group partitions, stored models and reported test metrics."""

import argparse
import hashlib
import json
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from scipy.sparse import load_npz
from sklearn.metrics import (
    average_precision_score, confusion_matrix, f1_score, precision_recall_curve,
    precision_score, recall_score,
)

ROOT = Path(__file__).resolve().parent
PARTS = ("train", "validation", "test")


def verify(dataset, recreate_hdfs=False):
    artifacts = ROOT / "artifacts" / dataset
    results = ROOT / "results" / dataset
    manifest = json.loads((artifacts / "manifest.json").read_text())
    split_file = artifacts / "split_indices.npz"
    assert hashlib.sha256(split_file.read_bytes()).hexdigest() == manifest["split_file_sha256"]
    indices = np.load(split_file, allow_pickle=False)
    counts = pd.read_csv(results / "split_counts.csv")
    total = 575061 if dataset == "hdfs" else manifest["clean_rows"]

    for split in ("group", "random"):
        partitions = [indices[f"{split}_{part}"] for part in PARTS]
        combined = np.concatenate(partitions)
        assert len(combined) == total
        assert np.array_equal(np.sort(combined), np.arange(total))
        for part, ix in zip(PARTS, partitions):
            row = counts[(counts.split == split) & (counts.partition == part)].iloc[0]
            assert len(ix) == row.rows

    # Load only the model artifacts created by our own notebooks.
    fitted = joblib.load(artifacts / "logistic_group.joblib")
    if dataset == "hdfs":
        arrays = np.load(artifacts / "group_arrays.npz", allow_pickle=False)
        raw = [arrays[f"X_{part}"] for part in PARTS]
        assert np.allclose(fitted["scaler"].mean_, raw[0].mean(axis=0, dtype=np.float64))
        patterns = [set(map(tuple, np.unique(x, axis=0))) for x in raw]
        assert not (patterns[0] & patterns[1] or patterns[0] & patterns[2] or patterns[1] & patterns[2])
        inputs = [fitted["scaler"].transform(x) for x in raw]
        key, identity = "sorted_block_index", indices["group_test"]
    else:
        arrays = np.load(artifacts / "group_labels.npz", allow_pickle=False)
        inputs = [load_npz(artifacts / f"X_{part}.npz") for part in PARTS]
        for part in PARTS:
            assert np.array_equal(arrays[f"record_id_{part}"], indices["record_ids"][indices[f"group_{part}"]])
        key, identity = "record_id", arrays["record_id_test"]

    labels = [arrays[f"y_{part}"] for part in PARTS]
    for part, x, y in zip(PARTS, inputs, labels):
        row = counts[(counts.split == "group") & (counts.partition == part)].iloc[0]
        positive = "anomaly" if dataset == "hdfs" else "attack"
        assert x.shape[0] == len(y) == row.rows
        assert int(y.sum()) == row[positive]

    model = fitted["model"]
    p, r, thresholds = precision_recall_curve(labels[1], model.predict_proba(inputs[1])[:, 1])
    validation_f1 = 2 * p[:-1] * r[:-1] / np.maximum(p[:-1] + r[:-1], 1e-12)
    threshold = fitted["threshold"]
    assert np.isclose(threshold, thresholds[np.argmax(validation_f1)])

    pt = model.predict_proba(inputs[2])[:, 1]
    pred = (pt >= threshold).astype(int)
    tn, fp, fn, tp = confusion_matrix(labels[2], pred, labels=[0, 1]).ravel()
    checks = dict(PR_AUC_AP=average_precision_score(labels[2], pt), F1=f1_score(labels[2], pred),
                  precision=precision_score(labels[2], pred), recall=recall_score(labels[2], pred),
                  FPR=fp / (fp + tn), TN=tn, FP=fp, FN=fn, TP=tp)
    reported = pd.read_csv(results / "leakage_comparison.csv").query("split == 'group'").iloc[0]
    for name, value in checks.items():
        assert np.isclose(reported[name], value, rtol=1e-9, atol=1e-10), name

    prediction_file = results / "group_test_predictions.csv.gz"
    if dataset == "hdfs" and recreate_hdfs and not prediction_file.exists():
        pd.DataFrame({key: identity, "y_true": labels[2], "probability": pt,
                      "prediction": pred}).to_csv(prediction_file, index=False, compression="gzip")
    predictions = pd.read_csv(prediction_file)
    assert np.array_equal(predictions[key], identity)
    assert np.array_equal(predictions.y_true, labels[2])
    assert np.array_equal(predictions.prediction, pred)
    assert np.allclose(predictions.probability, pt, rtol=1e-8, atol=1e-10)
    print(f"{dataset}: PASS (split indices, validation threshold, group test predictions and metrics)")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--recreate-hdfs", action="store_true", help="Create the HDFS prediction CSV only if it is missing.")
    args = parser.parse_args()
    verify("hdfs", args.recreate_hdfs)
    verify("unsw")
