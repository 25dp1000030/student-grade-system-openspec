"""Unit tests for grade calculation (grades.py)."""

import pytest

from grades import (
    SUBJECTS,
    calculate_average,
    calculate_grade_result,
    get_letter_grade,
)


class TestCalculateAverage:
    def test_average_of_five_marks(self):
        assert calculate_average([80, 90, 70, 85, 75]) == 80.0

    def test_empty_list_returns_zero(self):
        assert calculate_average([]) == 0.0

    def test_single_mark(self):
        assert calculate_average([50]) == 50.0


class TestGetLetterGrade:
    @pytest.mark.parametrize(
        "average,expected",
        [
            (100, "A"),
            (90, "A"),
            (89.9, "B"),
            (80, "B"),
            (79.9, "C"),
            (70, "C"),
            (69.9, "D"),
            (60, "D"),
            (59.9, "F"),
            (0, "F"),
        ],
    )
    def test_grade_boundaries(self, average, expected):
        assert get_letter_grade(average) == expected


class TestCalculateGradeResult:
    def test_all_subjects_used(self):
        marks = {s: 80.0 for s in SUBJECTS}
        result = calculate_grade_result(marks)
        assert len(result["marks_list"]) == 5
        assert result["average"] == 80.0
        assert result["grade"] == "B"

    def test_missing_subject_treated_as_zero(self):
        result = calculate_grade_result({"Math": 100})
        assert result["average"] == 20.0
        assert result["grade"] == "F"
