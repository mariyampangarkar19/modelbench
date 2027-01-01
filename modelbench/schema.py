"""The shape of the data. Every other part of the harness reads and writes these."""

import re
from enum import Enum

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator


class Form(str, Enum):
    EN = "en"
    HI_DEVA = "hi_deva"
    HINGLISH_SCRIPTED = "hinglish_scripted"
    HINGLISH_TYPED = "hinglish_typed"


class Question(BaseModel):
    """One fact asked in one form. Forms of the same fact share a question_id."""

    model_config = ConfigDict(extra="forbid")

    question_id: str = Field(min_length=1)
    form: Form
    text: str = Field(min_length=1)
    gold_answers: list[str] = Field(min_length=1)
    typist_id: str | None = None

    @field_validator("typist_id")
    @classmethod
    def anonymous_typist(cls, value: str | None) -> str | None:
        # Codes only (t01, t02), so a name or email can never reach the public dataset.
        if value is not None and not re.fullmatch(r"t\d{2}", value):
            raise ValueError("typist_id must look like t01")
        return value

    @model_validator(mode="after")
    def typist_matches_form(self) -> "Question":
        if (self.form is Form.HINGLISH_TYPED) != (self.typist_id is not None):
            raise ValueError("typist_id is required for typed Hinglish and only for it")
        return self
