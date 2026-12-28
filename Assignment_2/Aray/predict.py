"""Score new URLs or HDFS log blocks with the team's saved models.

    python predict.py input.csv output.csv

The input CSV needs a column `url` or a column `events`. The output has the same
rows plus `score` (0 to 1) and `alert` (1 if score >= validation threshold).
URLs are only read as text, never opened.
"""
import argparse
import json
import re
import sys
from pathlib import Path

import pandas as pd
import torch
from torch import nn
from torch.nn.utils.rnn import pack_padded_sequence

A2 = Path(__file__).resolve().parent.parent
CNN_FILE = A2 / "Arzhan" / "results" / "cnn.pt"
GRU_FILE = A2 / "Alina" / "Models" / "log_gru.pt"
GRU_CONFIG = A2 / "Alina" / "Models" / "log_config.json"


class URLCNN(nn.Module):
    """Same network as in part1_phishing.ipynb."""

    def __init__(self, vocab_size, embedding_dim, filters, kernel_size, dropout):
        super().__init__()
        self.embedding = nn.Embedding(vocab_size, embedding_dim, padding_idx=0)
        self.conv = nn.Conv1d(embedding_dim, filters, kernel_size)
        self.dropout = nn.Dropout(dropout)
        self.fc = nn.Linear(filters, 1)

    def forward(self, x, lengths):                 # lengths are only needed by the GRU
        x = self.embedding(x).transpose(1, 2)      # (batch, embedding_dim, L)
        x = torch.relu(self.conv(x))               # (batch, filters, L - kernel_size + 1)
        x = x.max(dim=2).values                    # global max pooling
        return self.fc(self.dropout(x)).squeeze(1)


class LogGRU(nn.Module):
    """Same network as in part2_logs.ipynb."""

    def __init__(self, vocab_size, embedding_dim, hidden_size):
        super().__init__()
        self.embedding = nn.Embedding(vocab_size, embedding_dim, padding_idx=0)
        self.gru = nn.GRU(embedding_dim, hidden_size, batch_first=True)
        self.fc = nn.Linear(hidden_size, 1)

    def forward(self, x, lengths):
        packed = pack_padded_sequence(self.embedding(x), lengths, batch_first=True,
                                      enforce_sorted=False)
        _, hidden = self.gru(packed)
        return self.fc(hidden[-1]).squeeze(1)


def load_url_model():
    c = torch.load(CNN_FILE, map_location="cpu", weights_only=True)
    model = URLCNN(c["vocab_size"], c["embedding_dim"], c["filters"], c["kernel_size"], c["dropout"])
    model.load_state_dict(c["state_dict"])
    return model.eval(), c["vocab"], c["max_len"], c["threshold"]   # eval() turns dropout off


def load_log_model():
    c = json.loads(GRU_CONFIG.read_text())
    model = LogGRU(len(c["vocab"]) + 2, c["embedding_dim"], c["hidden_size"])
    model.load_state_dict(torch.load(GRU_FILE, map_location="cpu", weights_only=True))
    return model.eval(), c["vocab"], c["max_length"], c["threshold"]


LOADERS = {"url": load_url_model, "events": load_log_model}


def split_input(kind, text):
    """URL -> characters; 'E5 E22' or '[E5,E22]' -> event IDs."""
    return list(text.strip()) if kind == "url" else re.findall(r"E\d+", text)


@torch.no_grad()
def score_texts(kind, texts, batch_size=512):
    """Return a list of scores and the validation threshold."""
    model, vocab, max_len, threshold = LOADERS[kind]()
    scores = []
    for start in range(0, len(texts), batch_size):
        rows, lengths = [], []
        for text in texts[start:start + batch_size]:
            ids = [vocab.get(t, 1) for t in split_input(kind, text)[:max_len]]   # 1 = unknown
            rows.append(ids + [0] * (max_len - len(ids)))                        # 0 = padding
            lengths.append(max(1, len(ids)))            # packing does not accept length 0
        scores += torch.sigmoid(model(torch.tensor(rows), torch.tensor(lengths))).tolist()
    return scores, threshold


def predict_file(src, dst):
    # everything stays text, so the original columns are written back unchanged
    df = pd.read_csv(src, dtype=str, keep_default_na=False, encoding="utf-8-sig")
    kinds = [k for k in LOADERS if k in df.columns]
    if len(kinds) != 1:
        raise ValueError(f"need exactly one column 'url' or 'events', found {list(df.columns)}")
    kind = kinds[0]
    empty = [i + 1 for i, text in enumerate(df[kind]) if not split_input(kind, text)]
    if empty:
        print(f"warning: no {kind} in data rows {empty[:10]}, their scores mean nothing",
              file=sys.stderr)
    df["score"], threshold = score_texts(kind, df[kind].tolist())
    df["alert"] = (df["score"] >= threshold).astype(int)
    Path(dst).parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(dst, index=False, encoding="utf-8")
    print(f"{kind}: {len(df)} rows, threshold {threshold:.4f}, {df['alert'].sum()} alerts -> {dst}")
    return df


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Score URLs or log blocks from a CSV file.")
    parser.add_argument("input", help="CSV with a column url or events")
    parser.add_argument("output", help="CSV to write")
    args = parser.parse_args()
    try:
        predict_file(args.input, args.output)
    except (ValueError, FileNotFoundError) as e:
        sys.exit(f"error: {e}")
