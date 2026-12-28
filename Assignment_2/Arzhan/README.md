# Part 1 — Phishing URLs

Student: Arzhan Akhayev (CS-2427)

## Tasks

- 1.1: PhiUSIIL data exploration and shortcut analysis
- 1.2: Domain split, TF-IDF baseline and URL normalization check
- 1.3: Character-level CNN, validation threshold, test metrics and error analysis
- 1.4: Red team on fictional URL strings

## Local setup

Download the PhiUSIIL CSV from [UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/967/phiusiil+phishing+url+dataset) into `data/PhiUSIIL_Phishing_URL_Dataset.csv`. Do not visit dataset URLs. Run `part1_phishing.ipynb` from this directory using the packages in `requirements_part1.txt` and a compatible PyTorch installation. The original notebook and model artifacts are to be uploaded from Arzhan's local completed run.

## Handover artifacts

- `results/cnn.pt`: saved CNN state_dict, vocabulary, maximum length and selected validation threshold
- `results/tfidf_baseline.joblib`: TF-IDF vectorizer, logistic regression and threshold
- `results/thresholds.json`: thresholds for both models
- `results/test_metrics.csv`, `results/training_history.csv`, `results/error_analysis.csv`
- `part1_redteam_v2.ipynb`: second red-team attempt with the saved CNN (no dataset needed)
- `redteam_urls.csv`, `results/redteam_scored.csv`: second attempt, 10 of 10 fooled the CNN
- `redteam_urls_attempt1.csv`, `results/redteam_scored_attempt1.csv`: first attempt, the one shown in `part1_phishing.ipynb`
- `part1_report.md`: report text of Part 1
- `results/split_manifest.csv`: original row indices and split names

CNN receives raw URL characters (75 positions; PAD=0, UNK=1); the model uses embedding dimension 32, 128 Conv1d filters of size 5, ReLU, global max pooling, dropout 0.3 and a linear output. Use sigmoid scores and the saved validation threshold. Label 1 means phishing. The final linear layer is named `fc` in the saved weights.

## Screenshots

See [screenshots](screenshots/) for the original VS Code execution evidence, organized by task. Some long cells are partially visible in screenshots; the executed notebook preserves their full code.

## AI disclosure

ChatGPT provided step-by-step coding guidance, explanations and draft synthetic Red Team examples. Arzhan ran the notebook locally, captured the outputs and adjusted the example strings. The first-attempt scores come from the local run; zero successful evasions and five false alarms were observed with the reserved .invalid test domains.
