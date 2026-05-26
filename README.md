# Student Grade Management System

A beginner-friendly Python console application to manage student records, store marks for five subjects, calculate averages, assign letter grades, and print report cards.

## Features

- **Add student details** — name and roll number
- **Store marks** — five subjects: Math, Science, English, History, Computer
- **Calculate average** — automatic when marks are entered
- **Assign grades** — letter grade from average (A–F)
- **Display report card** — formatted summary for any student
- **List all students** — quick overview with average and grade

## Grade scale

| Average (%) | Grade |
|-------------|-------|
| 90 – 100    | A     |
| 80 – 89     | B     |
| 70 – 79     | C     |
| 60 – 69     | D     |
| Below 60    | F     |

## Requirements

- Python 3.7 or newer (no extra packages needed)

## How to run

```bash
python main.py
```

## Menu options

1. **Add student** — enter name, roll number, and marks (0–100) for each subject  
2. **View report card** — enter a roll number to see the full report  
3. **List all students** — see every student with average and grade  
4. **Exit** — close the program  

## Example session

```
Welcome to the Student Grade Management System!
Each student has marks for: Math, Science, English, History, Computer

========================================
  STUDENT GRADE MANAGEMENT SYSTEM
========================================
  1. Add student
  2. View report card
  3. List all students
  4. Exit
========================================
Enter your choice (1–4): 1

--- Add Student ---
Student name: Alice
Roll number: 101
Enter marks for each subject:
  Enter marks for Math (0–100): 85
  ...
```

## Project structure

```
student-grade-system-openspec/
├── main.py      # Application entry point (run this file)
└── README.md    # This file
```

## Notes

- Data is stored in memory only; it is cleared when you close the program.
- Roll numbers must be unique.
- Marks must be between 0 and 100.
