#!/usr/bin/env python3
class Plant:
    class _Stats:
        def __init__(self) -> None:
            self._grow_count = 0
            self._age_count = 0
            self._show_count = 0

        def record_grow(self) -> None:
            self._grow_count += 1

        def record_age(self) -> None:
            self._age_count += 1

        def record_show(self) -> None:
            self._show_count += 1

        def display(self) -> None:
            print(
                f"Stats: {self._grow_count} grow, {self._age_count} age, "
                f"{self._show_count} show"
            )

    def __init__(self, name: str, height: float,
                 bioage: int, growth: float) -> None:
        # _height est « protégé », le code extérieur ne doit pas écrire plant.
        self._name = name
        self._height = height if height >= 0 else 0.0
        self._bioage = bioage if bioage >= 0 else 0
        self._growth = growth if growth >= 0 else 0.0
        self._stats = self._Stats()

    def show(self) -> None:
        self._stats.record_show()
        print(f"{self._name}: {self._height}cm, {self._bioage} days old")

    def age(self) -> None:
        self._stats.record_age()
        self._bioage += 1

    def grow(self) -> None:
        self._stats.record_grow()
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

    @staticmethod
    def is_a_year(age: int) -> bool:
        return age > 365

# écrire return cls permet d'appeler la méthode dans une sous-classe
# par ex Flower.create_anonymous(), cls vaudra Flower et retournera un
# objet flower.
    @classmethod
    def anonymous_plant(cls) -> "Plant":
        return cls("Unknown plant", 0.0, 0, 0.0)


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


class Seed(Flower):
    def __init__(self, name: str, height: float, age: int,
                 color: str, growth: float, seeds: int) -> None:
        super().__init__(name, height, age, color, growth)
        self._seeds = seeds

    def show(self) -> None:
        super().show()
        if self._bloomed:
            print(f" Seeds: {self._seeds}")
        else:
            print(" Seeds: 0")


class Tree(Plant):
    def __init__(self, name: str, height: float,
                 age: int, trunk_diameter: float, growth: float) -> None:
        super().__init__(name, height, age, growth)
        self._trunk_diameter = trunk_diameter
        self._shade_ability = False
        self._shade_count = 0

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {self._trunk_diameter}cm")

    def produce_shade(self) -> None:
        self._shade_ability = True
        self._shade_count += 1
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
        self._nutritional_value += 1


# (plant: Plant) est une annotation de type (type hint).
# plant est le nom du paramètre que je passe à la fonction quand je
# l'appelle ex: (rose), et : Plant indique que cet objet est une
# instance de classe Plant
# et ps: pas de self en dehors d'une classe, représente l'instance courante de
# la classe
def ft_get_stats(plant: Plant) -> None:
    print(f"[statistics for {plant._name}]")
    # display appartient à stats. plant est l'instance
    # de plante reçue en arg (rose, oak...)
    # plant._stats est l'instance de _Stats rattachée à cette plante
    # plant._stats.display() appelle la méthode sur cet objet en
    # lui passant automatiquement cette instance _Stats comme self.
    plant._stats.display()
    # ici hasattr demande si la plante a l'attribut
    # la fonction renvoie true or false
    # si true : j'écris ses stats.
    if hasattr(plant, "_shade_count"):
        print(f" {plant._shade_count} shade")


def ft_garden_analytics() -> None:
    print("=== Garden statistics ===")
    print("=== Check year-old")
    print(f"Is 30 days more than a year? -> {Plant.is_a_year(30)}")
    print(f"Is 400 days more than a year? -> {Plant.is_a_year(400)}")
    print()
    print("=== Flower")
    rose = Flower("Rose", 10.0, 3, "red", 0.1)
    rose.show()
    print("[asking the rose to grow and bloom]")
    rose.grow()
    rose.bloom()
    rose.show()
    ft_get_stats(rose)
    print()
    oak = Tree("Oak", 200.0, 365, 25.0, 1.5)
    print("=== Tree")
    oak.show()
    ft_get_stats(oak)
    print("[asking the oak to produce shade]")
    oak.produce_shade()
    ft_get_stats(oak)
    print()
    tomato = Vegetable("Tomato", 5.0, 10, "April", 2.1)
    print("=== Vegetable")
    tomato.show()
    print("[make tomato grow and age for 20 days]")
    for _ in range(0, 20):
        tomato.age()
        tomato.grow()
    tomato.show()
    ft_get_stats(tomato)
    print()
    print("=== Seed")
    sunflower = Seed("Sunflower", 80.0, 45, "yellow", 1.5, 42)
    sunflower.show()
    print("[make sunflower grow, age and bloom]")
    sunflower.grow()
    sunflower.age()
    sunflower.bloom()
    sunflower.show()
    ft_get_stats(sunflower)
    print()
    print("=== Anonymous")
    anonymous = Plant.anonymous_plant()
    anonymous.show()
    ft_get_stats(anonymous)


if __name__ == "__main__":
    ft_garden_analytics()
