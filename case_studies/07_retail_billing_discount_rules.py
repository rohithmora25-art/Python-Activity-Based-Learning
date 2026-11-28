# Case Study 07: Retail Billing with Multiple Discount Rules
# Syllabus topics used: variables, data types, operators, conditionals,
# loops, strings, lists, tuples, tuple unpacking.

print("=" * 78)
print("CASE STUDY 07: RETAIL BILLING WITH MULTIPLE DISCOUNT RULES")
print("=" * 78)

mode = input("Select mode (1 = Built-in Test Data, 2 = Custom Input) [1]: ").strip()
if mode == "":
    mode = "1"

MAX_CONCESSION_LIMIT = 2000.0

# Basket items as tuples: (code, name, category, unit_price, quantity)
basket = []

if mode == "2":
    n_str = input("Enter number of products in basket: ").strip()
    while not n_str.isdigit() or int(n_str) <= 0:
        print("Invalid count. Enter a positive integer.")
        n_str = input("Enter number of products in basket: ").strip()
    total_items = int(n_str)

    for i in range(total_items):
        print(f"\n--- Product {i + 1} ---")
        code = input("Product Code: ").strip().upper()
        pname = input("Product Name: ").strip()
        cat = input("Category (GROCERY / APPAREL / ELECTRONICS): ").strip().upper()
        price = float(input("Unit Price (INR): ").strip())
        qty = int(input("Quantity: ").strip())
        basket.append((code, pname, cat, price, qty))
else:
    basket = [
        ("P101", "Basmati Rice 5kg", "GROCERY", 650.0, 2),
        ("P205", "Winter Jacket", "APPAREL", 2800.0, 2),
        ("P309", "Wireless Headphones", "ELECTRONICS", 4500.0, 2),
        ("P112", "Olive Oil 1L", "GROCERY", 900.0, 1),
    ]

valid_items = []
gross_subtotal = 0.0

for code, pname, cat, price, qty in basket:
    if price < 0 or qty <= 0:
        print(f"Skipping invalid record: {code} ({pname})")
        continue
    line_base = price * qty
    gross_subtotal += line_base
    valid_items.append((code, pname, cat, price, qty, line_base))

if gross_subtotal >= 10000.0:
    discount_rate = 0.15
elif gross_subtotal >= 5000.0:
    discount_rate = 0.10
elif gross_subtotal >= 2000.0:
    discount_rate = 0.05
else:
    discount_rate = 0.0

raw_discount = gross_subtotal * discount_rate
cap_applied = False
if raw_discount > MAX_CONCESSION_LIMIT:
    final_discount = MAX_CONCESSION_LIMIT
    cap_applied = True
else:
    final_discount = raw_discount

effective_disc_ratio = (final_discount / gross_subtotal) if gross_subtotal > 0 else 0.0

print("\n--- ITEMIZED RETAIL INVOICE ---")
print(f"{'Code':<6} {'Item':<20} {'Cat':<12} {'Qty':<4} {'Base':<9} {'Disc':<8} {'Tax%':<5} {'Tax':<8} {'Total'}")
print("-" * 78)

total_tax = 0.0
grand_total = 0.0

for code, pname, cat, price, qty, line_base in valid_items:
    if cat == "GROCERY":
        tax_rate = 0.05
    elif cat == "APPAREL":
        tax_rate = 0.12
    elif cat == "ELECTRONICS":
        tax_rate = 0.18
    else:
        tax_rate = 0.10

    item_disc = line_base * effective_disc_ratio
    taxable_amt = line_base - item_disc
    item_tax = taxable_amt * tax_rate
    item_final = taxable_amt + item_tax

    total_tax += item_tax
    grand_total += item_final

    print(f"{code:<6} {pname:<20} {cat:<12} {qty:<4} {line_base:<9.2f} {item_disc:<8.2f} {tax_rate * 100:<5.0f} {item_tax:<8.2f} {item_final:.2f}")

print("-" * 78)
print(f"Gross Subtotal       : Rs. {gross_subtotal:,.2f}")
print(f"Threshold Rate       : {discount_rate * 100:.0f}% (Raw Discount: Rs. {raw_discount:,.2f})")
print(f"Concession Cap Used? : {'Yes (Capped at Rs. 2,000.00)' if cap_applied else 'No'}")
print(f"Total Discount       : -Rs. {final_discount:,.2f}")
print(f"Total Category Tax   : +Rs. {total_tax:,.2f}")
print(f"NET PAYABLE AMOUNT   : Rs. {grand_total:,.2f}")
