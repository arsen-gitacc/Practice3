class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    def car_info(self):
        return f"{self.brand} {self.model}, {self.year}"


class ElectricCar(Car):
    def __init__(self, brand, model, year, battery):
        super().__init__(brand, model, year)
        self.battery = battery

    def battery_info(self):
        return f"Battery: {self.battery} kWh"


car1 = Car("Toyota", "Camry", 2020)
car2 = ElectricCar("Tesla", "Model 3", 2022, 75)

print(car1.car_info())
print(car2.car_info())
print(car2.battery_info())
