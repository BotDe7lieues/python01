#!/usr/bin/env python3
# pense à chmod +x le fichier
# pour utiliser le shebang, il faut lancer le programme sans
# python3 devant, juste: ./ft_garden_intro.py

def ft_garden_intro():
    print("=== Welcome to My Garden ===")
    name = "Rose"
    height = "25cm"
    age = "30 days"
    print(f"Plant: {name}\nHeight: {height}\nAge: {age}\n")
    print("=== End of Program ===")


if __name__ == "__main__":
    ft_garden_intro()
