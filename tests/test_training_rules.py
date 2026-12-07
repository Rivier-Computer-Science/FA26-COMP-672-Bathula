"""The two rules the experiment depends on: features come from training data only,
and the test split stays locked without --final."""
import pandas as pd
import pytest

from negsent.__main__ import main
from negsent.modeling import fit
from negsent.settings import load_config


def test_vocabulary_comes_from_training_sentences_only():
    cfg = load_config()
    train = pd.DataFrame({"sentence": ["the movie was not good", "a great and funny film", "boring and dull"],
                          "label": [0, 1, 0]})
    pipe = fit(cfg, "bi_neg", "clause", 1.0, train)
    vocab = pipe.named_steps["tfidf"].vocabulary_
    size = len(vocab)
    pipe.predict(["an unseen zebra sentence is not here"])
    assert len(vocab) == size
    assert "zebra" not in vocab and "NOT_good" in vocab


@pytest.mark.parametrize("command", ["evaluate", "errors"])
def test_test_split_is_locked_without_final(command):
    with pytest.raises(SystemExit, match="locked"):
        main([command, "--split", "test"])
