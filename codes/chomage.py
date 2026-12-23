# Le chômage comme niveau d'un bassin
import numpy as np

def flux(s, f, u0, n=24):
    u = [u0]
    for _ in range(n):
        u.append(u[-1] + s * (1 - u[-1]) - f * u[-1])
    return np.array(u)

print(round(0.02 / 0.20, 2), round(0.02 / 0.10, 2))    # taux d'équilibre
print((100 * flux(0.02, 0.08, 0.10)[:5]).round(2))     # mois 0 à 4
print(round(np.log(0.5) / np.log(1 - 0.10), 1))        # demi-vie, en mois
