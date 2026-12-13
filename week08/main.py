from cafe import CATEGORIES, Order
from storage import (
    MENU_FILE,
    append_order,
    load_menu,
    load_orders,
    save_menu,
    write_report,
)


def safe_input(prompt):
    try:
        return input(prompt)
    except (EOFError, KeyboardInterrupt):
        print()
        return "quit"


def handle_order(menu):
    customer = safe_input("Customer name: ").strip()
    if customer == "":
        print("Customer name cannot be empty.")
        return

    existing_orders = load_orders()
    order_id = len(existing_orders) + 1
    order = Order(order_id, customer)

    while True:
        raw_code = safe_input("Item code (or done): ").strip()
        if raw_code.lower() == "done":
            break

        code = raw_code.upper()
        if code not in menu:
            print("Unknown code.")
            continue

        qty_text = safe_input("Quantity: ").strip()
        try:
            quantity = int(qty_text)
        except ValueError:
            print("Enter a whole number.")
            continue

        if quantity < 1:
            print("Quantity must be at least 1.")
            continue

        item = menu[code]
        if not item.can_sell(quantity):
            print(f"Not enough stock. Available: {item.stock}")
            continue

        if order.add(item, quantity):
            print(f"Added: {quantity} x {item.name}")

    if len(order.lines) == 0:
        print("Order cancelled (no items).")
        return

    print(order.receipt())
    append_order(order)
    save_menu(menu)


def handle_history():
    orders = load_orders()
    if len(orders) == 0:
        print("No orders yet.")
        return

    for order_id, customer, items, total in orders:
        total_items = sum(items.values())
        print(f"{order_id} | {customer} | {total_items} items | {total:.2f} TRY")


def handle_report(menu):
    orders = load_orders()
    num_orders = len(orders)

    revenue = 0.0
    sold_by_code = {}
    sold_by_category = {}
    for category in CATEGORIES:
        sold_by_category[category] = 0

    for _order_id, _customer, items, total in orders:
        revenue = revenue + total
        for code, qty in items.items():
            sold_by_code[code] = sold_by_code.get(code, 0) + qty
            if code in menu:
                cat = menu[code].category
                if cat in sold_by_category:
                    sold_by_category[cat] = sold_by_category[cat] + qty

    if num_orders > 0:
        avg_order = revenue / num_orders
    else:
        avg_order = 0.0

    best_code = None
    best_qty = 0
    for code, qty in sold_by_code.items():
        if qty > best_qty:
            best_qty = qty
            best_code = code

    if best_code is not None:
        best_name = menu[best_code].name if best_code in menu else best_code
        best_seller_text = f"Best seller: {best_name} ({best_qty})"
    else:
        best_seller_text = "Best seller: none"

    low_stock_items = []
    for item in menu.values():
        if item.stock < 5:
            low_stock_items.append(f"{item.name} ({item.stock})")

    if len(low_stock_items) > 0:
        low_stock_text = "Low stock: " + ", ".join(low_stock_items)
    else:
        low_stock_text = "Low stock: none"

    report_lines = [
        f"Orders: {num_orders}",
        f"Revenue: {revenue:.2f} TRY",
        f"Average order: {avg_order:.2f} TRY",
        best_seller_text,
        "Items sold by category:",
    ]
    for category, qty in sold_by_category.items():
        report_lines.append(f"  {category}: {qty}")
    report_lines.append(low_stock_text)

    for line in report_lines:
        print(line)

    write_report(report_lines)
    print("Report saved to data/report.txt")


def main():
    if not MENU_FILE.exists():
        print("data/menu.txt not found. Create it first.")
        return

    menu = load_menu()
    print(f"Campus Cafe Order Desk - {len(menu)} items loaded")

    while True:
        command = safe_input("menu / order / history / report / quit: ").strip().lower()
        if command == "menu":
            for item in menu.values():
                print(item)
        elif command == "order":
            handle_order(menu)
        elif command == "history":
            handle_history()
        elif command == "report":
            handle_report(menu)
        elif command == "quit":
            print("Goodbye.")
            break
        else:
            print("Unknown command.")


if __name__ == "__main__":
    main()
