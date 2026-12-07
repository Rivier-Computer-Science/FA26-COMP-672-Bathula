# negsent — Does negation marking help a sentiment classifier?

**COMP-672 final project · Lahari Bathula**

| | |
| --- | --- |
| **Task** | Binary sentiment (positive / negative) of English movie-review sentences |
| **Data** | SST-2, Stanford Sentiment Treebank (Socher et al., 2013): 6,916 train, 872 dev, 1,821 test sentences |
| **Question** | Does marking negation scope ("not good" → `not NOT_good`) add anything on top of bigram features? |
| **Primary test** | `bi_neg` vs `bi` on test sentences that contain a negation cue (373 sentences) |
| **Success** | ≥ 3 macro-F1 points gain on negated sentences, 95% CI above 0, ≤ 1 point drop overall (fixed in the proposal) |
| **Compute** | Laptop CPU; the whole pipeline runs in under a minute |

## Why negation is hard for bag-of-words models

A bag-of-words model scores "the movie was not good" with the same positive weight for *good* as "the movie was good". Bigrams fix this only when the cue sits right next to the word ("not good"), not in "not a very good film". Negation marking (Das and Chen, 2001; Pang et al., 2002) rewrites every token after a cue, up to the end of its scope, as a separate `NOT_` feature. The classifier can then learn a weight for `NOT_good` that is different from the weight for `good`.

## How it works

```
sentence ──► split_tokens ──► mark (optional) ──► TF-IDF n-grams ──► logistic regression ──► positive / negative
             "did n't"         NOT_ prefix         1-gram or 1–2-gram   C tuned on dev
```

Four feature sets share everything else:

| Model | n-grams | Negation marking | Role |
| --- | --- | --- | --- |
| `uni` | 1 | no | baseline |
| `bi` | 1–2 | no | control |
| `uni_neg` | 1 | yes | proposal's method |
| `bi_neg` | 1–2 | yes | **professor's comment:** the only difference from `bi` is marking |

**Scope rules** (compared on dev):
- `clause`: the scope runs until the next comma, "!" or "?".
- `window3`: the scope covers the next 3 tokens.

**Negation cues:** not, no, never, n't, nothing, nobody, none, neither, nor, without, nowhere, cannot.

## Quickstart

```bash
python -m venv .venv
.venv\Scripts\activate            # Windows  (macOS/Linux: source .venv/bin/activate)
pip install -r requirements.txt
python -m pytest                  # 10 tests, including doctests
```

Then run the pipeline:

```bash
python -m negsent download
python -m negsent prepare
python -m negsent train
python -m negsent evaluate --split dev
python -m negsent probe
python -m negsent errors --split dev
python -m negsent predict --demo
```

## Command reference

| Command | What it does | Writes |
| --- | --- | --- |
| `download` | Fetches SST-2 at commit `457ffd8` of [clairett/pytorch-sentiment-classification](https://github.com/clairett/pytorch-sentiment-classification) | `data/raw/*.tsv`, `data/raw/provenance.json` (SHA-256) |
| `prepare` | Official splits, duplicate removal, `negated` flag, 100-pair contrast set | `data/prepared/*.csv`, `stats.json` |
| `train` | Fits 30 configurations on train; picks C and scope rule per model by dev macro-F1 | `artifacts/models/*.joblib`, `outputs/tables/selection_dev.csv`, `chosen_settings.json` |
| `evaluate --split dev` | Predictions for all / negated / plain / contrast subsets, metrics, paired bootstrap, verdict | `outputs/predictions/`, `outputs/tables/*_dev.*` |
| `evaluate --split test --final` | Same on the test split. **Locked** without `--final`; run once | `outputs/tables/*_test.*` |
| `probe` | Weight probe (`good` vs `NOT_good`) and equal-C control, train and dev only | `outputs/tables/weight_probe.csv`, `equal_c_dev.csv` |
| `errors --split dev` / `--split test --final` | Fixed / broken / both-wrong examples with marked tokens and top features, accuracy by scope length, contrast set by adjective | `outputs/reports/errors_<split>.md`, `.csv` |
| `predict "text"` | Classifies one sentence (`--model bi` to compare, `--demo` for edge cases) | — |

## Experiment design

- **Splits.**
  - The official SST-2 train, dev and test splits are kept. Sentence IDs are saved in `data/prepared/`.
  - Duplicates are removed down the chain train → dev → test, so test is never changed. This removed 4 train sentences.
- **Negated subset.** Every sentence that contains a cue: 1,476 in train, 199 in dev, 373 in test.
- **Train-only fitting.** Vocabulary, IDF weights and classifier weights are fit on the training split only. A unit test checks this.
- **Tuning.** C ∈ {0.3, 1, 3, 10, 30} and the scope rule are chosen by overall dev macro-F1. The choices are recorded in `outputs/tables/chosen_settings.json`.
- **Uncertainty.**
  - The paired bootstrap resamples sentences 1,000 times, with seed 42 plus the subset index.
  - One matrix of resampled sentence indices is shared by all model pairs within a subset, so every pair is compared on exactly the same resamples.
  - Training is deterministic, so there is no training-seed variance.
- **Contrast set.** 100 template-built minimal pairs (10 topics × 10 adjectives), for example "the plot was boring" (negative) and "the plot was not boring" (positive). This is a synthetic diagnostic only.
- **Data note.** This SST-2 copy is lowercased and pre-tokenized, and has periods, semicolons and colons removed. A `clause` scope therefore often runs to the end of the sentence.

## Results (test set, run once with `--final`)

**Settings chosen on dev:**

| Model | Scope rule | C | Dev macro-F1 |
| --- | --- | --- | --- |
| `uni` | — | 3 | 79.44 |
| `bi` | — | 3 | 79.96 |
| `uni_neg` | window3 | 10 | 81.52 |
| `bi_neg` | clause | 30 | 82.06 |

**Test macro-F1 (%):**

| Subset | `uni` | `bi` | `uni_neg` | `bi_neg` |
| --- | --- | --- | --- | --- |
| All sentences (1,821) | 82.08 | 80.30 | 82.92 | 82.28 |
| Negated sentences (373) | 74.29 | 77.21 | 76.04 | 79.67 |
| Plain sentences (1,448) | 83.36 | 80.32 | 84.05 | 82.19 |
| Contrast set (200) | 48.11 | 47.45 | 60.84 | 57.89 |

**Paired bootstrap** (macro-F1 points, 95% interval, 1,000 resamples):

| Comparison | Negated | Plain | All |
| --- | --- | --- | --- |
| `bi_neg` − `bi` **(primary)** | **+2.45 [−1.19, +5.79]** | +1.87 [+0.56, +3.15] | +1.98 [+0.75, +3.14] |
| `bi` − `uni` (what bigrams add) | +2.92 [+0.08, +5.81] | −3.03 [−4.46, −1.36] | −1.78 [−3.16, −0.40] |
| `uni_neg` − `uni` | +1.75 [−1.59, +5.40] | +0.69 [−0.53, +1.93] | +0.84 [−0.30, +2.03] |
| `uni_neg` − `bi` (proposal's comparison) | −1.17 [−4.79, +2.16] | +3.72 [+1.98, +5.33] | +2.62 [+1.11, +4.14] |

**Verdict: the success criterion is not met.** Adding negation marking to the bigram model gains +2.45 points on negated test sentences. That is below the 3-point target, and the interval includes zero. Overall macro-F1 rises (+1.98), so the no-drop condition holds.

**What the evidence shows:**

1. **Bigrams already capture much of negation.** Bigrams improve negated sentences significantly (+2.92) but hurt plain ones (−3.03), so on top of them marking adds no reliable extra gain on negated sentences.
2. **Marking mainly cleans the plain words.** It improves sentences that contain no negation (+1.87 over `bi`). The weight probe shows why: once negated uses become separate `NOT_` features, plain weights grow (`good` 4.97 → 6.34, `bad` −9.60 → −12.64 at C = 30). The equal-C control on dev shows this gain is not a tuning artifact.
3. **The `NOT_` features themselves are weak.** Each `NOT_` form occurs only 3–42 times in training. Its weight is small and sometimes has the wrong sign (`NOT_great` +0.96).
4. **The models learn "not = negative", not how negation reverses meaning.** On the contrast set every model handles "not good", but almost none flips "not boring", "not dull" or "not tedious" to positive (best: 31% of pairs fully right).

On the negated test sentences, marking fixed 23 errors of the bigram model, broke 14 correct predictions, and both were wrong on 55. Examples and explanations are in `outputs/reports/errors_test.md`.

## Outputs

```
data/raw/            provenance.json (TSV files are re-downloaded, not committed)
data/prepared/       train.csv, dev.csv, test.csv, contrast.csv, stats.json
artifacts/models/    trained pipelines (not committed; rebuilt by `train`)
outputs/predictions/ <split>/<subset>/<model>.csv   sid, label, pred, p_pos, sentence
outputs/tables/      selection, metrics, contrast, bootstrap, verdict, weight probe, equal-C
outputs/reports/     errors_<split>.md / .csv
```

## Reproducing

Every step is deterministic (seed 42), and library versions are pinned in `requirements.txt`. The pipeline was developed with Python 3.11 on Windows and checked with Python 3.13 on Linux, giving identical dev numbers. No GPU is needed.

## Limits and responsible use

- **Domain.** SST-2 is short, edited, English movie-review text. Results may not transfer to product reviews, social media, dialects or other languages.
- **Rule coverage.** The cue list misses implicit negation ("hardly", "lacks", "fails to"). Double negation and sarcasm are not handled.
- **Small, synthetic contrast set.** It is a diagnostic only.
- **Intended use.** This is a classroom prototype for summarizing review trends or flagging sentences for a person to read. It must not drive decisions about individual customers, authors or employees.

## Credits

- **Data:** Stanford Sentiment Treebank (Socher et al., 2013), SST-2 copy by clairett.
- **Textbook:** Jurafsky and Martin, *Speech and Language Processing*, 3rd ed. draft (August 2026). Chapter 2 covers tokenization and regular expressions; Chapter 3 covers n-grams and train/dev/test sets; Chapter 4 covers logistic regression, evaluation, significance testing and interpreting weights; Chapter 11 covers TF-IDF.
- **Method:** negation marking after Das and Chen (2001) and Pang, Lee and Vaithyanathan (2002).
- **Libraries:** scikit-learn, pandas, NumPy, joblib, pytest.
