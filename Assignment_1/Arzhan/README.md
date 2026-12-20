# Assignment 1 — Arzhan Akhayev (CS-2427)

Tasks 4 and 5: MLP intrusion detector and evaluation.

## Run
1. Run Aray's Tasks 1 and 2 to produce the train, validation and test NPZ files in `Assignment_1/Aray/artifacts/`.
2. Open a terminal in `Assignment_1/Arzhan`. Use Python 3.10+ and install `requirements.txt`; select the appropriate PyTorch build for the machine.
3. Open `DLC_A1_Tasks_4_5.ipynb` in VS Code or Jupyter, then run the cells in order. The notebook contains the saved outputs from the original run. The original local paths were changed to relative paths for this repository; the experiments were not rerun after that change.

The model has 64 input features, two hidden layers (128 and 64 neurons), ReLU, dropout 0.2 and one output. Seeds: 42, 123, 2026. The best seed was 123. The total training time was about 35 minutes on the RTX 3050 Ti laptop GPU.

Test PR-AUC: 0.999609. F1: 0.993761. Precision: 0.995759. Recall: 0.991770. FPR: 0.000762. Validation threshold: 0.886903.

## Files
- `results/`: original metrics, per-attack recall, errors, plots and three small trained state_dict checkpoints.
- `screenshots/`: original screenshots of the completed notebook.
- `requirements.txt`: recorded core package versions.

The raw dataset and prepared NPZ files are not included. The shared data preparation has a documented limitation: after preprocessing, some model-input vectors overlap between splits.
AI assistance: ChatGPT helped with code guidance, repository-relative paths and organizing the results. No new training was done for this upload.
