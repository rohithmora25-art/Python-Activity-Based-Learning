# Case Study 02: Progressive Electricity Billing
# Syllabus topics used: variables, data types, operators, conditionals,
# loops, strings, lists, tuples, tuple unpacking.

print("=" * 72)
print("CASE STUDY 02: PROGRESSIVE ELECTRICITY BILLING & TREND ANALYSIS")
print("=" * 72)

mode = input("Select mode (1 = Built-in Test Data, 2 = Custom Input) [1]: ").strip()
if mode == "":
    mode = "1"

FIXED_CHARGE = 75.0
SURCHARGE_THRESHOLD = 400
SURCHARGE_RATE = 0.08
REBATE_THRESHOLD = 100
REBATE_RATE = 0.05

# Monthly records as tuples: (month_name, units_consumed)
monthly_readings = []

if mode == "2":
    n_str = input("Enter number of months to analyze: ").strip()
    while not n_str.isdigit() or int(n_str) <= 0:
        print("Invalid number. Enter a positive integer.")
        n_str = input("Enter number of months to analyze: ").strip()
    total_months = int(n_str)

    for i in range(total_months):
        m_name = input(f"Month {i + 1} name (e.g., Jan): ").strip()
        u_str = input(f"Units consumed in {m_name}: ").strip()
        while not u_str.isdigit():
            print("Invalid units. Enter a non-negative integer.")
            u_str = input(f"Units consumed in {m_name}: ").strip()
        monthly_readings.append((m_name, int(u_str)))
else:
    monthly_readings = [
        ("Jan", 90),
        ("Feb", 160),
        ("Mar", 210),
        ("Apr", 440),
        ("May", 560),
        ("Jun", 290),
    ]

bill_records = []
total_units_all = 0
total_bill_all = 0.0

for month_name, units in monthly_readings:
    energy_charge = 0.0
    remaining = units

    if remaining > 0:
        slab1 = 100 if remaining > 100 else remaining
        energy_charge += slab1 * 3.00
        remaining -= slab1

    if remaining > 0:
        slab2 = 150 if remaining > 150 else remaining
        energy_charge += slab2 * 5.50
        remaining -= slab2

    if remaining > 0:
        slab3 = 250 if remaining > 250 else remaining
        energy_charge += slab3 * 7.50
        remaining -= slab3

    if remaining > 0:
        energy_charge += remaining * 9.50

    surcharge = 0.0
    if units > SURCHARGE_THRESHOLD:
        surcharge = energy_charge * SURCHARGE_RATE

    rebate = 0.0
    if units <= REBATE_THRESHOLD:
        rebate = energy_charge * REBATE_RATE

    net_bill = energy_charge + FIXED_CHARGE + surcharge - rebate
    bill_records.append((month_name, units, energy_charge, surcharge, rebate, net_bill))
    total_units_all += units
    total_bill_all += net_bill

avg_units = total_units_all / len(bill_records)

print("\n--- MONTHLY ELECTRICITY BILL BREAKDOWN ---")
print(f"{'Month':<8} {'Units':<7} {'Energy':<10} {'Fixed':<8} {'Surchg':<9} {'Rebate':<9} {'Net Bill'}")
print("-" * 72)
for month_name, units, energy, surchg, rebate, net_bill in bill_records:
    print(f"{month_name:<8} {units:<7} {energy:<10.2f} {FIXED_CHARGE:<8.2f} {surchg:<9.2f} {rebate:<9.2f} {net_bill:.2f}")

print("\n--- MONTH-OVER-MONTH COMPARISON & ANOMALY DETECTION ---")
unusual_months = []
for idx in range(len(bill_records)):
    month_name, units, _, _, _, net_bill = bill_records[idx]
    if idx == 0:
        print(f"{month_name}: Baseline month ({units} units, Rs. {net_bill:.2f})")
    else:
        prev_month, prev_units, _, _, _, prev_bill = bill_records[idx - 1]
        if prev_units > 0:
            mom_change_pct = ((units - prev_units) / prev_units) * 100.0
        else:
            mom_change_pct = 0.0

        flags = []
        if mom_change_pct >= 30.0:
            flags.append(f"+{mom_change_pct:.1f}% vs {prev_month}")
        if units >= avg_units * 1.4:
            flags.append(f"Above 1.4x avg ({avg_units:.1f})")

        status = "NORMAL"
        if len(flags) > 0:
            status = "UNUSUAL INCREASE (" + ", ".join(flags) + ")"
            unusual_months.append(month_name)
        print(f"{month_name}: {units} units (MoM: {mom_change_pct:+.1f}%) -> {status}")

print(f"\nAverage Monthly Consumption: {avg_units:.2f} units | Total Bill: Rs. {total_bill_all:.2f}")
print("Unusual Increase Months:", ", ".join(unusual_months) if len(unusual_months) > 0 else "None")
