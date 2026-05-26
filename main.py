"""
Student Grade Management System
A beginner-friendly console app to manage student records and report cards.
"""

# Names of the 5 subjects (marks are stored in this order)
SUBJECTS = ["Math", "Science", "English", "History", "Computer"]

# All students are kept in this list; each student is a dictionary
students = []


def get_grade(average):
    """Return letter grade based on average marks (0–100)."""
    if average >= 90:
        return "A"
    if average >= 80:
        return "B"
    if average >= 70:
        return "C"
    if average >= 60:
        return "D"
    return "F"


def read_marks():
    """Ask the user for marks in all 5 subjects. Returns a list of 5 numbers."""
    marks = []
    for subject in SUBJECTS:
        while True:
            try:
                score = float(input(f"  Enter marks for {subject} (0–100): "))
                if 0 <= score <= 100:
                    marks.append(score)
                    break
                print("  Marks must be between 0 and 100. Try again.")
            except ValueError:
                print("  Please enter a valid number.")
    return marks


def calculate_average(marks):
    """Calculate average of a list of marks."""
    return sum(marks) / len(marks)


def add_student():
    """Add a new student with details and marks for 5 subjects."""
    print("\n--- Add Student ---")
    name = input("Student name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return

    roll = input("Roll number: ").strip()
    if not roll:
        print("Roll number cannot be empty.")
        return

    # Check for duplicate roll number
    for student in students:
        if student["roll"] == roll:
            print(f"Roll number {roll} already exists.")
            return

    print("Enter marks for each subject:")
    marks = read_marks()
    average = calculate_average(marks)
    grade = get_grade(average)

    student = {
        "name": name,
        "roll": roll,
        "marks": marks,
        "average": average,
        "grade": grade,
    }
    students.append(student)
    print(f"\nStudent {name} added successfully!")
    print(f"Average: {average:.2f}  |  Grade: {grade}")


def display_report_card(student):
    """Print a formatted report card for one student."""
    print("\n" + "=" * 40)
    print("           REPORT CARD")
    print("=" * 40)
    print(f"  Name       : {student['name']}")
    print(f"  Roll No.   : {student['roll']}")
    print("-" * 40)
    print("  Subject          Marks")
    print("-" * 40)
    for subject, mark in zip(SUBJECTS, student["marks"]):
        print(f"  {subject:<16} {mark:>6.1f}")
    print("-" * 40)
    print(f"  Average    : {student['average']:>6.2f}")
    print(f"  Grade      : {student['grade']:>6}")
    print("=" * 40)


def show_report_card():
    """Find a student by roll number and show their report card."""
    if not students:
        print("\nNo students in the system. Add a student first.")
        return

    roll = input("\nEnter roll number: ").strip()
    for student in students:
        if student["roll"] == roll:
            display_report_card(student)
            return
    print(f"No student found with roll number {roll}.")


def list_students():
    """Show a short summary of all students."""
    if not students:
        print("\nNo students in the system yet.")
        return

    print("\n--- All Students ---")
    print(f"{'Roll':<10} {'Name':<20} {'Average':>8} {'Grade':>6}")
    print("-" * 46)
    for student in students:
        print(
            f"{student['roll']:<10} "
            f"{student['name']:<20} "
            f"{student['average']:>8.2f} "
            f"{student['grade']:>6}"
        )


def show_menu():
    """Display the main menu."""
    print("\n" + "=" * 40)
    print("  STUDENT GRADE MANAGEMENT SYSTEM")
    print("=" * 40)
    print("  1. Add student")
    print("  2. View report card")
    print("  3. List all students")
    print("  4. Exit")
    print("=" * 40)


def main():
    """Run the program until the user chooses to exit."""
    print("Welcome to the Student Grade Management System!")
    print(f"Each student has marks for: {', '.join(SUBJECTS)}")

    while True:
        show_menu()
        choice = input("Enter your choice (1–4): ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            show_report_card()
        elif choice == "3":
            list_students()
        elif choice == "4":
            print("\nThank you for using the system. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
