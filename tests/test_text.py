from negsent.text import Analyzer, mark, split_tokens

CUES = {"not", "no", "never", "n't"}
BOUNDS = {",", "!", "?", "."}


def test_clitics_and_punctuation_are_split():
    assert split_tokens("I didn't like it, really!") == ["i", "did", "n't", "like", "it", ",", "really", "!"]
    assert split_tokens("It's fine") == ["it", "'s", "fine"]


def test_sst_formatted_text_is_unchanged():
    assert split_tokens("it does n't work , sadly") == ["it", "does", "n't", "work", ",", "sadly"]


def test_clause_scope_stops_at_boundary():
    out = mark(split_tokens("not a good movie , but fun"), CUES, BOUNDS, "clause")
    assert out == ["not", "NOT_a", "NOT_good", "NOT_movie", ",", "but", "fun"]


def test_window_scope_marks_three_tokens():
    out = mark(split_tokens("not a good movie at all"), CUES, BOUNDS, "window3")
    assert out == ["not", "NOT_a", "NOT_good", "NOT_movie", "at", "all"]


def test_sentence_without_cue_is_untouched():
    toks = split_tokens("a good movie , really fun")
    assert mark(toks, CUES, BOUNDS, "clause") == toks


def test_scope_length_counts_marked_tokens():
    assert Analyzer(True, CUES, BOUNDS).scope_length("never again , sadly") == 1
