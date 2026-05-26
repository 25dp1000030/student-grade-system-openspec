# Student Grade Management System — Testing Specification

**Document type:** Testing (Opsx)  
**Related:** [requirements.md](requirements.md) · [implementation.md](implementation.md)

---

## 1. Testing overview

| Test type | Location | Database required |
|-----------|----------|-------------------|
| Grade calculation | `tests/test_grades.py` | No |
| Input validation | `tests/test_validation.py` | No |
| Report generation | `tests/test_reports.py` | No |
| CRUD operations | `tests/test_crud.py` | Yes (PostgreSQL) |

**Run all tests:**

```bash
pip install -r requirements-dev.txt
pytest
```

**Run unit tests only (no database):**

```bash
pytest -m "not integration"
```

---

## 2. Test cases — grade calculation

| ID | Test case | Input | Expected output | Automated |
|----|-----------|-------|-----------------|-----------|
| GC-01 | Average of five marks | [80,90,70,85,75] | 80.0 | Yes |
| GC-02 | Empty marks list | [] | 0.0 | Yes |
| GC-03 | Grade A at boundary | average = 90 | A | Yes |
| GC-04 | Grade B below A | average = 89.9 | B | Yes |
| GC-05 | Grade B at boundary | average = 80 | B | Yes |
| GC-06 | Grade C at boundary | average = 70 | C | Yes |
| GC-07 | Grade D at boundary | average = 60 | D | Yes |
| GC-08 | Grade F below D | average = 59.9 | F | Yes |
| GC-09 | Full result all 80s | all subjects = 80 | avg 80, grade B | Yes |
| GC-10 | Missing subjects as zero | only Math = 100 | avg 20, grade F | Yes |

---

## 3. Test cases — input validation

| ID | Test case | Input | Expected result | Automated |
|----|-----------|-------|-----------------|-----------|
| IV-01 | Valid mark minimum | 0 | Accept | Yes |
| IV-02 | Valid mark maximum | 100 | Accept | Yes |
| IV-03 | Valid mark middle | 75 | Accept | Yes |
| IV-04 | Valid mark string number | "88.5" | Accept as 88.5 | Yes |
| IV-05 | Mark below range | -1 | Reject | Yes |
| IV-06 | Mark above range | 101, 150 | Reject | Yes |
| IV-07 | Non-numeric mark | "abc", None | Reject | Yes |
| IV-08 | Valid name with spaces | "  Alice  " | Accept "Alice" | Yes |
| IV-09 | Empty name | "", "   ", None | Reject | Yes |
| IV-10 | Valid roll number | "101" | Accept | Yes |
| IV-11 | Empty roll number | "", None | Reject | Yes |
| IV-12 | Complete marks dict | all 5 subjects | Accept | Yes |
| IV-13 | Missing subject in dict | only 2 subjects | Reject | Yes |
| IV-14 | Invalid mark in dict | Math = 150 | Reject | Yes |
| IV-15 | Marks not a dictionary | string input | Reject | Yes |

### Manual UI validation (main.py)

| ID | Test case | Steps | Expected |
|----|-----------|-------|----------|
| UI-01 | Invalid menu choice | Enter `9` or `abc` | "Invalid choice" message |
| UI-02 | Empty name on add | Leave name blank | "required" message |
| UI-03 | Invalid mark entry | Enter `150` then `80` | Reject then accept |
| UI-04 | Cancel delete | Choose delete, enter `n` | "Delete cancelled" |

---

## 4. Test cases — CRUD operations

| ID | Operation | Test case | Expected | Automated |
|----|-----------|-----------|----------|-----------|
| CR-01 | Create | Add valid student | Record saved, avg/grade set | Yes |
| CR-02 | Create | Duplicate roll number | ValueError raised | Yes |
| CR-03 | Read | Get by valid roll | Student returned with 5 marks | Yes |
| CR-04 | Read | Get non-existent roll | None returned | Yes |
| CR-05 | Read | List all students | Test student in list | Yes |
| CR-06 | Update | Update marks to 95 each | Average 95, grade A | Yes |
| CR-07 | Update | Update marks for missing roll | None returned | Yes |
| CR-08 | Update | Update student name | Name changed in DB | Yes |
| CR-09 | Delete | Delete existing student | Returns True, gone on read | Yes |
| CR-10 | Delete | Delete non-existent | Returns False | Yes |
| CR-11 | Persist | Add, reconnect, read | Data still present | Yes |

### Database constraint tests (PostgreSQL)

| ID | Test case | Expected |
|----|-----------|----------|
| DB-01 | Duplicate roll_number in DB | Unique constraint violation |
| DB-02 | Marks > 100 inserted directly | CHECK constraint failure |
| DB-03 | Delete student | subject_marks rows removed (CASCADE) |

---

## 5. Test cases — report cards

| ID | Test case | Expected | Automated |
|----|-----------|----------|-----------|
| RP-01 | build_report structure | 5 subjects, totals correct | Yes |
| RP-02 | format_report_card text | Contains name, roll, grade | Yes |
| RP-03 | save_report_card | File created with content | Yes |
| RP-04 | Report for valid student (manual) | Menu option 3 shows report | Manual |
| RP-05 | Save report to file (manual) | `report_<roll>.txt` created | Manual |

---

## 6. Test execution matrix

| Module | Tests | Command |
|--------|-------|---------|
| grades.py | 14+ | `pytest tests/test_grades.py` |
| validation.py | 20+ | `pytest tests/test_validation.py` |
| reports.py | 4 | `pytest tests/test_reports.py` |
| database.py (CRUD) | 11 | `pytest tests/test_crud.py` |

---

## 7. Acceptance test checklist (manual)

Before release, complete these steps on a machine with PostgreSQL running:

- [ ] **AT-01** Add student with roll `M001`, marks all 85 → average 85, grade B  
- [ ] **AT-02** View student `M001` → details match  
- [ ] **AT-03** View report card `M001` → formatted report correct  
- [ ] **AT-04** List students → `M001` appears  
- [ ] **AT-05** Update marks to all 95 → grade becomes A  
- [ ] **AT-06** Update name to "Test User" → name changes  
- [ ] **AT-07** Try add duplicate roll `M001` → error shown  
- [ ] **AT-08** Delete `M001` with confirm `y` → removed from list  
- [ ] **AT-09** Restart app → deleted student still gone; others remain  
- [ ] **AT-10** Run `pytest` → all automated tests pass  

---

## 8. Traceability

| Requirement | Test IDs |
|-------------|----------|
| FR-03 (mark validation) | IV-01 – IV-07, IV-12 – IV-15 |
| FR-04 (unique roll) | CR-02 |
| FR-06, FR-07 (grades) | GC-01 – GC-10 |
| FR-08, FR-09 (report card) | RP-01 – RP-05 |
| FR-10 (list) | CR-05 |
| FR-11, FR-12 (update marks) | CR-06 |
| FR-13, FR-14 (delete) | CR-09, CR-10 |
| FR-05 (persist) | CR-11, AT-09 |

---

*Automated tests live in `tests/`. Update this document when adding new test cases.*
