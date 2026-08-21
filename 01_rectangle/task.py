class Rectangle:
    """
    Represents a rectangle with a given width and height.

    Example:
    r = Rectangle(4, 5)
    r.area()       -> 20
    r.perimeter()  -> 18
    """

    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return (self.width + self.height) * 2


r = Rectangle(3,2)
print(r.area())
print(r.perimeter())