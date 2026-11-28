# Case Study 27: Advanced Numeric Pattern Generator
# Syllabus topics used: variables, data types, operators, conditionals,
# loops, nested loops, strings, pattern generation, lists.

print("=" * 72)
print("CASE STUDY 27: ADVANCED NUMERIC PATTERN GENERATOR")
print("=" * 72)

mode = input("Select mode (1 = Built-in Test Cases, 2 = Custom Dimension) [1]: ").strip()
if mode == "":
    mode = "1"

if mode == "2":
    dim_input = input("Enter pattern size n (integer from 2 to 9): ").strip()
    pattern_choice = input("Pattern type (1 = Hollow Diamond, 2 = Symmetric Pyramid, 3 = Both) [3]: ").strip()
    if pattern_choice == "":
        pattern_choice = "3"
    test_cases = [(dim_input, pattern_choice)]
else:
    test_cases = [
        ("1", "3"),
        ("12", "1"),
        ("abc", "2"),
        ("4", "1"),
        ("5", "2"),
    ]

for dim_str, p_type in test_cases:
    print(f"\n>>> Test Input -> size='{dim_str}', pattern_type='{p_type}'")

    if not dim_str.isdigit():
        print("Validation Error: Dimension must be a positive integer.")
        continue

    n = int(dim_str)
    if n < 2 or n > 9:
        print("Validation Error: Dimension must be between 2 and 9 for symmetric alignment.")
        continue

    if p_type == "1" or p_type == "3":
        print(f"\n[Hollow Numeric Diamond (n = {n})]")
        for row in range(1, n + 1):
            line = ""
            for _ in range(n - row):
                line += "  "
            line += str(row)
            if row > 1:
                for _ in range(2 * row - 3):
                    line += "  "
                line += " " + str(row)
            print(line)

        for row in range(n - 1, 0, -1):
            line = ""
            for _ in range(n - row):
                line += "  "
            line += str(row)
            if row > 1:
                for _ in range(2 * row - 3):
                    line += "  "
                line += " " + str(row)
            print(line)

    if p_type == "2" or p_type == "3":
        print(f"\n[Symmetric Palindromic Numeric Pyramid (n = {n})]")
        for row in range(1, n + 1):
            line = ""
            for _ in range(n - row):
                line += "  "
            for num in range(1, row + 1):
                line += str(num) + " "
            for num in range(row - 1, 0, -1):
                line += str(num) + " "
            print(line.rstrip())
