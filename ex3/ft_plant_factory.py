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


plant1 = Plant("Rose", 25.0, 30, 0.8)
plant2 = Plant("Sunflower", 80.0, 45, 1.2)
plant3 = Plant("Cactus", 15.0, 120, 0.3)
plant4 = Plant("Charlotte", 175.50, 12400, 0.1)
plant5 = Plant("Monstera", 90.0, 765, 0.5)
plants: list[Plant] = [plant1, plant2, plant3, plant4, plant5]


def ft_plant_factory() -> None:
    print("=== Plant Factory Output ===")
    for plant in plants:
        print("Created: ", end="")
        plant.show()


if __name__ == "__main__":
    ft_plant_factory()
