# Le modèle de Solow, alpha = 1/3
import numpy as np

def stationnaire(s, usure=0.06, alpha=1/3):
    k = (s / usure) ** (1 / (1 - alpha))
    return np.array([k, k**alpha, (1 - s) * k**alpha])   # k, y, c

print(stationnaire(0.24).round(3))
print(stationnaire(1/3).round(3))
k = [1.0]
for _ in range(3):
    k.append(k[-1] + 0.24 * k[-1] ** (1/3) - 0.06 * k[-1])
print(np.round(k, 4))
print(round(np.log(2) / ((1 - 1/3) * 0.06), 1))   # demi-vie de l'écart, en années
