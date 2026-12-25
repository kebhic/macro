"""Contrôle des nombres du chapitre 4 (budget, Euler, taux, durée, mur, Algérie, exercices). Lancer : python3 verif_ch04.py"""
import csv, os
import numpy as np
from scipy.optimize import minimize_scalar
l, e, H = np.log, np.exp, np.array; D = os.path.dirname(os.path.abspath(__file__)); B = 1 / 1.05
def ok(a, b, d=.051): assert np.allclose(a, b, atol=d), (a, b)
def plan(Y1, Y2, r, s=1, b=B): q = (b * (1 + r))**s; C = (Y1 + Y2 / (1 + r)) / (1 + q / (1 + r)); return H([C, q * C, Y1 - C])
def cherche(Y1, Y2, rp, re, s, b=B):   # deux taux, sans formule
    u = lambda c: l(c) if s == 1 else c**(1 - 1 / s) / (1 - 1 / s)
    f = lambda S: -(u(Y1 - S) + b * u(Y2 + (1 + (rp if S > 0 else re)) * S))
    return minimize_scalar(f, bounds=(-Y2 / (1 + re) + 1e-6, Y1 - 1e-6), method="bounded", options=dict(xatol=1e-9)).x
# budget, Euler
ok(42 * 1.05 / 2.05, 21.5); ok(20.5 * 1.05, 21.5); ok(plan(242, 200, .05), [221.5, 221.5, 20.5]); ok(plan(242, 200, .05, 1, .9)[:2], [227.6, 215.1]); ok([242 + 200 / 1.05, 1 + B], [432.5, 1.952])
M = H([[1, B, B**2], [-1, 1, 0], [0, -1, 1]]); W = 242 + 200 * B + 200 * B**2; ok(W, 613.9); ok(np.linalg.solve(M, [W, 0, 0]), 214.7); ok(1 + B + B * B, 2.859, .001)
# taux
for Y, th, a, L in (((300, 0), 1, 146.3, [143.7, 144.6, 146.3, 149.8]), ((300, 100), .51, 97.6, [96.4, 97.5, 99.8, 104.3]), ((100, 300), -.52, -97.6, [-94.2, -93.1, -90.9, -86.6])):
    p = plan(*Y, .05); ok(p[2], a); ok(1.05 * p[2] / p[1], th, .0051)
    for s, x in zip((.25, .5, 1, 2), L): ok(plan(*Y, .10, s)[2], x); ok(cherche(*Y, .10, .10, s), x)
    for s in (.25, .4, .7, 1.4, 3):    # le théorème, sur une petite hausse
        assert np.sign(plan(*Y, .0501, s)[2] - plan(*Y, .05, s)[2]) == np.sign(s - 1.05 * p[2] / p[1])
ok(plan(300, 100, .60)[:2], [185.7, 282.9]); ok([415, 415 / 1.05, 580, 580 / 1.6], [415, 395.2, 580, 362.5])
# durée
k = .05 / 1.05; ok([42 * k, 42 / 1.05**10], [2, 25.8]); ok([42 * k / (1 - B**n) for n in (2, 5, 10, 20, 40)], [21.5, 9.2, 5.2, 3.2, 2.3]); ok([100 * k / (1 - B**n) for n in (2, 5, 10, 20, 40)] + [100 * k], [51, 22, 12, 8, 6, 5], .5)
A = 42.
for t in range(23): ok(A, 63 - 21 * 1.05**t, 1e-9); A = 1.05 * (A - 3)
ok(l(3) / l(1.05), 22.5); ok([.05 / (1.05 - f) for f in (0, .5, .9, 1)], [.05, .09, .33, 1], .0051)
# mur
ok(plan(100, 120, .05), [109.8, 109.8, -9.8]); ok([1.02 / 1.05, 1.4 / 1.05, 120 / (1.02 / 1.05) - 100], [.97, 1.33, 23.5], .04)
for P in (0, 10, 23): ok(cherche(100 + P, 120, .02, .40, 1), 0, 1e-3)
assert cherche(130, 120, .02, .40, 1) > 1 and cherche(100, 140, .02, .40, 1) < -1
# Algérie
d = [{q: float(v) for q, v in r.items()} for r in csv.DictReader(open(D + "/algerie_consommation_2000_2025.csv"))]; assert len(d) == 26
c = H([1000 * r["consommation"] / r["population"] for r in d]); y = 100 * c / H([r["part_pib"] for r in d]); a = lambda n: n - 2000
for n, Y, C in ((2000, 2727, 1134), (2008, 4763, 1449), (2011, 5354, 1627), (2014, 5124, 1834), (2019, 4459, 1908), (2020, 3835, 1786), (2025, 4715, 1969)): ok([y[a(n)], c[a(n)]], [Y, C], .6)
ok([y[19] / y[11], c[19] / c[11]], [.83, 1.17], .0051); gc, gy = 100 * np.diff(l(c)), 100 * np.diff(l(y)); ok([gy.std(ddof=1), gc.std(ddof=1), np.polyfit(gy, gc, 1)[0]], [8, 2.3, .11], .05)
pr = H([1 + r["inflation"] / 100 for r in d]); tx = H([1 + r["taux_depot"] / 100 for r in d]); ok([pr[6:].prod(), 100 * tx[6:].prod(), 100 * (tx / pr)[6:].prod()], [2.56, 141.5, 55.3]); ok(100 * ((tx / pr)[6:] - 1).mean(), -2.9)
# exercices
p = plan(240, 110, .1, 1, .9); ok(p, [178.9, 177.2, 61.1], .06); ok([1.1 * p[2] / p[1], 110 + 1.1 * 61.05], [.38, 177.2]); q = plan(240, 110, .1, .3, .9); ok(1.1 * q[2] / q[1], .38, .0051); assert plan(240, 110, .11, .3, .9)[2] < q[2]
v = 1 / 1.03; ok([200 * 40 / 60, 200 * (1 - v**40) / (1 - v**60)], [133, 167], .4); ok([100 * (.02 / 1.02) / (1 - 1.02**-n) for n in (2, 20)], [50.5, 6.0])
z = 30 / 1.05**5; f = sum(1.05**j for j in range(1, 6)); ok([z, f, z * f, z * f * k, 30 - z], [23.5, 5.80, 136.4, 6.5, 6.5]); ok([(1.02 / 1.05)**.5, (1.4 / 1.05)**.5, 1 + (4 / 3)**.5 / 1.4], [.99, 1.155, 1.825], .005)
ok(plan(100, 120, .40, .5)[2], -1.8); ok(cherche(100, 120, .02, .40, .5), -1.8); ok(1 / 1.825, .55, .005); ok([1449 / .3043, 1520 / .3667, 4145 / 4762, 1520 / 1449], [4762, 4145, .87, 1.049], .4)
w = pr[20:].prod(); ok([w, 1.0175**6, 100 * 1.0175**6 / w, 100 * (w**(1 / 6) - 1)], [1.384, 1.110, 80.2, 5.6]); ok([50 * (l(1.01) - l(1.04)), e(10 * (l(1.01) - l(1.04)))], [-1.46, .75], .006)
n = 1 / 1.1; ok(plan(160, 55, .1, 1, n), [110, 110, 50]); ok(plan(181, 55, .1, 1, n)[0], 121); ok(plan(160, 55, .2, 1, n), [107.8, 117.6, 52.2]); ok(plan(55, 160, .1, 1, n)[0], 105); assert plan(76, 160, .1, 1, n)[0] > 76
ok([(52 + 2600) / 26, 260 / 26, 26 / 1.04, .04 / .14 * 14, .5 + .5 / 26], [102, 10, 25, 4, .52])
print("Chapitre 4 : tous les nombres sont confirmés.")
