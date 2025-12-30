from visitor import Visitor
from animals import Animal, Predator, Herbivore, Lion, Antelope, Elephant

class SimulationEngine:
    """
    Controls the main simulation loop.
    Manages daily phases, animal interactions, and statistics collection.
    """
    def __init__(self, visitor: Visitor, animals: list[Animal]):
        self.visitor = visitor
        self.animals = animals
        self.history = []

    def morning_phase(self):
        """Morning phase: animals are fed by the visitor and go for a walk."""

        for animal in self.animals:
            if animal.is_alive():
                self.visitor.feed_animal(animal)
                animal.walk()

    def afternoon_phase(self):
        """
        Afternoon phase:
        - Herbivores graze
        - Predators attempt to hunt once per day
        """
        for animal in self.animals:
            if not animal.is_alive():
                continue
        
            if isinstance(animal, Herbivore):
                animal.graze()

            if isinstance(animal, Predator):
                if animal.has_hunted_today:
                    animal.rest()
                    continue

                # Find the first available herbivore as a target
                target = None
                for possible_target in self.animals:
                    if (
                        isinstance(possible_target, Herbivore)
                        and possible_target.is_alive()
                        and possible_target is not animal
                        ):
                        target = possible_target
                        break
                    
                if target:
                    animal.hunt(target)
                    animal.has_hunted_today = True
                else:
                    animal.rest()


    def night_phase(self):
        """Night phase: all living animals sleep and recover energy."""
        for animal in self.animals:
            if animal.is_alive():
                animal.sleep()

    def reset_daily_state(self):
        """Reset per-day flags (e.g. hunting) at the end of each day."""
        for animal in self.animals:
            if isinstance(animal, Predator):
                animal.has_hunted_today = False


    def run_day(self):
        """Run all phases of a single simulation day."""
        print("\n--------Morning 🌞--------")
        self.morning_phase()
        
        print("\n--------Afternoon 🌞--------")
        self.afternoon_phase()

        print("\n--------Night 🌙--------")
        self.night_phase()

        # Collect and display daily statistics
        stats = self.collect_stats()

        print(f"\n📊 Daily statistics:")
        print(f"Alive: {stats['alive']} | Dead: {stats['dead']}")
        print(f"Energy → avg: {stats['avg_energy']}%")

        self.history.append(stats)

        # Reset all per-day flags at the end of the day
        self.reset_daily_state() 

    def run(self, days: int):
        """Run the simulation for a given number of days."""
        for i in range(days):
            print(f"\n--------DAY {i + 1}--------")
            self.run_day()

            self.collect_stats()
            
            # Print final simulation summary
        print("\n========== SIMULATION SUMMARY ==========")
           
        for day, stats in enumerate(self.history, start=1):
            print(
                f"Day {day}: "
                f"Alive={stats['alive']}, (Predators: {stats['alive_predators']} / Herbivore: {stats['alive_herbivores']}), "
                f"Dead={stats['dead']}, (Predators: {stats['dead_predators']} / Herbivore: {stats['dead_herbivores']}), "
                f"Avg energy={stats['avg_energy']}%"
            )

    def collect_stats(self):
        """
        Collect current population and energy statistics.
        Used for daily output and final summary.
        """
        alive_animals = [animal for animal in self.animals if animal.is_alive()]

        alive_predators = [alive_animal for alive_animal in alive_animals if isinstance(alive_animal, Predator)]
        alive_herbivores = [alive_animal for alive_animal in alive_animals if isinstance(alive_animal,Herbivore)]

        dead_animals = [animal for animal in self.animals if not animal.is_alive()]

        dead_predators = [dead_animal for dead_animal in dead_animals if isinstance(dead_animal, Predator)]
        dead_herbivores = [dead_animal for dead_animal in dead_animals if isinstance(dead_animal,Herbivore)]
        
        energies = [animal._energy_level for animal in self.animals]

        stats = {
            "alive": len(alive_animals),
            "alive_predators": len(alive_predators),
            "alive_herbivores": len(alive_herbivores),
            "dead": len (dead_animals),
            "dead_predators": len(dead_predators),
            "dead_herbivores": len(dead_herbivores),
            "avg_energy": round(sum(energies)/len(energies), 1)
        }

        return stats
    