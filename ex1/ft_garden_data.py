#!/usr/bin/env python3


# Définit la classe Plant (le modèle commun à toutes les plantes)
class Plant:
# __init__ initialise les attributs de l'instance créée (self = l'objet courant)
    def __init__(self, name, height, age):
        self.name = name
        self.height = height
        self.age = age
# Méthode d'instance : affiche les attributs propres à cet objet

    def show(self):
        print(f"{self.name}: {self.height}cm, {self.age} days old")

# Instanciation : crée trois objets Plant distincts avec leurs valeurs
plant1 = Plant("Rose", 25, 30)
plant2 = Plant("Sunflower", 80, 45)
plant3 = Plant("Cactus", 15, 120)


def ft_garden_data():
    print("=== Garden Plant Registry ===")
# Appelle la méthode show() sur chaque instance (self devient plant1, puis plant2, etc.)
    plant1.show()
    plant2.show()
    plant3.show()

# Exécuté uniquement si ce fichier est lancé directement (__name__ == "__main__"),
# pas s'il est importé comme module depuis un autre fichier
if __name__ == "__main__":
    ft_garden_data()