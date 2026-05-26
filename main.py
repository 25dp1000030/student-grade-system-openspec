"""
Student Grade Management System
Menu-driven console application with PostgreSQL backend.

Run: python main.py
"""

import sys

from database import (
    add_student,
    count_students,
    delete_student,
    get_student_by_roll,
    init_database,
    list_students,
    update_student_marks,
    update_student_name,
)
from grades import SUBJECTS
from reports import print_report_card, save_report_card
from validation import validate_mark, validate_name, validate_roll_number

_db_ready = False


def read_marks():
    """Prompt the user for marks in all five subjects."""
    marks = {}
    for subject in SUBJECTS:
        while True:
            raw = input(f"  {subject} (0-100): ")
            ok, result = validate_mark(raw)
            if ok:
                marks[subject] = result
                break
            print(f"  {result}")
    return marks


def handle_add_student():
    """CREATE — Add a new student record."""
    print("\n--- Add Student (Create) ---")
    name_input = input("Student name: ")
    roll_input = input("Roll number: ")

    ok, name = validate_name(name_input)
    if not ok:
        print(name)
        return
    ok, roll = validate_roll_number(roll_input)
    if not ok:
        print(roll)
        return

    print("Enter marks for each subject:")
    marks = read_marks()

    try:
        student = add_student(name, roll, marks)
    except ValueError as err:
        print(f"Error: {err}")
        return

    print(f"\nStudent '{student['name']}' added successfully.")
    print(f"Average: {student['average']:.2f}  |  Grade: {student['grade']}")


def handle_view_student():
    """READ — View one student by roll number."""
    roll = input("\nEnter roll number: ").strip()
    student = get_student_by_roll(roll)
    if not student:
        print(f"No student found with roll number {roll}.")
        return

    print(f"\n--- Student Details ---")
    print(f"  Name     : {student['name']}")
    print(f"  Roll No. : {student['roll_number']}")
    print(f"  Average  : {student['average']:.2f}")
    print(f"  Grade    : {student['grade']}")
    for subject in SUBJECTS:
        print(f"  {subject:<12}: {student['marks'].get(subject, 0):.1f}")


def handle_report_card():
    """READ — Generate and display a report card."""
    roll = input("\nEnter roll number for report card: ").strip()
    student = get_student_by_roll(roll)
    if not student:
        print(f"No student found with roll number {roll}.")
        return

    print_report_card(student)

    save = input("\nSave report to file? (y/n): ").strip().lower()
    if save == "y":
        filename = f"report_{roll}.txt"
        path = save_report_card(student, filename)
        print(f"Report saved to: {path}")


def handle_list_students():
    """READ — List all students."""
    students = list_students()
    if not students:
        print("\nNo students in the database.")
        return

    print(f"\n--- All Students ({len(students)} total) ---")
    print(f"{'Roll':<12} {'Name':<22} {'Average':>8} {'Grade':>6}")
    print("-" * 50)
    for student in students:
        print(
            f"{student['roll_number']:<12} "
            f"{student['name']:<22} "
            f"{student['average']:>8.2f} "
            f"{student['grade']:>6}"
        )


def handle_update_marks():
    """UPDATE — Change subject marks."""
    roll = input("\nEnter roll number: ").strip()
    if not get_student_by_roll(roll):
        print(f"No student found with roll number {roll}.")
        return

    print("Enter new marks:")
    marks = read_marks()
    student = update_student_marks(roll, marks)
    print(f"\nMarks updated for {student['name']}.")
    print(f"Average: {student['average']:.2f}  |  Grade: {student['grade']}")


def handle_update_name():
    """UPDATE — Change student name."""
    roll = input("\nEnter roll number: ").strip()
    new_name = input("New name: ").strip()
    if not new_name:
        print("Name cannot be empty.")
        return

    student = update_student_name(roll, new_name)
    if student:
        print(f"Name updated to '{student['name']}'.")
    else:
        print(f"No student found with roll number {roll}.")


def handle_delete_student():
    """DELETE — Remove a student record."""
    roll = input("\nEnter roll number to delete: ").strip()
    confirm = input(f"Delete student {roll}? (y/n): ").strip().lower()
    if confirm != "y":
        print("Delete cancelled.")
        return

    if delete_student(roll):
        print("Student record deleted successfully.")
    else:
        print(f"No student found with roll number {roll}.")


def show_menu():
    """Display the main menu."""
    total = count_students() if _db_ready else "?"
    print("\n" + "=" * 48)
    print("     STUDENT GRADE MANAGEMENT SYSTEM")
    print("=" * 48)
    print(f"  Students in database: {total}")
    print("-" * 48)
    print("  1. Add student          (Create)")
    print("  2. View student         (Read)")
    print("  3. View report card     (Read)")
    print("  4. List all students    (Read)")
    print("  5. Update marks         (Update)")
    print("  6. Update student name  (Update)")
    print("  7. Delete student       (Delete)")
    print("  8. Exit")
    print("=" * 48)


def main():
    """Application entry point."""
    global _db_ready

    print("=" * 48)
    print("  Student Grade Management System")
    print("  Python + PostgreSQL")
    print("=" * 48)
    print(f"Subjects: {', '.join(SUBJECTS)}")

    try:
        init_database()
        _db_ready = True
        print("Database connected and ready.\n")
    except Exception as exc:
        print(f"\nCould not connect to PostgreSQL: {exc}")
        print("\nSetup checklist:")
        print("  1. Install PostgreSQL and create database: grade_db")
        print("  2. Copy .env.example to .env and set DB_PASSWORD")
        print("  3. Run: pip install -r requirements.txt")
        sys.exit(1)

    while True:
        try:
            show_menu()
            choice = input("Enter choice (1-8): ").strip()

            if choice == "1":
                handle_add_student()
            elif choice == "2":
                handle_view_student()
            elif choice == "3":
                handle_report_card()
            elif choice == "4":
                handle_list_students()
            elif choice == "5":
                handle_update_marks()
            elif choice == "6":
                handle_update_name()
            elif choice == "7":
                handle_delete_student()
            elif choice == "8":
                print("\nThank you for using the system. Goodbye!")
                break
            else:
                print("Invalid choice. Please enter 1 to 8.")

        except KeyboardInterrupt:
            print("\n\nInterrupted. Goodbye!")
            break
        except Exception as exc:
            print(f"\nAn error occurred: {exc}")


if __name__ == "__main__":
    main()
