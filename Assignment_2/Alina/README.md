# DLC Assignment 2 — Part 2: HDFS Logs

## Overview
We built and evaluated two models for detecting anomalies in HDFS log sequences: Logistic Regression and GRU.

## Data Preparation
- Sample size: 150,000 blocks
- Normal blocks: 145,608
- Anomalous blocks: 4,392
- Training: 105,000
- Validation: 22,500
- Test: 22,500
- Event types: 29
- Random seed: 42

## Models

### Logistic Regression
We trained a baseline using event counts and balanced class weights.

### GRU
We trained a GRU with 16-dimensional embeddings and 64 hidden units. We used packed sequences, weighted loss and early stopping.

The best validation AP was 0.9876 at epoch 8.

## Test Results

| Model | Test AP | Unseen AP | F1 | FPR |
|---|---:|---:|---:|---:|
| Logistic Regression | 0.9508 | 0.8901 | 0.9791 | 0.0012 |
| GRU | 0.9910 | 0.9683 | 0.9815 | 0.0001 |

## Order Test
After shuffling events, GRU AP decreased from 0.9910 to 0.0655. This showed that the model was sensitive to event order.

## Block Analysis
We examined two detected anomalies and one missed anomaly. The missed block scored 0.8645, below the GRU threshold of 0.9395.

## Project Files
- `part2_logs.ipynb` — executed notebook
- `models/` — trained models and configuration
- `screenshots/` — notebook images with captions
- `predict_logs.py` — prediction script
- `sample_test_blocks.csv` — 20 test blocks
- `log_test_metrics.csv` — test results
- `part2_report.md` — report section
- `requirements.txt` — dependencies

## Conclusion
GRU achieved higher AP and a lower false positive rate than the baseline.

## AI Disclosure
AI helped with the distribution and explanation of tasks among the participants.
