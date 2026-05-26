"""
Input validation helpers for student records and marks.
"""

from grades import SUBJECTS


def validate_mark(value):
    """
    Validate a single subject mark.
    Returns (True, float_value) or (False, error_message).
    """
    try:
        mark = float(value)
    except (TypeError, ValueError):
        return False, "Please enter a valid number."
    if not 0 <= mark <= 100:
        return False, "Marks must be between 0 and 100."
    return True, mark


def validate_name(name):
    """Validate student name. Returns (True, name) or (False, error)."""
    if name is None or not str(name).strip():
        return False, "Name cannot be empty."
    return True, str(name).strip()


def validate_roll_number(roll_number):
    """Validate roll number. Returns (True, roll) or (False, error)."""
    if roll_number is None or not str(roll_number).strip():
        return False, "Roll number cannot be empty."
    return True, str(roll_number).strip()


def validate_marks_dict(marks):
    """
    Validate marks for all required subjects.
    Returns (True, cleaned_dict) or (False, list of errors).
    """
    if not isinstance(marks, dict):
        return False, ["Marks must be a dictionary."]

    errors = []
    cleaned = {}

    for subject in SUBJECTS:
        if subject not in marks:
            errors.append(f"Missing marks for {subject}.")
            continue
        ok, result = validate_mark(marks[subject])
        if ok:
            cleaned[subject] = result
        else:
            errors.append(f"{subject}: {result}")

    if errors:
        return False, errors
    return True, cleaned
