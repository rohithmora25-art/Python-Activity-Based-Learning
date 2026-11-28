# Case Study 42: Student Marks Matrix Analysis
# Syllabus topics used: variables, data types, operators, conditionals,
# loops, nested loops, strings, lists, nested lists, tuples, tuple unpacking.

print("=" * 76)
print("CASE STUDY 42: STUDENT MARKS MATRIX ANALYSIS")
print("=" * 76)

PASS_MARK = 40
LOW_SUBJECT_AVG_THRESHOLD = 65.0

mode = input("Select mode (1 = Built-in Matrix Data, 2 = Custom Input) [1]: ").strip()
if mode == "":
    mode = "1"

if mode == "2":
    s_count = int(input("Enter number of students: ").strip())
    sub_count = int(input("Enter number of subjects: ").strip())
    subjects = []
    for j in range(sub_count):
        subjects.append(input(f"Subject {j + 1} name: ").strip())
    students = []
    marks_matrix = []
    for i in range(s_count):
        sid = input(f"Student {i + 1} ID: ").strip().upper()
        sname = input(f"Student {i + 1} Name: ").strip()
        students.append((sid, sname))
        row = []
        for j in range(sub_count):
            m = int(input(f"  {sname}'s marks in {subjects[j]}: ").strip())
            row.append(m)
        marks_matrix.append(row)
else:
    subjects = ["Math", "Physics", "Chem", "CS", "English"]
    students = [
        ("S101", "Aarav"),
        ("S102", "Bhavna"),
        ("S103", "Chetan"),
        ("S104", "Divya"),
        ("S105", "Esha"),
        ("S106", "Farhan"),
    ]
    marks_matrix = [
        [92, 68, 58, 95, 84],
        [88, 62, 54, 90, 81],
        [45, 35, 48, 60, 55],
        [94, 71, 61, 93, 86],
        [76, 59, 52, 82, 74],
        [81, 64, 59, 88, 79],
    ]

num_students = len(students)
num_subjects = len(subjects)

print("\n--- ROW-WISE STUDENT STATISTICS ---")
print(f"{'ID':<6} {'Name':<10} {'Total':<7} {'Avg%':<8} {'Min':<5} {'Max':<5} {'Status'}")
print("-" * 76)

student_averages = []
highest_avg = -1.0

for i in range(num_students):
    sid, sname = students[i]
    row = marks_matrix[i]
    row_total = 0
    row_min = row[0]
    row_max = row[0]
    failed_any = False

    for mark in row:
        row_total += mark
        if mark < row_min:
            row_min = mark
        if mark > row_max:
            row_max = mark
        if mark < PASS_MARK:
            failed_any = True

    row_avg = row_total / num_subjects
    status = "FAIL" if failed_any else "PASS"
    student_averages.append((sid, sname, row_total, row_avg, status))
    if not failed_any and row_avg > highest_avg:
        highest_avg = row_avg

    print(f"{sid:<6} {sname:<10} {row_total:<7} {row_avg:<8.2f} {row_min:<5} {row_max:<5} {status}")

print("\n--- COLUMN-WISE SUBJECT STATISTICS ---")
print(f"{'Subject':<10} {'Total':<8} {'Average':<9} {'Min':<6} {'Max':<6} {'Performance Flag'}")
print("-" * 76)

weak_subjects = []
for j in range(num_subjects):
    col_total = 0
    col_min = marks_matrix[0][j]
    col_max = marks_matrix[0][j]

    for i in range(num_students):
        val = marks_matrix[i][j]
        col_total += val
        if val < col_min:
            col_min = val
        if val > col_max:
            col_max = val

    col_avg = col_total / num_students
    flag = "OK"
    if col_avg < LOW_SUBJECT_AVG_THRESHOLD:
        flag = f"LOW AVERAGE (< {LOW_SUBJECT_AVG_THRESHOLD:.0f})"
        weak_subjects.append((subjects[j], col_avg))

    print(f"{subjects[j]:<10} {col_total:<8} {col_avg:<9.2f} {col_min:<6} {col_max:<6} {flag}")

print("\n--- TOP PERFORMERS ---")
for sid, sname, tot, avg, status in student_averages:
    if status == "PASS" and avg == highest_avg:
        print(f"- {sid} {sname}: Total = {tot}, Average = {avg:.2f}%")

print("\n--- SUBJECTS WITH LOW AVERAGE PERFORMANCE ---")
if len(weak_subjects) == 0:
    print("None")
else:
    for sub_name, sub_avg in weak_subjects:
        print(f"- {sub_name}: {sub_avg:.2f}% (needs academic intervention)")
