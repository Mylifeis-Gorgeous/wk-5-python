class Superhero:
    def __init__(self, name, power, level):
        self.name = name
        self.power = power
        self.level = level

    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Power: {self.power}")
        print(f"Level: {self.level}")

    def use_power(self):
        print(f"{self.name} uses {self.power}!")

class FlyingSuperhero(Superhero):
    def __init__(self, name, power, level, flight_speed):
        super().__init__(name, power, level)
        self.flight_speed = flight_speed

    def use_power(self):  
        print(f"{self.name} flies at {self.flight_speed} km/h using {self.power}!")

hero1 = Superhero("ShadowBlade", "Invisibility", 5)
hero2 = FlyingSuperhero("SkyStorm", "Thunder Blast", 8, 300)

hero1.display_info()
hero1.use_power()
print()
hero2.display_info()
hero2.use_power()

print("\n---\n")


class Vehicle:
    def move(self):
        print("The vehicle moves.")

class Car(Vehicle):
    def move(self):
        print("Driving 🚗")

class Plane(Vehicle):
    def move(self):
        print("Flying ✈️")

class Boat(Vehicle):
    def move(self):
        print("Sailing 🚤")

vehicles = [Car(), Plane(), Boat()]

for vehicle in vehicles:
    vehicle.move()
