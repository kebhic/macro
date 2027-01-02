"""Refait les nombres du chapitre 5, « Le modèle à trois équations » (quelques secondes)."""
import csv, datetime as dt, os
import numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def ok(x, y, d=2):
    assert abs(round(float(x), d) - y) < 1e-9, (x, y)
b, k, s = .99, .1, 1
def TD(f, k=k): return 1 + 1 / b + s * k / b, (1 + s * k * f) / b
def racines(f, k=k): return np.sort(np.abs(np.roots([1, -TD(f, k)[0], TD(f, k)[1]])))
for f in (.5, .9, 1.5, 3):
    A = np.array([[1 / b, -k / b], [s * (f - 1 / b), 1 + s * k / b]]); assert np.allclose(np.sort(np.abs(np.linalg.eigvals(A))), racines(f))
T, D = TD(.5); ok(T, 2.111, 3); ok(D, 1.061, 3); ok(T * T, 4.457, 3); ok(4 * D, 4.242, 3)
ok(racines(.5)[0], .824, 3); ok(racines(.5)[1], 1.287, 3); ok(TD(1.5)[1], 1.162, 3); ok(4 * TD(1.5)[1], 4.646, 3); ok(racines(1.5)[0], 1.08)
ok((1 - b * racines(.5)[0]) / k, 1.84); ok(racines(.9)[0], .941, 3); ok(racines(.9)[1], 1.170, 3)
ok(np.log(.5) / np.log(.941), 11.4, 1); ok(np.log(.5) / np.log(.824), 3.6, 1)
# le coup, par la formule et pas à pas
def coup(f, r=.5, k=k):
    D = (1 - b * r) * (1 - r) + s * k * (f - r); return D, -(1 - b * r) / D, -k / D, -f * k / D
def pas(f, r=.5, k=k, n=300):
    x = p = 0
    for t in range(n, 0, -1):
        u = -r ** (t - 1) if r > 0 else -float(t == 1); x0 = (x - s * (f * b * p - p - u)) / (1 + s * f * k); p = b * p + k * x0; x = x0
    return x, p, f * p
for f, r, kk, v in ((1.5, .5, .1, (.3525, -1.43, -.28, -.43)), (3, .5, .1, (.5025, -1.0, -.20, -.60)), (2, .5, .1, (.4025, -1.25, -.25, -.50)), (1.5, 0, .1, (1.15, -.87, -.09, -.13)), (2, .5, .2, (.5525, -.91, -.36, -.72))):
    c = coup(f, r, kk); ok(c[0], v[0], 4)
    for a, z in zip(c[1:], v[1:]): ok(a, z)
    assert np.allclose(c[1:], pas(f, r, kk))
ok(1 + coup(1.5)[3], .57)
for f, p, x in ((1.5, .87, -1.30), (5, .67, -3.33), (2, .83, -1.67)): ok(1 / (1 + k * f), p); ok(-f / (1 + k * f), x)
# le gel
def gel(x, p, n, k=k):
    X = []; P = []
    for _ in range(n): x = x + p - 1; p = b * p + k * x; X.append(x); P.append(p)
    return X, P
X, P = gel(0, 0, 4)
for a, z in zip(X, (-1, -2.10, -3.41, -5.06)): ok(a, z)
for a, z in zip(P, (-.10, -.31, -.65, -1.15)): ok(a, z)
for a, z in zip(gel(1, .1, 4)[0], (.10, -.79, -1.76, -2.91)): ok(a, z)
X, P = gel(0, 0, 3, .2); ok(X[1], -2.2); ok(P[1], -.64); ok(X[2], -3.84)
# le sujet A
T, D = TD(.8, .2); ok(T, 2.212, 3); ok(D, 1.172, 3); ok(racines(.8, .2)[0], .879, 3); ok(racines(.8, .2)[1], 1.333, 3); ok(np.log(.5) / np.log(.879), 5.4, 1)
# l'Algérie
Q = [(dt.date.fromisoformat(r["date"]), float(r["taux"])) for r in csv.DictReader(open("algerie_taux_dates.csv"))]
def moyenne(a):
    j = [dt.date(a, 1, 1) + dt.timedelta(i) for i in range(366)]; j = [t for t in j if t.year == a]
    return np.mean([[v for q, v in Q if q <= t][-1] for t in j])
L = list(csv.DictReader(open("algerie_taux_2000_2025.csv"))); an, px, tx = (np.array([float(r[c]) for r in L]) for c in ("annee", "prix", "taux"))
for a, t in zip(an, tx): ok(moyenne(int(a)), t)
re = 100 * ((1 + tx / 100) / (1 + px / 100) - 1); rg = np.maximum(0, 2.5 + 1.5 * (px - 4))
for a, v in ((2012, (8.9, 4.0, -4.5, 9.8)), (2016, (6.4, 3.9, -2.4, 6.1)), (2019, (2.0, 3.5, 1.5, 0)), (2021, (7.2, 3.0, -3.9, 7.3)), (2023, (9.3, 3.0, -5.8, 10.5)), (2025, (1.4, 2.9, 1.5, 0)), (2022, (9.3, 3.0, -5.7, 10.4))):
    for z, w in zip((px, tx, re, rg), v): assert abs(z[a - 2000] - w) <= .051, (a, z[a - 2000], w)
m = an >= 2004; ok(np.polyfit(px[m], tx[m], 1)[0], -.04); assert (re[m] < 0).sum() == 12 and m.sum() == 22
ok(2 + 9.32 + .5 * 7.32, 15, 0); ok(100 * (1.025 / 1.058 - 1), -3.1, 1)
print("Chapitre 5 : tous les nombres sont confirmés.")
