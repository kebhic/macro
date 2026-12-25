"""Contrôle des nombres du chapitre 5 (budget de l'État, équivalence, dépense, mur, nouveaux, lissage, Algérie, exercices). Lancer : python3 verif_ch05.py"""
import csv, os
import numpy as np
from scipy.optimize import minimize_scalar
l, H = np.log, np.array; D = os.path.dirname(os.path.abspath(__file__)); k = .05 / 1.05
def ok(a, b, d=.051): assert np.allclose(a, b, atol=d), (a, b)
def plan(Y1, Y2, r): W = Y1 + Y2 / (1 + r); C = W / (1 + 1 / (1 + r)); return H([W, C, Y1 - C])
def mur(Y1, Y2, r, x):                  # sans formule
    R = 1 + r; f = lambda C: -(l(C) + l(Y2 - R * x + R * (Y1 + x - C)) / R)
    return minimize_scalar(f, bounds=(1, Y1 + x), method="bounded", options=dict(xatol=1e-9)).x
# registre, équivalence
ok([42 * 1.05, 42 * 1.05**2, 58 + 100 / 1.05 + 146.305 / 1.1025, 100 + 100 / 1.05 + 100 / 1.1025], [44.1, 46.3, 285.9, 285.9]); ok([100 / 1.05, 100 / 1.1025], [95.2, 90.7])
ok(plan(200, 200, .05), [390.5, 200, 0]); ok(plan(242, 155.9, .05), [390.5, 200, 42]); ok([(21 - 1) * 1.05, sum(1.05**-t for t in range(1, 2000))], [21, 20])
g = np.random.default_rng(1); q = 1.05**-np.arange(60.)
for _ in range(20):
    T = 100 + g.normal(0, 30, 60); T[-1] += (100 * q.sum() - (T * q).sum()) / q[-1]; ok(((300 - T) * q).sum() / q.sum(), 200, 1e-8)
# dépense, mur
ok([42 * k, 42 - 42 * k, 42 / 1.05], [2, 40, 40]); ok(plan(100, 120, .05)[1], 109.8); ok([mur(100, 120, .05, x) for x in (0, 5, 42)], [100, 105, 109.8]); ok(142 - 109.8, 32.2)
# nouveaux, matrice, lissage
ok([1.015**-20, 42 * (1 - 1.015**-20), 42 * (1 - 1.015**-20) * k], [.742, 10.8, .5]); ok(1.015**-20, .742, .0006)
M = lambda a: H([[a, -(1 - a) * k], [1 - a, (1 - a) * k], [-1, -1], [-a, -1 + (1 - a) * k]]); ok(M(.5) * 42, [[21, -1], [21, 1], [-42, -42], [-21, -41]]); ok(M(.3)[3], M(.3)[1] + M(.3)[2], 1e-12); ok(M(.3)[0] + M(.3)[1], [1, 0], 1e-12)
q = 1.05**-np.arange(3000.); T = np.full(3000, 100.); T[0] = 142; ok(((T - 102) * q).sum(), 0, 1e-6); ok(.005 * ((T**2 - 102**2) * q).sum(), 8.4); ok(40**2 + 4 * 20, 1680)
# Algérie
d = [{c: float(v) for c, v in r.items()} for r in csv.DictReader(open(D + "/algerie_soldes_2000_2025.csv"))]; assert len(d) == 26
b, a, de = (H([r[c] for r in d]) for c in ("solde_public", "solde_courant", "dette_publique")); p = a - b; i = lambda n: n - 2000
for n, x, y, z, w in ((2000, 8.9, 6.5, 15.4, 53), (2006, 12.9, 10.6, 23.5, 23), (2009, -6.5, 6.8, .3, 9), (2014, -7.1, 3.2, -3.9, 7), (2016, -11.8, -2.8, -14.6, 18), (2020, -10.5, -.8, -11.3, 46), (2023, -5.5, 8.1, 2.6, 48), (2024, -14, 12.9, -1.1, 48), (2025, -10.5, 1.6, -8.9, 52)): ok([b[i(n)], p[i(n)], a[i(n)]], [x, y, z], 1e-6); ok(de[i(n)], w, .51)
v = lambda s, m, n: s[i(n)] - s[i(m)]; ok([v(b, 2014, 2016), v(p, 2014, 2016), v(b, 2023, 2024), v(p, 2023, 2024), 4.8 / 8.5], [-4.7, -6, -8.5, 4.8, .56], .011); ok([v(b, 2006, 2009), v(p, 2006, 2009), v(a, 2006, 2009), v(b, 2024, 2025), v(p, 2024, 2025), v(a, 2024, 2025)], [-19.4, -3.8, -23.2, 3.5, -11.3, -7.8], 1e-6)
x, y = np.diff(b), np.diff(p); X = np.c_[np.ones(25), x]; c = np.linalg.lstsq(X, y, rcond=None)[0]; e = y - X @ c; ok([c[1], (e @ e / 23 * np.linalg.inv(X.T @ X)[1, 1])**.5], [-.09, .17], .0051)
# exercices
ok([25 * 1.04, 125 + 176 / 1.04, 150 + 150 / 1.04], [26, 294.2, 294.2]); ok(plan(250, 210, .04), [451.9, 230.4, 19.6]); ok(plan(275, 184, .04), [451.9, 230.4, 44.6])
ok(plan(80, 126, .05)[:2], [200, 102.4]); ok([mur(80, 126, .05, 10), mur(80, 126, .05, 30)], [90, 102.4]); ok(l(3) / l(1.05), 22.5); ok([78 / 26, 78 - 3], [3, 75]); ok([1.02**-30, 100 * (1 - 1.02**-30), 100 * (1 - 1.02**-30) / 21], [.552, 44.8, 2.1]); ok([100 - 63 / 21, 97 + 63 - 100], [97, 60]); ok(-k, -.048, .0005)
ok(plan(160, 55, .1), [210, 110, 50]); ok(plan(181, 31.9, .1), [210, 110, 71]); ok(plan(55, 160, .1)[1], 105); ok([mur(55, 160, .1, t) for t in (0, 21, 60)], [55, 76, 105]); ok([52 + 2600, 2652 / 26, 1.01**-25, 52 * (1 - 1.01**-25), 52 * (1 - 1.01**-25) / 26], [2652, 102, .78, 11.45, .44])
print("Chapitre 5 : tous les nombres sont confirmés.")
