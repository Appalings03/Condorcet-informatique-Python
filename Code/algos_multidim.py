        # -*- coding: utf-8 -*-
import numpy as np

def point_fixe_multidim(phi,first_guess,eps,compteur_max):
    """
    	Recherche d'un point fixe de la fonction phi à partir d'un first_guess
        Precision: eps
        Compteur_max: nombre max d'itérations. Renvoie un avertissement si pas de convergence avec ce nombre d'itérations max.
        Outputs: x = point fixe de phi, et compteur = nombre d'itérations            
    """
    compteur=0
    err=3*eps
    x=first_guess
    while err>eps:
        compteur+=1
        y=phi(x)
        err=np.linalg.norm(x-y)
        x=y
        if compteur>=compteur_max:
            print("Trop d'itérations => STOP")
            break
    return x,compteur
