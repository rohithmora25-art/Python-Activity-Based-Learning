# Case Study 07: Retail Billing with Multiple Discount Rules

**Source Code:** [`case_studies/07_retail_billing_discount_rules.py`](../case_studies/07_retail_billing_discount_rules.py)

---

## 1. Problem Statement
Design a Python retail billing system that processes multiple products and quantities, applies threshold-based basket discounts subject to a maximum concession limit, computes category-specific taxes on discounted amounts, and generates an itemized retail invoice.

## 2. Objectives
- Store shopping basket items as structured tuples and validate positive prices and quantities.
- Apply progressive threshold discount rates based on gross subtotal.
- Enforce a maximum concession cap (`Rs. 2,000.00`) and distribute the effective discount proportionally across items.
- Apply category-specific GST/tax rates (`GROCERY`, `APPAREL`, `ELECTRONICS`) and output an itemized invoice.

## 3. Assumptions
- Category tax rates: `GROCERY` = 5%, `APPAREL` = 12%, `ELECTRONICS` = 18%, fallback = 10%.
- Threshold discounts on gross subtotal: >= 10,000 -> 15%, >= 5,000 -> 10%, >= 2,000 -> 5%, else 0%.
- Maximum concession limit across an invoice is Rs. 2,000.00.
- Tax is calculated on each item's post-discount taxable value.

## 4. Algorithm
1. Start and load basket tuples `(code, name, category, unit_price, quantity)`.
2. Filter valid items (`price >= 0` and `quantity > 0`), compute `line_base = price * quantity`, and accumulate `gross_subtotal`.
3. Determine `discount_rate` using `gross_subtotal` thresholds.
4. Compute `raw_discount = gross_subtotal * discount_rate`; cap `final_discount` at `2000.0` if `raw_discount > 2000.0`.
5. Compute `effective_disc_ratio = final_discount / gross_subtotal`.
6. For each valid item, determine `tax_rate` from `category`, compute `item_disc`, `taxable_amt`, `item_tax`, and `item_final`.
7. Print each invoice line and the invoice footer summary.
8. Stop.

## 5. Flowchart
```mermaid
flowchart TD
    A([Start]) --> B[Load basket tuples]
    B --> C[Validate items & sum gross_subtotal]
    C --> D[Select threshold discount_rate]
    D --> E{raw_discount > 2000?}
    E -- Yes --> F[final_discount = 2000, cap_applied = True]
    E -- No --> G[final_discount = raw_discount]
    F --> H[Compute effective_disc_ratio]
    G --> H
    H --> I[Loop items: apply proportional discount & category tax]
    I --> J[Print itemized invoice & grand total]
    J --> K([End])
```

## 6. Pseudocode
```text
BEGIN
    SET MAX_CONCESSION = 2000.0
    FOR EACH (code, name, cat, price, qty) IN basket DO
        IF price >= 0 AND qty > 0 THEN
            line_base = price * qty
            gross_subtotal += line_base
            APPEND to valid_items
        ENDIF
    ENDFOR

    DETERMINE discount_rate FROM gross_subtotal
    raw_discount = gross_subtotal * discount_rate
    final_discount = MIN(raw_discount, MAX_CONCESSION)
    ratio = final_discount / gross_subtotal

    FOR EACH item IN valid_items DO
        LOOKUP tax_rate BY cat
        item_disc = line_base * ratio
        item_tax = (line_base - item_disc) * tax_rate
        item_total = (line_base - item_disc) + item_tax
        PRINT invoice row
    ENDFOR
    PRINT subtotal, discount, tax, net payable
END
```

## 7. Python Source Code
Refer to [`case_studies/07_retail_billing_discount_rules.py`](../case_studies/07_retail_billing_discount_rules.py).

## 8. Test Cases
| Test ID | Scenario | Input Summary | Expected Result | Actual Result | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| TC-01 | Gross >= 10,000 triggers 15% + Cap | Subtotal = Rs. 16,800.00 | Raw disc 2,520.00 capped at 2,000.00 | Capped at Rs. 2,000.00 | PASS |
| TC-02 | Category tax differentiation | Grocery (5%), Apparel (12%), Electronics (18%) | Distinct tax % applied per item on discounted base | Total tax Rs. 2,116.05, Net Rs. 16,916.05 | PASS |

## 9. Output Screenshot
![Output Screenshot](../screenshots/07_retail_billing_discount_rules.svg)

<details>
<summary>Captured Console Output</summary>

```text
==============================================================================
CASE STUDY 07: RETAIL BILLING WITH MULTIPLE DISCOUNT RULES
==============================================================================
Select mode (1 = Built-in Test Data, 2 = Custom Input) [1]: 
--- ITEMIZED RETAIL INVOICE ---
Code   Item                 Cat          Qty  Base      Disc     Tax%  Tax      Total
------------------------------------------------------------------------------
P101   Basmati Rice 5kg     GROCERY      2    1300.00   154.76   5     57.26    1202.50
P205   Winter Jacket        APPAREL      2    5600.00   666.67   12    592.00   5525.33
P309   Wireless Headphones  ELECTRONICS  2    9000.00   1071.43  18    1427.14  9355.71
P112   Olive Oil 1L         GROCERY      1    900.00    107.14   5     39.64    832.50
------------------------------------------------------------------------------
Gross Subtotal       : Rs. 16,800.00
Threshold Rate       : 15% (Raw Discount: Rs. 2,520.00)
Concession Cap Used? : Yes (Capped at Rs. 2,000.00)
Total Discount       : -Rs. 2,000.00
Total Category Tax   : +Rs. 2,116.05
NET PAYABLE AMOUNT   : Rs. 16,916.05
```

</details>

## 10. Conclusion
The retail billing engine handles multi-category taxation, threshold discounts, and concession capping accurately while outputting a clear itemized invoice.