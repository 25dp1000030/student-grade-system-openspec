# Student Grade Management System — Requirements Specification

**Project:** Student Grade Management System  
**Technology:** Python, PostgreSQL  
**Version:** 1.0  
**Document type:** Requirements (Opsx)

---

## 1. Introduction

The Student Grade Management System is a console-based application that allows academic staff to manage student records, store subject marks, calculate performance grades, and generate report cards. All data is stored persistently in a PostgreSQL database.

**Scope:** Single-user, local or LAN deployment; five fixed subjects per student; letter grades derived from average percentage.

---

## 2. Functional Requirements

Functional requirements describe **what the system must do**.

| ID | Requirement | Priority |
|----|-------------|----------|
| **FR-01** | The system shall allow users to add a new student with name and unique roll number. | Must |
| **FR-02** | The system shall store marks for exactly five subjects: Math, Science, English, History, and Computer. | Must |
| **FR-03** | The system shall validate that each subject mark is between 0 and 100 (inclusive). | Must |
| **FR-04** | The system shall reject duplicate roll numbers when adding a student. | Must |
| **FR-05** | The system shall persist student records and marks in PostgreSQL. | Must |
| **FR-06** | The system shall calculate the average marks across all five subjects for each student. | Must |
| **FR-07** | The system shall assign a letter grade (A, B, C, D, or F) based on the average using the defined grade scale. | Must |
| **FR-08** | The system shall generate and display a formatted report card for a student looked up by roll number. | Must |
| **FR-09** | The report card shall show student name, roll number, marks per subject, average, and letter grade. | Must |
| **FR-10** | The system shall list all students with roll number, name, average, and letter grade. | Must |
| **FR-11** | The system shall allow users to update marks for an existing student by roll number. | Must |
| **FR-12** | After updating marks, the system shall recalculate average and letter grade automatically. | Must |
| **FR-13** | The system shall allow users to delete a student record by roll number. | Must |
| **FR-14** | Deleting a student shall remove all associated subject marks from the database. | Must |
| **FR-15** | The system shall initialize database tables automatically on startup if they do not exist. | Must |
| **FR-16** | The system shall provide a text-based menu for all primary operations. | Must |

### Grade scale (FR-07)

| Average (%) | Letter grade |
|-------------|--------------|
| 90 – 100    | A            |
| 80 – 89     | B            |
| 70 – 79     | C            |
| 60 – 69     | D            |
| Below 60    | F            |

---

## 3. Non-Functional Requirements

Non-functional requirements describe **how well the system performs** its functions (quality attributes).

| ID | Category | Requirement |
|----|----------|-------------|
| **NFR-01** | **Reliability** | Student data shall persist across application restarts via PostgreSQL storage. |
| **NFR-02** | **Data integrity** | Roll numbers shall be enforced as unique at the database level. |
| **NFR-03** | **Data integrity** | Marks shall be constrained to 0–100 at the database level (`CHECK` constraint). |
| **NFR-04** | **Data integrity** | Deleting a student shall cascade-delete related marks (referential integrity). |
| **NFR-05** | **Performance** | Listing students and fetching a report card by roll number shall use indexed columns for efficient lookup. |
| **NFR-06** | **Usability** | The interface shall be a simple numbered menu suitable for beginners. |
| **NFR-07** | **Usability** | Invalid menu choices and invalid numeric input shall display clear error messages. |
| **NFR-08** | **Maintainability** | Application logic shall be separated into modules: UI (`main.py`), database (`database.py`), and grading (`grades.py`). |
| **NFR-09** | **Security** | Database credentials shall be configurable via environment variables (not hard-coded). |
| **NFR-10** | **Security** | SQL queries shall use parameterized statements to prevent SQL injection. |
| **NFR-11** | **Portability** | The application shall run on Windows, Linux, and macOS where Python 3.9+ and PostgreSQL are available. |
| **NFR-12** | **Recoverability** | Database transactions shall roll back on failure during write operations. |

---

## 4. Hardware Requirements

Minimum and recommended hardware for running the system in a typical school or lab environment.

### Minimum

| Component | Specification |
|-----------|---------------|
| **Processor** | 1 GHz dual-core CPU (x64 or ARM) |
| **RAM** | 2 GB available memory |
| **Storage** | 500 MB free disk space (OS, Python, PostgreSQL, and data) |
| **Display** | Terminal/console capable of 80×24 characters |
| **Network** | Not required for local-only use; required if PostgreSQL runs on a remote server |

### Recommended

| Component | Specification |
|-----------|---------------|
| **Processor** | 2 GHz quad-core CPU or better |
| **RAM** | 4 GB or more |
| **Storage** | 2 GB free disk space (room for database growth and backups) |
| **Display** | Standard monitor for comfortable terminal use |
| **Network** | Stable LAN connection when database is hosted on a separate machine |

### Server (PostgreSQL host, optional)

| Component | Specification |
|-----------|---------------|
| **Processor** | 2+ cores |
| **RAM** | 4 GB+ dedicated to database server |
| **Storage** | SSD preferred; size based on expected student volume (e.g. 1 GB per 10,000+ records) |

---

## 5. Software Requirements

### 5.1 Runtime and platform

| Software | Version | Purpose |
|----------|---------|---------|
| **Python** | 3.9 or higher | Application runtime |
| **PostgreSQL** | 12 or higher | Persistent data storage |
| **Operating system** | Windows 10+, Ubuntu 20.04+, macOS 11+, or equivalent | Host environment |

### 5.2 Python dependencies

| Package | Purpose |
|---------|---------|
| `psycopg2-binary` | PostgreSQL database adapter |
| `python-dotenv` | Load database settings from `.env` file |

Installed via:

```bash
pip install -r requirements.txt
```

### 5.3 Configuration

| Item | Description |
|------|-------------|
| **Database** | `grade_db` (or name set in `DB_NAME`) |
| **Environment file** | `.env` with `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER`, `DB_PASSWORD` |
| **Schema** | `schema.sql` — applied automatically on startup or manually via `psql` |

### 5.4 Optional tools

| Software | Purpose |
|----------|---------|
| `psql` (PostgreSQL client) | Manual database administration and schema deployment |
| Git | Version control for source code |
| Text editor / IDE | Code maintenance (e.g. VS Code, Cursor) |

---

## 6. User Requirements

User requirements describe **who uses the system** and **what they need** from it.

### 6.1 User roles

| Role | Description |
|------|-------------|
| **Academic administrator / teacher** | Primary user who adds students, enters marks, views report cards, and maintains records |
| **System administrator** | Sets up PostgreSQL, configures `.env`, installs Python dependencies, and runs backups |

### 6.2 User goals

| ID | User need | Supported by |
|----|-----------|--------------|
| **UR-01** | Register new students quickly with roll number and marks | Add student (menu option 1) |
| **UR-02** | Ensure marks are valid before saving | Input validation (0–100) |
| **UR-03** | View a printable-style report for one student | Report card (menu option 2) |
| **UR-04** | See an overview of all students and their performance | List all students (menu option 3) |
| **UR-05** | Correct marks after data entry errors | Update marks (menu option 4) |
| **UR-06** | Remove students who left or were entered by mistake | Delete student (menu option 5) |
| **UR-07** | Trust that grades are calculated consistently | Fixed grade scale (A–F) |
| **UR-08** | Keep records safe between sessions | PostgreSQL persistence |
| **UR-09** | Operate the system without advanced programming knowledge | Simple numbered menu and clear prompts |

### 6.3 User constraints and assumptions

- Users can read and type in English in a terminal.
- Users know student roll numbers when viewing or updating records.
- One operator uses the console at a time (no concurrent multi-user UI).
- System administrator has permission to install software and create the PostgreSQL database.
- Internet access is not required for day-to-day operation.

### 6.4 Acceptance criteria (user-facing)

The system is acceptable to users when:

1. A new student can be added with five subject marks and appears in the student list.
2. A report card displays correct marks, average, and letter grade for a valid roll number.
3. Updating marks changes the average and grade on the next report card view.
4. Deleted students no longer appear in the list or report card lookup.
5. Data remains available after closing and reopening the application.

---

## 7. Traceability summary

| Business need | Functional | Non-functional |
|---------------|------------|----------------|
| Add student records | FR-01, FR-02, FR-04, FR-05 | NFR-02, NFR-03 |
| Store marks | FR-02, FR-03, FR-05 | NFR-01, NFR-03 |
| Calculate grades | FR-06, FR-07, FR-12 | NFR-08 |
| Generate report cards | FR-08, FR-09 | NFR-05, NFR-06 |
| Manage academic records | FR-10–FR-14 | NFR-01, NFR-04, NFR-12 |

---

*This document supports spec-driven development and aligns with the implementation in `main.py`, `database.py`, `grades.py`, and `schema.sql`.*
