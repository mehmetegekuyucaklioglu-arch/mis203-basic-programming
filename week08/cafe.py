CATEGORIES = ("coffee", "tea", "food")


class MenuItem:
    def __init__(self, code, name, category, price, stock):
        self.code = code
        self.name = name
        self.category = category
        self.price = float(price)
        self.stock = int(stock)

    def can_sell(self, quantity):
        if type(quantity) is not int:
            return False
        return quantity >= 1 and quantity <= self.stock

    def sell(self, quantity):
        if not self.can_sell(quantity):
            return False
        self.stock = self.stock - quantity
        return True

    def to_line(self):
        return f"{self.code}|{self.name}|{self.category}|{self.price:.2f}|{self.stock}"

    def __str__(self):
        return (
            f"{self.code:<5}"
            f"{self.name:<15}"
            f"{self.category:<10}"
            f"{self.price:>6.2f} TRY   "
            f"stock: {self.stock}"
        )


class Order:
    def __init__(self, order_id, customer, lines=None):
        self.order_id = order_id
        self.customer = customer
        if lines is None:
            self.lines = []
        else:
            self.lines = lines

    def add(self, item, quantity):
        if not item.sell(quantity):
            return False
        line_total = item.price * quantity
        self.lines.append((item.code, item.name, quantity, line_total))
        return True

    def subtotal(self):
        total = 0.0
        for line in self.lines:
            total = total + line[3]
        return total

    def discount(self):
        sub = self.subtotal()
        if sub >= 300:
            return sub * 0.10
        return 0.0

    def total(self):
        return self.subtotal() - self.discount()

    def to_line(self):
        pairs = []
        for line in self.lines:
            code = line[0]
            quantity = line[2]
            pairs.append(f"{code}:{quantity}")
        pairs_text = ",".join(pairs)
        return f"{self.order_id}|{self.customer}|{pairs_text}|{self.total():.2f}"

    def receipt(self):
        lines_out = [f"--- Order {self.order_id}: {self.customer} ---"]
        for line in self.lines:
            name = line[1]
            quantity = line[2]
            line_total = line[3]
            lines_out.append(f"{quantity} x {name:<16}{line_total:>6.2f} TRY")
        lines_out.append(f"Subtotal: {self.subtotal():.2f} TRY")
        lines_out.append(f"Discount: {self.discount():.2f} TRY")
        lines_out.append(f"Total: {self.total():.2f} TRY")
        return "\n".join(lines_out)
