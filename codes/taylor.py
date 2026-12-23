# Désinflation sous une règle de taux
import numpy as np

def desinflation(phi, a=1, kappa=0.5, cible=2, r=2, pi0=10, n=60):
    t = np.arange(1, n + 1)
    ecart = (pi0 - cible) / (1 + kappa * a * phi) ** t
    return cible + ecart, r + cible + (1 + phi) * ecart, -a * phi * ecart

inflation, taux, activite = desinflation(0.5)
print(np.column_stack([inflation, taux, activite])[:4].round(2))
print([round(float(desinflation(p)[2].sum()), 2) for p in (0.5, 1, 2)])
