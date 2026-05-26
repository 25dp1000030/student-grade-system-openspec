# Student Grade Management System — Implementation

**Document type:** Implementation (Opsx)  
**Related:** [requirements.md](requirements.md) · [design.md](design.md) · [tasks.md](tasks.md)

---

## 1. Implementation overview

| Module | File | Responsibility |
|--------|------|----------------|
| Entry point / UI | `main.py` | Menu-driven interface, user input |
| Data access | `database.py` | PostgreSQL CRUD, connections |
| Grade logic | `grades.py` | Average and letter grade calculation |
| Reports | `reports.py` | Report card build, format, save |
| Schema | `schema.sql` | Table definitions |
| Config | `.env` | Database credentials |

---

## 2. CRUD operations mapping

| Operation | Function | Menu option |
|-----------|----------|-------------|
| **Create** | `add_student()` | 1. Add student |
| **Read** | `get_student_by_roll()` | 2. View student |
| **Read** | `get_student_by_roll()` + `print_report_card()` | 3. View report card |
| **Read** | `list_students()` | 4. List all students |
| **Update** | `update_student_marks()` | 5. Update marks |
| **Update** | `update_student_name()` | 6. Update student name |
| **Delete** | `delete_student()` | 7. Delete student |

---

## 3. Grade calculation flow

```
marks_by_subject (dict)
        │
        ▼
calculate_grade_result()  [grades.py]
        │
        ├── marks_list (ordered by SUBJECTS)
        ├── average = sum / 5
        └── grade = A|B|C|D|F
```

Used by `database._enrich_student()` after every read/write.

---

## 4. Report card flow

```
get_student_by_roll(roll)
        │
        ▼
build_report(student)     [reports.py]  → structured dict
        │
        ▼
format_report_card()      → text output
        │
        ├── print_report_card()  → console
        └── save_report_card()   → report_<roll>.txt
```

---

## 5. How to run

```bash
pip install -r requirements.txt
copy .env.example .env
# Edit .env with your PostgreSQL password
psql -U postgres -c "CREATE DATABASE grade_db;"
python main.py
```

---

## 6. Requirement traceability

| Requirement | Implementation |
|-------------|----------------|
| FR-01 – FR-05 | `database.add_student`, `schema.sql` |
| FR-06 – FR-07 | `grades.calculate_grade_result` |
| FR-08 – FR-09 | `reports.format_report_card` |
| FR-10 | `database.list_students` |
| FR-11 – FR-12 | `database.update_student_marks` |
| FR-13 – FR-14 | `database.delete_student`, CASCADE |
| FR-15 | `database.init_database` |
| FR-16 | `main.show_menu` loop |
| NFR-09 – NFR-10 | `.env`, parameterized SQL |
