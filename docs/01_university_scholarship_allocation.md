# Case Study 01: University Scholarship Allocation

**Source Code:** [`case_studies/01_university_scholarship_allocation.py`](../case_studies/01_university_scholarship_allocation.py)

---

## 1. Problem Statement
Design a Python program that evaluates university scholarship applicants using their aggregate marks percentage, subject-wise minimum marks, attendance percentage, and annual family income. The system must filter out ineligible applicants (reporting specific unmet criteria), rank eligible applicants, resolve ties using deterministic tie-breaking rules, and allocate Full Merit and Half Merit scholarships based on available slots.

## 2. Objectives
- Store structured applicant records using tuples and lists within the assigned syllabus.
- Validate each applicant against multiple eligibility conditions (subject minimum, aggregate percentage, attendance, and family income).
- Rank eligible candidates using deterministic tie-breaking rules implemented with nested loops and tuple unpacking.
- Produce a clear tabular scholarship allocation report and an explicit rejection summary.

## 3. Assumptions
- Each applicant has 4 subjects represented as a 4-tuple `(math, physics, cs, english)` out of 100 marks each.
- Eligibility thresholds: minimum subject mark $\ge 50$, aggregate $\ge 75.0\%$, attendance $\ge 80.0\%$, and annual family income $\le 350,000$.
- Available scholarship quota: 2 Full Merit (100%) slots and 2 Half Merit (50%) slots; remaining eligible applicants are waitlisted.
- Tie-breaking priority order: (1) Higher aggregate %, (2) Higher Mathematics mark, (3) Higher attendance %, (4) Lower family income, (5) Lexicographically smaller applicant ID.

## 4. Algorithm
1. Start the program and choose built-in test data or custom input mode.
2. Load all applicant tuples `(app_id, name, marks_tuple, attendance, income)` into `applicants`.
3. Initialize empty lists `eligible_list` and `rejected_list`.
4. For each applicant tuple, unpack its fields and iterate over `marks_tuple` to compute `total_marks` and `min_mark`.
5. Compute `aggregate_pct = total_marks / len(marks_tuple)` and collect any violated eligibility rules in `reasons`.
6. If `reasons` is empty, append the candidate tuple to `eligible_list`; otherwise append to `rejected_list`.
7. Sort `eligible_list` using a nested-loop bubble sort applying the five tie-breaking rules.
8. Print the ranked eligible table with assigned award tiers, followed by the rejected list and summary counts.
9. Stop.

## 5. Flowchart
```mermaid
flowchart TD
    A([Start]) --> B[Load applicant tuples list]
    B --> C{More applicants?}
    C -- Yes --> D[Unpack record & compute min_mark, aggregate_pct]
    D --> E{All eligibility rules met?}
    E -- Yes --> F[Append to eligible_list]
    E -- No --> G[Record reasons & append to rejected_list]
    F --> C
    G --> C
    C -- No --> H[Bubble sort eligible_list with tie-break rules]
    H --> I[Assign Full Merit / Half Merit / Waitlisted]
    I --> J[Print ranked table, rejected list & summary]
    J --> K([End])
```

## 6. Pseudocode
```text
BEGIN
    SET MIN_SUB = 50, MIN_AGG = 75.0, MIN_ATT = 80.0, MAX_INC = 350000
    LOAD applicants list of tuples
    INITIALIZE eligible_list = [], rejected_list = []

    FOR EACH (app_id, name, marks_tuple, att, inc) IN applicants DO
        COMPUTE total_marks, min_mark from marks_tuple
        COMPUTE agg = total_marks / LENGTH(marks_tuple)
        CHECK subject min, agg, att, inc -> build reasons list
        IF reasons IS EMPTY THEN
            APPEND (agg, marks_tuple[0], att, inc, app_id, name, marks_tuple) TO eligible_list
        ELSE
            APPEND (app_id, name, agg, reasons) TO rejected_list
        ENDIF
    ENDFOR

    SORT eligible_list BY (agg DESC, math DESC, att DESC, inc ASC, app_id ASC)
    DISPLAY ranked eligible_list with award slots
    DISPLAY rejected_list and totals
END
```

## 7. Python Source Code
Refer to [`case_studies/01_university_scholarship_allocation.py`](../case_studies/01_university_scholarship_allocation.py).

## 8. Test Cases
| Test ID | Scenario | Input Summary | Expected Outcome | Actual Outcome | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| TC-01 | Tie-break on Math & Attendance | `APP102` (Agg 90%, Math 95), `APP104` (Agg 90%, Math 92, Att 94%), `APP101` (Agg 90%, Math 92, Att 91.5%) | Rank 1: `APP102`, Rank 2: `APP104`, Rank 3: `APP101` | Ranked `APP102`, `APP104`, `APP101` | PASS |
| TC-02 | Subject-wise minimum failure | `APP103` with Physics = 46 (< 50), Agg = 75% | Rejected with `Subject mark 46 < 50` | Rejected with exact reason | PASS |
| TC-03 | Attendance failure | `APP105` with Attendance = 76.0% (< 80%) | Rejected with `Attendance 76.0% < 80.0%` | Rejected with exact reason | PASS |
| TC-04 | Income threshold failure | `APP106` with Income = 410000 (> 350000) | Rejected with `Income 410000 > 350000` | Rejected with exact reason | PASS |

## 9. Output Screenshot
![Output Screenshot](../screenshots/01_university_scholarship_allocation.svg)

<details>
<summary>Captured Console Output</summary>

```text
========================================================================
CASE STUDY 01: UNIVERSITY SCHOLARSHIP ALLOCATION SYSTEM
========================================================================
Select mode (1 = Built-in Test Data, 2 = Custom Input) [1]: 
--- ELIGIBLE APPLICANTS (RANKED) ---
Rank  ID       Name             Agg%    Math   Att%    Income     Award
------------------------------------------------------------------------
1     APP102   Diya Nair        90.00   95     88.0    260000     Full Merit (100%)
2     APP104   Sneha Iyer       90.00   92     94.0    240000     Full Merit (100%)
3     APP101   Aarav Sharma     90.00   92     91.5    220000     Half Merit (50%)
4     APP107   Vikram Das       81.00   82     85.0    195000     Half Merit (50%)

--- INELIGIBLE / REJECTED APPLICANTS ---
- APP103 (Rohan Verma, Agg: 75.00%): Subject mark 46 < 50
- APP105 (Kabir Patel, Agg: 77.00%): Attendance 76.0% < 80.0%
- APP106 (Meera Krishnan, Agg: 86.00%): Income 410000 > 350000

Summary: Total = 7 | Eligible = 4 | Rejected = 3
```

</details>

## 10. Conclusion
The University Scholarship Allocation system successfully filters applicants using multi-rule validation and produces a deterministic, tie-resolved ranking using only tuples, lists, conditionals, and nested loops.