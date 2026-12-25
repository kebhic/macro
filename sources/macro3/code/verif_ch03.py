"""Contrôle des nombres du chapitre 3 (sentier, idées, copie, pays, Algérie, exercices). Lancer : python3 verif_ch03.py"""
import csv, os
import numpy as np
from scipy.linalg import expm
l, e, H = np.log, np.exp, np.array; D = os.path.dirname(os.path.abspath(__file__))
def ok(a, b, d=.0051): assert np.allclose(a, b, atol=d), (a, b)
# sentier
ok([3 * .07, .21 * 400, .05 * 1200, l(10) / l(1.02), l(2**.5) / .02], [.21, 84, 60, 116, 17.3], .5); ok(400 / (1200**(1 / 3) * (400 / 3**.5)**(2 / 3)), 1); ok([2 / 3, 4 / 3], [.67, 1.33])
def suivre(s, T=1500, g=.02):
    K, E, Y = 1200., 400 / 3**.5, [400.]
    for _ in range(T): K = .95 * K + s * Y[-1]; E *= 1 + g; Y.append(K**(1 / 3) * E**(2 / 3))
    return H(Y)
a, b = suivre(.21), suivre(.42); ok(b[-1] / a[-1], 2**.5); ok(b[-1] / b[-2], 1.02, 1e-6); ok(a[116] / 400, 10, .1)
v = lambda t: 6 - 3 * e(-2 / 3 * .07 * t); ok(l(v(30) / 3) / l(2) / 2, .5 * l(2 - e(-.046667 * 30)) / l(2), 1e-3)
# idées
ok([(1000 + 1000) / 500, l(18) / 43, l(2) / 2, .067 / .35], [4, .067, .35, .19])
# copie
g, h = .02, .01; M = H([[g, 0], [h, -h]]); ok(np.sort(np.linalg.eigvals(M)), [-h, g]); ok([.1 * .02 / .9, h / (g + h), l(2) / .03], [.0022, 1 / 3, 23.1], .051)
for t, x, f, p in ((0, .1, 4000, 400), (10, .16, 4886, 784), (20, .21, 5967, 1225), (50, .28, 10873, 3058), (100, .32, 29556, 9509)):
    X = expm(M * t) @ H([4000, 400]); ok(X, [f, p], .9); ok(X[1] / X[0], x, .0051); ok(X[1] / X[0], 1 / 3 + (.1 - 1 / 3) * e(-.03 * t), 1e-9)
ok(37928 / 1596, 24, .5)
# pays
d = {r["code"]: [float(r[k]) for k in ("invest", "pib2019", "pib_travailleur")] for r in csv.DictReader(open(D + "/travailleurs_142_pays.csv"))}; assert len(d) == 142; F = d["FRA"]
def dec(c): s, y, w = d[c]; m = (s / F[0])**.5; return H([y / F[1], (y / w) / (F[1] / F[2]), m, w / F[2] / m])
for c, r in dict(USA=[1.29, 1.19, .98, 1.11], KOR=[.93, 1.28, 1.19, .61], TUR=[.54, .85, 1.07, .59], CHN=[.35, 1.27, 1.35, .21], DZA=[.28, .62, 1.23, .37], TUN=[.25, .74, 1.04, .32]).items(): ok(dec(c), r, .0052); ok(dec(c)[1:].prod(), dec(c)[0], 1e-9)
ok(l(dec("DZA")), [-1.26, -.48, .20, -.98]); ok([d["DZA"][1] / d["DZA"][2], F[1] / F[2], 59207 / 128928, .459 / 1.227, 53449 / 15199], [.257, .415, .459, .374, 3.52]); ok(59207 * F[1] / F[2], 24546, 2)
Z = H(list(d.values())); w = l(Z[:, 2]); m = l(Z[:, 0]) / 2; ok([np.cov(w, m)[0, 1] / w.var(ddof=1), np.cov(w, w - m)[0, 1] / w.var(ddof=1)], [.015, .985], .0006)
# exercices
ok([-.10 / (2 / 3), .24 / .08, 100 / 9, 1.5**.5, l(1.5**.5) / .015], [-.15, 3, 11.1, 1.22, 13.5], .051); ok([.21 / .08, (7 / 8)**.5, -l((7 / 8)**.5) / .01], [2.63, .935, 6.7], .03)
ok([100 * l(2) / 13, 5.3 / 1.5, 1 - 5.33 / 1.5], [5.3, 3.6, -2.6], .07); ok([.5 / 2.5, .5, 5 / 7, l(2) / .025, l(2) / .04, l(2) / .07], [.2, .5, .71, 27.7, 17.3, 9.9], .05); ok(.02 * .7 / .3, .047)
ok([l(.54 / .25), l(.85 / .74), l(1.07 / 1.04), l(.59 / .32), .61 / .77], [.77, .14, .03, .61, .79]); ok([e(-.0115 * 19), .37 / .8, .37 * .01 / .63], [.80, .46, .0059])
ok([l(2) / .03, .03 * .8 / .2, l(2) / .05, .6 - .4 * e(-1)], [23.1, .12, 13.9, .45], .04)
print("Chapitre 3 : tous les nombres sont confirmés.")
