"""Week 07 Lab Quiz: Inventory Desk console application."""

from __future__ import annotations

from typing import TypedDict


class Product(TypedDict):
    name: str
    price: float
    stock: int


INITIAL_INVENTORY: dict[str, Product] = {
    "PRD101": {"name": "Mechanical Keyboard", "price": 1450.00, "stock": 12},
    "PRD102": {"name": "Wireless Mouse", "price": 680.50, "stock": 25},
    "PRD103": {"name": "USB-C Hub", "price": 520.00, "stock": 8},
    "PRD104": {"name": "27-Inch Monitor", "price": 6400.00, "stock": 5},
}


def safe_input(prompt: str) -> str:
    """Read input safely so EOFError or KeyboardInterrupt never crashes the app."""
    try:
        return input(prompt).strip()
    except (EOFError, KeyboardInterrupt):
        print("\nInput interrupted. Returning to menu.")
        return ""


def parse_positive_int(raw_value: str) -> int | None:
    """Parse a positive integer safely without raising ValueError."""
    if not raw_value:
        return None
    try:
        value = int(raw_value)
    except ValueError:
        return None
    return value if value > 0 else None


def normalize_code(raw_code: str) -> str:
    """Normalize product codes to uppercase for consistent dictionary lookup."""
    return raw_code.strip().upper()


def show_stock(inventory: dict[str, Product]) -> None:
    """Display product code, name, price, and current stock."""
    print("\n--- CURRENT STOCK ---")
    if not inventory:
        print("Inventory is empty.")
        return

    print(f"{'Code':<8} | {'Product Name':<22} | {'Price':>10} | {'Stock':>6}")
    print("-" * 55)
    for code, item in inventory.items():
        print(
            f"{code:<8} | {item['name']:<22} | "
            f"{item['price']:>10.2f} | {item['stock']:>6}"
        )


def sell_items(inventory: dict[str, Product]) -> None:
    """Sell a positive quantity of an existing item if enough stock is available."""
    print("\n--- SELL ITEMS ---")
    code = normalize_code(safe_input("Enter product code (e.g., PRD101): "))
    if not code:
        print("Error: Product code cannot be empty.")
        return

    if code not in inventory:
        print(f"Error: Product code '{code}' was not found.")
        return

    qty = parse_positive_int(safe_input("Enter quantity to sell: "))
    if qty is None:
        print("Error: Quantity must be a whole number greater than 0.")
        return

    current_stock = inventory[code]["stock"]
    if qty > current_stock:
        print(
            f"Error: Insufficient stock for {inventory[code]['name']}. "
            f"Available: {current_stock}, Requested: {qty}."
        )
        return

    inventory[code]["stock"] = current_stock - qty
    line_total = qty * inventory[code]["price"]
    print(
        f"Sold {qty} x {inventory[code]['name']} ({code}) for {line_total:.2f}. "
        f"Remaining stock: {inventory[code]['stock']}."
    )


def restock_items(inventory: dict[str, Product]) -> None:
    """Add stock to an existing product or optionally add a new product code."""
    print("\n--- RESTOCK ITEMS ---")
    code = normalize_code(safe_input("Enter product code (e.g., PRD101): "))
    if not code:
        print("Error: Product code cannot be empty.")
        return

    qty = parse_positive_int(safe_input("Enter quantity to add: "))
    if qty is None:
        print("Error: Quantity must be a whole number greater than 0.")
        return

    if code in inventory:
        inventory[code]["stock"] += qty
        print(
            f"Restocked {qty} x {inventory[code]['name']} ({code}). "
            f"New stock: {inventory[code]['stock']}."
        )
        return

    print(f"Product code '{code}' does not exist yet.")
    add_new = safe_input("Add as a new product? (y/n): ").lower()
    if add_new != "y":
        print("Restock cancelled.")
        return

    name = safe_input("Enter product name: ")
    if not name:
        print("Error: Product name cannot be empty. Restock cancelled.")
        return

    raw_price = safe_input("Enter unit price (e.g., 250.00): ").replace(",", ".")
    try:
        price = float(raw_price)
    except ValueError:
        print("Error: Price must be a valid number. Restock cancelled.")
        return

    if price <= 0:
        print("Error: Price must be greater than 0. Restock cancelled.")
        return

    inventory[code] = {"name": name, "price": price, "stock": qty}
    print(
        f"Added new product {code} - {name} at {price:.2f} with stock {qty}."
    )


def print_report(inventory: dict[str, Product]) -> None:
    """Print an inventory valuation and stock status summary report."""
    print("\n--- INVENTORY REPORT ---")
    if not inventory:
        print("No products available to report.")
        return

    total_skus = len(inventory)
    total_units = 0
    total_value = 0.0
    low_stock_items: list[str] = []

    print(
        f"{'Code':<8} | {'Product Name':<22} | {'Price':>10} | "
        f"{'Stock':>6} | {'Value':>12} | {'Status'}"
    )
    print("-" * 78)

    for code, item in inventory.items():
        stock = item["stock"]
        price = item["price"]
        item_value = stock * price
        total_units += stock
        total_value += item_value

        if stock == 0:
            status = "OUT OF STOCK"
            low_stock_items.append(f"{code} ({item['name']})")
        elif stock <= 5:
            status = "LOW STOCK"
            low_stock_items.append(f"{code} ({item['name']}, {stock} left)")
        else:
            status = "OK"

        print(
            f"{code:<8} | {item['name']:<22} | {price:>10.2f} | "
            f"{stock:>6} | {item_value:>12.2f} | {status}"
        )

    print("-" * 78)
    print(f"Total Product Codes (SKUs): {total_skus}")
    print(f"Total Units in Stock:       {total_units}")
    print(f"Total Inventory Value:      {total_value:.2f}")
    if low_stock_items:
        print("Low / Out-of-Stock Alerts:  " + ", ".join(low_stock_items))
    else:
        print("Low / Out-of-Stock Alerts:  None")


def print_menu() -> None:
    """Print available commands."""
    print("\n=== INVENTORY DESK ===")
    print("1 / stock   - Show stock")
    print("2 / sell    - Sell items")
    print("3 / restock - Restock items")
    print("4 / report  - Print report")
    print("5 / exit    - Exit")


def run_inventory_desk() -> None:
    """Main interactive loop guarded against unexpected runtime exceptions."""
    inventory: dict[str, Product] = {
        code: {
            "name": details["name"],
            "price": float(details["price"]),
            "stock": int(details["stock"]),
        }
        for code, details in INITIAL_INVENTORY.items()
    }

    while True:
        try:
            print_menu()
            command = safe_input("Select a command: ").lower()

            if command in {"1", "stock", "show"}:
                show_stock(inventory)
            elif command in {"2", "sell"}:
                sell_items(inventory)
            elif command in {"3", "restock"}:
                restock_items(inventory)
            elif command in {"4", "report"}:
                print_report(inventory)
            elif command in {"5", "exit", "quit"}:
                print("Exiting Inventory Desk. Goodbye!")
                break
            elif command == "":
                continue
            else:
                print(
                    f"Unknown command '{command}'. "
                    "Please choose stock, sell, restock, report, or exit."
                )
        except Exception as exc:  # Defensive fallback so the loop never crashes
            print(f"Handled unexpected error safely: {exc}")


if __name__ == "__main__":
    run_inventory_desk()
