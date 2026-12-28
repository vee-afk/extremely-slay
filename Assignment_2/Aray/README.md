# Part 3: Handover

Aray Nurdillayeva ([nurdillayevaaray](https://github.com/nurdillayevaaray)). Prediction tool, forecast and CISO brief.

## Files

| File | What it is |
|---|---|
| `predict.py` | Scores a CSV with a column `url` (CNN) or `events` (GRU); adds `score` and `alert` |
| `part3_handover.ipynb` | Executed notebook: tool runs, format probe, forecast, CISO brief, Part 3 question |
| `log_sample.csv` | 20 random test blocks from Part 2 (seed 42) |
| `explained_blocks.csv` | The three anomalies explained in step 2.4 |
| `probe_urls.csv` | 7 domains in 5 URL forms, to see what the CNN reacts to (text only, never opened) |
| `results/` | Scored files and forecast tables |
| `screenshots/` | Screenshots for Appendix A, captions in `CAPTIONS.md` |

## How to run

No dataset is needed. The tool loads the models and validation thresholds from the other two folders, so keep the folder structure:

```
Assignment_2/Arzhan/results/cnn.pt
Assignment_2/Alina/Models/log_gru.pt
Assignment_2/Alina/Models/log_config.json
```

```
cd Assignment_2/Aray
pip install -r ../requirements.txt
python predict.py ../Arzhan/redteam_urls.csv results/redteam_scored.csv
python predict.py log_sample.csv results/log_sample_scored.csv
jupyter nbconvert --to notebook --execute --inplace part3_handover.ipynb
```

Input for the live test: a CSV with the header `url`, or with the header `events` and rows like `E5 E22 E5 E11 E9`.

## Versions

Python 3.10.11, packages in `../requirements.txt`, CPU only, Windows 11. The notebook runs in under a minute.
