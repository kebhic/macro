"""Contrôle des nombres du chapitre 8 (Friedman, retard, Brainard, Tinbergen, douche, Algérie, exercices). Lancer : python3 verif_ch08.py"""
import numpy as np
from scipy.stats import pearsonr
from scipy.optimize import minimize, minimize_scalar
A = np.array; S = np.linalg.solve
def ok(a, b, d=.0051): assert np.allclose(a, b, atol=d), (a, b)
ok(np.mean([6, 9, 8, 12, 4]), 7.8, 1e-9)
# politique qui a raison avec la probabilite p : enumeration des quatre cas
def reste(p): return sum(.5 * q * (x + s * -x)**2 for x in (40, -40) for q, s in ((p, 1), (1 - p, -1))) / 1600
ok([reste(.75), reste(.6), reste(.8), reste(.95), reste(2 / 3)], [1, 1.6, .8, .2, 4 / 3])
# retard : variance calculee par la matrice d'autocovariance, sans la formule du texte
def v(k, L, rho): c = lambda h: rho**h; w = A([1, -k]); return w @ A([[1, c(L)], [c(L), 1]]) @ w if L else (1 - k)**2
ok([v(1, L, .6) for L in range(4)], [0, .8, 1.28, 1.57]); best = [minimize_scalar(lambda k: v(k, L, .6), bounds=(0, 2), method='bounded') for L in range(4)]
ok([b.x for b in best], [1, .6, .36, .216], 1e-4); ok([b.fun for b in best], [0, .64, .87, .953]); ok(1 - v(.36, 2, .6), .13); ok(1 - v(.81, 2, .9), .66)
mal = lambda G, e=40, mu=2, sd=1: (e - mu * G)**2 + sd**2 * G**2
ok([mal(0), mal(16), mal(20), minimize_scalar(mal).x], [1600, 320, 400, 16], 1e-4); M = A([[2.5, -1250], [0, -500]]); ok(S(M, [20, 10]), [-2, -.02], 1e-9)
def douche(k, n=6, r=.6):
    x = [0, -40]
    for _ in range(n - 1): x.append(r * x[-1] - k * x[-2])
    return x[1:]
ok(douche(0), [-40, -24, -14.4, -8.6, -5.2, -3.1], .051); ok(douche(.5), [-40, -24, 5.6, 15.4, 6.4, -3.8], .051); ok(douche(1.2), [-40, -24, 33.6, 49, -10.9, -65.3], .051); ok(douche(.8, 5)[2:], [17.6, 29.8, 3.8], .051); assert min(-A(douche(.09, 60))) > 0
# Algerie
ok([14.5 - 10.4, 2626 / 1247, 1.05**3], [4.1, 2.106, 1.158]); ok([1966 + 1721 - 1027, 2660 + 328 - 2988], [2660, 0], 1e-9)
r, p = pearsonr([69.1, 97.1, 80.8, 78.7, 67.4], [7.7, 6.1, 8.6, 9.3, 10.5]); print("r =", round(r, 3), " p =", round(p, 3)); ok(r, -.75); ok(p, 1 / 7, .012)
# exercices
ok([np.log(2) / -np.log(.6), np.log(2) / -np.log(.9)], [1.36, 6.58]); ok([v(1, 1, .8), v(1, 2, .8), v(.8, 1, .8), v(.64, 2, .8)], [.4, .72, .36, .59]); ok([minimize_scalar(lambda G: mal(G, 30, 1.5, .5)).x, mal(18, 30, 1.5, .5), mal(20, 30, 1.5, .5)], [18, 90, 100], 1e-4)
ok(S(M, [10, 0]), [4, 0]); ok(S(M, [0, 15]), [-15, -.03]); d = minimize(lambda g: (40 - 2 * g.sum())**2 + (g**2).sum(), [1, 1]); ok(d.x, [8.89, 8.89]); ok(d.fun, 177.8, .05)
ok(sum(x - 60 for x in (97, 81, 79, 67, 55)) * .5, 39.5); ok([.25 * .64, .8**.5], [.16, .894])
ok([v(1, 1, .7), v(1, 2, .7), v(.7, 1, .7), v(.49, 2, .7), .49], [.6, 1.02, .51, .76, .49]); ok(minimize_scalar(lambda G: mal(G, 60, 2, .5)).x, 28.24); ok(S(A([[2, -800], [0, -400]]), [10, 8]), [-3, -.02])
print("Chapitre 8 : tous les nombres sont confirmés.")
