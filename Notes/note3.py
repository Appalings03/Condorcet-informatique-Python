from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import scipy.interpolate as scint


# Le fichier photovoltaic.dat se trouve dans le dossier "Documents",
# à côté du dossier "Notes" qui contient ce script.
fichier = Path(__file__).resolve().parents[1] / "Documents" / "photovoltaic.dat"

x = []  # Intensité I, en mA
y = []  # Tension V, en mV

with fichier.open("r", encoding="utf-8") as data:
    next(data)  # Ignore l'en-tête : I(mA) V(mV)

    for numero_ligne, ligne in enumerate(data, start=2):
        ligne = ligne.strip()
        if not ligne or ligne.startswith("#"):
            continue

        colonnes = ligne.split()
        if len(colonnes) < 2:
            raise ValueError(f"Ligne {numero_ligne} incorrecte : {ligne!r}")

        # Le fichier utilise la virgule comme séparateur décimal.
        x.append(float(colonnes[0].replace(",", ".")))
        y.append(float(colonnes[1].replace(",", ".")))
    
    data.close()

x = np.asarray(x)
y = np.asarray(y)

if len(x) < 4:
    raise ValueError("Il faut au moins quatre points pour une interpolation cubique.")

# interp1d attend des abscisses croissantes.
ordre = np.argsort(x)
x = x[ordre]
y = y[ordre]

x_interp = np.linspace(x.min(), x.max(), 1000)
f = scint.interp1d(x, y, kind="cubic")

plt.plot(x, y, "o", label="Mesures")
plt.plot(x_interp, f(x_interp), "r-", label="Interpolation spline cubique")
plt.xlabel("Intensité I (mA)")
plt.ylabel("Tension V (mV)")
plt.title("Caractéristique courant-tension photovoltaïque")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()
