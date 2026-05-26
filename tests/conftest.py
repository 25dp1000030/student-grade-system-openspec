"""Shared pytest fixtures."""

import sys
import uuid
from pathlib import Path

import pytest

# Allow imports from project root (database, grades, etc.)
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import database
from grades import SUBJECTS


def _db_available():
    """Return True if PostgreSQL is reachable."""
    try:
        database.init_database()
        with database.get_connection():
            pass
        return True
    except Exception:
        return False


DB_AVAILABLE = _db_available()


def pytest_configure(config):
    config.addinivalue_line(
        "markers", "integration: tests that require PostgreSQL"
    )


@pytest.fixture
def requires_db():
    """Skip test when database is not available."""
    if not DB_AVAILABLE:
        pytest.skip("PostgreSQL not available — set .env and start grade_db")


@pytest.fixture
def sample_marks():
    """Valid marks for all five subjects."""
    return {subject: 75.0 for subject in SUBJECTS}


@pytest.fixture
def unique_roll():
    """Unique roll number for isolated CRUD tests."""
    return f"TST{uuid.uuid4().hex[:8].upper()}"


@pytest.fixture
def test_student(requires_db, unique_roll, sample_marks):
    """Create a student before test and delete after."""
    student = database.add_student("Test Student", unique_roll, sample_marks)
    yield student
    database.delete_student(unique_roll)
