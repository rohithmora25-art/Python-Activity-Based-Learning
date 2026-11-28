# Case Study 04: Employee Payroll and Deduction Analysis

**Source Code:** [`case_studies/04_employee_payroll_deduction_analysis.py`](../case_studies/04_employee_payroll_deduction_analysis.py)

---

## 1. Problem Statement
Build a Python application that calculates employees' gross salary from basic pay, allowances (HRA and DA), overtime compensation, and performance incentives, applies progressive deductions (Provident Fund, Professional Tax, and slab-based Income Tax), and prints a formatted payroll statement.

## 2. Objectives
- Store employee compensation inputs using structured tuples inside a list.
- Compute allowances, overtime pay, and rating-based incentives cleanly with conditional logic.
- Apply progressive tax slabs and mandatory statutory deductions.
- Generate an aligned tabular salary statement along with aggregate payroll totals.

## 3. Assumptions
- HRA is 20% of basic pay and DA is 15% of basic pay.
- Performance incentive: Rating `A` = 10% of basic, Rating `B` = 5% of basic, Rating `C` = 0%.
- Provident Fund (PF) = 12% of basic pay; Professional Tax = Rs. 200 if gross > Rs. 25,000 else Rs. 0.
- Progressive monthly Income Tax: 0% up to Rs. 30,000; 10% on Rs. 30,001-60,000; 20% above Rs. 60,000.

## 4. Algorithm
1. Start and select built-in or custom employee input.
2. Read each employee tuple `(emp_id, name, basic, ot_hrs, ot_rate, rating)`.
3. Calculate `hra = 0.20 * basic`, `da = 0.15 * basic`, `overtime_pay = ot_hrs * ot_rate`, and rating `incentive`.
4. Sum components to obtain `gross_salary`.
5. Compute `pf = 0.12 * basic`, `prof_tax`, and progressive `income_tax` based on `gross_salary`.
6. Calculate `total_deductions` and `net_salary = gross_salary - total_deductions`.
7. Append statement tuple to `payroll_statements` and accumulate organization totals.
8. Print the formatted table and overall gross, deduction, and net totals.
9. Stop.

## 5. Flowchart
```mermaid
flowchart TD
    A([Start]) --> B[Load employee tuples list]
    B --> C{More employees?}
    C -- Yes --> D[Unpack tuple & compute HRA, DA, OT, Incentive]
    D --> E[Compute gross_salary]
    E --> F[Compute PF & Professional Tax]
    F --> G{gross_salary slab?}
    G -- "<= 30,000" --> H[tax = 0]
    G -- "30,001 - 60,000" --> I[tax = 10% excess over 30k]
    G -- "> 60,000" --> J[tax = 3000 + 20% excess over 60k]
    H --> K[net = gross - total_deductions]
    I --> K
    J --> K
    K --> C
    C -- No --> L[Print formatted salary table & totals]
    L --> M([End])
```

## 6. Pseudocode
```text
BEGIN
    LOAD employees list of (emp_id, name, basic, ot_hrs, ot_rate, rating)
    FOR EACH employee IN employees DO
        hra = 0.20 * basic
        da = 0.15 * basic
        ot_pay = ot_hrs * ot_rate
        incentive = 0.10 * basic IF rating=='A' ELSE (0.05 * basic IF rating=='B' ELSE 0)
        gross = basic + hra + da + ot_pay + incentive
        pf = 0.12 * basic
        pt = 200 IF gross > 25000 ELSE 0
        COMPUTE progressive income_tax on gross
        net = gross - (pf + pt + income_tax)
        STORE statement tuple & UPDATE totals
    ENDFOR
    PRINT formatted payroll table and summary totals
END
```

## 7. Python Source Code
Refer to [`case_studies/04_employee_payroll_deduction_analysis.py`](../case_studies/04_employee_payroll_deduction_analysis.py).

## 8. Test Cases
| Test ID | Employee | Input (Basic, OT, Rating) | Expected Net Pay | Actual Net Pay | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| TC-01 | `EMP01` Ananya Rao | Basic 24000, OT 5x250, Rating B | Gross 34850.00, Tax 485.00, Net 31285.00 | Net 31285.00 | PASS |
| TC-02 | `EMP02` Karthik Menon | Basic 42000, OT 10x350, Rating A | Gross 64400.00, Tax 3880.00, Net 55280.00 | Net 55280.00 | PASS |
| TC-03 | `EMP03` Priya Nair | Basic 65000, OT 4x500, Rating A | Gross 96250.00, Tax 10250.00, Net 78000.00 | Net 78000.00 | PASS |
| TC-04 | `EMP04` Rahul Joshi | Basic 18000, OT 0, Rating C | Gross 24300.00, PT 0, Tax 0, Net 22140.00 | Net 22140.00 | PASS |

## 9. Output Screenshot
![Output Screenshot](../screenshots/04_employee_payroll_deduction_analysis.svg)

<details>
<summary>Captured Console Output</summary>

```text
============================================================================
CASE STUDY 04: EMPLOYEE PAYROLL AND DEDUCTION ANALYSIS
============================================================================
Select mode (1 = Built-in Test Data, 2 = Custom Input) [1]: 
--- FORMATTED PAYROLL STATEMENT ---
ID      Name            Basic     Allow+OT   Gross      PF+PT     Tax       Net Pay
----------------------------------------------------------------------------
EMP01   Ananya Rao      24000.00  10850.00   34850.00   3080.00   485.00    31285.00
EMP02   Karthik Menon   42000.00  22400.00   64400.00   5240.00   3880.00   55280.00
EMP03   Priya Nair      65000.00  31250.00   96250.00   8000.00   10250.00  78000.00
EMP04   Rahul Joshi     18000.00  6300.00    24300.00   2160.00   0.00      22140.00
----------------------------------------------------------------------------
TOTAL GROSS PAYROLL : Rs. 219,800.00
TOTAL DEDUCTIONS    : Rs. 33,095.00
TOTAL NET DISBURSAL : Rs. 186,705.00
```

</details>

## 10. Conclusion
The payroll analysis program automates gross salary calculation, multi-tier statutory and tax deductions, and crisp formatted reporting across multiple employees using only tuples, lists, conditionals, and loops.