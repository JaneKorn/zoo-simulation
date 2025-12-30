import random

class Animal:
    """
    Base class for all animals in the zoo.
    Manages shared state such as energy level and alive/dead status.
    """
    def __init__(self, name: str, age: int, energy_level: int = 70):
        self.name = name
        self.age = age
        self._energy_level = energy_level
        self._is_alive = True

    def __str__(self):
        return f"name: {self.name}, age: {self.age}, energy level: {self._energy_level} %"
    
    def is_alive(self):
        """Return whether the animal is still alive."""
        return self._is_alive

    def _change_energy_level(self, x: int):
        """
        Safely update energy level within [0, 100].
        Handles animal death when energy reaches zero.
        """
        changed_energy_level = self._energy_level + x
        if 0 <= changed_energy_level <= 100:
            self._energy_level = changed_energy_level
        elif changed_energy_level < 0:
            self._energy_level = 0
        elif changed_energy_level > 100:
            self._energy_level = 100

        if self._energy_level == 0 and self._is_alive == True:
            self._is_alive = False
            print(f"{self.name} has died")
        
        return self._energy_level
            
    def eat(self):
        if not self.is_alive():
            return
        print (f"The animal eats")
        
    def sleep(self):
        if not self.is_alive():
            return

        print (f"The animal is sleeping zzzzzz")
        self._change_energy_level(40)
        print (f"{self.name}'s sleep restored energy to {self._energy_level} %")

    def make_sound(self):
        if not self.is_alive():
            return
        print(f"The animal makes sounds")

    def walk(self):
        if not self.is_alive():
            return
        print(f"The animal is walking")
        self._change_energy_level(-5)
        print (f"{self.name}'s energy level after walking is {self._energy_level} %")

    def rest(self):
        if not self.is_alive():
            return
        self._change_energy_level(15)
        print (f"{self.name} takes a short rest, energy restored to {self._energy_level} %")

    def play(self, partner):
        """
        Allow animals of the same type to play together
        if both have sufficient energy.
        """
        if not self.is_alive() or not partner.is_alive():
            return
        is_animal = isinstance(partner, Animal)
        not_self = partner != self
        enough_energy = self._energy_level >= 30 and partner._energy_level >= 30

        both_herbivores = isinstance(self, Herbivore) and isinstance(partner, Herbivore)
        both_predators = isinstance(self, Predator) and isinstance(partner, Predator)

        same_type = both_herbivores or both_predators

        if is_animal and not_self and enough_energy and same_type:
            print("Animals are playing...")
            self._play_energy_cost()
            partner._play_energy_cost()


class Herbivore(Animal):
    """Herbivorous animals that graze for food."""

    def graze(self):
        print("Herbivores graze")
        self.walk()
        self.eat()
        print (f"Green grass and leaves in the pasture have restored {self.name}'s energy to {self._energy_level} %")

    def eat(self):
        self._change_energy_level(25)
        print (f"Good food restored {self.name}'s energy to {self._energy_level} %")

    def _play_energy_cost(self):
        self._change_energy_level(-8)
        print(f"The game is fun, but it lowers energy levels to {self._energy_level} %" )
        

class Predator(Animal):
    """Predatory animals capable of hunting herbivores."""
    def __init__(self, name, age, has_hunted_today: bool = False, energy_level = 70):
        super().__init__(name, age, energy_level)
        self.has_hunted_today = has_hunted_today

    def hunt(self, target):
        """
        Attempt to hunt a herbivore.
        Hunting success depends on predator's energy level.
        """
        if isinstance(target, Animal) and not isinstance(target, Predator) and target != self:
            print("Predator hunting ...")
            
            # Prevent hunting when predator is already well-fed
            if self._energy_level > 95:
                print(f"{self.name} is not hungry enough to hunt today.")
                return
            
            base_chance = 0.3
            if self._energy_level >= 60:
                success_chance = base_chance + 0.1
            elif self._energy_level >= 50:
                success_chance = base_chance + 0.05
            else:
                success_chance = base_chance
                
            success = random.random() < success_chance

            self._change_energy_level(-25)
            print (f"{self.name}'s energy level after hunting is {self._energy_level} %")
            if success:
                target._change_energy_level(-40)
                if not target.is_alive():
                    return self.eat()
            else:
                target._change_energy_level(-5)
                print (f"Hunting was not successful for {self.name}.The prey escaped.")
                print(f"After unsuccess hunting energy drops to {self._energy_level} %")
                print (f"{target.name}'s energy level after runing from predator is {target._energy_level} %")

        else: 
            print (f"Hunt failed: invalid target.") 

    def eat(self):
        self._change_energy_level(35)
        print (f"Good food restored {self.name}'s energy to {self._energy_level} %")

    def _play_energy_cost(self):
        self._change_energy_level(-12)
        print(f"The game is fun, but it lowers energy levels to {self._energy_level} %" )

class Lion(Predator):
    """Concrete predator species."""
    def make_sound(self):
        print(f"{self.__class__.__name__} roars")


class Elephant(Herbivore):
    """Large herbivore species."""
    def make_sound(self):
        print(f"{self.__class__.__name__} is trumpeting.")
    

class Antelope(Herbivore):
    """Fast herbivore species."""
    def make_sound(self):
        print(f"{self.__class__.__name__} screams.")
