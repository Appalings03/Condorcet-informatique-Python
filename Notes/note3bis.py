# Equation différencielle
# Chapitre 8
# Intérer uniquement au EDO
# savoir passer d'un second degré au premier degré

import numpy as np
import matplotlib.pyplot as plt
import scipy.integrate as quad
import os

def main():
    print("""
Quel type d'équation différentielle voulez-vous résoudre ?
1) Équation à variables séparables (ordre 1) : y' = f(x)g(y)
2) Équation linéaire du premier ordre : y' + a(x)y = b(x)
3) Équation de Bernoulli (ordre 1) : y' + P(x)y = Q(x)y^n, n ≠ 0, 1
4) Équation exacte (ordre 1) : M(x,y)dx + N(x,y)dy = 0
    (condition d'exactitude : ∂M/∂y = ∂N/∂x)
5) Équation linéaire du second ordre à coefficients constants :
    ay'' + by' + cy = 0, a ≠ 0
6) Équation linéaire du second ordre avec second membre :
    ay'' + by' + cy = f(x), a ≠ 0
7) Équation différentielle d'ordre supérieur :
    y⁽ⁿ⁾ = F(x, y, y', …, y⁽ⁿ⁻¹⁾)
8) Système d'équations différentielles (EDO) : X' = F(t, X)
9) Équation aux dérivées partielles (EDP) :
    F(x₁, …, xₘ, u, ∂u/∂xᵢ, …) = 0
0) Quitter
""")
    while True:
        try:
            choix = int(input(""))
            types_equations = {
                1: "Équation à variables séparables (ordre 1)",
                2: "Équation linéaire du premier ordre",
                3: "Équation de Bernoulli (ordre 1)",
                4: "Équation exacte (ordre 1)",
                5: "Équation linéaire du second ordre à coefficients constants",
                6: "Équation linéaire du second ordre avec second membre",
                7: "Équation différentielle d'ordre supérieur",
                8: "Système d'équations différentielles (EDO)",
                9: "Équation aux dérivées partielles (EDP)",
            }
            if choix == 0:
                break
            elif choix in types_equations:
                print(types_equations[choix])
                data = value_input(choix)
                choix_algo(choix, data)
                break
            else:
                print("Choix non valable")
        except ValueError as e:
            print("\033[H\033[J", end="")
            print(e)

def value_input(c):
    """Demande les expressions et conditions initiales selon le type choisi."""
    donnees = {}

    def expression(message):
        return input(message).strip()

    def nombre(message):
        while True:
            try:
                return float(input(message))
            except ValueError:
                print("Veuillez entrer un nombre valide.")

    if c == 1:
        donnees["f(x)"] = expression("f(x) = ")
        donnees["g(y)"] = expression("g(y) = ")
        donnees["x0"] = nombre("x initial = ")
        donnees["y0"] = nombre("y initial = ")
    elif c == 2:
        donnees["a(x)"] = expression("a(x) = ")
        donnees["b(x)"] = expression("b(x) = ")
        donnees["x0"] = nombre("x initial = ")
        donnees["y0"] = nombre("y initial = ")
    elif c == 3:
        donnees["P(x)"] = expression("P(x) = ")
        donnees["Q(x)"] = expression("Q(x) = ")
        donnees["n"] = nombre("n = ")
        donnees["x0"] = nombre("x initial = ")
        donnees["y0"] = nombre("y initial = ")
    elif c == 4:
        donnees["M(x, y)"] = expression("M(x, y) = ")
        donnees["N(x, y)"] = expression("N(x, y) = ")
        donnees["x0"] = nombre("x initial = ")
        donnees["y0"] = nombre("y initial = ")
    elif c in (5, 6):
        donnees["a"] = nombre("a = ")
        donnees["b"] = nombre("b = ")
        donnees["c"] = nombre("c = ")
        if c == 6:
            donnees["f(x)"] = expression("f(x) = ")
        donnees["x0"] = nombre("x initial = ")
        donnees["y0"] = nombre("y(x0) = ")
        donnees["dy0"] = nombre("y'(x0) = ")
    elif c == 7:
        while True:
            try:
                ordre = int(input("Ordre de l'équation (au moins 1) = "))
                if ordre >= 1:
                    break
                print("L'ordre doit être au moins égal à 1.")
            except ValueError:
                print("Veuillez entrer un entier valide.")
        donnees["ordre"] = ordre
        donnees["F"] = expression("F(x, y, y', ...) = ")
        donnees["x0"] = nombre("x initial = ")
        donnees["conditions_initiales"] = [
            nombre(f"y^{i}(x0) = ") for i in range(ordre)
        ]
    elif c == 8:
        while True:
            try:
                dimension = int(input("Nombre d'équations dans le système = "))
                if dimension >= 1:
                    break
                print("La dimension doit être au moins égale à 1.")
            except ValueError:
                print("Veuillez entrer un entier valide.")
        donnees["dimension"] = dimension
        donnees["F(t, X)"] = expression("F(t, X) = ")
        donnees["t0"] = nombre("Temps initial = ")
        donnees["conditions_initiales"] = [
            nombre(f"X{i + 1}(t0) = ") for i in range(dimension)
        ]
    elif c == 9:
        print("La résolution des EDP n'est pas prise en charge par ce programme.")
        return None
    else:
        print("Choix non valable.")
        return None

    return donnees

def choix_algo():

    
    print("""
Quel type d'algo ritme voulez vous?
0) Quitter
1) Algorithme Solv_IVP
2) Algorithme 
 
    """)
    while True:
        try:
            choix = int(input(""))
            type_algo = {
                1: "Algorithme solve_ivp()",
                2:"",
                3:"",
                4:"",
            }
            if choix == 0:
                os.exit(0)
                break
            elif choix in type_algo:
                call_algo(choix)
                
            else:
                print("Choix non valable")
        except ValueError as e:
            print("\033[H\033[J", end="")
            print(e)

def call_algo(choix):
    
    ...


if __name__ == "__main__":
    main()