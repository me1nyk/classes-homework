class ShoppingCart:
    """
    Represents a shopping cart that holds (name, price) items and can
    calculate the total price of everything added so far.

    Example:
    cart = ShoppingCart()
    cart.add_item("apple", 2.5)
    cart.add_item("bread", 3.0)
    cart.total()  -> 5.5
    """

    def __init__(self):
        self.items = []

    def add_item(self, name, price):
        self.items.append((name, price))

    def total(self):
        return sum(price for name, price in self.items)