from pathlib import Path
from cafe import CATEGORIES, MenuItem

DATA = Path(__file__).resolve().parent / "data"
MENU_FILE = DATA / "menu.txt"
ORDERS_FILE = DATA / "orders.txt"
REPORT_FILE = DATA / "report.txt"


def load_menu():
    menu = {}
    if not MENU_FILE.exists():
        return menu

    try:
        with open(MENU_FILE, "r", encoding="utf-8") as file:
            for line_number, raw_line in enumerate(file, start=1):
                clean_line = raw_line.rstrip("\r\n")
                parts = clean_line.split("|")
                if len(parts) != 5:
                    print(f"Skipped line {line_number}: {clean_line}")
                    continue

                code = parts[0].strip().upper()
                name = parts[1].strip()
                category = parts[2].strip()
                price_text = parts[3].strip()
                stock_text = parts[4].strip()

                if code == "" or name == "" or category not in CATEGORIES:
                    print(f"Skipped line {line_number}: {clean_line}")
                    continue

                try:
                    price = float(price_text)
                    stock = int(stock_text)
                except ValueError:
                    print(f"Skipped line {line_number}: {clean_line}")
                    continue

                if price < 0 or stock < 0:
                    print(f"Skipped line {line_number}: {clean_line}")
                    continue

                menu[code] = MenuItem(code, name, category, price, stock)
    except OSError:
        return menu

    return menu


def save_menu(menu):
    DATA.mkdir(parents=True, exist_ok=True)
    with open(MENU_FILE, "w", encoding="utf-8") as file:
        for item in menu.values():
            file.write(item.to_line() + "\n")


def append_order(order):
    DATA.mkdir(parents=True, exist_ok=True)
    with open(ORDERS_FILE, "a", encoding="utf-8") as file:
        file.write(order.to_line() + "\n")


def load_orders():
    orders = []
    if not ORDERS_FILE.exists():
        return orders

    try:
        with open(ORDERS_FILE, "r", encoding="utf-8") as file:
            for raw_line in file:
                clean_line = raw_line.strip()
                if clean_line == "":
                    continue

                parts = clean_line.split("|")
                if len(parts) != 4:
                    continue

                try:
                    order_id = int(parts[0].strip())
                    customer = parts[1].strip()
                    items_text = parts[2].strip()
                    total = float(parts[3].strip())
                except ValueError:
                    continue

                if customer == "" or items_text == "":
                    continue

                items = {}
                valid_pairs = True
                for pair in items_text.split(","):
                    if ":" not in pair:
                        valid_pairs = False
                        break
                    code_part, qty_part = pair.split(":", 1)
                    code = code_part.strip().upper()
                    if code == "":
                        valid_pairs = False
                        break
                    try:
                        qty = int(qty_part.strip())
                    except ValueError:
                        valid_pairs = False
                        break
                    if qty < 1:
                        valid_pairs = False
                        break
                    items[code] = items.get(code, 0) + qty

                if not valid_pairs or len(items) == 0:
                    continue

                orders.append((order_id, customer, items, total))
    except OSError:
        return orders

    return orders


def write_report(lines):
    DATA.mkdir(parents=True, exist_ok=True)
    with open(REPORT_FILE, "w", encoding="utf-8") as file:
        for line in lines:
            file.write(str(line) + "\n")
