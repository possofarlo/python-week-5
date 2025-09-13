class Snake:
    def move(self):
        return "Slithers"

class Frog:
    def move(self):
        return "Jumps"

class Kangaroo:
    def move(self):
        return "Hops"

# Polymorphism in action
for animal in [Snake(), Frog(), Kangaroo()]:
    print(animal.move())
