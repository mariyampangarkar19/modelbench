import pytest
from pydantic import ValidationError

from modelbench.schema import Question

BASE = {"question_id": "q001", "text": "India ki capital kya hai?", "gold_answers": ["New Delhi"]}


def test_typed_hinglish_needs_an_anonymous_typist():
    assert Question(**BASE, form="hinglish_typed", typist_id="t01").typist_id == "t01"


@pytest.mark.parametrize("typist_id", [None, "Asha", "a@b.com"])
def test_rejects_missing_or_identifying_typist(typist_id):
    with pytest.raises(ValidationError):
        Question(**BASE, form="hinglish_typed", typist_id=typist_id)


def test_scripted_forms_have_no_typist():
    with pytest.raises(ValidationError):
        Question(**BASE, form="hinglish_scripted", typist_id="t01")
