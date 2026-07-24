"""
Milestone 2 - Tool Validation Tests
-------------------------------------
Simple, dependency-free tests that validate:
  1. Each tool returns the correct result for valid input (action execution
     accuracy).
  2. Each tool handles invalid/bad input gracefully instead of crashing
     (exception handling).

Run with:
    python test_tools.py
"""

from tools import get_customer_info, check_inventory, calculate_roi, send_notification


def check(label, condition):
    status = "PASS" if condition else "FAIL"
    print(f"[{status}] {label}")
    return condition


def main():
    results = []

    # --- get_customer_info ---
    out = get_customer_info.invoke({"customer_id": "C001"})
    results.append(check("Valid customer lookup returns balance", "15000" in out))

    out = get_customer_info.invoke({"customer_id": "C999"})
    results.append(check("Invalid customer ID handled gracefully (no crash)", "No customer found" in out))

    # --- check_inventory ---
    out = check_inventory.invoke({"product_name": "inverter"})
    results.append(check("Valid product returns stock count", "45" in out))

    out = check_inventory.invoke({"product_name": "battery pack"})
    results.append(check("Out-of-stock product correctly flagged", "OUT OF STOCK" in out))

    out = check_inventory.invoke({"product_name": "flying car"})
    results.append(check("Unknown product handled gracefully (no crash)", "not found" in out))

    # --- calculate_roi ---
    out = calculate_roi.invoke({"investment": 50000, "returns": 65000})
    results.append(check("ROI calculation is correct (30.00%)", "30.00%" in out))

    out = calculate_roi.invoke({"investment": 0, "returns": 1000})
    results.append(check("Zero investment handled gracefully (no crash)", "Error" in out))

    # --- send_notification ---
    out = send_notification.invoke({"recipient": "Ops Team", "message": "Stock alert"})
    results.append(check("Notification is sent/logged correctly", "Ops Team" in out))

    out = send_notification.invoke({"recipient": "", "message": ""})
    results.append(check("Empty notification input handled gracefully (no crash)", "Error" in out))

    print()
    passed = sum(results)
    print(f"Result: {passed}/{len(results)} tests passed")


if __name__ == "__main__":
    main()
