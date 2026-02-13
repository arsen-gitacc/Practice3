class Vehicle:
    def start(self):
        return "Vehicle is starting"

class Car(Vehicle):
    def start(self):
        return "Car is starting with ignition key"

class ElectricCar(Vehicle):
    def start(self):
        return "Electric car is starting silently"

v = Vehicle()
c = Car()
e = ElectricCar()

print(v.start())
print(c.start())
print(e.start())
