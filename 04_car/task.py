class Car:
    """
    Represents a car that tracks its own mileage.

    Example:
    car = Car("Toyota", "Corolla")
    car.drive(100)
    car.drive(50)
    car.mileage  -> 150
    car.drive(50) returns the string:
    "Toyota Corolla now has 150 miles"
    (using the mileage value AFTER this drive call is applied)
    """

    def __init__(self, make, model):
        self.make = make
        self.model = model
        self.mileage = 0

    def drive(self, miles):
        self.mileage += miles

        return f"{self.make} {self.model} now has {self.mileage} miles"


car = Car("Toyota", "Corolla")

print(car.drive(100))
print(car.drive(50))
print(car.mileage)
