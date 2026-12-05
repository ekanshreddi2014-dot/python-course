class vehicle:
    def __init__(self, brand, max_speed):
        self.brand = brand
        self.max_speed = max_speed
    def show_details(self):
        print("brand is", self.brand)
        print("max speed", self.max_speed, "km/h")
class car(vehicle):
    def __init__(self, model, seats, brand, max_speed):
        self.model = model
        self.seats = seats
        super().__init__(brand, max_speed)
    def show_details(self):
        print("model is", self.model)
        print("seats is", self.seats)
        super().show_details()
    def fuel_type(self, fuel):
        self.__fuel = fuel
        print(self.model, "uses", self.__fuel)
car1 = car("comet", 2, "mg", 100)
car1.show_details()
car1.fuel_type("petrol")
print("is car a subclass of vehicle?", issubclass(car, vehicle))
