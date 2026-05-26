# Software Design Document (SDD)

## Student Grade Management System

| Field | Detail |
|-------|--------|
| **Project** | Student Grade Management System |
| **Document** | Software Design Document (SDD) |
| **Version** | 1.0 |
| **Technology** | Python 3.9+, PostgreSQL 12+ |
| **Methodology** | Spec-Driven Development (SDD) |

**Related documents:**

- [openspec/requirements.md](../openspec/requirements.md) — Requirements specification  
- [openspec/testing.md](../openspec/testing.md) — Test cases and validation  
- [openspec/implementation.md](../openspec/implementation.md) — Implementation mapping  

---

## Table of contents

1. [Introduction](#1-introduction)  
2. [System architecture](#2-system-architecture)  
3. [Module design](#3-module-design)  
4. [Database schema](#4-database-schema)  
5. [Program flow](#5-program-flow)  
6. [Flowcharts](#6-flowcharts)  
7. [Input validation design](#7-input-validation-design)  
8. [Report card design](#8-report-card-design)  
9. [Security and configuration](#9-security-and-configuration)  
10. [Traceability](#10-traceability)  

---

## 1. Introduction

### 1.1 Purpose

This Software Design Document describes the technical design of the **Student Grade Management System** — a console application that manages student academic records using Python and PostgreSQL.

### 1.2 Scope

- Add, view, update, and delete student records (CRUD)  
- Store marks for five subjects per student  
- Calculate average marks and letter grades (A–F)  
- Generate and optionally save report cards  
- Menu-driven terminal interface for teachers/administrators  

**Out of scope:** Web UI, multi-user concurrency, authentication, mobile clients.

### 1.3 Architectural style

**Three-layer architecture** with a separate domain and validation layer:

| Layer | Modules | Responsibility |
|-------|---------|----------------|
| Presentation | `main.py` | Menus, user input, handlers |
| Validation | `validation.py` | Input rules (marks, name, roll) |
| Data access | `database.py` | PostgreSQL CRUD, transactions |
| Domain | `grades.py` | Average and letter grade rules |
| Reporting | `reports.py` | Report card build and export |
| Persistence | `schema.sql`, PostgreSQL | Durable storage |

---

## 2. System architecture

### 2.1 High-level architecture diagram

```mermaid
flowchart TB
    subgraph Users
        U[Teacher / Administrator]
    end

    subgraph Application["Python Application"]
        MAIN[main.py<br/>Presentation]
        VAL[validation.py<br/>Input Validation]
        REP[reports.py<br/>Reports]
        DB[database.py<br/>Data Access]
        GR[grades.py<br/>Domain Logic]
        MAIN --> VAL
        MAIN --> REP
        MAIN --> DB
        REP --> GR
        DB --> GR
    end

    subgraph External
        ENV[.env]
        PG[(PostgreSQL<br/>grade_db)]
    end

    U -->|Terminal| MAIN
    DB -->|psycopg2| PG
    DB -.-> ENV
```

### 2.2 Deployment view

```mermaid
flowchart LR
    subgraph Client["Client Machine"]
        PY[Python 3.9+]
        APP[Application modules]
        PY --> APP
    end

    subgraph DBHost["Database Host"]
        PG[(PostgreSQL)]
    end

    APP -->|Port 5432| PG
```

**Typical setup:** Application and PostgreSQL on the same machine; connection via `.env`.

### 2.3 Design principles

| Principle | Implementation |
|-----------|----------------|
| Separation of concerns | No SQL in UI; grades in dedicated module |
| Single source of truth | Data only in PostgreSQL |
| Computed grades | Average/grade derived at read time, not stored |
| Fail-safe writes | Transaction commit/rollback in `get_connection()` |
| Testability | Pure functions in `grades.py`, `validation.py` |

---

## 3. Module design

### 3.1 Module dependency diagram

```mermaid
flowchart LR
    main[main.py]
    validation[validation.py]
    reports[reports.py]
    database[database.py]
    grades[grades.py]

    main --> validation
    main --> reports
    main --> database
    reports --> grades
    database --> grades
    validation --> grades
```

### 3.2 `main.py` — Presentation layer

| Function | Purpose |
|----------|---------|
| `main()` | Startup, DB init, menu loop |
| `show_menu()` | Display options 1–8 and student count |
| `read_marks()` | Prompt five marks using `validate_mark()` |
| `handle_add_student()` | Create student |
| `handle_view_student()` | Read single student |
| `handle_report_card()` | Display/save report |
| `handle_list_students()` | Read all students |
| `handle_update_marks()` | Update marks |
| `handle_update_name()` | Update name |
| `handle_delete_student()` | Delete with confirmation |

**Menu (CRUD mapping):**

| Option | Action | CRUD |
|--------|--------|------|
| 1 | Add student | Create |
| 2 | View student | Read |
| 3 | View report card | Read |
| 4 | List all students | Read |
| 5 | Update marks | Update |
| 6 | Update student name | Update |
| 7 | Delete student | Delete |
| 8 | Exit | — |

### 3.3 `validation.py` — Input validation

| Function | Returns | Rule |
|----------|---------|------|
| `validate_mark(value)` | `(bool, float\|str)` | Numeric, 0–100 |
| `validate_name(name)` | `(bool, str)` | Non-empty after strip |
| `validate_roll_number(roll)` | `(bool, str)` | Non-empty after strip |
| `validate_marks_dict(marks)` | `(bool, dict\|list)` | All 5 subjects valid |

### 3.4 `grades.py` — Domain logic

| Symbol | Purpose |
|--------|---------|
| `SUBJECTS` | `["Math", "Science", "English", "History", "Computer"]` |
| `GRADE_SCALE` | Thresholds for A–F |
| `calculate_average(marks)` | Arithmetic mean |
| `get_letter_grade(average)` | Map average → A–F |
| `calculate_grade_result(marks_dict)` | Full result dict |

**Grade scale:**

| Average (%) | Grade |
|-------------|-------|
| 90 – 100 | A |
| 80 – 89 | B |
| 70 – 79 | C |
| 60 – 69 | D |
| &lt; 60 | F |

### 3.5 `database.py` — Data access layer

| Function | CRUD | Description |
|----------|------|-------------|
| `init_database()` | — | Run `schema.sql` |
| `add_student()` | Create | Insert student + 5 marks |
| `get_student_by_roll()` | Read | One enriched record |
| `list_students()` | Read | All enriched records |
| `count_students()` | Read | Total count |
| `update_student_marks()` | Update | Update five marks |
| `update_student_name()` | Update | Change name |
| `delete_student()` | Delete | Remove student (CASCADE) |

**Enriched student object:**

```python
{
    "id": 1,
    "name": "Alice",
    "roll_number": "101",
    "marks": {"Math": 85.0, "Science": 90.0, ...},
    "marks_list": [85.0, 90.0, 78.0, 92.0, 88.0],
    "average": 86.6,
    "grade": "B"
}
```

### 3.6 `reports.py` — Report generation

| Function | Purpose |
|----------|---------|
| `build_report(student)` | Structured report dict |
| `format_report_card(student)` | Multi-line text report |
| `print_report_card(student)` | Console output |
| `save_report_card(student, path)` | Write `report_<roll>.txt` |

### 3.7 `schema.sql` — Database DDL

Defines `students`, `subject_marks`, indexes, constraints. Executed by `init_database()`.

---

## 4. Database schema

### 4.1 Entity-relationship diagram

```mermaid
erDiagram
    STUDENTS ||--o{ SUBJECT_MARKS : has

    STUDENTS {
        serial id PK
        varchar name
        varchar roll_number UK
        timestamp created_at
    }

    SUBJECT_MARKS {
        serial id PK
        int student_id FK
        varchar subject
        numeric marks
    }
```

### 4.2 Table: `students`

| Column | Type | Constraints |
|--------|------|-------------|
| `id` | SERIAL | PRIMARY KEY |
| `name` | VARCHAR(100) | NOT NULL |
| `roll_number` | VARCHAR(20) | NOT NULL, UNIQUE |
| `created_at` | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP |

**Index:** `idx_students_roll` on `roll_number`

### 4.3 Table: `subject_marks`

| Column | Type | Constraints |
|--------|------|-------------|
| `id` | SERIAL | PRIMARY KEY |
| `student_id` | INTEGER | FK → students(id) ON DELETE CASCADE |
| `subject` | VARCHAR(50) | NOT NULL |
| `marks` | NUMERIC(5,2) | NOT NULL, CHECK (0–100) |

**Unique:** `(student_id, subject)`  
**Index:** `idx_marks_student` on `student_id`

### 4.4 SQL definition

```sql
CREATE TABLE IF NOT EXISTS students (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    roll_number VARCHAR(20) NOT NULL UNIQUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS subject_marks (
    id SERIAL PRIMARY KEY,
    student_id INTEGER NOT NULL REFERENCES students(id) ON DELETE CASCADE,
    subject VARCHAR(50) NOT NULL,
    marks NUMERIC(5, 2) NOT NULL CHECK (marks >= 0 AND marks <= 100),
    UNIQUE (student_id, subject)
);
```

### 4.5 Data design notes

- One student has exactly **five** mark rows (one per subject).  
- **Grades are not stored** — computed in `_enrich_student()` for consistency.  
- **Roll number** is the business key for UI operations.  
- **CASCADE delete** removes marks when a student is deleted.

---

## 5. Program flow

### 5.1 Application startup

1. Run `python main.py`  
2. Load `.env` (via `database.py`)  
3. `init_database()` — connect and execute `schema.sql`  
4. On failure → print setup checklist and exit  
5. Enter main menu loop  

### 5.2 Main control loop

```
WHILE not exit:
    SHOW menu (1–8)
    READ choice
    DISPATCH to handler
```

### 5.3 Add student (Create)

1. Validate name and roll (`validation.py`)  
2. Check duplicate roll (`get_student_by_roll`)  
3. Read and validate five marks (`read_marks`)  
4. `add_student()` — INSERT student + 5 marks in one transaction  
5. Display average and grade  

### 5.4 View report card (Read)

1. Input roll number  
2. `get_student_by_roll()` → enrich with grades  
3. `print_report_card()` or save to file  

### 5.5 Update marks (Update)

1. Verify student exists  
2. Read new marks  
3. `update_student_marks()` — five UPDATEs  
4. Recalculate and display new average/grade  

### 5.6 Delete student (Delete)

1. Input roll, confirm (`y/n`)  
2. `delete_student()` — CASCADE removes marks  

### 5.7 Sequence diagram — add student

```mermaid
sequenceDiagram
    actor User
    participant Main as main.py
    participant Val as validation.py
    participant DB as database.py
    participant Gr as grades.py
    participant PG as PostgreSQL

    User->>Main: Option 1, enter data
    Main->>Val: validate_name, validate_roll
    Main->>DB: get_student_by_roll
    DB->>PG: SELECT
    PG-->>DB: not found
    Main->>Val: validate_mark (x5)
    Main->>DB: add_student
    DB->>PG: INSERT students
    DB->>PG: INSERT subject_marks x5
    DB->>Gr: calculate_grade_result
    Gr-->>DB: average, grade
    DB-->>Main: student dict
    Main->>User: Success message
```

---

## 6. Flowcharts

### 6.1 Main program flow

```mermaid
flowchart TD
    START([Start]) --> INIT[init_database]
    INIT -->|Fail| ERR[Print error, exit]
    INIT -->|OK| MENU[Show menu 1-8]
    MENU --> INPUT[Read choice]
    INPUT --> C{Choice?}
    C -->|1| ADD[Add student]
    C -->|2| VIEW[View student]
    C -->|3| REPORT[Report card]
    C -->|4| LIST[List all]
    C -->|5| UPD_M[Update marks]
    C -->|6| UPD_N[Update name]
    C -->|7| DEL[Delete student]
    C -->|8| EXIT([Exit])
    C -->|Other| INV[Invalid choice]
    ADD --> MENU
    VIEW --> MENU
    REPORT --> MENU
    LIST --> MENU
    UPD_M --> MENU
    UPD_N --> MENU
    DEL --> MENU
    INV --> MENU
```

### 6.2 Add student flow

```mermaid
flowchart TD
    A([Add student]) --> B[Input name, roll]
    B --> V[Validate name and roll]
    V -->|Invalid| E1[Show error]
    V -->|Valid| D{Roll exists?}
    D -->|Yes| E2[Duplicate roll error]
    D -->|No| F[read_marks x5]
    F --> G[add_student to PostgreSQL]
    G --> H[Compute average and grade]
    H --> I[Print success]
    E1 --> END([Menu])
    E2 --> END
    I --> END
```

### 6.3 Grade calculation flow

```mermaid
flowchart TD
    M([Five subject marks]) --> AVG[calculate_average]
    AVG --> G90{average >= 90?}
    G90 -->|Yes| A[A]
    G90 -->|No| G80{average >= 80?}
    G80 -->|Yes| B[B]
    G80 -->|No| G70{average >= 70?}
    G70 -->|Yes| C[C]
    G70 -->|No| G60{average >= 60?}
    G60 -->|Yes| D[D]
    G60 -->|No| F[F]
```

### 6.4 Database transaction flow

```mermaid
flowchart TD
    T([Write operation]) --> CONN[get_connection]
    CONN --> OP[Execute SQL]
    OP --> OK{Success?}
    OK -->|Yes| COMMIT[commit]
    OK -->|No| ROLL[rollback]
    COMMIT --> CLOSE[close]
    ROLL --> RAISE[raise error]
    CLOSE --> DONE([Return])
```

### 6.5 Report card flow

```mermaid
flowchart TD
    R([Report card]) --> I[Input roll]
    I --> Q[get_student_by_roll]
    Q --> F{Found?}
    F -->|No| NF[Not found]
    F -->|Yes| P[print_report_card]
    P --> S{Save to file?}
    S -->|y| SAVE[save_report_card]
    S -->|n| END([Menu])
    SAVE --> END
    NF --> END
```

---

## 7. Input validation design

Validation occurs at two levels:

| Level | Location | Purpose |
|-------|----------|---------|
| Application | `validation.py` | User-friendly checks before DB |
| Database | `CHECK (marks 0–100)`, `UNIQUE` | Enforce integrity at storage |

**Validation flow for marks:**

```
User input → validate_mark() → float 0–100 → database INSERT/UPDATE
```

See [openspec/testing.md](../openspec/testing.md) for test cases IV-01 through IV-15.

---

## 8. Report card design

**Report structure (`build_report`):**

| Field | Source |
|-------|--------|
| name, roll_number | student record |
| subjects[] | five entries with marks |
| total_marks | sum of five marks |
| average, grade | computed values |

**Output channels:**

- Console — `print_report_card()`  
- File — `report_<roll_number>.txt`  

---

## 9. Security and configuration

| Concern | Design |
|---------|--------|
| Credentials | Stored in `.env`, not in source code |
| SQL injection | Parameterized queries (`%s` placeholders) |
| Data integrity | FK, UNIQUE, CHECK constraints |
| Error handling | Transaction rollback on failure |

**Environment variables:**

| Variable | Default |
|----------|---------|
| `DB_HOST` | localhost |
| `DB_PORT` | 5432 |
| `DB_NAME` | grade_db |
| `DB_USER` | postgres |
| `DB_PASSWORD` | (required in `.env`) |

---

## 10. Traceability

### 10.1 Requirements → design

| Requirement | Design element |
|-------------|----------------|
| FR-01 – FR-05 | `add_student`, tables, `validation.py` |
| FR-06 – FR-07 | `grades.py`, `_enrich_student()` |
| FR-08 – FR-09 | `reports.py` |
| FR-10 | `list_students()` |
| FR-11 – FR-12 | `update_student_marks()` |
| FR-13 – FR-14 | `delete_student()`, CASCADE |
| FR-15 | `init_database()` |
| FR-16 | `main()` menu loop |

### 10.2 File structure

```
student-grade-system-openspec/
├── main.py                 # Presentation
├── database.py             # PostgreSQL CRUD
├── grades.py               # Grade calculation
├── reports.py              # Report cards
├── validation.py           # Input validation
├── schema.sql              # Database DDL
├── requirements.txt        # Runtime dependencies
├── requirements-dev.txt    # pytest
├── tests/                  # Automated tests
├── specs/
│   └── sdd.md              # This document
├── openspec/
│   ├── requirements.md
│   ├── design.md
│   ├── tasks.md
│   ├── implementation.md
│   └── testing.md
└── README.md
```

---

## Document approval

| Role | Name | Signature | Date |
|------|------|-----------|------|
| Author | | | |
| Reviewer | | | |

---

*End of Software Design Document*
