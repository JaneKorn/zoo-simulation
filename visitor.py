from animals import Animal

class Visitor:
    def __init__(self, name):
        self.name = name

    def __str__(self):
        return f"Hi, I am {self.name} and I like animals!"
    
    def feed_animal(self, animal: Animal):
        print(f"Visitor {self.name} feeds {animal.__class__.__name__} {animal.name}")
        return animal.eat()
    
    def observe(self, animal: Animal):
        return f"Whan is the beautiful {animal.__class__.__name__} {animal.name}!!!"
    
