"""
PostgreSQL database layer.
Provides CRUD operations for students and marks.
"""

import os
from contextlib import contextmanager
from pathlib import Path

import psycopg2
from psycopg2 import errors as pg_errors
from psycopg2.extras import RealDictCursor
from dotenv import load_dotenv

from grades import SUBJECTS, calculate_grade_result

load_dotenv()

SCHEMA_FILE = Path(__file__).parent / "schema.sql"


def get_db_config():
    """Read database connection settings from environment variables."""
    return {
        "host": os.getenv("DB_HOST", "localhost"),
        "port": os.getenv("DB_PORT", "5432"),
        "dbname": os.getenv("DB_NAME", "grade_db"),
        "user": os.getenv("DB_USER", "postgres"),
        "password": os.getenv("DB_PASSWORD", "postgres"),
    }


@contextmanager
def get_connection():
    """Open a database connection; commit on success, rollback on error."""
    conn = psycopg2.connect(**get_db_config())
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def init_database():
    """Create tables and indexes if they do not exist."""
    sql = SCHEMA_FILE.read_text(encoding="utf-8")
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(sql)


def _marks_dict(rows):
    """Convert query rows to {subject: marks}."""
    return {row["subject"]: float(row["marks"]) for row in rows}


def _enrich_student(student_row, mark_rows):
    """Attach marks, average, and letter grade to a student row."""
    marks_by_subject = _marks_dict(mark_rows)
    grade_result = calculate_grade_result(marks_by_subject)
    return {
        "id": student_row["id"],
        "name": student_row["name"],
        "roll_number": student_row["roll_number"],
        "marks": marks_by_subject,
        "marks_list": grade_result["marks_list"],
        "average": grade_result["average"],
        "grade": grade_result["grade"],
    }


def _fetch_marks(cur, student_id):
    cur.execute(
        """
        SELECT subject, marks
        FROM subject_marks
        WHERE student_id = %s
        ORDER BY subject
        """,
        (student_id,),
    )
    return cur.fetchall()


# ---------------------------------------------------------------------------
# CREATE
# ---------------------------------------------------------------------------

def add_student(name, roll_number, marks_by_subject):
    """
    Create a new student with marks for all subjects.
    Raises ValueError if roll number already exists.
    """
    try:
        with get_connection() as conn:
            with conn.cursor(cursor_factory=RealDictCursor) as cur:
                cur.execute(
                    """
                    INSERT INTO students (name, roll_number)
                    VALUES (%s, %s)
                    RETURNING id, name, roll_number
                    """,
                    (name, roll_number),
                )
                student = cur.fetchone()

                for subject in SUBJECTS:
                    cur.execute(
                        """
                        INSERT INTO subject_marks (student_id, subject, marks)
                        VALUES (%s, %s, %s)
                        """,
                        (student["id"], subject, marks_by_subject[subject]),
                    )

                mark_rows = _fetch_marks(cur, student["id"])
                return _enrich_student(student, mark_rows)
    except pg_errors.UniqueViolation:
        raise ValueError(f"Roll number '{roll_number}' already exists.") from None


# ---------------------------------------------------------------------------
# READ
# ---------------------------------------------------------------------------

def get_student_by_roll(roll_number):
    """Read one student by roll number, or None if not found."""
    with get_connection() as conn:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute(
                """
                SELECT id, name, roll_number
                FROM students
                WHERE roll_number = %s
                """,
                (roll_number,),
            )
            student = cur.fetchone()
            if not student:
                return None
            mark_rows = _fetch_marks(cur, student["id"])
            return _enrich_student(student, mark_rows)


def list_students():
    """Read all students with marks, averages, and grades."""
    with get_connection() as conn:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute(
                """
                SELECT id, name, roll_number
                FROM students
                ORDER BY roll_number
                """
            )
            students = cur.fetchall()
            return [
                _enrich_student(s, _fetch_marks(cur, s["id"])) for s in students
            ]


def count_students():
    """Return total number of students in the database."""
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT COUNT(*) FROM students")
            return cur.fetchone()[0]


# ---------------------------------------------------------------------------
# UPDATE
# ---------------------------------------------------------------------------

def update_student_marks(roll_number, marks_by_subject):
    """Update marks for an existing student. Returns None if not found."""
    with get_connection() as conn:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute(
                "SELECT id, name, roll_number FROM students WHERE roll_number = %s",
                (roll_number,),
            )
            student = cur.fetchone()
            if not student:
                return None

            for subject in SUBJECTS:
                cur.execute(
                    """
                    UPDATE subject_marks
                    SET marks = %s
                    WHERE student_id = %s AND subject = %s
                    """,
                    (marks_by_subject[subject], student["id"], subject),
                )

            mark_rows = _fetch_marks(cur, student["id"])
            return _enrich_student(student, mark_rows)


def update_student_name(roll_number, new_name):
    """Update a student's name. Returns None if not found."""
    with get_connection() as conn:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute(
                """
                UPDATE students
                SET name = %s
                WHERE roll_number = %s
                RETURNING id, name, roll_number
                """,
                (new_name, roll_number),
            )
            student = cur.fetchone()
            if not student:
                return None
            mark_rows = _fetch_marks(cur, student["id"])
            return _enrich_student(student, mark_rows)


# ---------------------------------------------------------------------------
# DELETE
# ---------------------------------------------------------------------------

def delete_student(roll_number):
    """Delete a student and all marks (CASCADE). Returns True if deleted."""
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "DELETE FROM students WHERE roll_number = %s",
                (roll_number,),
            )
            return cur.rowcount > 0
