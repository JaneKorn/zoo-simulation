from animals import Animal, Herbivore, Predator, Lion, Elephant, Antelope
from visitor import Visitor
from simulation_engine import SimulationEngine
from animal_generation import generate_animals


# Create a visitor for the zoo simulation
visitor = Visitor("Dilan")

# Generate initial animal population
animals = generate_animals(num_lions=3, num_antelopes=20, num_elephants=4)

def main():
    """Entry point for the zoo simulation."""
    print("Welcome to the zoo simulation!")

     # Ask user for the number of simulation days
    while True:
        days_number = int(input("Enter the numbers of simalution days: "))
        if days_number > 0:
            break
        else:
            print("Enter valid numbers of days")

     # Initialize and run the simulation engine
    simulat= SimulationEngine(visitor, animals)
    simulat.run(days_number)

    print("\nSimulation finished. Thank you for visiting the zoo!")


if __name__ == "__main__":
    main()

