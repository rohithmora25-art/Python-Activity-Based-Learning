# Case Study 27: Advanced Numeric Pattern Generator

**Source Code:** [`case_studies/27_advanced_numeric_pattern_generator.py`](../case_studies/27_advanced_numeric_pattern_generator.py)

---

## 1. Problem Statement
Create a Python program that generates symmetric numeric patterns-specifically a Hollow Numeric Diamond and a Symmetric Palindromic Numeric Pyramid-based on user-specified dimensions, while validating invalid dimensions and maintaining clean column alignment.

## 2. Objectives
- Validate numeric dimension inputs (reject non-numeric strings and out-of-range dimensions).
- Use nested `for` loops to construct aligned hollow diamond and palindromic numeric patterns.
- Build formatted rows via string concatenation without relying on external libraries.

## 3. Assumptions
- Valid dimension `n` is an integer in `[2, 9]` so every printed digit has width 1 and remains symmetrically aligned.
- Pattern choice `1` renders the Hollow Numeric Diamond, `2` renders the Symmetric Palindromic Numeric Pyramid, and `3` renders both.

## 4. Algorithm
1. Start and choose built-in test cases or custom input mode.
2. For each `(dim_str, p_type)` test case, verify `dim_str.isdigit()` and `2 <= int(dim_str) <= 9`.
3. If invalid, print a descriptive validation error and skip to the next case.
4. For the Hollow Numeric Diamond (`p_type` in `("1", "3")`):
   - Iterate upper rows `1..n` and lower rows `n-1..1`, appending leading spaces, left digit `row`, inner spaces (`2*row - 3` pairs) when `row > 1`, and right digit `row`.
5. For the Symmetric Palindromic Pyramid (`p_type` in `("2", "3")`):
   - Iterate rows `1..n`, appending `n - row` leading space pairs, ascending numbers `1..row`, and descending numbers `row-1..1`.
6. Stop.

## 5. Flowchart
```mermaid
flowchart TD
    A([Start]) --> B[Read size dim_str & pattern_choice]
    B --> C{Is dim_str integer in 2..9?}
    C -- No --> D[Print validation error]
    C -- Yes --> E{Pattern type 1 or 3?}
    E -- Yes --> F[Nested loops: print Hollow Numeric Diamond]
    E -- No --> G{Pattern type 2 or 3?}
    F --> G
    G -- Yes --> H[Nested loops: print Palindromic Pyramid]
    G -- No --> I([End])
    D --> I
    H --> I
```

## 6. Pseudocode
```text
BEGIN
    READ (dim_str, p_type)
    IF NOT IS_DIGIT(dim_str) OR INT(dim_str) < 2 OR INT(dim_str) > 9 THEN
        PRINT "Validation Error"
        CONTINUE
    ENDIF
    n = INT(dim_str)
    IF p_type == "1" OR p_type == "3" THEN
        FOR row FROM 1 TO n DO PRINT hollow diamond row
        FOR row FROM n - 1 DOWNTO 1 DO PRINT hollow diamond row
    ENDIF
    IF p_type == "2" OR p_type == "3" THEN
        FOR row FROM 1 TO n DO PRINT spaces + 1..row + (row-1)..1
    ENDIF
END
```

## 7. Python Source Code
Refer to [`case_studies/27_advanced_numeric_pattern_generator.py`](../case_studies/27_advanced_numeric_pattern_generator.py).

## 8. Test Cases
| Test ID | Input (`size`, `type`) | Expected Outcome | Actual Outcome | Status |
| :--- | :--- | :--- | :--- | :--- |
| TC-01 | `('1', '3')` | Validation error (out of range < 2) | Validation error printed | PASS |
| TC-02 | `('12', '1')` | Validation error (out of range > 9) | Validation error printed | PASS |
| TC-03 | `('abc', '2')` | Validation error (non-integer) | Validation error printed | PASS |
| TC-04 | `('4', '1')` | Aligned 7-row Hollow Numeric Diamond | Symmetric hollow diamond printed | PASS |
| TC-05 | `('5', '2')` | Aligned 5-row Palindromic Numeric Pyramid | Symmetric pyramid printed | PASS |

## 9. Output Screenshot
![Output Screenshot](../screenshots/27_advanced_numeric_pattern_generator.svg)

<details>
<summary>Captured Console Output</summary>

```text
========================================================================
CASE STUDY 27: ADVANCED NUMERIC PATTERN GENERATOR
========================================================================
Select mode (1 = Built-in Test Cases, 2 = Custom Dimension) [1]: 
>>> Test Input -> size='1', pattern_type='3'
Validation Error: Dimension must be between 2 and 9 for symmetric alignment.

>>> Test Input -> size='12', pattern_type='1'
Validation Error: Dimension must be between 2 and 9 for symmetric alignment.

>>> Test Input -> size='abc', pattern_type='2'
Validation Error: Dimension must be a positive integer.

>>> Test Input -> size='4', pattern_type='1'

[Hollow Numeric Diamond (n = 4)]
      1
    2   2
  3       3
4           4
  3       3
    2   2
      1

>>> Test Input -> size='5', pattern_type='2'

[Symmetric Palindromic Numeric Pyramid (n = 5)]
        1
      1 2 1
    1 2 3 2 1
  1 2 3 4 3 2 1
1 2 3 4 5 4 3 2 1
```

</details>

## 10. Conclusion
The pattern generator demonstrates nested loop control, boundary validation, and precise spacing arithmetic to output symmetric hollow diamonds and numeric pyramids.