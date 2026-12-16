class Product:
    def __init__(self, name, category, quantity, reorder_level, price):
        self.name = name
        self.category = category
        self.quantity = quantity
        self.reorder_level = reorder_level
        self.price = price

    def total_value(self):
        """Value of the stock on hand."""
        return self.quantity * self.price

    def is_low_stock(self):
        """True when quantity is at or below the reorder level."""
        return self.quantity <= self.reorder_level

    def stock_in(self, amount):
        """Add stock from a delivery."""
        if amount <= 0:
            raise ValueError("Stock-in amount must be greater than zero.")
        self.quantity += amount

    def stock_out(self, amount):
        """Business rule: stock can never go below zero."""
        if amount <= 0:
            raise ValueError("Stock-out amount must be greater than zero.")
        if amount > self.quantity:
            raise ValueError(
                f"Cannot remove {amount} of {self.name}; only {self.quantity} in stock."
            )
        self.quantity -= amount

    def __str__(self):
        status = "LOW STOCK" if self.is_low_stock() else "OK"
        return f"{self.name} ({self.category}) - Qty: {self.quantity} - P{self.price:.2f} [{status}]"

    def to_dict(self):
        return {
            "name": self.name,
            "category": self.category,
            "quantity": self.quantity,
            "reorder_level": self.reorder_level,
            "price": self.price,
        }


def get_low_stock(product_list):
    """Return only the products that need reordering (list comprehension)."""
    return [p for p in product_list if p.is_low_stock()]


if __name__ == "__main__":
    products = [
        Product("Instant Noodles", "Food", 50, 10, 12.50),
        Product("Bottled Water", "Beverages", 8, 10, 20.00),
        Product("Laundry Soap", "Household", 30, 5, 8.75),
    ]

    print("=== Product List ===")
    for p in products:
        print(f"{p.name}: {p.quantity} pcs, total value P{p.total_value():.2f}")
        print(p)
        print(p.to_dict())
        print()

    print("=== Rule Test ===")
    noodles = products[0]

    noodles.stock_out(5)
    print(f"Valid stock-out OK. New quantity: {noodles.quantity}")

    try:
        noodles.stock_out(100)
    except ValueError as error:
        print(f"Invalid stock-out blocked: {error}")

    print()
    print("=== Stock-In Test ===")
    water = products[1]
    print(f"Before: {water}")
    water.stock_in(20)
    print(f"After:  {water}")

    print()
    print("=== Low Stock Report ===")
    products[1].stock_out(20)  # bring water back below reorder level
    for p in get_low_stock(products):
        print(f"Reorder needed: {p.name} (qty {p.quantity}, reorder at {p.reorder_level})")