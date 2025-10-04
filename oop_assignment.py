# Assignment 1: Design Your Own Class

class Smartphone:
    def __init__(self, brand, model, battery_percent):
        self.brand = brand
        self.model = model
        self.battery_percent = battery_percent

    def make_call(self, number):
        print(f"{self.brand} {self.model} is calling {number}...")

    def charge(self, amount):
        self.battery_percent += amount
        if self.battery_percent > 100:
            self.battery_percent = 100
        print(f"Battery charged to {self.battery_percent}%")

class GamingPhone(Smartphone):
    def play_game(self, game):
        print(f"Playing {game} on {self.brand} {self.model}")

# Assignment 1: Testing
phone1 = Smartphone("Samsung", "Galaxy S23", 50)
phone2 = GamingPhone("Asus", "ROG Phone 6", 80)

phone1.make_call("123-456-7890")
phone2.play_game("Genshin Impact")
phone2.charge(15)

# Assignment 2: Polymorphism Challenge

class Car:
    def move(self):
        print("Driving on the road")

class Plane:
    def move(self):
        print("Flying in the sky")

class Boat:
    def move(self):
        print("Sailing on water")

# Polymorphism in action
vehicles = [Car(), Plane(), Boat()]
for vehicle in vehicles:
    vehicle.move()
