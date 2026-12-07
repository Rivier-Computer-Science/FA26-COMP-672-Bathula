"""Analysis: what does marking change, and where does it fail?

probe()      Weight probe + equal-C control (train and dev only).
             * For each probe word: its weight in `bi` refit at bi_neg's C (same scale),
               its plain weight in `bi_neg`, its NOT_ weight in `bi_neg`, and how often
               each form occurs in training.
             * `bi` and `bi_neg` refit at every C: if `bi_neg` still wins at equal C, the
               gain is not caused by picking a different regularization strength.
error_report()  Example-level report for bi_neg vs bi on negated sentences: fixed / broken /
             both-wrong groups with marked tokens and top features, accuracy by scope length,
             and contrast-set accuracy per adjective. Explanations are written by hand.
"""
from __future__ import annotations

from collections import Counter

import numpy as np
import pandas as pd
from sklearn.metrics import f1_score

from .data import load_split
from .modeling import fit, load_model
from .settings import PATHS, read_json, write_json

SENTIMENT = {0: "negative", 1: "positive"}


def _weight(pipe, feature: str):
    j = pipe.named_steps["tfidf"].vocabulary_.get(feature)
    return None if j is None else round(float(pipe.named_steps["logreg"].coef_[0][j]), 2)


def probe(cfg: dict) -> None:
    train, dev = load_split("train"), load_split("dev")
    chosen = read_json(PATHS.tables / "chosen_settings.json")["bi_neg"]
    marked = load_model("bi_neg")
    plain_same_c = fit(cfg, "bi", "none", chosen["C"], train)
    analyzer = marked.named_steps["tfidf"].tokenizer
    freq = Counter(t for s in train["sentence"] for t in analyzer(s))

    weights = pd.DataFrame([{
        "word": w, "count": freq[w], "count_NOT": freq["NOT_" + w],
        "bi": _weight(plain_same_c, w), "bi_neg": _weight(marked, w), "bi_neg_NOT": _weight(marked, "NOT_" + w),
    } for w in cfg["analysis"]["probe_words"]])
    weights.to_csv(PATHS.tables / "weight_probe.csv", index=False)
    print(f"Weight probe (C = {chosen['C']:g}; positive pushes toward positive):")
    print(weights.to_string(index=False))

    subsets = {"all": dev, "negated": dev[dev["negated"]], "plain": dev[~dev["negated"]]}
    rows = []
    for C in cfg["training"]["C_values"]:
        pa = fit(cfg, "bi_neg", chosen["rule"], C, train)
        pb = fit(cfg, "bi", "none", C, train)
        for s, d in subsets.items():
            fa = pa.predict(d["sentence"].tolist())
            fb = pb.predict(d["sentence"].tolist())
            rows.append({"C": C, "subset": s,
                         "gain": round(100 * (f1_score(d["label"], fa, average="macro") - f1_score(d["label"], fb, average="macro")), 2)})
    eq = pd.DataFrame(rows).pivot(index="C", columns="subset", values="gain")[["all", "negated", "plain"]]
    eq.to_csv(PATHS.tables / "equal_c_dev.csv")
    print(f"\nEqual-C control on dev: bi_neg minus bi, macro-F1 points (scope rule '{chosen['rule']}'):")
    print(eq.to_string())


def _top_features(pipe, sentence: str, pred: int, k: int = 5):
    vec, lr = pipe.named_steps["tfidf"], pipe.named_steps["logreg"]
    x = vec.transform([sentence])
    names = vec.get_feature_names_out()
    sign = 1 if pred == 1 else -1
    pairs = [(names[j], sign * v * lr.coef_[0][j]) for j, v in zip(x.indices, x.data)]
    return sorted(pairs, key=lambda p: -p[1])[:k]


def error_report(cfg: dict, split: str) -> None:
    a, b = cfg["evaluation"]["primary"]
    base = PATHS.predictions / split / "negated"
    ma, mb = pd.read_csv(base / f"{a}.csv"), pd.read_csv(base / f"{b}.csv")
    df = ma.assign(pred_b=mb["pred"].values, p_b=mb["p_pos"].values)
    ok_a, ok_b = df["pred"] == df["label"], df["pred_b"] == df["label"]
    groups = {"fixed_by_marking": df[ok_a & ~ok_b], "broken_by_marking": df[~ok_a & ok_b], "both_wrong": df[~ok_a & ~ok_b]}

    pipe = load_model(a)
    an = pipe.named_steps["tfidf"].tokenizer
    md = [f"# Error report — {split}, negated sentences, {a} vs {b}", "",
          f"Negated sentences: {len(df)}. Accuracy: {b} {ok_b.mean():.1%}, {a} {ok_a.mean():.1%}.", "",
          "| Group | Sentences |", "| --- | --- |"] + [f"| {g} | {len(v)} |" for g, v in groups.items()] + [""]
    records = []
    for gname, g in groups.items():
        md += [f"## {gname.replace('_', ' ')}", ""]
        for r in g.sample(min(cfg["analysis"]["examples_per_group"], len(g)), random_state=cfg["seed"]).itertuples():
            feats = _top_features(pipe, r.sentence, r.pred)
            md += [f"### `{r.sid}`", f"> {r.sentence}", "",
                   f"- Gold **{SENTIMENT[r.label]}** · {b}: {SENTIMENT[r.pred_b]} (p+ {r.p_b:.2f}) · {a}: {SENTIMENT[r.pred]} (p+ {r.p_pos:.2f})",
                   f"- Marked: `{' '.join(an(r.sentence))}`",
                   f"- Strongest features: " + ", ".join(f"`{n}` {v:+.2f}" for n, v in feats),
                   "- Why: _(write the explanation here)_", ""]
            records.append({"group": gname, "sid": r.sid, "sentence": r.sentence, "label": r.label,
                            f"{b}_pred": r.pred_b, f"{a}_pred": r.pred, "marked": " ".join(an(r.sentence)),
                            "features": "; ".join(f"{n} {v:+.2f}" for n, v in feats)})

    scope = df["sentence"].map(an.scope_length)
    buckets = pd.cut(scope, [-1, 2, 5, 10, np.inf], labels=["0-2", "3-5", "6-10", "11+"])
    md += ["## Accuracy by scope length (NOT_ tokens)", "", f"| Scope | n | {b} | {a} |", "| --- | --- | --- | --- |"]
    for label, idx in df.groupby(buckets, observed=True).groups.items():
        md.append(f"| {label} | {len(idx)} | {ok_b[idx].mean():.1%} | {ok_a[idx].mean():.1%} |")

    cs = load_split("contrast")
    negated = cs["negated"].values
    md += ["", "## Contrast set: negated sentences right, by adjective", "",
           "| Adjective | Without 'not' it is | " + " | ".join(cfg["models"]) + " |",
           "| --- | --- |" + " --- |" * len(cfg["models"])]
    right = {m: pd.read_csv(PATHS.predictions / split / "contrast" / f"{m}.csv").pipe(lambda f: f["pred"] == f["label"]).values
             for m in cfg["models"]}
    for adj in cs["adjective"].unique():
        sel = negated & (cs["adjective"] == adj).values
        tone = "positive" if cs.loc[sel, "label"].iloc[0] == 0 else "negative"
        md.append(f"| {adj} | {tone} | " + " | ".join(f"{right[m][sel].mean():.0%}" for m in cfg["models"]) + " |")

    (PATHS.reports / f"errors_{split}.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    pd.DataFrame(records).to_csv(PATHS.reports / f"errors_{split}.csv", index=False)
    write_json({g: len(v) for g, v in groups.items()}, PATHS.reports / f"error_groups_{split}.json")
    print(f"wrote outputs/reports/errors_{split}.md  ({', '.join(f'{g}={len(v)}' for g, v in groups.items())})")
