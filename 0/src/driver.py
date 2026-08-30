#Klassen Driver har ett beroende av klassen Car
class Driver:

    def __init__(self, name, age, car):
        self.name = name
        self.age = age
        self.car = car

    def start_trip(self):
        return self.car.drive()

    def fill_tank(self, amount):
        return self.car.refuel(amount)