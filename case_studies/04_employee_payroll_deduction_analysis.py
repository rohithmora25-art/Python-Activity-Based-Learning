# Case Study 04: Employee Payroll and Deduction Analysis
# Syllabus topics used: variables, data types, operators, conditionals,
# loops, strings, lists, tuples, tuple unpacking.

print("=" * 76)
print("CASE STUDY 04: EMPLOYEE PAYROLL AND DEDUCTION ANALYSIS")
print("=" * 76)

mode = input("Select mode (1 = Built-in Test Data, 2 = Custom Input) [1]: ").strip()
if mode == "":
    mode = "1"

# Employee tuples: (emp_id, name, basic_pay, ot_hours, ot_rate, rating)
employees = []

if mode == "2":
    n_str = input("Enter number of employees: ").strip()
    while not n_str.isdigit() or int(n_str) <= 0:
        print("Invalid count. Enter a positive integer.")
        n_str = input("Enter number of employees: ").strip()
    total_emp = int(n_str)

    for i in range(total_emp):
        print(f"\n--- Employee {i + 1} ---")
        emp_id = input("Employee ID: ").strip().upper()
        name = input("Employee Name: ").strip()
        basic = float(input("Basic Pay (INR): ").strip())
        ot_hrs = float(input("Overtime Hours: ").strip())
        ot_rate = float(input("Overtime Rate per Hour: ").strip())
        rating = input("Performance Rating (A/B/C): ").strip().upper()
        employees.append((emp_id, name, basic, ot_hrs, ot_rate, rating))
else:
    employees = [
        ("EMP01", "Ananya Rao", 24000.0, 5.0, 250.0, "B"),
        ("EMP02", "Karthik Menon", 42000.0, 10.0, 350.0, "A"),
        ("EMP03", "Priya Nair", 65000.0, 4.0, 500.0, "A"),
        ("EMP04", "Rahul Joshi", 18000.0, 0.0, 200.0, "C"),
    ]

payroll_statements = []
total_gross_all = 0.0
total_ded_all = 0.0
total_net_all = 0.0

for emp in employees:
    emp_id, name, basic, ot_hrs, ot_rate, rating = emp

    hra = basic * 0.20
    da = basic * 0.15
    overtime_pay = ot_hrs * ot_rate

    if rating == "A":
        incentive = basic * 0.10
    elif rating == "B":
        incentive = basic * 0.05
    else:
        incentive = 0.0

    gross_salary = basic + hra + da + overtime_pay + incentive

    pf = basic * 0.12
    prof_tax = 200.0 if gross_salary > 25000.0 else 0.0

    if gross_salary <= 30000.0:
        income_tax = 0.0
    elif gross_salary <= 60000.0:
        income_tax = (gross_salary - 30000.0) * 0.10
    else:
        income_tax = (30000.0 * 0.10) + ((gross_salary - 60000.0) * 0.20)

    total_deductions = pf + prof_tax + income_tax
    net_salary = gross_salary - total_deductions

    payroll_statements.append(
        (emp_id, name, basic, hra, da, overtime_pay, incentive, gross_salary, pf, prof_tax, income_tax, total_deductions, net_salary)
    )
    total_gross_all += gross_salary
    total_ded_all += total_deductions
    total_net_all += net_salary

print("\n--- FORMATTED PAYROLL STATEMENT ---")
print(f"{'ID':<7} {'Name':<15} {'Basic':<9} {'Allow+OT':<10} {'Gross':<10} {'PF+PT':<9} {'Tax':<9} {'Net Pay'}")
print("-" * 76)
for row in payroll_statements:
    emp_id, name, basic, hra, da, ot_pay, inc, gross, pf, pt, tax, tot_ded, net = row
    allow_ot = hra + da + ot_pay + inc
    pf_pt = pf + pt
    print(f"{emp_id:<7} {name:<15} {basic:<9.2f} {allow_ot:<10.2f} {gross:<10.2f} {pf_pt:<9.2f} {tax:<9.2f} {net:.2f}")

print("-" * 76)
print(f"TOTAL GROSS PAYROLL : Rs. {total_gross_all:,.2f}")
print(f"TOTAL DEDUCTIONS    : Rs. {total_ded_all:,.2f}")
print(f"TOTAL NET DISBURSAL : Rs. {total_net_all:,.2f}")
