# Fiche de théorie — Python pour développeur C (42 / piscine)

> **Objectif de cette fiche :** Comprendre les mécanismes clés de Python en s'appuyant sur ce que tu sais déjà en **C**, afin de ne pas bloquer sur les différences de fonctionnement ni pendant l'évaluation.

---

## 1. Compilé (C) vs Interprété (Python) : pourquoi il n'y a pas de `int main()`

### En C

* Tu écris du code source (`.c`), puis tu utilises un **compilateur** (`cc`, `gcc`) pour produire un **binaire** exécutable par le processeur.
* Le système d'exploitation ou le runtime C cherche un point d'entrée conventionnel : `int main(...)`.
* Ce qui est hors de `main` ne s'exécute pas tout seul comme un script séquentiel (hormis déclarations, prototypes, variables globales).

### En Python

* Python est un langage **interprété** : quand tu exécutes `python3 script.py`, l'interpréteur `python3` lit ton fichier texte et exécute les instructions au fur et à mesure.
* *(Nuance technique : en interne, CPython compile ton code en **bytecode** `.pyc` pour optimiser l'exécution, mais **toi**, tu n'as pas d'étape de compilation manuelle avant de lancer ton programme.)*
* **Il n'y a pas de fonction `main()` obligatoire** : toute instruction placée au niveau racine (non indentée, hors d'une fonction/classe) est exécutée dès que Python arrive dessus.

### Exemple concret

```python
# Ce code est au niveau racine : il s'exécute dès que Python lit la ligne
print("1. Lecture du fichier...")


def dire_bonjour():
    # L'intérieur d'une fonction n'est PAS exécuté à sa définition :
    # Python enregistre juste la fonction en mémoire.
    print("2. Bonjour depuis la fonction !")


print("3. Fin de la lecture des définitions.")
dire_bonjour()  # Appel explicite de la fonction

```

**Sortie à l'exécution (`python3 exemple.py`) :**

```text
1. Lecture du fichier...
3. Fin de la lecture des définitions.
2. Bonjour depuis la fonction !

```

---

## 2. Comprendre `__name__` et `if __name__ == "__main__":`

### Qu'est-ce que `__name__` ?

Avant d'exécuter un fichier `.py`, Python crée automatiquement une variable spéciale (souvent appelée *dunder*, pour *double underscore*) nommée `__name__`.
Cette variable indique **comment le fichier est utilisé** :

1. **Exécution directe** (`python3 mon_module.py` ou `./mon_module.py`) :
Python considère ce fichier comme le point de départ du programme et affecte :
`__name__ = "__main__"`
2. **Importation depuis un autre fichier** (`import mon_module` ou `from mon_module import ma_fonction`) :
Python considère ce fichier comme un **module** importé et affecte :
`__name__ = "mon_module"` (le nom du fichier sans l'extension `.py`).

### Pourquoi la condition `if __name__ == "__main__":` est vraie ou fausse ?

* Si tu lances `mon_module.py` directement : `__name__` vaut `"__main__"`.
La condition `"__main__" == "__main__"` est **vraie** $\rightarrow$ le bloc indenté sous le `if` s'exécute.
* Si un autre fichier fait `import mon_module` : `__name__` vaut `"mon_module"`.
La condition `"mon_module" == "__main__"` est **fausse** $\rightarrow$ Python ignore tout le bloc indenté sous le `if`.

### Pourquoi c'est une bonne pratique (et crucial aux évaluations) ?

Imagine un script de test (ou un évaluateur) qui fait :

```python
from ft_hello_garden import ft_hello_garden

```

* **Sans `if __name__ == "__main__":**` : si tu as laissé un appel `ft_hello_garden()` ou un `input(...)` tout en bas à gauche de ton fichier, cet appel va s'exécuter **dès l'import**, avant même que le test n'appelle ta fonction (ou pire : bloquer sur un `input()` inattendu ou polluer `stdout`).
* **Avec `if __name__ == "__main__":**` : les fonctions sont bien importables et utilisables par d'autres fichiers, mais ton code de test/démarrage ne se lance que lorsque tu exécutes le fichier directement.

### Exemple complet à deux fichiers

**Fichier 1 : `ft_hello_garden.py**`

```python
#!/usr/bin/env python3


def ft_hello_garden():
    print("Welcome to the garden community!")


if __name__ == "__main__":
    # Exécuté UNIQUEMENT si on lance ce fichier directement
    ft_hello_garden()

```

**Fichier 2 : `test_eval.py**`

```python
from ft_hello_garden import ft_hello_garden

print("Début du test")
ft_hello_garden()
print("Fin du test")

```

* Si tu fais `python3 ft_hello_garden.py` : `__name__` vaut `"__main__"` $\rightarrow$ affiche `Welcome to the garden community!`.
* Si tu fais `python3 test_eval.py` : lors de l'import, `__name__` dans `ft_hello_garden.py` vaut `"ft_hello_garden"`, donc le `if` est faux et n'affiche rien à l'import. Ensuite `test_eval.py` appelle `ft_hello_garden()` une seule fois.

*(Note : en C, l'équivalent mental d'un fichier de bibliothèque sans `main` vs un fichier avec `main` est de ne pas mettre de `int main()` dans un `.c` destiné à être compilé avec un `main.c` externe — sinon tu as une erreur de double définition de `main` au lien.)*

---

## 3. Le shebang (`#!`) et l'exécution directe (`./script.py`)

### Qu'est-ce que le shebang ?

C'est une directive placée **strictement sur la toute première ligne** d'un fichier script (commençant par les caractères `#!`, d'où le nom *sharp-bang* $\rightarrow$ *shebang*).

En Python, la forme standard et portable est :

```python
#!/usr/bin/env python3

```

### Quel est le lien avec `if __name__ == "__main__":` ?

**Aucun lien logique direct : ce sont deux mécanismes distincts à deux étapes différentes :**

1. **Le shebang (`#!`)** agit **au niveau du shell / noyau** au moment où tu lances le fichier comme un exécutable (`./script.py`). Il indique quel interpréteur doit lire le fichier.
2. **`if __name__ == "__main__":`** agit **à l'intérieur de Python** pendant l'exécution du code, pour savoir si le fichier est le script principal ou un module importé.

### Pourquoi `#!/usr/bin/env python3` plutôt que `#!/usr/bin/python3` ?

* `env` cherche `python3` dynamiquement dans la variable d'environnement `PATH` de l'utilisateur courant.
* C'est plus portable d'un poste ou d'un environnement virtuel/système à un autre que d'imposer un chemin fixe en dur.

### Les 3 étapes pour rendre un script exécutable directement (à maîtriser en live à l'éval)

1. **Écrire le shebang en ligne 1** (pas d'espace ni de ligne vide avant `#!`) :
```python
#!/usr/bin/env python3

def ft_hello_garden():
    print("Welcome to the garden community!")

if __name__ == "__main__":
    ft_hello_garden()

```


2. **Donner la permission d'exécution** au fichier :
```bash
chmod +x ft_hello_garden.py

```


*(Sans `+x`, le shell refusera avec `Permission denied`.)*
3. **Lancer directement le fichier** :
```bash
./ft_hello_garden.py

```


Le shell lit `#!/usr/bin/env python3` et lance en réalité `python3 ./ft_hello_garden.py`.

---

## 4. Récapitulatif rapide pour l'évaluation

| Question / Piège | Réponse courte et claire |
| --- | --- |
| **Pourquoi pas de `int main()` ?** | Python est interprété : il exécute le code de haut en bas sans point d'entrée compilé imposé. |
| **Que vaut `__name__` si on lance le fichier ?** | `"__main__"`. |
| **Que vaut `__name__` si on importe le fichier ?** | Le nom du module (le nom du fichier sans `.py`). |
| **À quoi sert `if __name__ == "__main__":` ?** | À n'exécuter le code principal/de test que lors d'une exécution directe, et pas lors d'un `import`. |
| **Où doit être le shebang ?** | **Ligne 1, caractère 1** du fichier (`#!/usr/bin/env python3`). |
| **Que faut-il en plus du shebang pour faire `./script.py` ?** | La permission d'exécution : `chmod +x script.py`. |
| **Shebang et `__main__`, c'est la même chose ?** | Non : le shebang dit au shell *avec quel programme lancer le fichier* ; `__name__ == "__main__"` dit à Python *si le fichier est lancé directement ou importé*. |