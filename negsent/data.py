"""Data: download SST-2, build leak-free splits, and generate the contrast set."""
from __future__ import annotations

import csv
import hashlib
import re
import urllib.request
from itertools import product

import pandas as pd

from .settings import PATHS, load_config, write_json
from .text import contains_cue, split_tokens


def download(cfg: dict) -> dict:
    """Fetch the three TSV files at the pinned commit and record their SHA-256 hashes."""
    src = cfg["source"]
    record = {"dataset": "SST-2, Stanford Sentiment Treebank binary sentences (Socher et al., 2013)",
              "copy": "github.com/clairett/pytorch-sentiment-classification, data/SST2",
              "commit": src["commit"], "files": {}}
    for name in src["files"]:
        url = f"{src['repo']}/{src['commit']}/data/SST2/{name}.tsv"
        target = PATHS.raw / f"{name}.tsv"
        urllib.request.urlretrieve(url, target)
        record["files"][name] = {"url": url, "sha256": hashlib.sha256(target.read_bytes()).hexdigest()}
        print(f"downloaded {name}.tsv")
    write_json(record, PATHS.raw / "provenance.json")
    return record


def _canonical(sentence: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"[^\w\s]", "", sentence.lower())).strip()


def _read_tsv(name: str) -> pd.DataFrame:
    df = pd.read_csv(PATHS.raw / f"{name}.tsv", sep="\t", header=None, names=["sentence", "label"],
                     quoting=csv.QUOTE_NONE, dtype={"sentence": str, "label": int})
    df.insert(0, "sid", [f"{name[:2]}{i:05d}" for i in range(len(df))])
    return df


def prepare(cfg: dict) -> dict:
    """Official splits; drop any train/dev sentence that also appears later in the chain
    train -> dev -> test (so test is never touched); flag sentences that contain a cue."""
    cues = set(cfg["negation"]["cues"])
    frames = {name: _read_tsv(name) for name in ("train", "dev", "test")}
    seen = set(frames["test"]["sentence"].map(_canonical))
    removed = {}
    for name in ("dev", "train"):
        df = frames[name]
        dup = df["sentence"].map(_canonical).isin(seen)
        removed[name] = int(dup.sum())
        frames[name] = df[~dup]
        seen |= set(frames[name]["sentence"].map(_canonical))

    stats = {"duplicates_removed": removed}
    for name, df in frames.items():
        df = df.assign(negated=df["sentence"].map(lambda s: contains_cue(s, cues)))
        df.to_csv(PATHS.prepared / f"{name}.csv", index=False)
        stats[name] = {"sentences": len(df), "positive": int(df["label"].sum()), "negated": int(df["negated"].sum())}
    write_json(stats, PATHS.prepared / "stats.json")
    return stats


# Minimal pairs: each pair differs only by "not". Edit these lists to change the set.
TOPICS = ["the acting", "the plot", "the script", "the ending", "the dialogue",
          "the story", "the direction", "the soundtrack", "this movie", "the cast"]
PRAISE = ["good", "funny", "clever", "moving", "entertaining"]
CRITICISM = ["bad", "boring", "dull", "predictable", "tedious"]


def build_contrast_set() -> pd.DataFrame:
    """100 pairs = 200 sentences, e.g. "the plot was boring" (0) / "the plot was not boring" (1).
    No final period: this SST-2 copy has periods removed. A small synthetic diagnostic only."""
    rows = []
    adjectives = [(a, 1) for a in PRAISE] + [(a, 0) for a in CRITICISM]
    for k, (topic, (adj, polarity)) in enumerate(product(TOPICS, adjectives), start=1):
        verb = "is" if topic == "this movie" else "was"
        for negated in (False, True):
            words = [topic, verb] + (["not"] if negated else []) + [adj]
            rows.append({"sid": f"cp{k:03d}{'n' if negated else 'p'}", "pair": f"cp{k:03d}",
                         "sentence": " ".join(words), "label": 1 - polarity if negated else polarity,
                         "negated": negated, "adjective": adj})
    df = pd.DataFrame(rows)
    vocab = {w for s in load_split("train")["sentence"] for w in split_tokens(s)}
    missing = sorted({w for s in df["sentence"] for w in split_tokens(s)} - vocab)
    if missing:
        raise SystemExit(f"contrast words missing from training data: {missing}")
    df.to_csv(PATHS.prepared / "contrast.csv", index=False)
    return df


def load_split(name: str) -> pd.DataFrame:
    """name in {train, dev, test, contrast}. Columns: sid, sentence, label, negated (+ pair, adjective)."""
    return pd.read_csv(PATHS.prepared / f"{name}.csv")


if __name__ == "__main__":
    print(prepare(load_config()))
