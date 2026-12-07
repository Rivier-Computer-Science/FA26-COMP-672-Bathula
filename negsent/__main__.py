"""Command-line interface.

  python -m negsent download                  fetch SST-2 at the pinned commit
  python -m negsent prepare                   splits, duplicate removal, contrast set
  python -m negsent train                     fit 4 models, choose settings on dev
  python -m negsent evaluate --split dev      metrics, contrast set, bootstrap, verdict
  python -m negsent evaluate --split test --final
  python -m negsent probe                     weight probe + equal-C control (dev only)
  python -m negsent errors --split dev        example-level error report
  python -m negsent errors --split test --final
  python -m negsent predict "text"            classify one sentence (--demo for edge cases)
"""
from __future__ import annotations

import argparse
import json
import sys

from .settings import PATHS, load_config

DEMO = [
    "a gorgeous , witty and moving film",
    "the plot is not good",
    "the movie is not boring at all",
    "I didn't hate it, but I didn't love it",
    "",
    "   ?!   ",
    "🙂🙂🙂",
    "c'est un film magnifique",
    "great " * 300,
]


def _guard(args) -> None:
    if getattr(args, "split", "dev") == "test" and not args.final:
        sys.exit("The test split is locked. Freeze every setting, then rerun with --final.")


def _classify(text, pipe, cfg) -> dict:
    d = cfg["demo"]
    info = {"text": text if text is None or len(text) <= 80 else text[:77] + "...", "notes": []}
    if text is None or not text.strip():
        return {**info, "sentiment": None, "p_positive": None, "uncertain": True, "notes": ["empty input"]}
    if len(text) > d["max_chars"]:
        text = text[: d["max_chars"]].rsplit(" ", 1)[0]
        info["notes"].append(f"truncated to {d['max_chars']} characters")
    letters = any(c.isalpha() for c in text)
    if not letters:
        info["notes"].append("no letters")
    if any(ord(c) > 127 for c in text):
        info["notes"].append("non-ASCII text (emoji or another language); trained on English only")
    tokens = pipe.named_steps["tfidf"].tokenizer(text)
    vocab = pipe.named_steps["tfidf"].vocabulary_
    unknown = [t for t in tokens if t not in vocab]
    all_unknown = bool(tokens) and len(unknown) == len(tokens)
    if all_unknown:
        info["notes"].append("every token unseen in training: output is only the class prior")
    p = float(pipe.predict_proba([text])[0][1])
    conf = max(p, 1 - p)
    if conf < d["uncertain_below"]:
        info["notes"].append(f"confidence {conf:.3f} < {d['uncertain_below']}")
    return {**info, "sentiment": "positive" if p >= 0.5 else "negative", "p_positive": round(p, 3),
            "uncertain": conf < d["uncertain_below"] or not letters or all_unknown,
            "tokens": tokens[:40], "unknown": unknown[:20]}


def main(argv=None) -> None:
    parser = argparse.ArgumentParser(prog="negsent", description="Negation-aware sentiment classification on SST-2")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("download")
    sub.add_parser("prepare")
    sub.add_parser("train")
    for name in ("evaluate", "errors"):
        p = sub.add_parser(name)
        p.add_argument("--split", choices=["dev", "test"], default="dev")
        p.add_argument("--final", action="store_true", help="unlock the test split (run once)")
    sub.add_parser("probe")
    p = sub.add_parser("predict")
    p.add_argument("text", nargs="?")
    p.add_argument("--model", default=None)
    p.add_argument("--demo", action="store_true")
    args = parser.parse_args(argv)

    cfg = load_config()
    PATHS.ensure()
    if args.command == "download":
        from .data import download
        download(cfg)
    elif args.command == "prepare":
        from .data import build_contrast_set, prepare
        print(json.dumps(prepare(cfg), indent=2))
        print(f"contrast set: {len(build_contrast_set())} sentences")
    elif args.command == "train":
        from .modeling import select_all
        for name, t in select_all(cfg).items():
            print(f"chosen {name:8s} rule={t['rule']:8s} C={t['C']:<5g} dev F1={100 * t['dev_f1']:.2f}")
    elif args.command == "evaluate":
        _guard(args)
        from .evaluation import run
        run(cfg, args.split)
    elif args.command == "probe":
        from .analysis import probe
        probe(cfg)
    elif args.command == "errors":
        _guard(args)
        from .analysis import error_report
        error_report(cfg, args.split)
    elif args.command == "predict":
        from .modeling import load_model
        pipe = load_model(args.model or cfg["demo"]["model"])
        for text in (DEMO if args.demo else [args.text or ""]):
            print(json.dumps(_classify(text, pipe, cfg), ensure_ascii=False))


if __name__ == "__main__":
    main()
