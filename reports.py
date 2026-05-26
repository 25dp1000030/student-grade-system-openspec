"""
Report card generation module.
Builds and formats student academic reports.
"""

from grades import SUBJECTS


def build_report(student):
    """
    Build a structured report from a student record.
    Expects keys: name, roll_number, marks, average, grade.
    """
    return {
        "name": student["name"],
        "roll_number": student["roll_number"],
        "subjects": [
            {"subject": subject, "marks": student["marks"].get(subject, 0.0)}
            for subject in SUBJECTS
        ],
        "average": student["average"],
        "grade": student["grade"],
        "total_subjects": len(SUBJECTS),
        "total_marks": sum(student["marks"].get(s, 0) for s in SUBJECTS),
    }


def format_report_card(student):
    """Return a formatted report card as a multi-line string."""
    report = build_report(student)
    lines = [
        "=" * 44,
        "              REPORT CARD",
        "=" * 44,
        f"  Name       : {report['name']}",
        f"  Roll No.   : {report['roll_number']}",
        "-" * 44,
        "  Subject          Marks",
        "-" * 44,
    ]
    for item in report["subjects"]:
        lines.append(f"  {item['subject']:<16} {item['marks']:>6.1f}")
    lines.extend(
        [
            "-" * 44,
            f"  Total Marks: {report['total_marks']:>6.1f}",
            f"  Average    : {report['average']:>6.2f}",
            f"  Grade      : {report['grade']:>6}",
            "=" * 44,
        ]
    )
    return "\n".join(lines)


def print_report_card(student):
    """Print the report card to the console."""
    print("\n" + format_report_card(student))


def save_report_card(student, filepath):
    """Save the report card to a text file. Returns the file path."""
    content = format_report_card(student)
    with open(filepath, "w", encoding="utf-8") as file:
        file.write(content + "\n")
    return filepath
