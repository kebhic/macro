"""Contrôle des nombres du chapitre 6 (course, règle, limite, peur, Algérie, exercices). Lancer : python3 verif_ch06.py"""
import csv, os
import numpy as np
l, H = np.log, np.array; D = os.path.dirname(os.path.abspath(__file__))
def ok(a, b, d=.051): assert np.allclose(a, b, atol=d), (a, b)
def suite(d, q, s, T):
    for t in range(T): d = q * d - s(d)
    return d
# course et attente
q = 1.071 / 1.05; ok(q, 1.02, 1e-9)
for T, a, b in ((0, 60, 3.2), (10, 95, 3.9), (20, 138, 4.8)): x = suite(60, q, lambda d: -2, T); ok(x, a, .3); ok(x, q**T * 160 - 100, 1e-6); ok(.02 * x + 2, b); ok(.02 * x, b - 2, .051)
# règle
for a, z in ((.06, 50), (.05, 66.7), (.03, 200)): ok(suite(60, q, lambda d: a * d - 2, 4000), z)
assert suite(60, q, lambda d: .01 * d - 2, 1500) > 1e6
for e, v in ((.5, [.533, .957]), (.1, [.958, .958])): M = H([[1.02 - e * .06, -(1 - e)], [e * .06, 1 - e]]); ok(np.sort(abs(np.linalg.eigvals(M))), v, .0006); ok([np.trace(M), np.linalg.det(M)], [1.49, .51] if e == .5 else [1.914, .918], 1e-9)
ok(1.914**2 - 4 * .918, -.009, .0006)
# limite
t = np.linspace(0, 1, 100001); ok([(t * (1 - t)).max(), t[(t * (1 - t)).argmax()]], [.25, .5], 1e-4); ok([3 / .02, 3 / .01, 3 / .04, 5 / .06], [150, 300, 75, 83.3])
s = lambda d: min(.06 * d - 2, 3); ok(suite(149, q, s, 3000), 50); assert suite(151, q, s, 3000) > 1e6; ok(2 - .04 * 83.333, -1.333, .001); ok(.02 * 200 - 3, 1)
# peur
def av(b, M, i, th, m=1): return b * (1 + i) <= M, b * (1 + i) * (1 - m + m / th) > M
ok([84 / 1.05, .8 * 80, 70 * 1.05, 1.05 / .8 - 1, 73.5 / .8], [80, 64, 73.5, .3125, 91.9]); assert [av(b, 84, .05, .8) for b in (60, 64, 70, 80, 85)] == [(True, False), (True, False), (True, True), (True, True), (False, True)]
# Algérie
R = list(csv.DictReader(open(D + "/algerie_dette_1999_2025.csv"))); an = H([int(r["annee"]) for r in R]); Y = H([float(r["pib"]) for r in R]); d = H([float(r["dette"]) for r in R]); b = H([float(r["solde_public"] or "nan") for r in R])
g = Y[1:] / Y[:-1] - 1; cr = -g / (1 + g) * d[:-1]; de = -b[1:]; re = np.diff(d) - cr - de; a1 = an[1:]
for u, w, z in ((2000, 2008, [53.4, -32.8, -53.7, 40.7, 7.6]), (2008, 2014, [7.6, -4.1, 20.8, -17.4, 6.9]), (2014, 2025, [6.9, -26.6, 97.7, -25.9, 52.1])): k = (a1 > u) & (a1 <= w); ok([d[an == u][0], cr[k].sum(), de[k].sum(), re[k].sum(), d[an == w][0]], z); ok(d[an == u][0] + cr[k].sum() + de[k].sum() + re[k].sum(), d[an == w][0], 1e-9)
f = lambda y: H([100 * g[a1 == y][0], cr[a1 == y][0], re[a1 == y][0]]); ok(f(2022), [27.3, -11.8, 1.8]); ok(f(2016), [4.8, -.35, -1.0]); ok([d[an == 2015][0] - d[an == 2014][0], b[an == 2015][0], b[an == 2018][0]], [.8, -13.9, -6.2])
def route(i, gm, p, x=52.1):
    o = [x]
    for v in p: o.append((1 + i) / (1 + gm) * o[-1] + v)
    return H(o)
P = [max(9.2 - 1.5 * n, 0) for n in range(1, 11)]
for r, z in ((route(.025, .055, [9.2] * 10), [59.8, 74.6, 88.6, 120.1]), (route(.025, .055, P), [58.3, 65.8, 66.9, 58.1]), (route(.05, .03, [9.2] * 10), [62.3, 83.3, 105.2, 163.6])): ok(r[[1, 3, 5, 10]], z)
ok([100 * (1.025 / 1.055 - 1), 100 * (1.05 / 1.03 - 1)], [-2.84, 1.94], .01)
# exercices
ok(l(2) / -l(.96), 17, .1); ok([5 / 1.03, 80 * .05 / 1.03, 2 / 1.05, 80 * .02 / 1.05], [4.85, 3.9, 1.9, 1.5]); ok([1.02**15, 1.02**15 * 4.6, 1.02**15 * 230 - 150], [1.346, 6.2, 159.6]); ok([1 / 1.6, 1 / 3.2, 3.25 / .025, 4.25 / .025], [.625, .3125, 130, 170])
ok([63 / 1.05, 45, 1.05 / .75, 50 * 1.4, 58 * 1.05, 65 * 1.05], [60, 45, 1.4, 70, 60.9, 68.25]); ok([52.1 * .03 / 1.055, 9.2 - 52.1 * .03 / 1.055, 52.1 * .02 / 1.03, 9.2 + 52.1 * .02 / 1.03], [1.5, 7.7, 1.0, 10.2]); ok([l(5 / 3.2) / l(1.02), l(5 / 4.4) / l(1.04)], [22.5, 3.3])
p = np.linspace(0, 1, 100001); ok([(p * (.2 - .2 * p)).max(), p[(p * (.2 - .2 * p)).argmax()]], [.05, .5], 1e-4); ok([(1.12 + .89) / 2, 1.12 * .89], [1.005, .9968], 1e-9)
ok([103, 1 / .02, l(2) / -l(.98), 125, l(3.5 / 3) / l(1.02)], [suite(100, 1.02, lambda d: -1, 1), 50, 34.3, 125, 7.8]); ok([72.8, 91, .8 * 91, 78 / 1.04, 72.8 * 1.0625], [70 * 1.04, 70 * 1.3, 72.8, 75, 77.35]); assert av(70, 78, .04, .8) == (True, True) and av(70, 78, .04, .8, .25) == (True, False)
print("Chapitre 6 : tous les nombres sont confirmés.")
