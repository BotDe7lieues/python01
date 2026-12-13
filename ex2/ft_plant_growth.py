#!/usr/bin/env python3

class Plant:
    def __init__(self, name: str, height: float,
                 bioage: int, growth: float) -> None:
        self.name = name
        self.height = height
        self.bioage = bioage
        self.growth = growth

    def show(self) -> None:
        print(f"{self.name}: {self.height}cm, {self.bioage} days old")

    def age(self) -> None:
        self.bioage += 1

    def grow(self) -> None:
        self.height = round(self.height + self.growth, 1)


plant1 = Plant("Rose", 25.0, 30, 0.8)
plant2 = Plant("Sunflower", 80.0, 45, 1.2)
plant3 = Plant("Cactus", 15.0, 120, 0.3)


def ft_plant_growth() -> None:
    print("=== Garden Plant Growth ===")
    initial_height = plant1.height
    plant1.show()
    for day in range(1, 8):
        print(f"=== Day {day} ===")
        plant1.age()
        plant1.grow()
        plant1.show()
    print(f"Growth this week: {round(plant1.height - initial_height, 1)} cm")


if __name__ == "__main__":
    ft_plant_growth()
