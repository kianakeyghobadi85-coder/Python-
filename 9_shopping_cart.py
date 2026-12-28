class ShoppingCart:
    """A shopping cart that stores products."""

    def __init__(self):
        self.items = []

    def add_item(self, name, price):
        self.items.append({"name": name, "price": price})

    def calculate_total(self):
        return sum(item["price"] for item in self.items)


cart = ShoppingCart()
cart.add_item("Keyboard", 25)
cart.add_item("Mouse", 15)
print(f"Total: {cart.calculate_total()}")
