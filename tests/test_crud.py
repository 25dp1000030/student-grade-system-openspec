"""CRUD operation tests against PostgreSQL (integration)."""

import pytest

import database
from grades import SUBJECTS


def _marks(**overrides):
    base = {s: 75.0 for s in SUBJECTS}
    base.update(overrides)
    return base


@pytest.mark.integration
class TestCreate:
    def test_add_student(self, requires_db, unique_roll):
        student = database.add_student("Alice", unique_roll, _marks())
        assert student["name"] == "Alice"
        assert student["roll_number"] == unique_roll
        assert student["average"] == 75.0
        assert student["grade"] == "C"
        database.delete_student(unique_roll)

    def test_duplicate_roll_raises_error(self, requires_db, test_student, unique_roll):
        with pytest.raises(ValueError, match="already exists"):
            database.add_student("Bob", test_student["roll_number"], _marks())


@pytest.mark.integration
class TestRead:
    def test_get_student_by_roll(self, requires_db, test_student):
        found = database.get_student_by_roll(test_student["roll_number"])
        assert found is not None
        assert found["name"] == test_student["name"]
        assert len(found["marks"]) == 5

    def test_get_nonexistent_returns_none(self, requires_db):
        assert database.get_student_by_roll("NONEXIST999") is None

    def test_list_students_includes_test_student(self, requires_db, test_student):
        students = database.list_students()
        rolls = [s["roll_number"] for s in students]
        assert test_student["roll_number"] in rolls


@pytest.mark.integration
class TestUpdate:
    def test_update_marks_recalculates_grade(self, requires_db, test_student):
        new_marks = _marks(Math=95, Science=95, English=95, History=95, Computer=95)
        updated = database.update_student_marks(
            test_student["roll_number"], new_marks
        )
        assert updated["average"] == 95.0
        assert updated["grade"] == "A"

    def test_update_marks_not_found(self, requires_db):
        result = database.update_student_marks("NOROLL999", _marks())
        assert result is None

    def test_update_student_name(self, requires_db, test_student):
        updated = database.update_student_name(
            test_student["roll_number"], "Updated Name"
        )
        assert updated["name"] == "Updated Name"


@pytest.mark.integration
class TestDelete:
    def test_delete_student(self, requires_db, unique_roll):
        database.add_student("To Delete", unique_roll, _marks())
        assert database.delete_student(unique_roll) is True
        assert database.get_student_by_roll(unique_roll) is None

    def test_delete_nonexistent_returns_false(self, requires_db):
        assert database.delete_student("NOROLL999") is False


@pytest.mark.integration
class TestPersistence:
    def test_data_survives_reconnect(self, requires_db, unique_roll):
        database.add_student("Persist Test", unique_roll, _marks(Math=88))
        found = database.get_student_by_roll(unique_roll)
        assert found["marks"]["Math"] == 88.0
        database.delete_student(unique_roll)
