# Case Study 02: Progressive Electricity Billing

**Source Code:** [`case_studies/02_progressive_electricity_billing.py`](../case_studies/02_progressive_electricity_billing.py)

---

## 1. Problem Statement
Develop a Python program to calculate monthly household electricity bills using progressive consumption slabs, a fixed meter charge, conditional surcharges for high consumption, and rebates for low consumption. The program must then compare bills across multiple months and identify unusual consumption increases.

## 2. Objectives
- Implement tiered slab-based billing calculations using arithmetic operators and conditional statements.
- Apply fixed charges, high-usage surcharges (> 400 units), and low-usage rebates (<= 100 units).
- Compute month-over-month percentage changes and overall average consumption using lists and tuple unpacking.
- Flag months showing abnormal spikes (>= 30% MoM increase or >= 1.4x average consumption).

## 3. Assumptions
- Tariff slabs: 0-100 units @ Rs. 3.00/unit, 101-250 @ Rs. 5.50/unit, 251-500 @ Rs. 7.50/unit, > 500 @ Rs. 9.50/unit.
- Fixed monthly meter charge is Rs. 75.00.
- Surcharge of 8% of energy charge applies if units > 400; eco-rebate of 5% of energy charge applies if units <= 100.
- Unusual increase is flagged when month-over-month growth >= 30% or usage >= 1.4x average units.

## 4. Algorithm
1. Start and select built-in or custom monthly reading input.
2. Store monthly readings as `(month_name, units)` tuples in `monthly_readings`.
3. For each `(month_name, units)`, split `units` sequentially across the four tariff slabs to compute `energy_charge`.
4. Compute `surcharge` (8% if `units > 400`) and `rebate` (5% if `units <= 100`).
5. Calculate `net_bill = energy_charge + 75.0 + surcharge - rebate` and store in `bill_records`.
6. Compute `avg_units` across all months.
7. Iterate through `bill_records` comparing each month after the first against the previous month (`mom_change_pct`) and `1.4 * avg_units`.
8. Print the itemized monthly table, anomaly flags, average units, and total bill.
9. Stop.

## 5. Flowchart
```mermaid
flowchart TD
    A([Start]) --> B[Read monthly tuples month, units]
    B --> C[Loop over each month]
    C --> D[Compute slab-wise energy_charge]
    D --> E{units > 400?}
    E -- Yes --> F[Apply 8% surcharge]
    E -- No --> G{units <= 100?}
    G -- Yes --> H[Apply 5% rebate]
    G -- No --> I[No surcharge or rebate]
    F --> J[Compute net_bill & accumulate totals]
    H --> J
    I --> J
    J --> K{More months?}
    K -- Yes --> C
    K -- No --> L[Compute avg_units & MoM % changes]
    L --> M[Flag MoM >= 30% or units >= 1.4x avg]
    M --> N([End])
```

## 6. Pseudocode
```text
BEGIN
    SET FIXED_CHARGE = 75.0
    READ monthly_readings list of (month, units)

    FOR EACH (month, units) IN monthly_readings DO
        COMPUTE energy_charge across slabs (100, 150, 250, remainder)
        IF units > 400 THEN surcharge = 0.08 * energy_charge ELSE surcharge = 0
        IF units <= 100 THEN rebate = 0.05 * energy_charge ELSE rebate = 0
        net_bill = energy_charge + FIXED_CHARGE + surcharge - rebate
        STORE (month, units, energy_charge, surcharge, rebate, net_bill)
    ENDFOR

    avg_units = total_units / LENGTH(bill_records)
    FOR EACH month index i FROM 1 TO LENGTH(bill_records) - 1 DO
        COMPUTE mom_pct = ((units[i] - units[i-1]) / units[i-1]) * 100
        IF mom_pct >= 30 OR units[i] >= 1.4 * avg_units THEN
            FLAG month as UNUSUAL INCREASE
        ENDIF
    ENDFOR
END
```

## 7. Python Source Code
Refer to [`case_studies/02_progressive_electricity_billing.py`](../case_studies/02_progressive_electricity_billing.py).

## 8. Test Cases
| Test ID | Scenario | Input | Expected Output | Actual Output | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| TC-01 | Low usage with rebate | `Jan`, 90 units | Energy 270.00, Rebate 13.50, Net 331.50 | Energy 270.00, Rebate 13.50, Net 331.50 | PASS |
| TC-02 | Multi-slab + Surcharge | `Apr`, 440 units | Energy 2550.00, Surcharge 204.00, Net 2829.00 | Energy 2550.00, Surcharge 204.00, Net 2829.00 | PASS |
| TC-03 | Highest slab (>500) + Avg spike | `May`, 560 units | Energy 3570.00, Surcharge 285.60, Net 3930.60, Flagged above 1.4x avg | Exact values and flagged | PASS |
| TC-04 | Consumption drop | `Jun`, 290 units (-48.2% vs May) | Net 1500.00, Status `NORMAL` | Net 1500.00, Status `NORMAL` | PASS |

## 9. Output Screenshot
![Output Screenshot](../screenshots/02_progressive_electricity_billing.svg)

<details>
<summary>Captured Console Output</summary>

```text
========================================================================
CASE STUDY 02: PROGRESSIVE ELECTRICITY BILLING & TREND ANALYSIS
========================================================================
Select mode (1 = Built-in Test Data, 2 = Custom Input) [1]: 
--- MONTHLY ELECTRICITY BILL BREAKDOWN ---
Month    Units   Energy     Fixed    Surchg    Rebate    Net Bill
------------------------------------------------------------------------
Jan      90      270.00     75.00    0.00      13.50     331.50
Feb      160     630.00     75.00    0.00      0.00      705.00
Mar      210     905.00     75.00    0.00      0.00      980.00
Apr      440     2550.00    75.00    204.00    0.00      2829.00
May      560     3570.00    75.00    285.60    0.00      3930.60
Jun      290     1425.00    75.00    0.00      0.00      1500.00

--- MONTH-OVER-MONTH COMPARISON & ANOMALY DETECTION ---
Jan: Baseline month (90 units, Rs. 331.50)
Feb: 160 units (MoM: +77.8%) -> UNUSUAL INCREASE (+77.8% vs Jan)
Mar: 210 units (MoM: +31.2%) -> UNUSUAL INCREASE (+31.2% vs Feb)
Apr: 440 units (MoM: +109.5%) -> UNUSUAL INCREASE (+109.5% vs Mar, Above 1.4x avg (291.7))
May: 560 units (MoM: +27.3%) -> UNUSUAL INCREASE (Above 1.4x avg (291.7))
Jun: 290 units (MoM: -48.2%) -> NORMAL

Average Monthly Consumption: 291.67 units | Total Bill: Rs. 10276.10
Unusual Increase Months: Feb, Mar, Apr, May
```

</details>

## 10. Conclusion
The progressive electricity billing script accurately models tiered utility tariffs, surcharges, rebates, and multi-month spike detection using elementary loops, conditionals, lists, and tuples.