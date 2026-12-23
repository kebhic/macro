# Ramsey : trouver la consommation de départ par dichotomie
import numpy as np
rho, delta, theta = 0.04, 0.06, 1
k_et = (0.5 / (rho + delta)) ** 2
c_et = np.sqrt(k_et) - delta * k_et
print(round(k_et, 3), round(c_et, 3))
J = np.array([[rho, -1], [c_et * (-0.25 * k_et**-1.5) / theta, 0]])
print(np.linalg.eigvals(J).round(4))         # un signe de chaque : point selle

def issue(c0, k0=9, h=0.02):                 # 1 : k s'épuise, -1 : c recule
    k, x = k0, c0
    while True:
        dk = np.sqrt(k) - x - delta * k
        dc = x * (0.5 / np.sqrt(k) - delta - rho) / theta
        if dk < 0: return 1
        if dc < 0: return -1
        k, x = k + h * dk, x + h * dc

bas, haut = 0.1, 2.4
for _ in range(40):
    m = (bas + haut) / 2
    if issue(m) > 0: haut = m
    else: bas = m
print(round(m, 3))
