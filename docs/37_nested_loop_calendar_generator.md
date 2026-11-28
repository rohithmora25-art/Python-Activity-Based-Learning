# Case Study 37: Nested Loop Calendar Generator

**Source Code:** [`case_studies/37_nested_loop_calendar_generator.py`](../case_studies/37_nested_loop_calendar_generator.py)

---

## 1. Problem Statement
Create a Python program that generates a formatted monthly calendar grid given a starting weekday (`0 = Sun` to `6 = Sat`) and month length (`28`, `29`, `30`, or `31` days), validating invalid inputs and aligning weeks cleanly using nested loops.

## 2. Objectives
- Store weekday labels and valid month lengths as tuples and check membership with `in`.
- Validate numeric inputs for weekday index (`0..6`) and month length (`28, 29, 30, 31`).
- Use nested `for` loops (week rows x 7 day columns) to align leading blanks and date numbers.

## 3. Assumptions
- Week starts on Sunday (`0`) and ends on Saturday (`6`).
- Only standard Gregorian month lengths `(28, 29, 30, 31)` are accepted.
- Each column is right-aligned to 5 characters for clean monospaced formatting.

## 4. Algorithm
1. Start and define tuples `WEEKDAYS` and `VALID_LENGTHS`.
2. Read calendar request `(title, start_str, days_str)`.
3. Verify `start_str` and `days_str` are digits, `0 <= start_day <= 6`, and `num_days in VALID_LENGTHS`.
4. Print month title and weekday header row from `WEEKDAYS`.
5. Compute `total_weeks = (start_day + num_days + 6) // 7` and initialize `current_day = 1`.
6. Outer loop `week` from `0` to `total_weeks - 1`; inner loop `col` from `0` to `6`:
   - If `week * 7 + col < start_day` or `current_day > num_days`, append 5 spaces.
   - Else append right-aligned `current_day` and increment `current_day`.
7. Print each formatted week row.
8. Stop.

## 5. Flowchart
```mermaid
flowchart TD
    A([Start]) --> B[Read title, start_str, days_str]
    B --> C{Valid weekday 0..6 and days in 28,29,30,31?}
    C -- No --> D[Print validation error]
    C -- Yes --> E[Print header from WEEKDAYS tuple]
    E --> F[Compute total_weeks; set current_day = 1]
    F --> G[Outer loop: week in 0..total_weeks-1]
    G --> H[Inner loop: col in 0..6]
    H --> I{Before start_day or > num_days?}
    I -- Yes --> J[Append blank cell]
    I -- No --> K[Append current_day & increment]
    J --> H
    K --> H
    H --> L[Print week row]
    L --> G
    D --> M([End])
    G --> M
```

## 6. Pseudocode
```text
BEGIN
    SET WEEKDAYS = ("Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat")
    SET VALID_LENGTHS = (28, 29, 30, 31)
    VALIDATE start_day IN 0..6 AND num_days IN VALID_LENGTHS
    PRINT header from WEEKDAYS
    total_weeks = (start_day + num_days + 6) // 7
    current_day = 1
    FOR week FROM 0 TO total_weeks - 1 DO
        row_str = ""
        FOR col FROM 0 TO 6 DO
            IF (week * 7 + col) < start_day OR current_day > num_days THEN
                row_str += "     "
            ELSE
                row_str += FORMAT(current_day, width=5)
                current_day += 1
            ENDIF
        ENDFOR
        PRINT row_str
    ENDFOR
END
```

## 7. Python Source Code
Refer to [`case_studies/37_nested_loop_calendar_generator.py`](../case_studies/37_nested_loop_calendar_generator.py).

## 8. Test Cases
| Test ID | Request | Expected Outcome | Actual Outcome | Status |
| :--- | :--- | :--- | :--- | :--- |
| TC-01 | `start='2', days='32'` | Validation error (invalid month length) | Error printed | PASS |
| TC-02 | `start='8', days='30'` | Validation error (weekday > 6) | Error printed | PASS |
| TC-03 | November 2026 (`start=0, days=30`) | 5 rows, 1 on Sun, 30 on Mon | Aligned 5-week calendar | PASS |
| TC-04 | February 2026 (`start=0, days=28`) | Exact 4 rows (Sun-Sat) | Exact 4-row grid | PASS |
| TC-05 | October 2026 (`start=4, days=31`) | 4 leading blanks, 1 on Thu, 31 on Sat | Aligned 5-week grid | PASS |

## 9. Output Screenshot
![Output Screenshot](../screenshots/37_nested_loop_calendar_generator.svg)

<details>
<summary>Captured Console Output</summary>

```text
====================================================================
CASE STUDY 37: NESTED LOOP MONTHLY CALENDAR GENERATOR
====================================================================
Select mode (1 = Built-in Test Cases, 2 = Custom Input) [1]: 
>>> Request: November 2026 | start_day='0' | num_days='30'

        November 2026 (Starts on Sun)
-----------------------------------
  Sun  Mon  Tue  Wed  Thu  Fri  Sat
-----------------------------------
    1    2    3    4    5    6    7
    8    9   10   11   12   13   14
   15   16   17   18   19   20   21
   22   23   24   25   26   27   28
   29   30
-----------------------------------
```

</details>

## 10. Conclusion
The calendar generator cleanly validates weekday and month-length bounds and produces properly aligned monthly grids via nested loops and tuple indexing.