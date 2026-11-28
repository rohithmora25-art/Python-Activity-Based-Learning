# Case Study 38: ATM Menu-Driven Banking Simulation

**Source Code:** [`case_studies/38_atm_menu_driven_banking.py`](../case_studies/38_atm_menu_driven_banking.py)

---

## 1. Problem Statement
Implement an ATM menu-driven banking simulation using a `while` loop that supports deposits, withdrawals, balance inquiries, and transaction summaries, while enforcing minimum balance rules, per-transaction limits, daily withdrawal caps, and input validation.

## 2. Objectives
- Build an interactive/scripted menu loop (`1` Deposit, `2` Withdraw, `3` Balance Inquiry, `4` Summary, `5` Exit).
- Validate deposit and withdrawal constraints (positive amounts, multiples of Rs. 100, transaction cap, daily cap, minimum balance).
- Record every valid and rejected attempt as a tuple in `transactions` and display a structured summary.

## 3. Assumptions
- Initial account balance is Rs. 15,000.00; minimum required balance is Rs. 1,000.00.
- Maximum single deposit is Rs. 50,000.00.
- Withdrawals must be multiples of Rs. 100, at most Rs. 20,000.00 per transaction, and at most Rs. 40,000.00 per day.

## 4. Algorithm
1. Start and initialize `balance = 15000.0`, `withdrawn_today = 0.0`, `transactions = []`, and `txn_counter = 0`.
2. Enter a `while True` menu loop to accept choice (`1` to `5`).
3. On `1` (Deposit): reject if `amt <= 0` or `amt > 50000`; otherwise add to `balance` and log `SUCCESS` tuple.
4. On `2` (Withdraw): check `amt > 0`, `amt % 100 == 0`, `amt <= 20000`, `withdrawn_today + amt <= 40000`, and `balance - amt >= 1000`; deduct on pass, otherwise log rejection reason.
5. On `3` (Balance Inquiry): display `balance` and `withdrawn_today`.
6. On `4` (Summary): unpack each tuple in `transactions` and print table + success/rejected counts.
7. On `5` (Exit): print final balance and `break`.
8. Stop.

## 5. Flowchart
```mermaid
flowchart TD
    A(["Start: balance=15000"]) --> B[Menu Loop: Read choice 1-5]
    B --> C{Choice?}
    C -- 1 Deposit --> D{"0 < amt <= 50000?"}
    D -- Yes --> E[Add to balance & log SUCCESS]
    D -- No --> F[Log REJECTED]
    C -- 2 Withdraw --> G{Valid x100, limits & min bal?}
    G -- Yes --> H[Subtract balance, add withdrawn_today, log SUCCESS]
    G -- No --> F
    C -- 3 Inquiry --> I[Display balance & withdrawn_today]
    C -- 4 Summary --> J[Print transactions table & counts]
    C -- 5 Exit --> K[Print final balance]
    K --> L([End])
    E --> B
    F --> B
    I --> B
    J --> B
```

## 6. Pseudocode
```text
BEGIN
    SET balance = 15000.0, withdrawn_today = 0.0, transactions = []
    WHILE TRUE DO
        READ choice
        IF choice == "1" THEN
            READ amt
            VALIDATE 0 < amt <= 50000 -> UPDATE balance & APPEND txn tuple
        ELSE IF choice == "2" THEN
            READ amt
            VALIDATE amt > 0, amt % 100 == 0, amt <= 20000,
                     withdrawn_today + amt <= 40000, balance - amt >= 1000
            UPDATE balance & withdrawn_today OR LOG rejection
        ELSE IF choice == "3" THEN
            PRINT balance, withdrawn_today
        ELSE IF choice == "4" THEN
            PRINT transactions table and counts
        ELSE IF choice == "5" THEN
            PRINT final balance
            BREAK
        ENDIF
    ENDWHILE
END
```

## 7. Python Source Code
Refer to [`case_studies/38_atm_menu_driven_banking.py`](../case_studies/38_atm_menu_driven_banking.py).

## 8. Test Cases
| Test ID | Action | Input | Expected Outcome | Actual Outcome | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| TC-01 | Initial balance inquiry | Choice `3` | Balance Rs. 15,000.00 | Rs. 15,000.00 | PASS |
| TC-02 | Negative deposit | Choice `1`, `-500` | Rejected (Non-positive) | Rejected, balance unchanged | PASS |
| TC-03 | Valid deposit | Choice `1`, `10000` | Balance becomes Rs. 25,000.00 | Rs. 25,000.00 | PASS |
| TC-04 | Non-100 multiple withdrawal | Choice `2`, `1250` | Rejected (Not x100) | Rejected | PASS |
| TC-05 | Per-txn limit exceeded | Choice `2`, `25000` | Rejected (Txn Limit) | Rejected | PASS |
| TC-06 | Minimum balance breach | Choice `2`, `6500` (when bal=7000) | Rejected (Min Balance) | Rejected | PASS |
| TC-07 | Valid withdrawals + summary | Withdraw `18000`, `5000`, Choice `4` | 7 txns (3 Success, 4 Rejected), Final Rs. 2,000.00 | Exact summary & final balance | PASS |

## 9. Output Screenshot
![Output Screenshot](../screenshots/38_atm_menu_driven_banking.svg)

<details>
<summary>Captured Console Output</summary>

```text
==========================================================================
CASE STUDY 38: ATM MENU-DRIVEN BANKING SIMULATION
==========================================================================
Select mode (1 = Built-in Simulation Sequence, 2 = Interactive Menu) [1]: 
[Simulated Menu Choice -> 3]
Current Balance: Rs. 15,000.00 | Withdrawn Today: Rs. 0.00

[Simulated Menu Choice -> 1]
Deposit requested: Rs. -500.00
REJECTED: Deposit amount must be positive.

Total Txns: 7 | Successful: 3 | Rejected: 4

Session ended. Final Balance: Rs. 2,000.00
```

</details>

## 10. Conclusion
The menu-driven ATM simulator reliably enforces banking rules and limits, prevents invalid state updates, and maintains an accurate tuple-based audit trail.