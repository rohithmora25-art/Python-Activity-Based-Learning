# Case Study 35: Text Compression Using Character Runs

**Source Code:** [`case_studies/35_text_compression_character_runs.py`](../case_studies/35_text_compression_character_runs.py)

---

## 1. Problem Statement
Develop a Python program that compresses strings by grouping consecutive repeated characters (Run-Length Encoding), compares original and encoded lengths, identifies cases where encoding is not beneficial (`encoded length >= original length`), and verifies lossless reconstruction.

## 2. Objectives
- Traverse strings sequentially using loops and character indexing.
- Encode consecutive character runs as `<char><count>`.
- Compare `len(encoded)` vs `len(original)` to decide whether compression is beneficial.
- Decode the compressed string back and verify lossless round-trip equality.

## 3. Assumptions
- Input strings consist of non-digit characters (letters/symbols) so run counts can be unambiguously parsed during decoding.
- Compression is beneficial only when `len(encoded) < len(original)`.
- Empty strings produce no compressed output and are reported separately.

## 4. Algorithm
1. Start and obtain input strings (built-in suite or custom string).
2. If `len(original) == 0`, report empty string and continue.
3. Initialize `current_char = original[0]`, `run_count = 1`, and `encoded = ""`.
4. Loop `idx` from `1` to `len(original) - 1`:
   - If `original[idx] == current_char`, increment `run_count`.
   - Else append `current_char + str(run_count)` to `encoded`, reset `current_char`, and set `run_count = 1`.
5. Append the final `current_char + str(run_count)` to `encoded`.
6. Compare `len(encoded)` against `len(original)` to compute space saved and classify `BENEFICIAL` vs `NOT BENEFICIAL`.
7. Decode `encoded` with a `while` loop reading each character followed by its multi-digit count and check `decoded == original`.
8. Print per-case results and the summary table.
9. Stop.

## 5. Flowchart
```mermaid
flowchart TD
    A([Start]) --> B[Read original string]
    B --> C{Length == 0?}
    C -- Yes --> D[Report EMPTY string]
    C -- No --> E[Init current_char, run_count = 1, encoded = empty]
    E --> F[Loop remaining characters]
    F --> G{Same as current_char?}
    G -- Yes --> H[Increment run_count]
    G -- No --> I[Append char + count; reset run]
    H --> F
    I --> F
    F --> J[Append final run]
    J --> K{len encoded < len original?}
    K -- Yes --> L[Verdict: BENEFICIAL]
    K -- No --> M[Verdict: NOT BENEFICIAL]
    L --> N[Decode & verify round-trip]
    M --> N
    D --> O([End])
    N --> O
```

## 6. Pseudocode
```text
BEGIN
    READ original string
    IF LENGTH(original) == 0 THEN
        PRINT "Empty string"
        STOP
    ENDIF
    SET current_char = original[0], run_count = 1, encoded = ""
    FOR idx FROM 1 TO LENGTH(original) - 1 DO
        IF original[idx] == current_char THEN
            run_count = run_count + 1
        ELSE
            encoded = encoded + current_char + STR(run_count)
            current_char = original[idx]
            run_count = 1
        ENDIF
    ENDFOR
    encoded = encoded + current_char + STR(run_count)
    COMPARE LENGTH(encoded) WITH LENGTH(original)
    DECODE encoded AND ASSERT decoded == original
END
```

## 7. Python Source Code
Refer to [`case_studies/35_text_compression_character_runs.py`](../case_studies/35_text_compression_character_runs.py).

## 8. Test Cases
| Test ID | Input | Expected Encoded | Expected Verdict | Actual Output | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| TC-01 | `AAABBBCCDAA` | `A3B3C2D1A2` (10 vs 11) | `BENEFICIAL`, Round-trip `True` | `A3B3C2D1A2`, `BENEFICIAL`, `True` | PASS |
| TC-02 | `WWWWWWWWWWWWB...B` (53 chars) | `W12B1W12B3W24B1` (15 vs 53) | `BENEFICIAL` (+71.7% saved) | `W12B1W12B3W24B1`, +71.7% | PASS |
| TC-03 | `ABCDEF` (6 chars) | `A1B1C1D1E1F1` (12 vs 6) | `NOT BENEFICIAL` (keep original) | `NOT BENEFICIAL`, kept `ABCDEF` | PASS |
| TC-04 | `AABBCC` (6 chars) | `A2B2C2` (6 vs 6) | `NOT BENEFICIAL` (0% saved) | `NOT BENEFICIAL`, kept `AABBCC` | PASS |
| TC-05 | `""` (empty) | `""` | `EMPTY` | Reported empty string | PASS |

## 9. Output Screenshot
![Output Screenshot](../screenshots/35_text_compression_character_runs.svg)

<details>
<summary>Captured Console Output</summary>

```text
==========================================================================
CASE STUDY 35: TEXT COMPRESSION USING CHARACTER RUNS (RLE)
==========================================================================
Select mode (1 = Built-in Test Cases, 2 = Custom String) [1]: 
--- Input String: 'AAABBBCCDAA' ---
Original Length : 11
Encoded String  : 'A3B3C2D1A2' (Length: 10)
Space Saved     : 1 chars (+9.1%)
Verdict         : BENEFICIAL
Recommended Out : 'A3B3C2D1A2' | Round-trip Verified: True

--- COMPRESSION SUMMARY ---
Orig Len   Enc Len    Verdict
------------------------------------------------
11         10         BENEFICIAL
53         15         BENEFICIAL
6          12         NOT BENEFICIAL (Original kept)
6          6          NOT BENEFICIAL (Original kept)
0          0          EMPTY
```

</details>

## 10. Conclusion
The run-length encoder accurately compresses consecutive character runs, quantifies compression gains, rejects non-beneficial expansion cases, and verifies lossless decoding using pure string and loop constructs.