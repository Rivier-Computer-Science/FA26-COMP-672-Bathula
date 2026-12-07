"""Evaluation: predictions on every subset, metrics, contrast-set scoring, paired
bootstrap intervals and the pre-registered verdict, all in one pass.

Subsets of a split:  all, negated, plain (no cue)   + the contrast set.
Bootstrap: for each subset ONE matrix of resampled sentence indices is drawn
(seeded) and reused for every model pair, so all pairs are compared on exactly
the same resamples. Resampling unit = sentence.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from .data import load_split
from .modeling import load_model
from .settings import PATHS, write_json


def _f1_rows(gold: np.ndarray, pred: np.ndarray) -> np.ndarray:
    """Binary macro-F1 for each row of (resamples x n) matrices, vectorized."""
    out = np.zeros(gold.shape[0])
    for c in (0, 1):
        tp = ((pred == c) & (gold == c)).sum(1)
        denom = (pred == c).sum(1) + (gold == c).sum(1)
        out += np.divide(2 * tp, denom, out=np.zeros_like(out), where=denom > 0)
    return out / 2


def f1(gold, pred) -> float:
    return float(_f1_rows(np.asarray(gold)[None, :], np.asarray(pred)[None, :])[0])


def predict_split(cfg: dict, split: str) -> dict[str, dict[str, pd.DataFrame]]:
    df = load_split(split)
    subsets = {"all": df, "negated": df[df["negated"]], "plain": df[~df["negated"]], "contrast": load_split("contrast")}
    out: dict[str, dict[str, pd.DataFrame]] = {}
    for model_name in cfg["models"]:
        pipe = load_model(model_name)
        for subset, d in subsets.items():
            p = pipe.predict_proba(d["sentence"].tolist())[:, 1]
            frame = pd.DataFrame({"sid": d["sid"].values, "label": d["label"].values,
                                  "pred": (p >= 0.5).astype(int), "p_pos": p.round(4), "sentence": d["sentence"].values})
            target = PATHS.predictions / split / subset
            target.mkdir(parents=True, exist_ok=True)
            frame.to_csv(target / f"{model_name}.csv", index=False)
            out.setdefault(subset, {})[model_name] = frame
    return out


def contrast_summary(preds: dict[str, pd.DataFrame]) -> pd.DataFrame:
    cs = load_split("contrast")
    rows = []
    for model_name, frame in preds.items():
        right = frame["pred"].values == frame["label"].values
        per_pair = pd.Series(right).groupby(cs["pair"].values).all()
        flips = pd.Series(frame["pred"].values).groupby(cs["pair"].values).nunique().eq(2)
        rows.append({"model": model_name, "pairs_fully_right": round(100 * per_pair.mean(), 1),
                     "pairs_flipped": round(100 * flips.mean(), 1),
                     "negated_sentences_right": round(100 * right[cs["negated"].values].mean(), 1)})
    return pd.DataFrame(rows)


def bootstrap(cfg: dict, preds: dict[str, dict[str, pd.DataFrame]]) -> pd.DataFrame:
    rows = []
    for k, subset in enumerate(("all", "negated", "plain")):
        frames = preds[subset]
        gold = next(iter(frames.values()))["label"].to_numpy()
        rng = np.random.default_rng(cfg["seed"] + k)
        idx = rng.integers(0, len(gold), size=(cfg["evaluation"]["resamples"], len(gold)))
        g = gold[idx]
        for a, b in cfg["evaluation"]["pairs"]:
            assert (frames[a]["sid"].values == frames[b]["sid"].values).all()
            pa, pb = frames[a]["pred"].to_numpy(), frames[b]["pred"].to_numpy()
            deltas = 100 * (_f1_rows(g, pa[idx]) - _f1_rows(g, pb[idx]))
            lo, hi = np.percentile(deltas, [2.5, 97.5])
            rows.append({"subset": subset, "model": a, "versus": b, "n": len(gold),
                         "model_f1": round(100 * f1(gold, pa), 2), "versus_f1": round(100 * f1(gold, pb), 2),
                         "delta": round(100 * (f1(gold, pa) - f1(gold, pb)), 2),
                         "ci_low": round(lo, 2), "ci_high": round(hi, 2)})
    return pd.DataFrame(rows)


def verdict(cfg: dict, boot: pd.DataFrame) -> dict:
    a, b = cfg["evaluation"]["primary"]
    pick = lambda s: boot[(boot.subset == s) & (boot.model == a) & (boot.versus == b)].iloc[0]  # noqa: E731
    neg, every = pick("negated"), pick("all")
    checks = {
        "gain_on_negated_meets_target": bool(neg["delta"] >= cfg["evaluation"]["target_gain"]),
        "gain_interval_above_zero": bool(neg["ci_low"] > 0),
        "no_large_drop_overall": bool(every["delta"] >= -cfg["evaluation"]["allowed_drop"]),
    }
    checks["criterion_met"] = all(checks.values())
    checks["primary_comparison"] = f"{a} vs {b}"
    return checks


def run(cfg: dict, split: str) -> None:
    preds = predict_split(cfg, split)
    metrics = pd.DataFrame([{"subset": s, "model": m, "n": len(f), "macro_f1": round(100 * f1(f["label"], f["pred"]), 2),
                             "accuracy": round(100 * (f["label"] == f["pred"]).mean(), 2)}
                            for s, frames in preds.items() for m, f in frames.items()])
    metrics.to_csv(PATHS.tables / f"metrics_{split}.csv", index=False)
    contrast = contrast_summary(preds["contrast"])
    contrast.to_csv(PATHS.tables / f"contrast_{split}.csv", index=False)
    boot = bootstrap(cfg, preds)
    boot.to_csv(PATHS.tables / f"bootstrap_{split}.csv", index=False)
    result = verdict(cfg, boot)
    write_json(result, PATHS.tables / f"verdict_{split}.json")

    order = list(cfg["models"])
    print(f"\nMacro-F1 (%) on {split}:")
    print(metrics.pivot(index="subset", columns="model", values="macro_f1")[order]
          .loc[["all", "negated", "plain", "contrast"]].to_string())
    print("\nContrast set (%):")
    print(contrast.to_string(index=False))
    print("\nPaired bootstrap (points, 95% interval):")
    for r in boot.itertuples():
        print(f"  {r.subset:8s} {r.model:>7s} - {r.versus:<4s} {r.delta:+6.2f}  [{r.ci_low:+6.2f}, {r.ci_high:+6.2f}]")
    print("\nVerdict:", "criterion met" if result["criterion_met"] else "criterion NOT met")
    for k, v in result.items():
        if isinstance(v, bool) and k != "criterion_met":
            print(f"  {'yes' if v else 'no ':3s}  {k}")
