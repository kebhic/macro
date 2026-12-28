"""Refait les nombres du chapitre 1, « Ramsey-Cass-Koopmans »."""
import csv, os
import numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def ok(x, y, d=2):
    assert abs(round(x, d) - y) < 1e-9, (x, y)
f = lambda k: 2 * k ** .5
# prix, repos, règle d'or
for k, w, r in ((25, 5, 14), (100, 10, 4), (64, 8, 6.5)):
    ok(f(k) - k * k ** -.5, w); ok(100 * (k ** -.5 - .06), r)
ok(f(100) - 6, 14); ok((1 / .06) ** 2, 278, 0); ok(f((1 / .06) ** 2) - .06 * (1 / .06) ** 2, 16.7, 1)
# le bon départ, par dichotomie (point milieu, pas 0,01 an)
def pas(k, c, th, h=.01):
    a, b = f(k) - .06 * k - c, c * (k ** -.5 - .1) / th
    k2, c2 = k + h / 2 * a, c + h / 2 * b
    return k + h * (f(k2) - .06 * k2 - c2), c + h * c2 * (k2 ** -.5 - .1) / th
def depart(k0, th):
    bas, haut = 0, f(k0)
    for _ in range(60):
        m = (bas + haut) / 2; k, c = k0, m
        for _ in range(40000):
            if f(k) - .06 * k < c: haut = m; break
            if k > 100: bas = m; break
            k, c = pas(k, c, th)
        else: break
    return m
def chemin(k, c, th, ans):
    o = [(k, c)]
    for _ in range(ans * 100):
        k, c = pas(k, c, th); o.append((k, c))
        if k < 1.5: break
    return o
D = {1: 5.03, 10 / 3: 7.0}
for th, k_, w_ in ((1, (25, 56, 76, 87, 96), (5, 7.5, 8.7, 9.3, 9.8)), (10 / 3, (25, 40, 53, 63, 79), (5, 6.3, 7.3, 8.0, 8.9))):
    c0 = depart(25, th); ok(c0, D[th]); o = chemin(25, c0, th, 50)
    for t, a, b in zip((0, 10, 20, 30, 50), k_, w_): ok(o[100 * t][0], a, 0); ok(o[100 * t][0] ** .5, b, 1)
ok(depart(64, 10 / 3), 11.2)
o = chemin(25, 6.2, 1, 60); ok(len(o) / 100, 11, 0); ok(max(x[0] for x in o), 31, 0)
o = chemin(25, 4.2, 1, 45); ok(o[-1][0], 447, 0); ok(o[-1][1], 2.4, 1)
# vitesse
for th, m, d in ((1, .066, 10.5), (10 / 3, .03, 23.1)):
    mu = ((.0016 + 4 * .007 / th) ** .5 - .04) / 2; ok(mu, m, 3); ok(np.log(2) / mu, d, 1)
# impôt
def repos(tau, rho=.04, us=.06):
    r = rho / (1 - tau); k = (1 / (r + us)) ** 2; return k, k ** .5, (r - rho) * k
k, w, T = repos(1 / 3); ok(k, 69.4, 1); ok(w, 8.33); ok(T, 1.39); ok(w + T, 9.72)
k, w, T = repos(.5); ok(k, 51, 0); ok(w + T, 9.18)
k, w, T = repos(.5, .05, .05); ok(k, 44.4, 1); ok(w, 6.67); ok(T, 2.22); ok(w + T, 8.89)
k, y = 100., []
for i in range(30001):
    r = k ** -.5 - .06; y.append(k ** .5 + r * k / 3); k += .01 * k * (2 / 3 * r - .04)
ok(y[0], 11.33); ok(y[1000], 10.8, 1); ok(y[3000], 10.2, 1)
ok(next(i for i, v in enumerate(y) if v < 10) / 100, 45, 0)
g = sum(.04 * np.exp(-.0004 * i) * np.log(v / 10) for i, v in enumerate(y)) / 100
ok(100 * (np.exp(g) - 1), 5, 0)
# Algérie
lire = lambda n: {int(r["annee"]): {a: float(v) for a, v in r.items() if v} for r in csv.DictReader(open(n))}
P, F = lire("algerie_pib_investissement_1974_2019.csv"), lire("algerie_consommation_2000_2025.csv")
def machine(al, d):
    K, r, x = 3 * P[1974]["pib"], {}, {}
    for t in range(1974, 2020):
        x[t] = K / P[t]["pib"]; r[t] = 100 * (al / x[t] - d); K = (1 - d) * K + P[t]["investissement"]
    return r, x
L = {t: 100 * ((1 + x["taux_depot"] / 100) / (1 + x["inflation"] / 100) - 1) for t, x in F.items()}
m, x = machine(.4, .05); ok(x[2019], 4.45)
for t, a, b in ((2005, 7.3, .6), (2008, 7.1, -3), (2012, 6.1, -6.6), (2016, 5.1, -4.4), (2019, 4, -.2)): ok(m[t], a, 1); ok(L[t], b, 1)
ok(L[2022], -6.9, 1); ok(L[2023], -6.9, 1)
moy = lambda r: np.mean([r[t] for t in range(2005, 2020)])
ok(moy(m), 6, 1); ok(moy(L), -2.4, 1)
N = [moy(machine(a, d)[0]) for a in (1 / 3, .4, .5) for d in (.04, .05, .06)]; ok(min(N), 4.1, 1); ok(max(N), 9.4, 1)
h = lambda t: 1000 * F[t]["consommation"] / F[t]["population"]
ok(h(2005), 1309, 0); ok(h(2019), 1908, 0); ok(100 * ((h(2019) / h(2005)) ** (1 / 14) - 1), 2.7, 1)
ok(100 * np.prod([1 + L[t] / 100 for t in range(2005, 2026)]), 56, 0)
assert all(F[t]["inflation"] > 1.75 for t in range(2006, 2025))
print("Chapitre 1 : tous les nombres sont confirmés.")
