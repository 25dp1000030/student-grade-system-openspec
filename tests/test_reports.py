"""Tests for report card generation (reports.py)."""

import tempfile
from pathlib import Path

from grades import SUBJECTS
from reports import build_report, format_report_card, save_report_card

SAMPLE_STUDENT = {
    "name": "Alice",
    "roll_number": "101",
    "marks": {s: 80.0 for s in SUBJECTS},
    "average": 80.0,
    "grade": "B",
}


class TestBuildReport:
    def test_report_contains_all_subjects(self):
        report = build_report(SAMPLE_STUDENT)
        assert report["name"] == "Alice"
        assert report["roll_number"] == "101"
        assert len(report["subjects"]) == 5
        assert report["total_subjects"] == 5
        assert report["total_marks"] == 400.0
        assert report["average"] == 80.0
        assert report["grade"] == "B"


class TestFormatReportCard:
    def test_format_includes_key_fields(self):
        text = format_report_card(SAMPLE_STUDENT)
        assert "REPORT CARD" in text
        assert "Alice" in text
        assert "101" in text
        assert "Math" in text
        assert "80.0" in text
        assert "Grade" in text


class TestSaveReportCard:
    def test_save_creates_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "report_101.txt"
            save_report_card(SAMPLE_STUDENT, str(path))
            assert path.exists()
            content = path.read_text(encoding="utf-8")
            assert "Alice" in content
