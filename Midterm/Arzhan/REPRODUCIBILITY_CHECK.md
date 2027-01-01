# Reproducibility check

Both submitted notebooks were run again in a separate working directory using the original data files and the recorded package versions. All 15 code cells completed without a notebook execution error. The submitted notebooks, original results and frozen partitions remain unchanged.

| Check | HDFS_v1 | UNSW-NB15 |
|---|---|---|
| Source SHA-256 fingerprints | Match | Match |
| Split file SHA-256 and all index arrays | Match | Match |
| Cleaning audit and split counts | Match | Match |
| Leakage check counts | Match | Match |
| Test AP, F1, precision, recall, FPR | Match | Match |
| Test confusion counts, both splits | Match | Match |
| Saved group model and validation threshold | Verified | Verified |
| Test predictions and labels | Verified | Verified |

| Dataset | Group AP | Random AP | Group F1 | Random F1 |
|---|---:|---:|---:|---:|
| HDFS_v1 | 0.986154 | 0.991426 | 0.986595 | 0.987853 |
| UNSW-NB15 | 0.976697 | 0.955570 | 0.934103 | 0.910757 |

The HDFS validation-selected probability threshold changed by at most 0.0000053 on the new run because of small numerical differences. All reported classification metrics and confusion counts matched. Timings can differ between executions and were not required to match exactly.

To check the submitted artifacts, run `python verify_artifacts.py` from this folder. The original HDFS notebook saves the fitted model and test arrays; the helper can also recreate its prediction CSV when it is missing. The helper was tested against both the submitted artifacts and the fresh notebook run.

The 14 screenshots were verified against the original Windows captures. Each is an exact rectangular crop; no pixels inside the retained area were changed.

The Group split is the shared evaluation partition for subsequent models. The UNSW group split prevents repeated endpoint *pairs*, not all shared hosts or projected feature overlap. The HDFS experiment uses system anomaly labels, not confirmed incidents. Do not change the splits or interpret the random-versus-group score difference as a causal estimate of leakage.
