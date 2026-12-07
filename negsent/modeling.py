"""Model construction and dev-set selection.

Every model is TF-IDF features + logistic regression. Models differ only in
n-gram order and whether negation marking is applied:

  uni      unigrams                       baseline
  bi       unigrams + bigrams             control (bigrams see adjacent "not good")
  uni_neg  unigrams + marking             proposal's method
  bi_neg   unigrams + bigrams + marking   professor's comment: isolates what marking adds

Fitting happens on TRAIN only. For each model, C (and the scope rule when marking
is on) is chosen by overall dev macro-F1. The test set is never read here.
"""
from __future__ import annotations

import time
from dataclasses import asdict, dataclass

import joblib
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import f1_score
from sklearn.pipeline import Pipeline

from .data import load_split
from .settings import PATHS, write_json
from .text import Analyzer


@dataclass
class Trial:
    model: str
    rule: str
    C: float
    features: int
    dev_f1: float
    dev_negated_f1: float
    seconds: float


def make_pipeline(cfg: dict, name: str, rule: str, C: float) -> Pipeline:
    spec = cfg["models"][name]
    analyzer = Analyzer(spec["mark_negation"], cfg["negation"]["cues"], cfg["negation"]["boundaries"], rule)
    return Pipeline([
        ("tfidf", TfidfVectorizer(tokenizer=analyzer, lowercase=False, token_pattern=None,
                                  ngram_range=tuple(spec["ngrams"]), sublinear_tf=cfg["training"]["sublinear_tf"])),
        ("logreg", LogisticRegression(C=C, max_iter=cfg["training"]["max_iter"])),
    ])


def fit(cfg: dict, name: str, rule: str, C: float, train: pd.DataFrame) -> Pipeline:
    pipe = make_pipeline(cfg, name, rule, C)
    return pipe.fit(train["sentence"].tolist(), train["label"])


def macro_f1(pipe: Pipeline, df: pd.DataFrame) -> float:
    return f1_score(df["label"], pipe.predict(df["sentence"].tolist()), average="macro")


def select_all(cfg: dict) -> dict:
    train, dev = load_split("train"), load_split("dev")
    dev_neg = dev[dev["negated"]]
    trials, winners = [], {}
    for name, spec in cfg["models"].items():
        rules = cfg["negation"]["scope_rules"] if spec["mark_negation"] else ["none"]
        for rule in rules:
            for C in cfg["training"]["C_values"]:
                start = time.time()
                pipe = fit(cfg, name, rule, C, train)
                t = Trial(name, rule, C, len(pipe.named_steps["tfidf"].vocabulary_),
                          macro_f1(pipe, dev), macro_f1(pipe, dev_neg), round(time.time() - start, 2))
                trials.append(t)
                if name not in winners or t.dev_f1 > winners[name][0].dev_f1:
                    winners[name] = (t, pipe)
                print(f"  {name:8s} rule={rule:8s} C={C:<5g} dev F1={100 * t.dev_f1:6.2f}  negated F1={100 * t.dev_negated_f1:6.2f}")

    pd.DataFrame([asdict(t) for t in trials]).to_csv(PATHS.tables / "selection_dev.csv", index=False)
    chosen = {}
    for name, (t, pipe) in winners.items():
        joblib.dump(pipe, PATHS.models / f"{name}.joblib")
        chosen[name] = asdict(t)
    write_json(chosen, PATHS.tables / "chosen_settings.json")
    return chosen


def load_model(name: str) -> Pipeline:
    return joblib.load(PATHS.models / f"{name}.joblib")
