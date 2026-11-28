# Case Study 37: Nested Loop Calendar Generator
# Syllabus topics used: variables, data types, operators, conditionals,
# loops, nested loops, strings, lists, tuples, tuple unpacking.

print("=" * 68)
print("CASE STUDY 37: NESTED LOOP MONTHLY CALENDAR GENERATOR")
print("=" * 68)

WEEKDAYS = ("Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat")
VALID_LENGTHS = (28, 29, 30, 31)

mode = input("Select mode (1 = Built-in Test Cases, 2 = Custom Input) [1]: ").strip()
if mode == "":
    mode = "1"

if mode == "2":
    m_name = input("Enter Month Name & Year (e.g., October 2026): ").strip()
    start_in = input("Enter starting weekday (0=Sun, 1=Mon, ..., 6=Sat): ").strip()
    days_in = input("Enter number of days in month (28, 29, 30, or 31): ").strip()
    calendar_requests = [(m_name, start_in, days_in)]
else:
    calendar_requests = [
        ("Invalid Day Month", "2", "32"),
        ("Invalid Weekday Month", "8", "30"),
        ("November 2026", "0", "30"),
        ("February 2026", "0", "28"),
        ("October 2026", "4", "31"),
    ]

for title, start_str, days_str in calendar_requests:
    print(f"\n>>> Request: {title} | start_day='{start_str}' | num_days='{days_str}'")

    if not start_str.isdigit() or not days_str.isdigit():
        print("Validation Error: Starting weekday and number of days must be integers.")
        continue

    start_day = int(start_str)
    num_days = int(days_str)

    if start_day < 0 or start_day > 6:
        print("Validation Error: Starting weekday must be between 0 (Sun) and 6 (Sat).")
        continue

    if num_days not in VALID_LENGTHS:
        print("Validation Error: Month length must be 28, 29, 30, or 31 days.")
        continue

    print(f"\n        {title} (Starts on {WEEKDAYS[start_day]})")
    print("-" * 35)
    header = ""
    for day_name in WEEKDAYS:
        header += f"{day_name:>5}"
    print(header)
    print("-" * 35)

    current_day = 1
    total_cells = start_day + num_days
    total_weeks = (total_cells + 6) // 7

    for week in range(total_weeks):
        row_str = ""
        for col in range(7):
            cell_index = week * 7 + col
            if cell_index < start_day or current_day > num_days:
                row_str += "     "
            else:
                row_str += f"{current_day:>5}"
                current_day += 1
        print(row_str)
    print("-" * 35)
