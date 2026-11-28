# Case Study 42: Student Marks Matrix Analysis

**Source Code:** [`case_studies/42_student_marks_matrix_analysis.py`](../case_studies/42_student_marks_matrix_analysis.py)

---

## 1. Problem Statement
Analyze a 2D nested-list matrix of student marks across multiple subjects to compute row-wise student statistics (total, average, min, max, pass/fail), column-wise subject statistics, top-performing students, and subjects with low average performance.

## 2. Objectives
- Represent tabular student marks as a nested list (`marks_matrix[student][subject]`).
- Traverse rows and columns using nested `for` loops without external matrix libraries.
- Identify top-performing passing students and flag subjects with class average below `65.0`.

## 3. Assumptions
- Each row corresponds to a student tuple `(sid, sname)` and each column corresponds to an entry in `subjects`.
- Minimum pass mark per subject is `40`; failing any subject sets student status to `FAIL`.
- A subject average strictly below `65.0` is flagged as low average performance.

## 4. Algorithm
1. Start and initialize `subjects`, `students` (tuples), and `marks_matrix` (nested list).
2. Row-wise pass: for each student `i`, sum `marks_matrix[i]`, track `row_min`, `row_max`, and check `mark < 40`. Compute `row_avg` and update `highest_avg` for passing students.
3. Column-wise pass: for each subject `j`, loop over `i = 0..num_students-1` on `marks_matrix[i][j]` to compute `col_total`, `col_avg`, `col_min`, and `col_max`.
4. Flag any subject where `col_avg < 65.0`.
5. Print top performers matching `highest_avg` and list weak subjects needing intervention.
6. Stop.

## 5. Flowchart
```mermaid
flowchart TD
    A([Start]) --> B[Load students, subjects & nested list marks_matrix]
    B --> C[Row-wise nested loop: compute student Total, Avg, Min, Max, PASS/FAIL]
    C --> D[Track highest_avg among PASS students]
    D --> E[Column-wise nested loop: compute subject Total, Avg, Min, Max]
    E --> F{Subject Avg < 65.0?}
    F -- Yes --> G[Add to weak_subjects]
    F -- No --> H[Mark subject OK]
    G --> I[Print Top Performers & Weak Subjects]
    H --> I
    I --> J([End])
```

## 6. Pseudocode
```text
BEGIN
    LOAD subjects, students, marks_matrix
    SET highest_avg = -1
    FOR i FROM 0 TO num_students - 1 DO
        COMPUTE row_total, row_min, row_max, failed_any FROM marks_matrix[i]
        row_avg = row_total / num_subjects
        IF NOT failed_any AND row_avg > highest_avg THEN highest_avg = row_avg
        PRINT student row stats
    ENDFOR
    FOR j FROM 0 TO num_subjects - 1 DO
        COMPUTE col_total, col_min, col_max across marks_matrix[0..n-1][j]
        col_avg = col_total / num_students
        IF col_avg < 65.0 THEN APPEND (subjects[j], col_avg) TO weak_subjects
        PRINT subject column stats
    ENDFOR
    PRINT top performers and weak_subjects
END
```

## 7. Python Source Code
Refer to [`case_studies/42_student_marks_matrix_analysis.py`](../case_studies/42_student_marks_matrix_analysis.py).

## 8. Test Cases
| Test ID | Scope | Input / Condition | Expected Output | Actual Output | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| TC-01 | Row-wise failure detection | `S103 Chetan` has Physics = 35 (< 40) | Status = `FAIL`, Avg = 48.60% | `FAIL`, Avg = 48.60% | PASS |
| TC-02 | Top performer identification | `S104 Divya` (`[94, 71, 61, 93, 86]`) | Total = 405, Avg = 81.00% | `S104 Divya`: Total 405, 81.00% | PASS |
| TC-03 | Low subject average flagging | Physics (59.83), Chem (55.33) < 65.0 | Both flagged `LOW AVERAGE` | Both flagged | PASS |

## 9. Output Screenshot
![Output Screenshot](../screenshots/42_student_marks_matrix_analysis.svg)

<details>
<summary>Captured Console Output</summary>

```text
============================================================================
CASE STUDY 42: STUDENT MARKS MATRIX ANALYSIS
============================================================================
Select mode (1 = Built-in Matrix Data, 2 = Custom Input) [1]: 
--- ROW-WISE STUDENT STATISTICS ---
ID     Name       Total   Avg%     Min   Max   Status
----------------------------------------------------------------------------
S101   Aarav      397     79.40    58    95    PASS
S102   Bhavna     375     75.00    54    90    PASS
S103   Chetan     243     48.60    35    60    FAIL
S104   Divya      405     81.00    61    94    PASS
S105   Esha       343     68.60    52    82    PASS
S106   Farhan     371     74.20    59    88    PASS

--- COLUMN-WISE SUBJECT STATISTICS ---
Math       476      79.33     45     94     OK
Physics    359      59.83     35     71     LOW AVERAGE (< 65)
Chem       332      55.33     48     61     LOW AVERAGE (< 65)
CS         508      84.67     60     95     OK
English    459      76.50     55     86     OK

--- TOP PERFORMERS ---
- S104 Divya: Total = 405, Average = 81.00%

--- SUBJECTS WITH LOW AVERAGE PERFORMANCE ---
- Physics: 59.83% (needs academic intervention)
- Chem: 55.33% (needs academic intervention)
```

</details>

## 10. Conclusion
Nested lists combined with row-major and column-major loops allow full multi-dimensional academic analytics without any external libraries.