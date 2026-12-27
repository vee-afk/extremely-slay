"""Load the saved HDFS GRU and score event sequences."""
import argparse
import json
import re
from pathlib import Path

import pandas as pd
import torch
from torch import nn
from torch.nn.utils.rnn import pack_padded_sequence

DEFAULT_MODELS = Path(__file__).resolve().parent / "models"

class LogGRU(nn.Module):
    def __init__(self, vocab_size, embedding_dim=16, hidden_size=64):
        super().__init__()
        self.embedding = nn.Embedding(vocab_size, embedding_dim, padding_idx=0)
        self.gru = nn.GRU(embedding_dim, hidden_size, batch_first=True)
        self.fc = nn.Linear(hidden_size, 1)

    def forward(self, x, lengths):
        packed = pack_padded_sequence(self.embedding(x), lengths.cpu(),
                                      batch_first=True, enforce_sorted=False)
        _, hidden = self.gru(packed)
        return self.fc(hidden[-1]).squeeze(-1)

def load_log_model(model_dir=DEFAULT_MODELS):
    model_dir = Path(model_dir)
    config = json.loads((model_dir / "log_config.json").read_text())
    model = LogGRU(len(config["vocab"]) + 2, config["embedding_dim"], config["hidden_size"])
    model.load_state_dict(torch.load(model_dir / "log_gru.pt", map_location="cpu", weights_only=True))
    model.eval()
    return model, config

def score_log_events(events, model, config):
    ids = [config["vocab"].get(e, 1) for e in re.findall(r"E\d+", str(events))]
    ids = ids[:config["max_length"]]
    if not ids:
        raise ValueError("Expected event IDs such as E5 E22 E11")
    length = len(ids)
    ids += [0] * (config["max_length"] - length)
    with torch.no_grad():
        score = torch.sigmoid(model(torch.tensor([ids]), torch.tensor([length]))).item()
    return score, int(score >= config["threshold"])

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input")
    parser.add_argument("output")
    args = parser.parse_args()
    df = pd.read_csv(args.input)
    if "events" not in df:
        parser.error("CSV must contain an events column")
    model, config = load_log_model()
    predictions = [score_log_events(e, model, config) for e in df["events"]]
    df["score"] = [s for s, _ in predictions]
    df["alert"] = [a for _, a in predictions]
    df.to_csv(args.output, index=False)
    print(df.head().to_string(index=False))

if __name__ == "__main__":
    main()
