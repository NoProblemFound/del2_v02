class Car:

    def __init__(self, brand, fuel):
        self.brand = brand
        self.fuel = fuel

    def drive(self):
        return f"{self.brand} is on its way."

    def refuel(self, amount):
        self.fuel += amount
        return self.fuel