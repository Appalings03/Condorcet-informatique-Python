# Préparation au test 3 — résolutions et méthodes

Cette fiche répond aux questions du sujet `Questions_test3.pdf` à partir des ressources présentes dans le workspace. Les questions 1 et 5 ne donnent pas un énoncé complet : les exercices de code ci-dessous sont donc des modèles d'entraînement tirés des ressources du cours, pas une prédiction de l'énoncé du test.

> Le sujet précise que, pendant le test, seuls certains fichiers du cours sont autorisés et que les fichiers personnels ne le sont pas. Cette fiche sert donc à réviser avant le test ; elle ne remplace pas les supports autorisés.

## 1. Exercice original sur les conteneurs standards

Le sujet ne précise pas les données ni la tâche de l'exercice. Le notebook `conteneur.ipynb` fournit toutefois des exercices très proches du niveau attendu : parcourir une liste, filtrer des éléments et construire un dictionnaire. Voici les patrons à savoir refaire.

### Vérifier si deux listes ont un élément commun

```python
def ont_un_element_commun(liste1, liste2):
    for element in liste1:
        if element in liste2:
            return True
    return False


print(ont_un_element_commun([1, 4, 7], [2, 7, 9]))  # True
print(ont_un_element_commun([1, 4], [2, 7]))         # False
```

La fonction s'arrête dès qu'elle trouve un élément commun. Si la liste est vide ou qu'aucun élément ne correspond, elle renvoie `False`.

### Garder les mots dont la première et la dernière lettre sont identiques

On demande ici des mots d'au moins deux caractères.

```python
def mots_symetriques(mots):
    resultat = []
    for mot in mots:
        if len(mot) >= 2 and mot[0] == mot[-1]:
            resultat.append(mot)
    return resultat


mots = ['er', 'f', '5', 'abc', 'aba', 'xyz', '1221']
print(mots_symetriques(mots))  # ['aba', '1221']
```

La même sélection peut s'écrire avec une compréhension de liste :

```python
resultat = [mot for mot in mots if len(mot) >= 2 and mot[0] == mot[-1]]
```

### Ajouter au dictionnaire une clé associée à la somme des valeurs

Dans cet exemple, les clés sont des entiers ; on choisit donc la clé entière suivante.

```python
def ajouter_somme(dictionnaire):
    if not dictionnaire:
        raise ValueError("Le dictionnaire ne peut pas être vide")

    nouvelle_cle = max(dictionnaire) + 1
    dictionnaire[nouvelle_cle] = sum(dictionnaire.values())
    return dictionnaire


d = {0: 1, 1: 10, 2: 20}
print(ajouter_somme(d))  # {0: 1, 1: 10, 2: 20, 3: 31}
```

Cette fonction modifie le dictionnaire reçu en argument. `dictionnaire.keys()` donne ses clés, `dictionnaire.values()` ses valeurs, et `sum(...)` calcule leur somme.

### Mélange de Monge : exemple de parcours et de découpage

Le notebook donne aussi un exercice sur une liste de longueur paire. Le résultat est formé des éléments d'indices impairs lus de droite à gauche, puis des éléments d'indices pairs lus de gauche à droite.

```python
def melange_monge(liste):
    if not isinstance(liste, list):
        raise TypeError("L'entrée doit être une liste")
    if len(liste) == 0 or len(liste) % 2 != 0:
        raise ValueError("La liste doit avoir une longueur paire et non nulle")

    return liste[-1:0:-2] + liste[0::2]


print(melange_monge([1, 2, 3, 4, 5, 6, 7, 8]))
# [8, 6, 4, 2, 1, 3, 5, 7]
```

Dans `note_1.py`, la fonction appelée `mel_monge` trie les valeurs au lieu d'effectuer ce mélange. Pour l'exercice du notebook, il faut appliquer la règle de réorganisation ci-dessus.

## 2. Démontrer la différence progressive

### Contexte

La dérivée est définie par une limite. En calcul numérique, on ne peut généralement pas prendre une limite exacte : on l'approche avec les valeurs de la fonction en des points séparés d'un pas `h`. La différence progressive n'utilise que `f(x)` et `f(x+h)`. Elle est donc utile lorsqu'on ne dispose pas du point situé avant `x`, par exemple à une extrémité de l'intervalle.

### Démonstration par Taylor

Supposons `f` suffisamment régulière autour de `x`. Le développement de Taylor en `x` donne :

$$
f(x+h)=f(x)+h f'(x)+\frac{h^2}{2}f''(x)+O(h^3).
$$

On soustrait `f(x)`, puis on divise par `h` :

$$
\frac{f(x+h)-f(x)}{h}
=f'(x)+\frac{h}{2}f''(x)+O(h^2).
$$

Ainsi,

$$
\boxed{f'(x)\approx\frac{f(x+h)-f(x)}{h}},
\qquad\text{erreur de troncature }O(h).
$$

Quand `h` diminue, le terme d'erreur principal diminue proportionnellement à `h` (tant que les erreurs d'arrondi ne dominent pas).

## 3. Démontrer la différence centrée

### Contexte

Si les valeurs de la fonction sont disponibles de part et d'autre de `x`, on peut utiliser les points symétriques `x-h` et `x+h`. La symétrie annule les termes pairs des deux développements de Taylor et donne une approximation plus précise que la différence progressive, pour un même pas `h`.

### Démonstration par Taylor

Développons la fonction autour de `x` dans les deux directions :

$$
\begin{aligned}
f(x+h)&=f(x)+h f'(x)+\frac{h^2}{2}f''(x)
       +\frac{h^3}{6}f'''(x)+\frac{h^4}{24}f^{(4)}(x)+O(h^5),\\
f(x-h)&=f(x)-h f'(x)+\frac{h^2}{2}f''(x)
       -\frac{h^3}{6}f'''(x)+\frac{h^4}{24}f^{(4)}(x)+O(h^5).
\end{aligned}
$$

On soustrait la deuxième égalité de la première. Les termes en `f(x)`, `f''(x)` et `f⁽⁴⁾(x)` s'annulent :

$$
f(x+h)-f(x-h)=2h f'(x)+\frac{h^3}{3}f'''(x)+O(h^5).
$$

Après division par `2h`, on obtient :

$$
\boxed{f'(x)\approx\frac{f(x+h)-f(x-h)}{2h}},
\qquad\text{erreur de troncature }O(h^2).
$$

La formule centrée est donc d'ordre deux : son erreur principale est proportionnelle à `h²`.

## 4. Démontrer une formule pour la dérivée seconde

On choisit la formule centrée à trois points. Elle n'utilise que `f(x-h)`, `f(x)` et `f(x+h)`.

Additionnons les deux développements de Taylor utilisés précédemment :

$$
f(x+h)+f(x-h)
=2f(x)+h^2 f''(x)+\frac{h^4}{12}f^{(4)}(x)+O(h^6).
$$

On isole `f''(x)` :

$$
\frac{f(x+h)-2f(x)+f(x-h)}{h^2}
=f''(x)+\frac{h^2}{12}f^{(4)}(x)+O(h^4).
$$

Par conséquent,

$$
\boxed{f''(x)\approx\frac{f(x+h)-2f(x)+f(x-h)}{h^2}},
\qquad\text{erreur de troncature }O(h^2).
$$

Cette formule est une approximation locale : on estime une dérivée à partir de valeurs de la fonction sur une grille régulière. Le formulaire de dérivées sur grille fournit aussi des variantes adaptées aux extrémités, où il manque un point d'un côté.

## 5. Exemple de question de code sur les dérivées numériques

L'énoncé du test ne donne pas la fonction ni la dérivée à programmer. Comme modèle, on reprend l'exercice de cours qui demande de calculer une dérivée première avec une erreur `O(h)`, puis de comparer le résultat à la dérivée exacte de `f(x)=sin(4x)`.

### Fonction de dérivation progressive sur une grille

La grille contient `N` points entre `a` et `b`, donc son pas vaut `h=(b-a)/(N-1)`. On utilise une différence vers l'avant, sauf au dernier point où l'on utilise la différence vers l'arrière. Les deux approximations ont une erreur `O(h)`.

```python
import numpy as np
import matplotlib.pyplot as plt


def derivee_progressive(f, a, b, N):
    """Approxime f' sur une grille régulière avec une erreur O(h)."""
    if isinstance(N, bool) or not isinstance(N, (int, np.integer)) or N < 2:
        raise ValueError("N doit être un entier supérieur ou égal à 2")

    x = np.linspace(a, b, N)
    y = np.array([f(xi) for xi in x], dtype=float)
    h = x[1] - x[0]

    derivee = np.empty_like(y)
    derivee[:-1] = (y[1:] - y[:-1]) / h
    derivee[-1] = (y[-1] - y[-2]) / h
    return x, derivee
```

### Application et graphique

Pour `f(x)=sin(4x)`, la dérivée exacte est `f'(x)=4 cos(4x)`.

```python
def f(x):
    return np.sin(4 * x)


def derivee_exacte(x):
    return 4 * np.cos(4 * x)


plt.figure(figsize=(9, 5))

for N in (10, 100, 1000):
    x, derivee_num = derivee_progressive(f, -np.pi, np.pi, N)
    plt.plot(x, derivee_num, label=f"Différence progressive, N={N}")
    erreur_max = np.max(np.abs(derivee_num - derivee_exacte(x)))
    print(f"N={N:4d} : erreur maximale = {erreur_max:.6e}")

x_fin = np.linspace(-np.pi, np.pi, 1000)
plt.plot(x_fin, derivee_exacte(x_fin), "k--", label="Dérivée exacte")
plt.xlabel("x")
plt.ylabel("f'(x)")
plt.title("Dérivée numérique de sin(4x)")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()
```

À commenter : quand `N` augmente, le pas `h` diminue et les approximations se rapprochent généralement de la dérivée exacte. La différence progressive a une erreur de troncature d'ordre `O(h)`.

### Variante à connaître : dérivée seconde avec une erreur O(h⁴)

Le fichier d'exercices du cours propose aussi une dérivée seconde d'ordre quatre. La formule centrée s'applique aux points intérieurs ; les deux premiers et les deux derniers points utilisent des formules décentrées du formulaire.

```python
def derivee_seconde_Oh4(f, a, b, N):
    """Approxime f'' sur une grille régulière avec une erreur O(h**4)."""
    if isinstance(N, bool) or not isinstance(N, (int, np.integer)) or N < 6:
        raise ValueError("N doit être un entier supérieur ou égal à 6")

    x = np.linspace(a, b, N)
    y = np.array([f(xi) for xi in x], dtype=float)
    h = x[1] - x[0]
    h2 = 12 * h**2
    d2 = np.empty_like(y)

    d2[0] = (45*y[0] - 154*y[1] + 214*y[2] - 156*y[3]
             + 61*y[4] - 10*y[5]) / h2
    d2[1] = (10*y[0] - 15*y[1] - 4*y[2] + 14*y[3]
             - 6*y[4] + y[5]) / h2

    for i in range(2, N - 2):
        d2[i] = (-y[i-2] + 16*y[i-1] - 30*y[i]
                 + 16*y[i+1] - y[i+2]) / h2

    d2[-2] = (y[-6] - 6*y[-5] + 14*y[-4] - 4*y[-3]
              - 15*y[-2] + 10*y[-1]) / h2
    d2[-1] = (-10*y[-6] + 61*y[-5] - 156*y[-4] + 214*y[-3]
              - 154*y[-2] + 45*y[-1]) / h2
    return x, d2
```

Pour `f(x)=sin(4x)`, on comparerait cette sortie à `f''(x)=-16 sin(4x)`. La structure reste la même : construire la grille, calculer `y`, appliquer la bonne formule à chaque position, puis tracer ou comparer à la dérivée exacte.

## Rappels rapides pour un exercice de code

1. Identifier le nombre de points `N` et calculer le pas `h` correctement. Pour `N` points inclus entre `a` et `b`, `h=(b-a)/(N-1)`.
2. Vérifier combien de valeurs la formule utilise et réserver les indices nécessaires aux extrémités.
3. Pour une dérivée seconde, ne pas oublier le dénominateur `h**2` ; pour une dérivée troisième, le dénominateur est `h**3`.
4. Tracer la dérivée numérique et, si elle est connue, la dérivée exacte sur le même graphique.
5. Une formule d'ordre `O(h**p)` réduit son erreur de troncature quand `h` diminue, mais un pas extrêmement petit peut amplifier les erreurs d'arrondi.

## Ressources locales utilisées

- `Projet Python M1.1/Documents/conteneur.ipynb` : notions et exercices sur les listes, dictionnaires et mélange de Monge.
- `Projet Python M1.1/Notes/note_1.py` : essais personnels pour plusieurs exercices de conteneurs.
- `Projet Python M1.1/Code/dérivée_numérique.ipynb` : grille, approximations de dérivées et graphiques.
- `Mathématiques M1.1/Documents/Formulaire_derivees_numeriques.pdf` et `Formulaire_derivees_premiere_seconde_pour_grille.pdf` : formules et ordres d'erreur.
- `Mathématiques M1.1/Documents/Exercices.pdf` : exercices du chapitre 5 utilisés pour l'exemple de code.

La question 5 du sujet indique de ne pas traiter l'exercice 4 du fichier d'exercices du chapitre 5. Cette fiche n'en donne pas la résolution.
