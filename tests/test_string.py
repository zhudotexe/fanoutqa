import os

os.environ.setdefault("FANOUTQA_OPENAI_API_KEY", "unused")

from fanoutqa.eval.string import answer_in_text


def test_answers_with_leading_or_trailing_symbols():
    assert answer_in_text("$87 billion", "The budget was $87 billion.").found
    assert answer_in_text("Miami (Fla.)", "It is Miami (Fla.)").found
    assert answer_in_text({"Tesla": "$1.027 billion"}, "Tesla - $1.027 billion").score == 1


def test_answer_inside_longer_word_is_not_found():
    assert not answer_in_text("cat", "concatenate").found
    assert not answer_in_text("$87", "$870 million").found
