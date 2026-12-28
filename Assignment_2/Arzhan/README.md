# Part 1 — Phishing URLs

Student: Arzhan Akhayev (CS-2427)

## Tasks

- 1.1: URL statistics and shortcut analysis
- 1.2: Domain split, TF-IDF baseline and URL normalization
- 1.3: Character CNN, training, test metrics and error analysis
- 1.4: Red Team tests on fictional URL strings

## How to run

1. Download PhiUSIIL from the [UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/967/phiusiil+phishing+url+dataset).
2. Put the CSV at `data/PhiUSIIL_Phishing_URL_Dataset.csv`.
3. Install the libraries listed in `requirements_part1.txt` using a compatible Python and PyTorch environment. The recorded PyTorch build is CUDA-enabled, but the notebook uses CPU.
4. Run `part1_phishing.ipynb` from this folder. It contains the data analysis, model training, test evaluation and both Red Team attempts.

The separate `part1_redteam_v2.ipynb` can also run the second attempt using the saved CNN without the dataset.

Treat all URLs as strings only. Do not open or resolve them.

## Saved files

- `results/cnn.pt`: CNN weights, character vocabulary, maximum length and threshold.
- `results/tfidf_baseline.joblib`: TF-IDF vectorizer, logistic regression and threshold.
- `results/thresholds.json`: validation thresholds.
- `results/test_metrics.csv`, `results/training_history.csv`, `results/error_analysis.csv`: metrics and errors.
- `results/split_manifest.csv`: dataset row indices and split names.
- `redteam_urls_attempt1.csv`, `results/redteam_scored_attempt1.csv`: first attempt, including one legitimate control example.
- `redteam_urls.csv`, `results/redteam_scored.csv`: second attempt.
- `part1_report.md`: Part 1 report and answers.
- `screenshots/`: execution evidence.

The CNN uses 75 character positions, padding index 0, unknown index 1 and the saved validation threshold. Label 1 means phishing. The CNN's sigmoid output is its score.

## Red Team results

| Attempt | Missed fictional phishing examples | False positives |
| --- | ---: | ---: |
| 1 | 0/5 | 5/6 |
| 2 | 5/5 | 5/5 |

The results show that the model depends too much on URL formatting.

## Screenshots

See [screenshots](screenshots/). The original VS Code screenshot from the second attempt is `1.4_05_redteam_second_attempt_local.webp`.

## AI disclosure

ChatGPT provided coding guidance, explanations and draft synthetic Red Team examples. Arzhan ran the notebook locally, captured the outputs and adjusted example strings. Both Red Team attempts were reproduced locally with the saved CNN and its original validation threshold. Include the contributions and AI use in Appendix B of the final team report.
