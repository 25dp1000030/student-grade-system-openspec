# Student Grade Management System

A Python console application with **PostgreSQL** storage for managing student academic records: add students, store marks, calculate grades, generate report cards, and maintain records over time.

## Features

| Feature | Description |
|---------|-------------|
| **Add student records** | Name, roll number, and marks for five subjects |
| **Store marks** | Persisted in PostgreSQL (`subject_marks` table) |
| **Calculate grades** | Average and letter grade (A–F) computed automatically |
| **Report cards** | Formatted view by roll number |
| **Manage records** | List, update marks, or delete students |

## Subjects

Math, Science, English, History, Computer (0–100 marks each)

## Grade scale

| Average (%) | Grade |
|-------------|-------|
| 90 – 100    | A     |
| 80 – 89     | B     |
| 70 – 79     | C     |
| 60 – 69     | D     |
| Below 60    | F     |

## Requirements

- Python 3.9+
- PostgreSQL 12+

## Setup

### 1. Create the database

```sql
CREATE DATABASE grade_db;
```

Or in `psql`:

```bash
psql -U postgres -c "CREATE DATABASE grade_db;"
```

### 2. Install Python dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure connection

Copy the example env file and edit your credentials:

```bash
copy .env.example .env
```

On Linux/macOS: `cp .env.example .env`

| Variable     | Default     | Description        |
|--------------|-------------|--------------------|
| `DB_HOST`    | localhost   | PostgreSQL host    |
| `DB_PORT`    | 5432        | Port               |
| `DB_NAME`    | grade_db    | Database name      |
| `DB_USER`    | postgres    | Username           |
| `DB_PASSWORD`| postgres    | Password           |

Tables are created automatically on first run (`schema.sql`). You can also apply the schema manually:

```bash
psql -U postgres -d grade_db -f schema.sql
```

### 4. Run the application

```bash
python main.py
```

## Menu

| # | Action | CRUD |
|---|--------|------|
| 1 | Add student | Create |
| 2 | View student | Read |
| 3 | View report card (optional save to file) | Read |
| 4 | List all students | Read |
| 5 | Update marks | Update |
| 6 | Update student name | Update |
| 7 | Delete student | Delete |
| 8 | Exit | — |

## Project structure

```
student-grade-system-openspec/
├── main.py           # Menu-driven interface (entry point)
├── database.py       # PostgreSQL CRUD operations
├── grades.py         # Average and letter grade calculation
├── reports.py        # Report card generation and export
├── validation.py   # Input validation helpers
├── tests/            # Automated pytest suite
├── schema.sql        # Table definitions
├── requirements.txt  # Python packages
├── .env.example      # Connection template
└── README.md
```

## Database design

- **students** — `id`, `name`, `roll_number` (unique), `created_at`
- **subject_marks** — `student_id`, `subject`, `marks` (one row per subject per student)

Indexes on `roll_number` and `student_id` support fast lookups when listing or generating report cards.

## Testing

```bash
pip install -r requirements-dev.txt
pytest                  # all tests
pytest -m "not integration"   # unit tests only (no database)
```

| Test file | Covers |
|-----------|--------|
| `tests/test_grades.py` | Average and letter grade calculation |
| `tests/test_validation.py` | Input validation (marks, name, roll) |
| `tests/test_reports.py` | Report card build and export |
| `tests/test_crud.py` | PostgreSQL Create, Read, Update, Delete |

Full test case catalog: [openspec/testing.md](openspec/testing.md)

## Specification

| Document | Contents |
|----------|----------|
| [specs/sdd.md](specs/sdd.md) | **Software Design Document (SDD)** — architecture, modules, schema, flows, flowcharts |
| [openspec/requirements.md](openspec/requirements.md) | Functional, non-functional, hardware, software, and user requirements |
| [openspec/design.md](openspec/design.md) | Design specification (Opsx) |
| [openspec/tasks.md](openspec/tasks.md) | Phased project tasks: Planning, Design, Developing, Testing, Deployment |
| [openspec/implementation.md](openspec/implementation.md) | Code structure, CRUD mapping, run instructions |
| [openspec/testing.md](openspec/testing.md) | Test cases, validation tests, CRUD tests, acceptance checklist |

## Notes

- Roll numbers must be unique.
- Deleting a student removes all associated marks (foreign key with `ON DELETE CASCADE`).
- Data persists in PostgreSQL across application restarts.
