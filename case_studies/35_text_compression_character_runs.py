# Case Study 35: Text Compression Using Character Runs
# Syllabus topics used: variables, data types, operators, conditionals,
# loops, strings, lists, tuples, tuple unpacking.

print("=" * 74)
print("CASE STUDY 35: TEXT COMPRESSION USING CHARACTER RUNS (RLE)")
print("=" * 74)

mode = input("Select mode (1 = Built-in Test Cases, 2 = Custom String) [1]: ").strip()
if mode == "":
    mode = "1"

if mode == "2":
    user_text = input("Enter text to compress (letters only recommended): ")
    inputs = [user_text]
else:
    inputs = [
        "AAABBBCCDAA",
        "WWWWWWWWWWWWBWWWWWWWWWWWWBBBWWWWWWWWWWWWWWWWWWWWWWWWB",
        "ABCDEF",
        "AABBCC",
        "",
    ]

results = []

for original in inputs:
    print(f"\n--- Input String: '{original}' ---")
    orig_len = len(original)

    if orig_len == 0:
        print("Result: Empty string -> Nothing to compress.")
        results.append((original, "", 0, 0, "EMPTY"))
        continue

    encoded = ""
    current_char = original[0]
    run_count = 1

    for idx in range(1, orig_len):
        ch = original[idx]
        if ch == current_char:
            run_count += 1
        else:
            encoded += current_char + str(run_count)
            current_char = ch
            run_count = 1
    encoded += current_char + str(run_count)

    enc_len = len(encoded)
    saved_chars = orig_len - enc_len
    ratio_pct = (saved_chars / orig_len) * 100.0

    if enc_len < orig_len:
        verdict = "BENEFICIAL"
        recommended = encoded
    else:
        verdict = "NOT BENEFICIAL (Original kept)"
        recommended = original

    decoded = ""
    pos = 0
    while pos < len(encoded):
        ch = encoded[pos]
        pos += 1
        num_str = ""
        while pos < len(encoded) and encoded[pos].isdigit():
            num_str += encoded[pos]
            pos += 1
        decoded += ch * int(num_str)

    round_trip_ok = (decoded == original)

    print(f"Original Length : {orig_len}")
    print(f"Encoded String  : '{encoded}' (Length: {enc_len})")
    print(f"Space Saved     : {saved_chars} chars ({ratio_pct:+.1f}%)")
    print(f"Verdict         : {verdict}")
    print(f"Recommended Out : '{recommended}' | Round-trip Verified: {round_trip_ok}")
    results.append((original, encoded, orig_len, enc_len, verdict))

print("\n--- COMPRESSION SUMMARY ---")
print(f"{'Orig Len':<10} {'Enc Len':<10} {'Verdict'}")
print("-" * 48)
for _, _, o_len, e_len, v in results:
    print(f"{o_len:<10} {e_len:<10} {v}")
