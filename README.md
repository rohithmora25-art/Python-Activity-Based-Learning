# Python Activity-Based Learning — 10 Case Studies

Complete Python solutions and academic documentation for **10 selected case studies** from the *Python Activity-Based Learning* assignment.

Every solution adheres strictly to the **assigned syllabus** (no user-defined functions, classes, dictionaries, sets, comprehensions, lambdas, or external imports):
- Computational thinking, algorithms, flowcharts, and pseudocode
- Variables, data types, and operators
- Conditional statements (`if` / `elif` / `else`)
- Loops (`for`, `while`, nested loops)
- Strings and pattern generation
- Lists and nested lists (2D matrices)
- Tuples, tuple operations, and tuple unpacking

---

## Selected Case Studies & Deliverables

Each case study includes: **Problem Statement, Objectives, Assumptions, Algorithm, Flowchart (Mermaid), Pseudocode, Python Source Code, Test Cases, Output Screenshot, and Conclusion**.

| # | Problem No. | Case Study Title | Key Syllabus Concepts | Source Code | Full Report & Screenshot |
| :-: | :-: | :--- | :--- | :--- | :--- |
| 1 | #01 | University Scholarship Allocation | Tuples, unpacking, lists, nested-loop tie-break sorting | [`01_university_scholarship_allocation.py`](case_studies/01_university_scholarship_allocation.py) | [Report & Output](docs/01_university_scholarship_allocation.md) |
| 2 | #02 | Progressive Electricity Billing | Slab conditionals, MoM % operators, anomaly flags | [`02_progressive_electricity_billing.py`](case_studies/02_progressive_electricity_billing.py) | [Report & Output](docs/02_progressive_electricity_billing.md) |
| 3 | #04 | Employee Payroll and Deduction Analysis | Progressive tax slabs, tuple unpacking, formatted strings | [`04_employee_payroll_deduction_analysis.py`](case_studies/04_employee_payroll_deduction_analysis.py) | [Report & Output](docs/04_employee_payroll_deduction_analysis.md) |
| 4 | #07 | Retail Billing with Multiple Discount Rules | Threshold discounts, concession cap, category GST | [`07_retail_billing_discount_rules.py`](case_studies/07_retail_billing_discount_rules.py) | [Report & Output](docs/07_retail_billing_discount_rules.md) |
| 5 | #27 | Advanced Numeric Pattern Generator | Nested loops, input validation, hollow diamond & pyramid | [`27_advanced_numeric_pattern_generator.py`](case_studies/27_advanced_numeric_pattern_generator.py) | [Report & Output](docs/27_advanced_numeric_pattern_generator.md) |
| 6 | #35 | Text Compression Using Character Runs | String traversal, run-length encoding, round-trip verify | [`35_text_compression_character_runs.py`](case_studies/35_text_compression_character_runs.py) | [Report & Output](docs/35_text_compression_character_runs.md) |
| 7 | #37 | Nested Loop Calendar Generator | Nested loops, tuple membership & indexing, alignment | [`37_nested_loop_calendar_generator.py`](case_studies/37_nested_loop_calendar_generator.py) | [Report & Output](docs/37_nested_loop_calendar_generator.md) |
| 8 | #38 | ATM Menu-Driven Banking Simulation | `while` menu loop, rule enforcement, tuple audit log | [`38_atm_menu_driven_banking.py`](case_studies/38_atm_menu_driven_banking.py) | [Report & Output](docs/38_atm_menu_driven_banking.md) |
| 9 | #42 | Student Marks Matrix Analysis | Nested lists (2D matrix), row/column stats, flagging | [`42_student_marks_matrix_analysis.py`](case_studies/42_student_marks_matrix_analysis.py) | [Report & Output](docs/42_student_marks_matrix_analysis.md) |
| 10 | #48 | Tuple-Based Employee Shift Conflict Detection | Tuples, `HH:MM` parsing, pairwise overlap detection | [`48_tuple_employee_shift_conflict.py`](case_studies/48_tuple_employee_shift_conflict.py) | [Report & Output](docs/48_tuple_employee_shift_conflict.md) |

---

## Repository Structure

```text
Python-Activity-Based-Learning/
├── README.md
├── case_studies/        # 10 standalone Python 3 scripts (built-in test + interactive modes)
├── docs/                # Complete 10-section academic reports with Mermaid flowcharts
└── screenshots/         # Rendered terminal output screenshots captured from Python 3 runs
```

## How to Run Locally

Run any script using Python 3:

```bash
python case_studies/01_university_scholarship_allocation.py
```

Each program prompts for mode:
- Press **`1`** (or **`Enter`**) to execute the **built-in test suite** immediately.
- Press **`2`** to enter **custom input** interactively.