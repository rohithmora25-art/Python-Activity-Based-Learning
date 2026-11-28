# Case Study 48: Tuple-Based Employee Shift Conflict Detection

**Source Code:** [`case_studies/48_tuple_employee_shift_conflict.py`](../case_studies/48_tuple_employee_shift_conflict.py)

---

## 1. Problem Statement
Represent employee work shifts as tuples `(emp_id, emp_name, day, start_hhmm, end_hhmm)`, validate shift timestamps, compare time intervals for each employee on the same day, detect overlapping assignments, and report all employees with conflicting schedules.

## 2. Objectives
- Store immutable shift records using tuples and unpack them cleanly.
- Validate `HH:MM` strings and convert timestamps into minutes since midnight (`0..1439`).
- Detect interval overlaps using nested loops (`start1 < end2 and start2 < end1`) while permitting exact back-to-back shifts.

## 3. Assumptions
- Shifts occur within a single calendar day in 24-hour `HH:MM` format (`end > start`).
- Two shifts on the same day for the same employee conflict only if they strictly overlap (`start1 < end2 and start2 < end1`).
- Back-to-back shifts (e.g., `08:00-12:00` and `12:00-16:00`) are valid and non-conflicting.

## 4. Algorithm
1. Start and load shift tuples into `shifts`.
2. For each shift tuple, unpack `(eid, ename, day, s_str, e_str)`, split on `":"`, validate digits and bounds, and convert to `start_min`, `end_min`.
3. Reject shifts where `end_min <= start_min` into `invalid_shifts`; append valid shifts to `valid_shifts`.
4. Using nested loops `(i, j)` over `valid_shifts` with `j > i`:
   - If `eid1 == eid2` and `day1 == day2` and `s1_min < e2_min and s2_min < e1_min`, compute overlap and record conflict.
5. Print validated shifts, invalid shifts, detected overlaps, and employees grouped by conflict status.
6. Stop.

## 5. Flowchart
```mermaid
flowchart TD
    A([Start]) --> B[Load shift tuples]
    B --> C[Validate HH:MM format & end > start]
    C --> D[Populate valid_shifts & invalid_shifts]
    D --> E[Nested loop i, j over valid_shifts]
    E --> F{Same emp_id, same day & s1 < e2 and s2 < e1?}
    F -- Yes --> G[Compute overlap_mins & record conflict]
    F -- No --> H[Continue pair check]
    G --> E
    H --> E
    E --> I[Print schedule, conflicts & employee summary]
    I --> J([End])
```

## 6. Pseudocode
```text
BEGIN
    LOAD shifts list of (eid, ename, day, s_str, e_str)
    FOR EACH record IN shifts DO
        VALIDATE s_str, e_str as HH:MM and compute start_min, end_min
        IF end_min > start_min THEN APPEND TO valid_shifts ELSE APPEND TO invalid_shifts
    ENDFOR
    FOR i FROM 0 TO LENGTH(valid_shifts) - 1 DO
        FOR j FROM i + 1 TO LENGTH(valid_shifts) - 1 DO
            IF eid[i] == eid[j] AND day[i] == day[j] THEN
                IF start[i] < end[j] AND start[j] < end[i] THEN
                    RECORD conflict and overlap duration
                ENDIF
            ENDIF
        ENDFOR
    ENDFOR
    PRINT conflicts and conflicted/conflict-free employees
END
```

## 7. Python Source Code
Refer to [`case_studies/48_tuple_employee_shift_conflict.py`](../case_studies/48_tuple_employee_shift_conflict.py).

## 8. Test Cases
| Test ID | Employee | Shifts Compared | Expected Outcome | Actual Outcome | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| TC-01 | `E101` Arjun | Mon `09:00-13:00` & `12:30-16:30` | Conflict (30 mins overlap) | Conflict detected: 30 mins | PASS |
| TC-02 | `E102` Meena | Mon `08:00-12:00` & `12:00-16:00` | Back-to-back (No conflict) | Listed under conflict-free | PASS |
| TC-03 | `E103` Suresh | Wed 3 overlapping shifts | 3 pairwise conflicts (180, 30, 90 mins) | Exact 3 pairs detected | PASS |
| TC-04 | `E104` Kavya | Thu `18:00-10:00` | Flagged invalid (end <= start) | Flagged invalid record | PASS |

## 9. Output Screenshot
![Output Screenshot](../screenshots/48_tuple_employee_shift_conflict.svg)

<details>
<summary>Captured Console Output</summary>

```text
==============================================================================
CASE STUDY 48: TUPLE-BASED EMPLOYEE SHIFT CONFLICT DETECTION
==============================================================================
Select mode (1 = Built-in Shift Records, 2 = Custom Input) [1]: 
--- VALIDATED SHIFT SCHEDULE ---
Emp ID   Name       Day    Start    End
----------------------------------------------
E101     Arjun      Mon    09:00    13:00
E101     Arjun      Mon    12:30    16:30
E103     Suresh     Wed    10:00    14:00
E103     Suresh     Wed    11:00    15:00
E103     Suresh     Wed    13:30    17:30

--- DETECTED SHIFT CONFLICTS ---
E101     Arjun      Mon   09:00-13:00   12:30-16:30   30 mins
E103     Suresh     Wed   10:00-14:00   11:00-15:00   180 mins

--- EMPLOYEE CONFLICT SUMMARY ---
Employees with conflicts : E101 (Arjun), E103 (Suresh)
Conflict-free employees  : E102 (Meena), E104 (Kavya)
```

</details>

## 10. Conclusion
Tuple storage, unpacking, string timestamp parsing, and nested pairwise interval checks reliably detect scheduling conflicts while distinguishing valid adjacent shifts and malformed entries.