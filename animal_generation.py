from animals import Animal, Predator, Herbivore, Lion, Antelope, Elephant
from visitor import Visitor

import random

def generate_animals(num_lions = 1, num_antelopes = 1, num_elephants = 1):
    animals = []

    for i in range(num_lions):
        animals.append(Lion(f"Lion{i + 1}", age = random.randint (3, 10)))

    for i in range(num_antelopes):
        animals.append(Antelope(f"Antelope{i + 1}", age = random.randint (2, 8)))

    for i in range(num_elephants):
        animals.append(Elephant(f"Elephant{i + 1}", age = random.randint (5, 20)))

    return animals



