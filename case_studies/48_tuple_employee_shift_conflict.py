# Case Study 48: Tuple-Based Employee Shift Conflict Detection
# Syllabus topics used: variables, data types, operators, conditionals,
# loops, nested loops, strings, lists, tuples, tuple operations, unpacking.

print("=" * 78)
print("CASE STUDY 48: TUPLE-BASED EMPLOYEE SHIFT CONFLICT DETECTION")
print("=" * 78)

mode = input("Select mode (1 = Built-in Shift Records, 2 = Custom Input) [1]: ").strip()
if mode == "":
    mode = "1"

# Shifts stored as tuples: (emp_id, emp_name, day, start_hhmm, end_hhmm)
shifts = []

if mode == "2":
    n_str = input("Enter number of shift records: ").strip()
    while not n_str.isdigit() or int(n_str) <= 0:
        print("Invalid count. Enter a positive integer.")
        n_str = input("Enter number of shift records: ").strip()
    total_shifts = int(n_str)

    for i in range(total_shifts):
        print(f"\n--- Shift {i + 1} ---")
        eid = input("Employee ID: ").strip().upper()
        ename = input("Employee Name: ").strip()
        day = input("Day (e.g., Mon): ").strip().capitalize()
        s_time = input("Start time (HH:MM, 24-hr): ").strip()
        e_time = input("End time (HH:MM, 24-hr): ").strip()
        shifts.append((eid, ename, day, s_time, e_time))
else:
    shifts = [
        ("E101", "Arjun", "Mon", "09:00", "13:00"),
        ("E101", "Arjun", "Mon", "12:30", "16:30"),
        ("E101", "Arjun", "Tue", "09:00", "17:00"),
        ("E102", "Meena", "Mon", "08:00", "12:00"),
        ("E102", "Meena", "Mon", "12:00", "16:00"),
        ("E103", "Suresh", "Wed", "10:00", "14:00"),
        ("E103", "Suresh", "Wed", "11:00", "15:00"),
        ("E103", "Suresh", "Wed", "13:30", "17:30"),
        ("E104", "Kavya", "Thu", "18:00", "10:00"),
    ]

valid_shifts = []
invalid_shifts = []
unique_employees = []

for record in shifts:
    eid, ename, day, s_str, e_str = record

    if (eid, ename) not in unique_employees:
        unique_employees.append((eid, ename))

    s_parts = s_str.split(":")
    e_parts = e_str.split(":")
    if len(s_parts) != 2 or len(e_parts) != 2:
        invalid_shifts.append((record, "Malformed time format"))
        continue
    if not (s_parts[0].isdigit() and s_parts[1].isdigit() and e_parts[0].isdigit() and e_parts[1].isdigit()):
        invalid_shifts.append((record, "Non-numeric time value"))
        continue

    sh, sm = int(s_parts[0]), int(s_parts[1])
    eh, em = int(e_parts[0]), int(e_parts[1])
    if sh > 23 or sm > 59 or eh > 23 or em > 59:
        invalid_shifts.append((record, "Hour/minute out of range"))
        continue

    start_min = sh * 60 + sm
    end_min = eh * 60 + em
    if end_min <= start_min:
        invalid_shifts.append((record, "End time must be after start time"))
        continue

    valid_shifts.append((eid, ename, day, s_str, e_str, start_min, end_min))

print("\n--- VALIDATED SHIFT SCHEDULE ---")
print(f"{'Emp ID':<8} {'Name':<10} {'Day':<6} {'Start':<8} {'End'}")
print("-" * 46)
for eid, ename, day, s_str, e_str, _, _ in valid_shifts:
    print(f"{eid:<8} {ename:<10} {day:<6} {s_str:<8} {e_str}")

if len(invalid_shifts) > 0:
    print("\n--- INVALID SHIFT RECORDS ---")
    for rec, err in invalid_shifts:
        print(f"- {rec}: {err}")

conflicts = []
conflicted_emp_ids = []

for i in range(len(valid_shifts)):
    eid1, ename1, day1, s1_str, e1_str, s1_min, e1_min = valid_shifts[i]
    for j in range(i + 1, len(valid_shifts)):
        eid2, ename2, day2, s2_str, e2_str, s2_min, e2_min = valid_shifts[j]

        if eid1 == eid2 and day1 == day2:
            if s1_min < e2_min and s2_min < e1_min:
                overlap_start = s1_min if s1_min > s2_min else s2_min
                overlap_end = e1_min if e1_min < e2_min else e2_min
                overlap_mins = overlap_end - overlap_start
                conflicts.append((eid1, ename1, day1, s1_str + "-" + e1_str, s2_str + "-" + e2_str, overlap_mins))
                if eid1 not in conflicted_emp_ids:
                    conflicted_emp_ids.append(eid1)

print("\n--- DETECTED SHIFT CONFLICTS ---")
if len(conflicts) == 0:
    print("No overlapping shifts detected.")
else:
    print(f"{'Emp ID':<8} {'Name':<10} {'Day':<5} {'Shift A':<13} {'Shift B':<13} {'Overlap'}")
    print("-" * 70)
    for eid, ename, day, sh_a, sh_b, ov_min in conflicts:
        print(f"{eid:<8} {ename:<10} {day:<5} {sh_a:<13} {sh_b:<13} {ov_min} mins")

print("\n--- EMPLOYEE CONFLICT SUMMARY ---")
conflict_free_names = []
conflicted_names = []
for eid, ename in unique_employees:
    if eid in conflicted_emp_ids:
        conflicted_names.append(f"{eid} ({ename})")
    else:
        conflict_free_names.append(f"{eid} ({ename})")

print("Employees with conflicts :", ", ".join(conflicted_names) if len(conflicted_names) > 0 else "None")
print("Conflict-free employees  :", ", ".join(conflict_free_names) if len(conflict_free_names) > 0 else "None")
