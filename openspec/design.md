# Student Grade Management System — Design Specification

**Project:** Student Grade Management System  
**Technology:** Python 3.9+, PostgreSQL 12+  
**Version:** 1.0  
**Document type:** Design (Opsx)  
**Related:** [requirements.md](requirements.md)

---

## 1. System Architecture

### 1.1 Architectural style

The system uses a **three-layer architecture** with a console presentation layer, a business/data-access layer, and a PostgreSQL persistence layer. There is no web server or API tier; the user interacts directly with a Python CLI.

| Layer | Component | Responsibility |
|-------|-----------|----------------|
| **Presentation** | `main.py` | Menus, user input, validation prompts, report card display |
| **Business / data access** | `database.py` | CRUD operations, transactions, connection management |
| **Domain logic** | `grades.py` | Subject list, average calculation, letter grade rules |
| **Persistence** | PostgreSQL + `schema.sql` | Durable storage of students and marks |

### 1.2 System context diagram

```mermaid
flowchart TB
    subgraph Users
        T[Teacher / Administrator]
    end

    subgraph Application["Python Application"]
        MAIN[main.py<br/>Presentation Layer]
        DB_MOD[database.py<br/>Data Access Layer]
        GR[grades.py<br/>Domain Logic]
        MAIN --> DB_MOD
        DB_MOD --> GR
    end

    subgraph External
        ENV[.env<br/>Configuration]
        PG[(PostgreSQL<br/>grade_db)]
    end

    T -->|Keyboard / Terminal| MAIN
    DB_MOD -->|psycopg2| PG
    DB_MOD -.->|load_dotenv| ENV
```

### 1.3 Deployment view

```mermaid
flowchart LR
    subgraph ClientMachine["Client Machine"]
        PY[Python Runtime]
        APP[main.py + modules]
        PY --> APP
    end

    subgraph DatabaseHost["Database Host (same or remote)"]
        PG[(PostgreSQL)]
    end

    APP -->|TCP 5432| PG
```

**Typical deployment:** Both application and PostgreSQL run on the same machine (development or small school lab). For larger setups, PostgreSQL may run on a dedicated server; connection details are supplied via `.env`.

### 1.4 Design principles

- **Separation of concerns** — UI does not contain SQL; grading rules live in one module.
- **Single source of truth** — Marks and identity persist only in PostgreSQL.
- **Computed grades** — Average and letter grade are derived at read time (not stored in DB), ensuring consistency after mark updates.
- **Fail-safe writes** — Transactions commit on success and roll back on error.

---

## 2. Module Design

### 2.1 Module overview

```mermaid
flowchart LR
    main[main.py]
    database[database.py]
    grades[grades.py]
    schema[schema.sql]
    dotenv[python-dotenv]
    psycopg2[psycopg2]

    main --> database
    main --> grades
    database --> grades
    database --> schema
    database --> psycopg2
    database --> dotenv
```

### 2.2 `main.py` — Presentation layer

| Function | Purpose |
|----------|---------|
| `main()` | Entry point; initializes DB; runs menu loop |
| `show_menu()` | Displays numbered options 1–6 |
| `read_marks()` | Prompts for five subject marks with validation |
| `print_report_card(student)` | Formats and prints report card to console |
| `handle_add_student()` | Orchestrates add flow |
| `handle_report_card()` | Lookup by roll and display report |
| `handle_list_students()` | Tabular summary of all students |
| `handle_update_marks()` | Update marks for existing roll |
| `handle_delete_student()` | Delete by roll number |

**Dependencies:** `database`, `grades.SUBJECTS`  
**Does not:** Execute SQL directly or implement grade rules.

### 2.3 `grades.py` — Domain logic

| Symbol | Type | Purpose |
|--------|------|---------|
| `SUBJECTS` | `list[str]` | Fixed list of five subject names |
| `calculate_average(marks)` | function | Arithmetic mean of mark values |
| `get_letter_grade(average)` | function | Maps average % to A–F |

**Dependencies:** None (pure Python)  
**Used by:** `database.py` (enrichment), `main.py` (display order)

### 2.4 `database.py` — Data access layer

| Function | Visibility | Purpose |
|----------|------------|---------|
| `get_db_config()` | public | Build connection dict from environment |
| `get_connection()` | public | Context manager: connect, commit/rollback, close |
| `init_database()` | public | Execute `schema.sql` on startup |
| `add_student(name, roll, marks)` | public | Insert student + 5 mark rows |
| `get_student_by_roll(roll)` | public | Fetch one enriched student or `None` |
| `list_students()` | public | Fetch all enriched students |
| `update_student_marks(roll, marks)` | public | Update marks; return enriched student |
| `delete_student(roll)` | public | Delete student; cascade marks |
| `_fetch_marks(cur, student_id)` | private | SELECT marks for one student |
| `_marks_dict(rows)` | private | Convert rows to `{subject: marks}` |
| `_enrich_student(row, marks)` | private | Attach average, grade, marks dict |

**Student record shape (returned to UI):**

```python
{
    "id": int,
    "name": str,
    "roll_number": str,
    "marks": {"Math": 85.0, ...},
    "marks_list": [85.0, 90.0, ...],
    "average": 86.6,
    "grade": "B",
}
```

### 2.5 `schema.sql` — Database definition

DDL for tables and indexes. Loaded by `init_database()` and optionally run manually via `psql`.

### 2.6 Configuration

| File | Role |
|------|------|
| `.env` | Runtime secrets and DB connection (not committed) |
| `.env.example` | Template for required variables |

---

## 3. Database Schema

### 3.1 Entity-relationship diagram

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

### 3.2 Table: `students`

Stores core student identity.

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| `id` | `SERIAL` | PRIMARY KEY | Surrogate key |
| `name` | `VARCHAR(100)` | NOT NULL | Student full name |
| `roll_number` | `VARCHAR(20)` | NOT NULL, UNIQUE | External identifier for lookup |
| `created_at` | `TIMESTAMP` | DEFAULT `CURRENT_TIMESTAMP` | Record creation time |

**Index:** `idx_students_roll` on `roll_number` — fast report card and update/delete by roll.

### 3.3 Table: `subject_marks`

Stores one mark per subject per student (normalized; five rows per student).

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| `id` | `SERIAL` | PRIMARY KEY | Surrogate key |
| `student_id` | `INTEGER` | NOT NULL, FK → `students(id)` ON DELETE CASCADE | Owner |
| `subject` | `VARCHAR(50)` | NOT NULL | e.g. `Math`, `Science` |
| `marks` | `NUMERIC(5,2)` | NOT NULL, CHECK 0–100 | Subject score |

**Unique:** `(student_id, subject)` — prevents duplicate subject rows per student.  
**Index:** `idx_marks_student` on `student_id` — fast mark retrieval when listing or enriching records.

### 3.4 Referential integrity

```mermaid
flowchart TD
    DEL[DELETE FROM students<br/>WHERE roll_number = ?]
    DEL --> CASCADE[CASCADE DELETE]
    CASCADE --> SM[subject_marks rows<br/>for that student_id removed]
```

### 3.5 Data cardinality

| Relationship | Cardinality |
|--------------|-------------|
| Student → subject marks | 1 : 5 (exactly five subjects per student at insert) |
| Subject mark → student | N : 1 |

### 3.6 Design notes

- **Grades not stored** — `average` and letter `grade` are computed in `_enrich_student()` using `grades.py`, so the grade scale can change without migrating stored grades.
- **Roll number as business key** — UI and most operations use `roll_number`; `id` is internal.

---

## 4. Program Flow

### 4.1 Application startup

1. User runs `python main.py`.
2. `main()` prints welcome message and subject list.
3. `init_database()` loads `.env`, connects to PostgreSQL, executes `schema.sql`.
4. On connection failure → error message and `sys.exit(1)`.
5. On success → enter main menu loop.

### 4.2 Main control loop

1. Display menu (options 1–6).
2. Read user choice.
3. Dispatch to handler or exit on choice `6`.
4. Repeat until exit.

### 4.3 Add student flow

1. Prompt name and roll number.
2. Validate non-empty fields.
3. `get_student_by_roll(roll)` — if exists, abort with message.
4. `read_marks()` — collect five validated scores.
5. `add_student(name, roll, marks)`:
   - Begin transaction.
   - `INSERT` into `students` → get `id`.
   - `INSERT` five rows into `subject_marks`.
   - Fetch marks and `_enrich_student()`.
   - Commit.
6. Display confirmation with average and grade.

### 4.4 View report card flow

1. Prompt roll number.
2. `get_student_by_roll(roll)`:
   - `SELECT` student.
   - `SELECT` marks for `student_id`.
   - Compute average and letter grade.
3. If found → `print_report_card()`; else error message.

### 4.5 List students flow

1. `list_students()`:
   - `SELECT` all students ordered by roll.
   - For each student, fetch marks and enrich.
2. Print table or “no students” message.

### 4.6 Update marks flow

1. Prompt roll number.
2. Verify student exists.
3. `read_marks()` for new values.
4. `update_student_marks()` — five `UPDATE` statements, re-fetch, enrich.
5. Display updated average and grade.

### 4.7 Delete student flow

1. Prompt roll number.
2. `delete_student(roll)` — `DELETE FROM students` (marks cascade).
3. Report success or not found.

### 4.8 Sequence: add student

```mermaid
sequenceDiagram
    actor User
    participant Main as main.py
    participant DB as database.py
    participant Gr as grades.py
    participant PG as PostgreSQL

    User->>Main: Choose 1, enter name/roll/marks
    Main->>DB: get_student_by_roll(roll)
    DB->>PG: SELECT students
    PG-->>DB: empty
    DB-->>Main: None
    Main->>DB: add_student(name, roll, marks)
    DB->>PG: INSERT students
    DB->>PG: INSERT subject_marks (x5)
    DB->>PG: SELECT subject_marks
    PG-->>DB: mark rows
    DB->>Gr: calculate_average, get_letter_grade
    Gr-->>DB: average, grade
    DB-->>Main: enriched student dict
    Main->>User: Success + average/grade
```

---

## 5. Flowcharts

### 5.1 Main program flowchart

```mermaid
flowchart TD
    START([Start: python main.py]) --> INIT[init_database]
    INIT -->|Fail| ERR[Print error, exit]
    INIT -->|OK| MENU[Show menu]
    MENU --> INPUT[Read choice 1-6]
    INPUT --> C1{Choice?}
    C1 -->|1| ADD[handle_add_student]
    C1 -->|2| REP[handle_report_card]
    C1 -->|3| LIST[handle_list_students]
    C1 -->|4| UPD[handle_update_marks]
    C1 -->|5| DEL[handle_delete_student]
    C1 -->|6| EXIT([Exit: Goodbye])
    C1 -->|Other| INV[Invalid choice message]
    ADD --> MENU
    REP --> MENU
    LIST --> MENU
    UPD --> MENU
    DEL --> MENU
    INV --> MENU
```

### 5.2 Add student flowchart

```mermaid
flowchart TD
    A([Add student]) --> B[Input name, roll]
    B --> C{Name and roll<br/>non-empty?}
    C -->|No| E1[Error: required fields]
    C -->|Yes| D{Roll exists?}
    D -->|Yes| E2[Error: duplicate roll]
    D -->|No| F[read_marks for 5 subjects]
    F --> G[database.add_student]
    G --> H[INSERT student + marks]
    H --> I[Enrich: average + grade]
    I --> J[Print success]
    E1 --> END([Return to menu])
    E2 --> END
    J --> END
```

### 5.3 Report card flowchart

```mermaid
flowchart TD
    R([View report card]) --> I[Input roll number]
    I --> Q[get_student_by_roll]
    Q --> F{Found?}
    F -->|No| NF[Print not found]
    F -->|Yes| P[print_report_card]
    P --> O[Show name, roll, 5 marks,<br/>average, letter grade]
    NF --> END([Return to menu])
    O --> END
```

### 5.4 Grade calculation flowchart

```mermaid
flowchart TD
    M([List of 5 marks]) --> AVG[calculate_average<br/>sum / 5]
    AVG --> G{average >= 90?}
    G -->|Yes| A[Grade A]
    G -->|No| G2{average >= 80?}
    G2 -->|Yes| B[Grade B]
    G2 -->|No| G3{average >= 70?}
    G3 -->|Yes| C[Grade C]
    G3 -->|No| G4{average >= 60?}
    G4 -->|Yes| D[Grade D]
    G4 -->|No| F[Grade F]
    A --> OUT([Return grade])
    B --> OUT
    C --> OUT
    D --> OUT
    F --> OUT
```

### 5.5 Database transaction flowchart

```mermaid
flowchart TD
    T([Write operation]) --> CONN[get_connection]
    CONN --> OP[Execute SQL]
    OP --> OK{Success?}
    OK -->|Yes| COMMIT[commit]
    OK -->|No| ROLL[rollback]
    COMMIT --> CLOSE[close connection]
    ROLL --> RAISE[raise exception]
    CLOSE --> DONE([Return result])
    RAISE --> FAIL([Propagate to main])
```

### 5.6 Delete student flowchart

```mermaid
flowchart TD
    D([Delete student]) --> I[Input roll number]
    I --> DEL[delete_student SQL]
    DEL --> C{rowcount > 0?}
    C -->|Yes| OK[Print deleted]
    C -->|No| NF[Print not found]
    OK --> END([Return to menu])
    NF --> END
```

---

## 6. Component-to-requirements traceability

| Requirement | Design element |
|-------------|----------------|
| FR-01–FR-05 | `handle_add_student`, `add_student`, `students` + `subject_marks` tables |
| FR-06–FR-07 | `grades.py`, `_enrich_student()` |
| FR-08–FR-09 | `handle_report_card`, `print_report_card` |
| FR-10 | `handle_list_students`, `list_students` |
| FR-11–FR-12 | `handle_update_marks`, `update_student_marks` |
| FR-13–FR-14 | `handle_delete_student`, `ON DELETE CASCADE` |
| FR-15 | `init_database`, `schema.sql` |
| FR-16 | `show_menu`, `main()` loop |
| NFR-09–NFR-10 | `.env`, parameterized `%s` queries |
| NFR-12 | `get_connection` commit/rollback |

---

## 7. File structure (implementation map)

```
student-grade-system-openspec/
├── main.py              # Presentation — menu & handlers
├── database.py          # Data access — PostgreSQL CRUD
├── grades.py            # Domain — averages & letter grades
├── schema.sql           # DDL — tables & indexes
├── requirements.txt     # psycopg2-binary, python-dotenv
├── .env.example         # Connection template
├── openspec/
│   ├── requirements.md  # What the system must do
│   └── design.md        # This document
└── README.md            # Setup & usage guide
```

---

*This design aligns with the current implementation and supports traceability to [requirements.md](requirements.md).*
