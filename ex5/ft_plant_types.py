#!/usr/bin/env python3
class Plant:
    def __init__(self, name: str, height: float,
                 bioage: int, growth: float) -> None:
        # _height est « protégé », le code extérieur ne doit pas écrire plant.
        self._name = name
        self._height = height if height >= 0 else 0.0
        self._bioage = bioage if bioage >= 0 else 0
        self._growth = growth if growth >= 0 else 0.0

    def show(self) -> None:
        print(f"{self._name}: {self._height}cm, {self._bioage} days old")

    def age(self) -> None:
        self._bioage += 1

    def grow(self) -> None:
        self._height = round(self._height + self._growth, 1)

# get_xxx lit la valeur pour le code extérieur à la classe.
    def get_height(self) -> float:
        return self._height

    def set_height(self, height: float) -> None:
        if height < 0:
            print(f"{self._name}: Error, height can't be negative")
            print("Height update rejected")
            return
        else:
            self._height = height
            print(f"Height updated: {self._height}cm")

    def get_age(self) -> int:
        return self._bioage

    def set_age(self, age: int) -> None:
        if age < 0:
            print(f"{self._name}: Error, age can't be negative")
            print("Age update rejected")
            return
        else:
            self._bioage = age
            print(f"Age updated: {self._bioage} days")


class Flower(Plant):
    def __init__(self, name: str, height: float,
                 age: int, color: str, growth:  float) -> None:
        super().__init__(name, height, age, growth)
        self._color = color
        self._bloomed = False

    def show(self) -> None:
        super().show()
        print(f" Color: {self._color}")
        if not self._bloomed:
            print(f" {self._name} has not bloomed yet")
        else:
            print(f" {self._name} is blooming beautifully!")

    def bloom(self) -> None:
        self._bloomed = True


class Tree(Plant):
    def __init__(self, name: str, height: float, age: int,
                 trunk_diameter: float, growth: float) -> None:
        super().__init__(name, height, age, growth)
        self._trunk_diameter = trunk_diameter
        self._shade_ability = False

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {self._trunk_diameter}cm")

    def produce_shade(self) -> None:
        self._shade_ability = True
        print(f"{self._name} now produces a shade of ", end="")
        print(f"{self._height}cm long and {self._trunk_diameter}cm wide.")


class Vegetable(Plant):
    def __init__(self, name: str, height: float,
                 age: int, harvest_season: str, growth: float) -> None:
        super().__init__(name, height, age, growth)
        self._harvest_season = harvest_season
        self._nutritional_value = 0

    def show(self) -> None:
        super().show()
        print(f" Harvest season: {self._harvest_season}")
        print(f" Nutritional value: {self._nutritional_value}")

    def age(self) -> None:
        super().age()
        self._nutritional_value += 0.5

    def grow(self) -> None:
        super().grow()
        self._nutritional_value += 0.5



def ft_plant_types() -> None:
    rose = Flower("Rose", 10.0, 3, "red", 0.1)
    print("=== Garden Plant Types ===")
    print("=== Flower")
    rose.show()
    print("[asking the rose to bloom]")
    rose.bloom()
    rose.show()
    print()
    oak = Tree("Oak", 200.0, 365, 25.0, 1.5)
    print("=== Tree")
    oak.show()
    print("[asking the oak to produce shade]")
    oak.produce_shade()
    print()
    tomato = Vegetable("Tomato", 5.0, 10, "April", 2.1)
    print("=== Vegetable")
    tomato.show()
    print("[make tomato grow and age for 20 days]")
    for _ in range(0, 20):
        tomato.age()
        tomato.grow()
    tomato.show()


if __name__ == "__main__":
    ft_plant_types()
