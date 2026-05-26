# Student Grade Management System — Project Tasks

**Project:** Student Grade Management System  
**Technology:** Python, PostgreSQL  
**Version:** 1.0  
**Document type:** Tasks (Opsx)  
**Related:** [requirements.md](requirements.md) · [design.md](design.md)

---

## Overview

This document breaks the project into five phases. Use task IDs (`PLAN-xx`, `DES-xx`, etc.) for tracking. Status: **Done** = completed in this repository, **Todo** = not started, **Optional** = enhancement beyond v1.0.

| Phase | Goal | Key deliverables |
|-------|------|------------------|
| 1. Planning | Define scope and needs | Requirements, project plan |
| 2. Design | Define structure and data | Architecture, schema, flows |
| 3. Developing | Build the application | Source code, config files |
| 4. Testing | Verify correctness | Test results, bug fixes |
| 5. Deployment | Run in production/lab | Installed system, docs |

---

## Phase 1 — Planning Phase

**Objective:** Understand the problem, define scope, and document what the system must do.

| ID | Task | Deliverable | Status |
|----|------|-------------|--------|
| PLAN-01 | Define project purpose and scope | Problem statement, in/out of scope | Done |
| PLAN-02 | Identify stakeholders and user roles | Teacher, system administrator | Done |
| PLAN-03 | List core features (add students, marks, grades, report cards) | Feature list | Done |
| PLAN-04 | Choose technology stack (Python + PostgreSQL) | Stack decision record | Done |
| PLAN-05 | Write functional requirements (FR-01 – FR-16) | `openspec/requirements.md` §2 | Done |
| PLAN-06 | Write non-functional requirements (NFR-01 – NFR-12) | `openspec/requirements.md` §3 | Done |
| PLAN-07 | Document hardware requirements | `openspec/requirements.md` §4 | Done |
| PLAN-08 | Document software requirements | `openspec/requirements.md` §5 | Done |
| PLAN-09 | Document user requirements and acceptance criteria | `openspec/requirements.md` §6 | Done |
| PLAN-10 | Create initial README with project overview | `README.md` | Done |
| PLAN-11 | Estimate timeline and milestones | Project schedule (team-specific) | Todo |
| PLAN-12 | Review requirements with stakeholders | Signed-off or reviewed requirements | Todo |

**Phase 1 exit criteria:** Requirements document complete; scope agreed; README describes the project.

---

## Phase 2 — Design Phase

**Objective:** Design system structure, modules, database, and control flow before or alongside implementation.

| ID | Task | Deliverable | Status |
|----|------|-------------|--------|
| DES-01 | Define system architecture (3-layer: UI, data access, domain) | `openspec/design.md` §1 | Done |
| DES-02 | Create system context / deployment diagrams | Mermaid diagrams in design doc | Done |
| DES-03 | Design module breakdown (`main`, `database`, `grades`) | `openspec/design.md` §2 | Done |
| DES-04 | Define module interfaces and responsibilities | Function list per module | Done |
| DES-05 | Design database schema (tables, keys, constraints) | `schema.sql` + design doc §3 | Done |
| DES-06 | Define ER diagram and relationships | `openspec/design.md` §3 | Done |
| DES-07 | Design grade calculation rules (A–F scale) | `grades.py` + design doc | Done |
| DES-08 | Document program flow (startup, menu loop, CRUD) | `openspec/design.md` §4 | Done |
| DES-09 | Create flowcharts (main menu, add student, report card) | Mermaid flowcharts in design doc | Done |
| DES-10 | Design configuration approach (`.env` variables) | `.env.example` | Done |
| DES-11 | Plan error handling and transaction rollback | Design notes in `database.py` | Done |
| DES-12 | Design review and approval | Reviewed design document | Todo |

**Phase 2 exit criteria:** Architecture, modules, schema, and flows documented; schema SQL ready.

---

## Phase 3 — Developing Phase

**Objective:** Implement all features according to requirements and design.

| ID | Task | Deliverable | Status |
|----|------|-------------|--------|
| DEV-01 | Set up project structure and `.gitignore` | Repository layout | Done |
| DEV-02 | Create `requirements.txt` (psycopg2, python-dotenv) | Dependency file | Done |
| DEV-03 | Implement grade logic (`calculate_average`, `get_letter_grade`) | `grades.py` | Done |
| DEV-04 | Implement database connection and `get_db_config()` | `database.py` | Done |
| DEV-05 | Implement `init_database()` from `schema.sql` | `database.py` | Done |
| DEV-06 | Implement `add_student()` with transaction | `database.py` | Done |
| DEV-07 | Implement `get_student_by_roll()` | `database.py` | Done |
| DEV-08 | Implement `list_students()` | `database.py` | Done |
| DEV-09 | Implement `update_student_marks()` | `database.py` | Done |
| DEV-10 | Implement `delete_student()` with cascade | `database.py` | Done |
| DEV-11 | Build console menu and input validation | `main.py` | Done |
| DEV-12 | Implement report card display formatter | `main.py` | Done |
| DEV-13 | Wire menu options to database functions | `main.py` | Done |
| DEV-14 | Add startup DB connection check and error message | `main.py` | Done |
| DEV-15 | Create `.env.example` for configuration template | `.env.example` | Done |
| DEV-16 | Code review and refactor for readability | Clean, beginner-friendly code | Todo |
| DEV-17 | Optional: add logging for errors and operations | `logging` module | Optional |
| DEV-18 | Optional: export report card to text/PDF file | New feature module | Optional |

**Phase 3 exit criteria:** All FR-xx requirements implemented; application runs against PostgreSQL; code matches module design.

---

## Phase 4 — Testing Phase

**Objective:** Verify the system meets requirements and handles errors correctly.

| ID | Task | Deliverable | Status |
|----|------|-------------|--------|
| TEST-01 | Set up test database (`grade_db` or `grade_db_test`) | Test environment | Todo |
| TEST-02 | Unit test `calculate_average()` and `get_letter_grade()` | `tests/test_grades.py` | Todo |
| TEST-03 | Test grade boundaries (90, 80, 70, 60, 59.9) | Test cases documented | Todo |
| TEST-04 | Integration test: add student → data in PostgreSQL | DB verification | Todo |
| TEST-05 | Integration test: duplicate roll number rejected | FR-04 verified | Todo |
| TEST-06 | Integration test: invalid marks (negative, >100) rejected | FR-03 verified | Todo |
| TEST-07 | Integration test: update marks recalculates grade | FR-12 verified | Todo |
| TEST-08 | Integration test: delete student removes marks | FR-14 verified | Todo |
| TEST-09 | Manual test: full menu walkthrough (options 1–6) | Test checklist | Todo |
| TEST-10 | Manual test: report card format and values | Screenshot or log | Todo |
| TEST-11 | Test DB connection failure shows clear message | Error handling verified | Todo |
| TEST-12 | Test data persistence after app restart | NFR-01 verified | Todo |
| TEST-13 | Regression test after bug fixes | Pass/fail record | Todo |
| TEST-14 | User acceptance testing with teacher/admin | UR-xx sign-off | Todo |

**Phase 4 exit criteria:** Critical paths tested; known bugs fixed; acceptance criteria from requirements §6.4 met.

### Suggested manual test checklist

- [ ] Add student with valid marks → success message, correct average/grade  
- [ ] Add student with duplicate roll → error, no duplicate row  
- [ ] View report card for valid roll → all fields correct  
- [ ] View report card for invalid roll → not found message  
- [ ] List all students → all records shown  
- [ ] Update marks → new average and grade on report card  
- [ ] Delete student → removed from list and DB  
- [ ] Restart app → previous data still present  

---

## Phase 5 — Deployment Phase

**Objective:** Install and run the system in the target environment (school lab or admin machine).

| ID | Task | Deliverable | Status |
|----|------|-------------|--------|
| DEP-01 | Install Python 3.9+ on target machine | Python available | Todo |
| DEP-02 | Install PostgreSQL 12+ on target machine or server | PostgreSQL running | Todo |
| DEP-03 | Create production database (`grade_db`) | `CREATE DATABASE` executed | Todo |
| DEP-04 | Create database user with least privilege | DB user + grants | Todo |
| DEP-05 | Copy project files to deployment location | Application directory | Todo |
| DEP-06 | Create `.env` from `.env.example` with real credentials | Secured config (not in git) | Todo |
| DEP-07 | Run `pip install -r requirements.txt` | Dependencies installed | Todo |
| DEP-08 | Run `python main.py` — verify schema auto-creation | Tables created | Todo |
| DEP-09 | Smoke test: add one student, view report card | Live system OK | Todo |
| DEP-10 | Document deployment steps in README | `README.md` setup section | Done |
| DEP-11 | Configure PostgreSQL backup schedule | Backup procedure doc | Todo |
| DEP-12 | Train end users (menu usage, roll numbers) | User guide / demo | Todo |
| DEP-13 | Hand over to operations / school IT | Deployment sign-off | Todo |
| DEP-14 | Optional: run as scheduled job or service | systemd / Windows service | Optional |

**Phase 5 exit criteria:** Application runs on target hardware; DB backed up; users can operate the menu without developer support.

---

## Phase timeline (suggested)

```mermaid
gantt
    title Student Grade Management System — Phases
    dateFormat  YYYY-MM-DD
    section Planning
    Requirements & scope     :plan1, 2026-05-01, 5d
    section Design
    Architecture & schema    :des1, after plan1, 5d
    section Developing
    Core implementation      :dev1, after des1, 10d
    section Testing
    Unit & integration tests :test1, after dev1, 5d
    section Deployment
    Install & go-live        :dep1, after test1, 3d
```

*Adjust dates to your team schedule.*

---

## Traceability: phases → requirements

| Phase | Covers |
|-------|--------|
| Planning | All FR, NFR, UR definition |
| Design | NFR-05, NFR-08; structural foundation for FR-xx |
| Developing | FR-01 – FR-16 implementation |
| Testing | NFR-01 – NFR-12 verification; UR acceptance criteria |
| Deployment | Software/hardware requirements; NFR-09 (secure config) |

---

## Quick status summary

| Phase | Progress |
|-------|----------|
| Planning | Complete (requirements + README) |
| Design | Complete (design doc + schema) |
| Developing | Complete (core application) |
| Testing | Not started (automated tests pending) |
| Deployment | Partial (docs ready; environment setup per site) |

---

*Update task status as work progresses. Link pull requests or commits to task IDs where helpful.*
