# Le circuit : une relance de 20
import numpy as np

def revenu(G, I=40, t=0.25, c=0.8, C0=20):
    return (C0 + I + G) / (1 - c * (1 - t))

Y = np.array([revenu(100), revenu(120)])
print(Y.round(2))
vagues = 20 * 0.6 ** np.arange(6)      # les six premiers tours de dépense
print(np.cumsum(vagues).round(2))
print((0.25 * Y - [100, 120]).round(2))  # impôts moins dépenses publiques
