"""Input validation tests (validation.py)."""

import pytest

from grades import SUBJECTS
from validation import (
    validate_mark,
    validate_marks_dict,
    validate_name,
    validate_roll_number,
)


class TestValidateMark:
    @pytest.mark.parametrize("value", [0, 50, 100, "75", 88.5])
    def test_valid_marks(self, value):
        ok, result = validate_mark(value)
        assert ok is True
        assert 0 <= result <= 100

    @pytest.mark.parametrize("value", [-1, 101, 150, -0.1])
    def test_out_of_range_rejected(self, value):
        ok, msg = validate_mark(value)
        assert ok is False
        assert "0 and 100" in msg

    @pytest.mark.parametrize("value", ["abc", "", None, "ten"])
    def test_non_numeric_rejected(self, value):
        ok, msg = validate_mark(value)
        assert ok is False
        assert "valid number" in msg


class TestValidateName:
    def test_valid_name(self):
        ok, name = validate_name("  Alice  ")
        assert ok is True
        assert name == "Alice"

    @pytest.mark.parametrize("value", ["", "   ", None])
    def test_empty_name_rejected(self, value):
        ok, msg = validate_name(value)
        assert ok is False
        assert "empty" in msg.lower()


class TestValidateRollNumber:
    def test_valid_roll(self):
        ok, roll = validate_roll_number("101")
        assert ok is True
        assert roll == "101"

    @pytest.mark.parametrize("value", ["", None, "   "])
    def test_empty_roll_rejected(self, value):
        ok, msg = validate_roll_number(value)
        assert ok is False


class TestValidateMarksDict:
    def test_complete_valid_marks(self):
        marks = {s: 80 for s in SUBJECTS}
        ok, cleaned = validate_marks_dict(marks)
        assert ok is True
        assert len(cleaned) == 5

    def test_missing_subject_rejected(self):
        marks = {"Math": 80, "Science": 70}
        ok, errors = validate_marks_dict(marks)
        assert ok is False
        assert any("Missing" in e for e in errors)

    def test_invalid_mark_in_dict_rejected(self):
        marks = {s: 80 for s in SUBJECTS}
        marks["Math"] = 150
        ok, errors = validate_marks_dict(marks)
        assert ok is False
        assert any("Math" in e for e in errors)

    def test_not_a_dict_rejected(self):
        ok, errors = validate_marks_dict("not a dict")
        assert ok is False
