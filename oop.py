# Base class
class Superhero:
    def __init__(self, name, universe, power_level):
        self.name = name
        self.universe = universe
        self.power_level = power_level

    def introduce(self):
        print(f"I am {self.name} from the {self.universe} universe with power level {self.power_level}.")

    def fight(self):
        print(f"{self.name} is fighting with a power level of {self.power_level}.")

# Subclass: Superman
class Superman(Superhero):
    def __init__(self, universe, power_level, strength, flight, heat_vision):
        super().__init__("Superman", universe, power_level)
        self.strength = strength
        self.flight = flight
        self.heat_vision = heat_vision

    def use_powers(self):
        print(f"{self.name} shows his strength of {self.strength}.")
        print(f"{self.name} flies at {self.flight} km/h.")
        print(f"{self.name} uses heat vision with intensity {self.heat_vision}.")

# Subclass: Flash
class Flash(Superhero):
    def __init__(self, universe, power_level, speed, reflexes, time_travel):
        super().__init__("Flash", universe, power_level)
        self.speed = speed
        self.reflexes = reflexes
        self.time_travel = time_travel

    def use_powers(self):
        print(f"{self.name} runs at {self.speed} km/h.")
        print(f"{self.name} has reflexes rated {self.reflexes}/10.")
        print(f"{self.name} can time travel: {self.time_travel}.")

# Create objects
superman = Superman("DC", 100, strength=1000, flight=2000, heat_vision=900)
flash = Flash("DC", 95, speed=3000, reflexes=10, time_travel=True)

# Test methods
superman.introduce()
superman.use_powers()
print("---")
flash.introduce()
flash.use_powers()
