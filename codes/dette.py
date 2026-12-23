# Dette publique en % du PIB
import numpy as np

def dette(r, g, s, d0=60, n=20):
    d = [d0]
    for _ in range(n):
        d.append((1 + r) / (1 + g) * d[-1] - s)
    return np.array(d)

def stable(r, g, d0=60):
    return (r - g) / (1 + g) * d0

print(round(stable(0.05, 0.03), 3))                  # excédent qui stabilise
print(dette(0.05, 0.03, 0)[[1, 10, 20]].round(2))    # sans effort
print(dette(0.02, 0.04, 0)[[1, 10, 20]].round(2))    # croissance > taux
