# Lib
import numpy as np
import scipy.integrate as scint

# Point Milieu
def pm(f, a, b, N):
    """Fonction d'intégration par la méthode du point milieu

    Args:
        f (function): function intégrable sur un intervalle [a, b]
        a (float): Borne inférieur de l'intervalle
        b (float): borne supérieur de l'intevralle
        N (int): nombre de valeurs sur l'intervalle [a, b]]

    Returns:
        float: approximation numérique de la valeur de l'intégrale
    """
    esti = 0.0
    
    if not callable(f):
        raise TypeError("La fonction doit etre intégrable")
    a, b = float(a), float(b)
    if not np.isfinite(a) or not np.isfinite(b):
        raise ValueError("Les bornes a et b doivent être finies")
    if isinstance(N, bool) or not isinstance(N, (int, np.integer)) or N < 1:
        raise ValueError("N doit être un entier strictement positif")
    if a == b:
        return esti
    
    h = (b - a) / N

    for i in range(N):
        x_milieu = a + (i + 0.5) * h
        valeur = float(f(x_milieu))
        if not np.isfinite(valeur):
            raise ValueError("La function doit renvoyer des valeurs finies")
        esti += valeur
    
    return h*esti


# Trapèze
def trap(f, a, b, N):
    """Fonction d'intégration par la méthode des trapèze

    Args:
        f (function): function intégrable sur un intervalle [a, b]
        a (float): borne inférieur de l'intervalle
        b (float): borne supérieur de l'inervalle
        N (int): nombre de valeurs sur l'intervalle [a, b]

    Returns:
        float: approximation numérique de la valeur de l'intégrale
    """
    esti = 0.0
    
    if not callable(f):
        raise TypeError("La fonction doit etre intégrable")
    a, b = float(a), float(b)
    if not np.isfinite(a) or not np.isfinite(b):
        raise ValueError("Les bornes a et b doivent être finies")
    if isinstance(N, bool) or not isinstance(N, (int, np.integer)) or N < 1:
        raise ValueError("N doit être un entier strictement positif")
    if a == b:
        return esti
    
    
    h = (b - a) / N

    for i in range(N + 1):
        x = a + i * h
        valeur = float(f(x))
        if not np.isfinite(valeur):
            raise ValueError("function doit renvoyer des valeurs finies")

        # Les extrémités ont un poids 1/2, les points intérieurs un poids 1
        poids = 0.5 if i == 0 or i == N else 1.0
        esti += poids * valeur

    return h * esti


# Simpson
def simpson(f, a, b, N):
    """Fonction d'intégration par la méthode de simpson 

    Args:
        f (function): fonction intégrable sur un intervalle [a, b]
        a (float): borne inférieur de l'intervalle
        b (float): borne supérieur de l'intervalle
        N (int): nombre de valeurs sur l'intervalle [a, b]

    Returns:
        float: approximation numérique de la valeur de l'intégrale
    """
    esti = 0.0

    if not callable(f):
        raise TypeError("La fonction doit etre intégrable")
    a, b = float(a), float(b)
    if not np.isfinite(a) or not np.isfinite(b):
        raise ValueError("Les bornes a et b doivent être finies")
    if isinstance(N, bool) or not isinstance(N, (int, np.integer)) or N < 2 or N % 2 != 0:
        raise ValueError("N doit être un entier pair supérieur ou égal à 2")
    if a == b:
        return esti
    
    h = (b - a) / N
   
    for i in range(N + 1):
        x = a + i * h
        valeur = float(f(x))
        if not np.isfinite(valeur):
            raise ValueError("La function doit renvoyer des valeurs finies")

        # Poids : 1 aux extrémités, 4 aux indices impairs, 2 aux indices pairs
        if i == 0 or i == N:
            poids = 1.0
        elif i % 2 == 1:
            poids = 4.0
        else:
            poids = 2.0
        esti += poids * valeur

    return h / 3 * esti 

if __name__ == "__main__":
    f = lambda x: np.exp(x) * np.cos(x)
    a, b = 0, np.pi / 2
    exacte = (np.exp(np.pi / 2) - 1) / 2   # ≈ 1.905239
    
    try:
        PM = pm(f, a, b, 1000)
        TRAP = trap(f, a, b, 1000)
        SIMP = simpson(f,a,b, 1000)
        QUAD = scint.quad(f,a,b)
        PM1 = pm(f, a, b, 20)
        TRAP1 = trap(f, a, b, 20)
        SIMP1 = simpson(f,a,b, 20)

        print(
            f"""
    METHODE         N=1000\t\t\tN=20
    Exacte:         {exacte}\t\t{exacte}
    Quad:           {QUAD[0]}\t\t{QUAD[0]}     
    Point Milieux:  {PM}\t\t{PM1}       
    Trapeze:        {TRAP}\t\t{TRAP1}    
    Simpson:        {SIMP}\t\t{SIMP1}    
            """)
    except ValueError as e:
        print(e)
