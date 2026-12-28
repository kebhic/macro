"""Refait les nombres du chapitre 2, « Incertitude et équation d'Euler »."""
import csv, os
import numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def ok(x, y, d=2):
    assert abs(round(float(x), d) - y) < 1e-9, (x, y)
def monde(b, th, g, p=(.5, .5)):
    g, p = np.array(g, float), np.array(p, float); m = b * g ** -th
    q = p @ (m * g); A = q / (1 - q); R = g * (1 + A) / A
    return m, 1 / (p @ m), A, R, p @ R
# le village
m, s, A, R, M = monde(.96, 1, (1.25, .8))
ok(m[0], .768, 3); ok(m[1], 1.2); ok(.5 * m[0] * 10, 3.84); ok(.5 * m[1] * 10, 6); ok(5 / s, 4.92)
ok(100 * (5 / 3.84 - 1), 30.2, 1); ok(100 * (s - 1), 1.6, 1); ok(100 * (5 / 6 - 1), -16.7, 1)
ok(1 - .984 * 5 / 3.84, -.281, 3); ok(.28125 / .984, .286, 3)
ok(A, 24); ok(R[0], 1.302, 3); ok(R[1], .833, 3); ok(M, 1.068, 3); ok(100 * (M - s), 5.1, 1)
ok(np.std([1.25, .8]) * 100, 22, 0)
# la borne et l'énigme
ok(6.18 / 16.67, .37); ok(.3707 / .0357, 10, 0)
ok(1 - (.5 * (1.2 ** -9 + .8 ** -9)) ** (-1 / 9), .14)
s2 = np.log(1 + (.0357 / 1.0183) ** 2); mu = np.log(1.0183) - s2 / 2; ok(s2, .00123, 5); ok(mu, .0175, 4)
for th, a, b in ((1, .1, 2.7), (2, .2, 4.4), (5, .6, 8.6), (10, 1.2, 13.2)):
    ok(100 * (np.exp(th * s2) - 1), a, 1); ok(100 * (np.exp(-np.log(.99) + th * mu - th ** 2 * s2 / 2) - 1), b, 1)
ok(np.log(1.0698 / 1.008) / s2, 48, 0); ok(mu / s2, 14, 0)
# la catastrophe
m, s, A, R, M = monde(.97, 4, (1.025, .65), (.98, .02)); ok(100 * (s - 1), 3.1, 1); ok(100 * (M - 1), 6.7, 1)
m, s, A, R, M = monde(.97, 4, (1.025,), (1,)); ok(100 * (s - 1), 13.8, 1); ok(100 * (M - 1), 13.8, 1)
# exercices
ok(100 * (12.5 / 10.68 - 1), 17, 0)
m, s, A, R, M = monde(.96, 1, (1.1, 1 / 1.1)); ok(100 * (s - 1), 3.7, 1); ok(100 * (M - 1), 4.6, 1); ok(100 * (M - s), .9, 1)
m, *_ = monde(.96, 2, (1.25, .8)); ok(5 * m[0], 3.07); ok(5 * m[1], 7.5); ok(5 * m.mean(), 5.29)
m, s, A, R, M = monde(.96, 1, (1.6, .8)); ok(5 * m[0], 3); ok(5 * m[1], 6); ok(100 * (s - 1), 11.1, 1); ok(100 * (M - 1), 25, 0)
# Algérie
D = {int(r["annee"]): {k: float(v) for k, v in r.items() if v} for r in csv.DictReader(open("algerie_or_livret_2000_2025.csv"))}
T = range(2006, 2025); P = lambda t: 1 + D[t]["prix"] / 100
c = {t: 100 * (D[t]["consommation"] / D[t]["population"] / (D[t-1]["consommation"] / D[t-1]["population"]) - 1) for t in T}
o = {t: 100 * (D[t]["or_dollars"] * D[t]["dollar"] / (D[t-1]["or_dollars"] * D[t-1]["dollar"]) / P(t) - 1) for t in T}
l = {t: 100 * ((1 + D[t]["depot"] / 100) / P(t) - 1) for t in T}
C, O, L = (np.array([z[t] for t in T]) for z in (c, o, l)); k = np.array([t != 2020 for t in T])
ok(C.mean(), 2, 1); ok(c[2020], -6.4, 1); ok(min(C), c[2020], 9) if False else None; assert min(C) == c[2020]
for z, a, b, r, y, cent in ((L, -3.1, 2.1, -.22, -.7, 55), (O, 8.2, 13.5, -.28, 31.9, 389)):
    ok(z.mean(), a, 1); ok(z.std(ddof=1), b, 1); ok(np.corrcoef(z, C)[0, 1], r); ok(z[~k][0], y, 1); ok(100 * np.prod(1 + z / 100), cent, 0)
ok(np.cov(O, C)[0, 1], -9.9, 1); ok(np.cov(L, C)[0, 1], -1.2, 1); ok((O - L).mean(), 11.3, 1); ok(np.corrcoef(O[k], C[k])[0, 1], .10)
moy = lambda a, b: np.mean([o[t] for t in range(a, b + 1)])
ok(moy(2006, 2012), 16.5, 1); ok(moy(2013, 2019), 0, 0); ok(moy(2020, 2024), 8, 1); ok(o[2024], 17, 0)
e = [100 * (D[t]["euro_rue"] / D[t-1]["euro_rue"] / P(t) - 1) for t in range(2018, 2025)]
ok(np.mean(e), -1.5, 1); ok(e[2], -1.9, 1); ok(e[5], -4, 0); ok(e[6], 10, 0); ok(np.mean([l[t] for t in range(2018, 2025)]), -3.5, 1)
print("Chapitre 2 : tous les nombres sont confirmés.")
