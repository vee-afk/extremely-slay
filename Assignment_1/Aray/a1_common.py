"""Shared helpers for Task 1 (audit) and Task 2 (cleaning and splits).

Both notebooks load the raw CSV files the same way, so the loading code lives here.
"""
import gc
import hashlib
from pathlib import Path

import numpy as np
import pandas as pd

SEED = 42
DATA_DIR = Path("data")
RESULTS_DIR = Path("results")
ARTIFACTS_DIR = Path("artifacts")   # big arrays for Tasks 3-6, not in git

# 1.0 = full data. With less than 8 GB of RAM use e.g. 0.3 and say it in the report.
SAMPLE_FRAC = 1.0

FILES = {
    "Monday-WorkingHours": "Mon",
    "Tuesday-WorkingHours": "Tue",
    "Wednesday-workingHours": "Wed",
    "Thursday-WorkingHours-Morning-WebAttacks": "Thu AM",
    "Thursday-WorkingHours-Afternoon-Infilteration": "Thu PM",
    "Friday-WorkingHours-Morning": "Fri AM",
    "Friday-WorkingHours-Afternoon-PortScan": "Fri PM PortScan",
    "Friday-WorkingHours-Afternoon-DDos": "Fri PM DDoS",
}
DAYS = list(FILES.values())


def md5(path, chunk=1 << 20):
    h = hashlib.md5()
    with open(path, "rb") as f:
        while block := f.read(chunk):
            h.update(block)
    return h.hexdigest()


def load_file(stem, day):
    matches = list(DATA_DIR.rglob(f"{stem}.pcap_ISCX.csv"))
    assert len(matches) == 1, f"expected one file for {stem}, found {matches}"
    header = pd.read_csv(matches[0], nrows=0).columns
    dtypes = {c: "float32" for c in header if c.strip() != "Label"}
    # errors="replace" turns any undecodable byte into U+FFFD, so it can be counted later
    part = pd.read_csv(matches[0], dtype=dtypes, encoding="utf-8", encoding_errors="replace")
    part.columns = part.columns.str.strip()
    part["day"] = day
    if SAMPLE_FRAC < 1:   # thin out only big classes, keep every rare attack row
        big = part.groupby("Label")["Label"].transform("size") > 1000
        keep = part[big].sample(frac=SAMPLE_FRAC, random_state=SEED).index
        part = part.loc[part.index.isin(keep) | ~big]
    return part


def load_raw():
    """All eight files, stripped column names, float32 features, a `day` column."""
    df = pd.concat([load_file(s, d) for s, d in FILES.items()], ignore_index=True)
    assert df["Label"].notna().all(), "rows without a label found"
    df["Label"] = df["Label"].astype("category")
    df["day"] = pd.Categorical(df["day"], categories=DAYS, ordered=True)
    features = [c for c in df.columns if c not in ("Label", "day")]
    df[features] = df[features] + 0.0     # -0.0 becomes 0.0, so equal values get equal hashes
    gc.collect()
    return df, features


def hash_rows(X):
    return pd.util.hash_pandas_object(X, index=False).to_numpy()


def find_identical(frame, cols):
    """Return {copy: original}. The first column of each group is the original."""
    seen, copies = {}, {}
    for c in cols:
        v = frame[c].to_numpy()
        key = hashlib.md5(np.ascontiguousarray(v).tobytes()).hexdigest()
        if key in seen and np.array_equal(v, frame[seen[key]].to_numpy(), equal_nan=True):
            copies[c] = seen[key]
        else:
            seen.setdefault(key, c)
    return copies


def constant_columns(frame, cols):
    return [c for c in cols if frame[c].nunique(dropna=False) == 1]


def fix_label(s):
    return s.replace("\ufffd", "-").replace("\u2013", "-").replace("\x96", "-")
