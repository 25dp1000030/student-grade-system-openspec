"""
Grade calculation module.
Computes average marks and assigns letter grades (A–F).
"""

SUBJECTS = ["Math", "Science", "English", "History", "Computer"]

# Grade scale: (minimum average, letter grade)
GRADE_SCALE = [
    (90, "A"),
    (80, "B"),
    (70, "C"),
    (60, "D"),
    (0, "F"),
]


def calculate_average(marks):
    """Return the average of a list of numeric marks."""
    if not marks:
        return 0.0
    return sum(marks) / len(marks)


def get_letter_grade(average):
    """Return letter grade (A–F) from average percentage."""
    for minimum, letter in GRADE_SCALE:
        if average >= minimum:
            return letter
    return "F"


def calculate_grade_result(marks_by_subject):
    """
    Calculate average and letter grade from a subject -> marks dict.
    Returns dict with marks_list, average, and grade.
    """
    marks_list = [float(marks_by_subject.get(subject, 0)) for subject in SUBJECTS]
    average = calculate_average(marks_list)
    return {
        "marks_list": marks_list,
        "average": average,
        "grade": get_letter_grade(average),
    }
