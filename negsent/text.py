"""Text processing: PTB-style tokenization and negation-scope marking (J&M Ch 2).

The marker walks through the tokens with a small counter:
  * a cue token (e.g. "not", "n't") opens a scope and is kept unchanged;
  * every following token inside the scope gets the prefix "NOT_";
  * a boundary token (comma, "!", "?", ...) closes the scope;
  * under the "window3" rule the scope also closes after 3 marked tokens.
A new cue inside a scope simply opens a fresh scope (double negation is not resolved).

>>> mark(split_tokens("not a good movie , but fun"), {"not"}, {","}, "clause")
['not', 'NOT_a', 'NOT_good', 'NOT_movie', ',', 'but', 'fun']
"""
from __future__ import annotations

import re

_CLITICS = re.compile(r"(\w)(n't|'s|'re|'ve|'ll|'d|'m)\b")
_PUNCT = re.compile(r"([.,;:!?()\"]|--)")
PREFIX = "NOT_"


def split_tokens(text: str) -> list[str]:
    """Lowercase, split clitics ("didn't" -> "did n't") and separate punctuation."""
    text = _CLITICS.sub(r"\1 \2", str(text).lower())
    return _PUNCT.sub(r" \1 ", text).split()


def mark(tokens: list[str], cues: set[str], boundaries: set[str], rule: str) -> list[str]:
    budget = 3 if rule == "window3" else None
    left = 0
    marked = []
    for tok in tokens:
        if tok in cues:
            left = budget if budget is not None else len(tokens)
            marked.append(tok)
        elif tok in boundaries:
            left = 0
            marked.append(tok)
        elif left:
            marked.append(PREFIX + tok)
            left -= 1
        else:
            marked.append(tok)
    return marked


def contains_cue(text: str, cues: set[str]) -> bool:
    return not cues.isdisjoint(split_tokens(text))


class Analyzer:
    """Callable handed to the TF-IDF vectorizer as its tokenizer. Picklable."""

    def __init__(self, negation: bool, cues, boundaries, rule: str = "clause"):
        self.negation, self.rule = negation, rule
        self.cues, self.boundaries = frozenset(cues), frozenset(boundaries)

    def __call__(self, text: str) -> list[str]:
        toks = split_tokens(text)
        return mark(toks, self.cues, self.boundaries, self.rule) if self.negation else toks

    def scope_length(self, text: str) -> int:
        return sum(t.startswith(PREFIX) for t in self(text))
