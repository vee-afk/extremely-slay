# Assignment 2 — Operation Night Shift

Deep Learning in Cybersecurity | Team extremely-slay

| Student | Part | Folder |
| --- | --- | --- |
| Arzhan | Part 1 — Phishing URLs | [Arzhan](Arzhan/) |
| Alina | Part 2 — HDFS log anomalies | [Alina](Alina/) |
| Aray | Part 3 — Handover, prediction and final report | [Aray](Aray/) |

Label 1 = phishing / anomaly, 0 = legitimate / normal. Seed 42.

## Datasets

Keep the datasets local; do not commit them.

| Dataset | Source | Where to put it |
| --- | --- | --- |
| PhiUSIIL | [UCI, id 967](https://archive.ics.uci.edu/dataset/967/phiusiil+phishing+url+dataset) | `Arzhan/data/PhiUSIIL_Phishing_URL_Dataset.csv` |
| HDFS_v1 | [Loghub](https://github.com/logpai/loghub) | `Alina/data/preprocessed/` with `Event_traces.csv`, `anomaly_label.csv`, `HDFS.log_templates.csv` |

## Run order

Install the packages, then run every notebook from its own folder:

```
cd Assignment_2
pip install -r requirements.txt
```

1. `Arzhan/part1_phishing.ipynb`: trains and evaluates the phishing URL models (needs PhiUSIIL).
2. `Arzhan/part1_redteam_v2.ipynb`: second red-team attempt with the saved CNN.
3. `Alina/part2_logs.ipynb`: trains and evaluates the log anomaly models (needs HDFS_v1).
4. `Aray/part3_handover.ipynb`: runs `predict.py`, forecast and CISO brief.

Steps 2 and 4 work without the datasets, because the trained models are in the repository.

## Prediction tool

```
cd Assignment_2/Aray
python predict.py input.csv output.csv
```

The input needs a column `url` or a column `events` (for example `E5 E22 E5 E11 E9`). The output gets the columns `score` and `alert`.

## Versions

`requirements.txt` lists the versions used for Part 3 (Python 3.10.11, CPU). The versions used for training are in `Arzhan/requirements_part1.txt` and `Alina/requirements.txt`. Alina's count baseline was saved with scikit-learn 1.9.1, so scikit-learn 1.7.2 shows a version warning when loading it; `predict.py` does not use it.

The contributions and the AI disclosure are in Appendix B of the report.
