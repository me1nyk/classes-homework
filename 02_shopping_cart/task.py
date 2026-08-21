from os import name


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
        total_price = 0
        for item in self.items:
            total_price += item[1]

        return total_price

cart = ShoppingCart()
cart.add_item("apple", 2.5)
cart.add_item("bread", 3.0)

print("Items:", cart.items)
print("Number of items:", len(cart.items))
print("Total:", cart.total())



