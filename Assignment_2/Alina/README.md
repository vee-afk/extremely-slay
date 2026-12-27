# DLC Assignment 2 — Part 2: HDFS logs

This folder contains the executed log analysis notebook, trained GRU, count baseline, configuration and test results.

## Run
Use Python 3.11. Create a virtual environment and install the pinned requirements.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Download HDFS_v1.zip from https://zenodo.org/records/8196385 . Extract Event_traces.csv, anomaly_label.csv and HDFS.log_templates.csv into data/preprocessed/. Run `jupyter notebook`, open part2_logs.ipynb and run the cells in order. The notebook writes models/ and result CSV files in this directory. Training uses seed 42, with a stratified 150,000-block sample and a 70/15/15 split. The GRU checkpoint is a state_dict. Its vocabulary, maximum sequence length and threshold are in models/log_config.json.

## Handover
Use predict_logs.py to score an events CSV with the saved GRU.

```bash
python predict_logs.py sample_test_blocks.csv scored_logs.csv
```

The combined predict.py can import load_log_model and score_log_events from predict_logs.py. The default model directory is models/ alongside this file. The input events column contains IDs separated by spaces or commas.

## Data and disclosure
Source: Loghub, https://github.com/logpai/loghub . Cite the Loghub paper in the combined report. The full datasets are excluded from this folder. AI assistance was used for code preparation and guidance with instructor permission. Include actual contributions and commit hashes in the combined report Appendix B.
