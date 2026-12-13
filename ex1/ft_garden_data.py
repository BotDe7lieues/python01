#!/usr/bin/env python3

# init est une méthode, c'est une fonction définie dans une classe
# elle initialise les attributs de l'instance créée (self = l'objet courant)
class Plant:
    def __init__(self, name: str, height: float, age: int):
        # ensuite les attributs sont définis
        self.name = name
        self.height = height
        self.age = age
# Méthode d'instance : affiche les attributs propres à cet objet

    def show(self) -> None:
        print(f"{self.name}: {self.height}cm, {self.age} days old")


plant1 = Plant("Rose", 25, 30)
plant2 = Plant("Sunflower", 80, 45)
plant3 = Plant("Cactus", 15, 120)


def ft_garden_data() -> None:
    print("=== Garden Plant Registry ===")
# Appelle la méthode show() sur chaque instance
# (self devient plant1, puis plant2, etc.)
    plant1.show()
    plant2.show()
    plant3.show()

# Exécuté uniquement si ce fichier est lancé
# directement (__name__ == "__main__"),
# pas s'il est importé comme module depuis un autre fichier


if __name__ == "__main__":
    ft_garden_data()
