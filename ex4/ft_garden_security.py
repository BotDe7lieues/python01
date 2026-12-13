#!/usr/bin/env python3
class Plant:
    def __init__(self, name: str, height: float,
                 age: int, growth: float) -> None:
        # _height est « protégé », le code extérieur ne doit pas écrire plant.
        self._name = name
        self._height = height if height >= 0 else 0.0
        self._age = age if age >= 0 else 0
        self._growth = growth

    def show(self) -> None:
        print(f"{self._name}: {self._height}cm, {self._age} days old")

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
        return self._age

    def set_age(self, age: int) -> None:
        if age < 0:
            print(f"{self._name}: Error, age can't be negative")
            print("Age update rejected")
            return
        else:
            self._age = age
            print(f"Age updated: {self._age} days")


def ft_garden_security() -> None:
    # plant2 = Plant("Sunflower", 80.0, 45, 1.2)
    # plant3 = Plant("Cactus", 15.0, 120, 0.3)
    # plant4 = Plant("Charlotte", 175.50, 12400, 0.1)
    # plant5 = Plant("Monstera", 90.0, 765, 0.5)
    print("=== Garden Security System ===")
    print("Plant created: ", end="")
    plant1 = Plant("Rose", 25.0, -5, 0.8)
    plant1.show()
    plant1.set_age(20)
    plant1.set_height(20)
    print("Current state: ", end="")
    plant1.show()


if __name__ == "__main__":
    ft_garden_security()
