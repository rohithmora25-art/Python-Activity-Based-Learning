# Case Study 01: University Scholarship Allocation
# Syllabus topics used: variables, data types, operators, conditionals,
# loops, strings, lists, nested lists, tuples, tuple operations, unpacking.

print("=" * 72)
print("CASE STUDY 01: UNIVERSITY SCHOLARSHIP ALLOCATION SYSTEM")
print("=" * 72)

mode = input("Select mode (1 = Built-in Test Data, 2 = Custom Input) [1]: ").strip()
if mode == "":
    mode = "1"

# Policy constants
MIN_SUBJECT_MARK = 50
MIN_AGGREGATE_PCT = 75.0
MIN_ATTENDANCE_PCT = 80.0
MAX_FAMILY_INCOME = 350000.0
FULL_SCHOLARSHIP_SLOTS = 2
HALF_SCHOLARSHIP_SLOTS = 2

# Applicants stored as tuples:
# (app_id, name, (math, physics, cs, english), attendance_pct, family_income)
applicants = []

if mode == "2":
    count_str = input("Enter number of applicants: ").strip()
    while not count_str.isdigit() or int(count_str) <= 0:
        print("Invalid count. Enter a positive integer.")
        count_str = input("Enter number of applicants: ").strip()
    total_applicants = int(count_str)

    for idx in range(total_applicants):
        print(f"\n--- Applicant {idx + 1} ---")
        app_id = input("Applicant ID (e.g., APP101): ").strip().upper()
        name = input("Full Name: ").strip()
        m1 = int(input("Mathematics marks (0-100): ").strip())
        m2 = int(input("Physics marks (0-100): ").strip())
        m3 = int(input("Computer Science marks (0-100): ").strip())
        m4 = int(input("English marks (0-100): ").strip())
        att = float(input("Attendance percentage (0-100): ").strip())
        inc = float(input("Annual family income (INR): ").strip())
        marks_tuple = (m1, m2, m3, m4)
        applicants.append((app_id, name, marks_tuple, att, inc))
else:
    applicants = [
        ("APP101", "Aarav Sharma", (92, 88, 95, 85), 91.5, 220000.0),
        ("APP102", "Diya Nair", (95, 89, 91, 85), 88.0, 260000.0),
        ("APP103", "Rohan Verma", (84, 46, 88, 82), 89.0, 180000.0),
        ("APP104", "Sneha Iyer", (92, 88, 95, 85), 94.0, 240000.0),
        ("APP105", "Kabir Patel", (78, 76, 80, 74), 76.0, 210000.0),
        ("APP106", "Meera Krishnan", (88, 84, 90, 82), 86.0, 410000.0),
        ("APP107", "Vikram Das", (82, 80, 84, 78), 85.0, 195000.0),
    ]

eligible_list = []
rejected_list = []

for record in applicants:
    app_id, name, marks_tuple, attendance, income = record
    num_subjects = len(marks_tuple)
    total_marks = 0
    min_mark = marks_tuple[0]

    for mark in marks_tuple:
        total_marks += mark
        if mark < min_mark:
            min_mark = mark

    aggregate_pct = total_marks / num_subjects
    math_mark = marks_tuple[0]

    reasons = []
    if min_mark < MIN_SUBJECT_MARK:
        reasons.append(f"Subject mark {min_mark} < {MIN_SUBJECT_MARK}")
    if aggregate_pct < MIN_AGGREGATE_PCT:
        reasons.append(f"Aggregate {aggregate_pct:.2f}% < {MIN_AGGREGATE_PCT}%")
    if attendance < MIN_ATTENDANCE_PCT:
        reasons.append(f"Attendance {attendance:.1f}% < {MIN_ATTENDANCE_PCT}%")
    if income > MAX_FAMILY_INCOME:
        reasons.append(f"Income {income:.0f} > {MAX_FAMILY_INCOME:.0f}")

    if len(reasons) == 0:
        eligible_list.append((aggregate_pct, math_mark, attendance, income, app_id, name, marks_tuple))
    else:
        rejected_list.append((app_id, name, aggregate_pct, reasons))

n = len(eligible_list)
for i in range(n):
    for j in range(0, n - i - 1):
        a_agg, a_math, a_att, a_inc, a_id, _, _ = eligible_list[j]
        b_agg, b_math, b_att, b_inc, b_id, _, _ = eligible_list[j + 1]

        swap_needed = False
        if b_agg > a_agg:
            swap_needed = True
        elif b_agg == a_agg:
            if b_math > a_math:
                swap_needed = True
            elif b_math == a_math:
                if b_att > a_att:
                    swap_needed = True
                elif b_att == a_att:
                    if b_inc < a_inc:
                        swap_needed = True
                    elif b_inc == a_inc and b_id < a_id:
                        swap_needed = True

        if swap_needed:
            temp = eligible_list[j]
            eligible_list[j] = eligible_list[j + 1]
            eligible_list[j + 1] = temp

print("\n--- ELIGIBLE APPLICANTS (RANKED) ---")
print(f"{'Rank':<5} {'ID':<8} {'Name':<16} {'Agg%':<7} {'Math':<6} {'Att%':<7} {'Income':<10} {'Award'}")
print("-" * 72)

for idx in range(len(eligible_list)):
    agg, math_m, att, inc, app_id, name, marks_t = eligible_list[idx]
    rank = idx + 1
    if rank <= FULL_SCHOLARSHIP_SLOTS:
        award = "Full Merit (100%)"
    elif rank <= FULL_SCHOLARSHIP_SLOTS + HALF_SCHOLARSHIP_SLOTS:
        award = "Half Merit (50%)"
    else:
        award = "Waitlisted"
    print(f"{rank:<5} {app_id:<8} {name:<16} {agg:<7.2f} {math_m:<6} {att:<7.1f} {inc:<10.0f} {award}")

print("\n--- INELIGIBLE / REJECTED APPLICANTS ---")
if len(rejected_list) == 0:
    print("None")
else:
    for item in rejected_list:
        app_id, name, agg, reasons = item
        reason_text = "; ".join(reasons)
        print(f"- {app_id} ({name}, Agg: {agg:.2f}%): {reason_text}")

print("\nSummary: Total =", len(applicants), "| Eligible =", len(eligible_list), "| Rejected =", len(rejected_list))
