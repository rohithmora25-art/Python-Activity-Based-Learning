# Case Study 38: ATM Menu-Driven Banking Simulation
# Syllabus topics used: variables, data types, operators, conditionals,
# while/for loops, strings, lists, tuples, tuple unpacking.

print("=" * 74)
print("CASE STUDY 38: ATM MENU-DRIVEN BANKING SIMULATION")
print("=" * 74)

MIN_BALANCE = 1000.0
MAX_DEPOSIT = 50000.0
MAX_WITHDRAW_TXN = 20000.0
DAILY_WITHDRAW_LIMIT = 40000.0

balance = 15000.0
withdrawn_today = 0.0
transactions = []
txn_counter = 0

mode = input("Select mode (1 = Built-in Simulation Sequence, 2 = Interactive Menu) [1]: ").strip()
if mode == "":
    mode = "1"

scripted_actions = [
    ("3", 0.0),
    ("1", -500.0),
    ("1", 10000.0),
    ("2", 1250.0),
    ("2", 25000.0),
    ("2", 18000.0),
    ("2", 6500.0),
    ("2", 5000.0),
    ("4", 0.0),
    ("5", 0.0),
]
action_idx = 0

while True:
    if mode == "2":
        print("\n--- ATM MENU ---")
        print("1. Deposit")
        print("2. Withdraw")
        print("3. Balance Inquiry")
        print("4. Transaction Summary")
        print("5. Exit")
        choice = input("Enter choice (1-5): ").strip()
    else:
        if action_idx >= len(scripted_actions):
            break
        choice, scripted_amt = scripted_actions[action_idx]
        action_idx += 1
        print(f"\n[Simulated Menu Choice -> {choice}]")

    if choice == "1":
        if mode == "2":
            amt_str = input("Enter deposit amount (INR): ").strip()
            amt = float(amt_str)
        else:
            amt = scripted_amt
            print(f"Deposit requested: Rs. {amt:.2f}")

        txn_counter += 1
        if amt <= 0:
            print("REJECTED: Deposit amount must be positive.")
            transactions.append((txn_counter, "DEPOSIT", amt, "REJECTED (Non-positive)", balance))
        elif amt > MAX_DEPOSIT:
            print(f"REJECTED: Exceeds single deposit limit of Rs. {MAX_DEPOSIT:,.2f}.")
            transactions.append((txn_counter, "DEPOSIT", amt, "REJECTED (Limit)", balance))
        else:
            balance += amt
            print(f"SUCCESS: Deposited Rs. {amt:,.2f}. New Balance: Rs. {balance:,.2f}")
            transactions.append((txn_counter, "DEPOSIT", amt, "SUCCESS", balance))

    elif choice == "2":
        if mode == "2":
            amt_str = input("Enter withdrawal amount (multiple of 100): ").strip()
            amt = float(amt_str)
        else:
            amt = scripted_amt
            print(f"Withdrawal requested: Rs. {amt:.2f}")

        txn_counter += 1
        if amt <= 0:
            print("REJECTED: Withdrawal amount must be positive.")
            transactions.append((txn_counter, "WITHDRAW", amt, "REJECTED (Non-positive)", balance))
        elif amt % 100 != 0:
            print("REJECTED: Amount must be a multiple of Rs. 100.")
            transactions.append((txn_counter, "WITHDRAW", amt, "REJECTED (Not x100)", balance))
        elif amt > MAX_WITHDRAW_TXN:
            print(f"REJECTED: Exceeds per-transaction limit (Rs. {MAX_WITHDRAW_TXN:,.2f}).")
            transactions.append((txn_counter, "WITHDRAW", amt, "REJECTED (Txn Limit)", balance))
        elif withdrawn_today + amt > DAILY_WITHDRAW_LIMIT:
            print(f"REJECTED: Exceeds daily limit (Rs. {DAILY_WITHDRAW_LIMIT:,.2f}).")
            transactions.append((txn_counter, "WITHDRAW", amt, "REJECTED (Daily Limit)", balance))
        elif balance - amt < MIN_BALANCE:
            print(f"REJECTED: Must retain minimum balance of Rs. {MIN_BALANCE:,.2f}.")
            transactions.append((txn_counter, "WITHDRAW", amt, "REJECTED (Min Balance)", balance))
        else:
            balance -= amt
            withdrawn_today += amt
            print(f"SUCCESS: Withdrew Rs. {amt:,.2f}. New Balance: Rs. {balance:,.2f}")
            transactions.append((txn_counter, "WITHDRAW", amt, "SUCCESS", balance))

    elif choice == "3":
        print(f"Current Balance: Rs. {balance:,.2f} | Withdrawn Today: Rs. {withdrawn_today:,.2f}")

    elif choice == "4":
        print("\n--- TRANSACTION SUMMARY ---")
        if len(transactions) == 0:
            print("No transactions recorded yet.")
        else:
            print(f"{'No.':<5} {'Type':<10} {'Amount':<11} {'Status':<25} {'Balance After'}")
            print("-" * 74)
            success_count = 0
            rejected_count = 0
            for t_no, t_type, t_amt, t_status, t_bal in transactions:
                print(f"{t_no:<5} {t_type:<10} {t_amt:<11.2f} {t_status:<25} {t_bal:,.2f}")
                if t_status == "SUCCESS":
                    success_count += 1
                else:
                    rejected_count += 1
            print(f"Total Txns: {len(transactions)} | Successful: {success_count} | Rejected: {rejected_count}")

    elif choice == "5":
        print(f"\nSession ended. Final Balance: Rs. {balance:,.2f}")
        break

    else:
        print("Invalid menu choice. Select 1 to 5.")
