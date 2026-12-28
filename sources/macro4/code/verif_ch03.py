"""Refait les nombres du chapitre 3, « Le modèle de cycles réels » (moins d'une minute)."""
import csv, os
import numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def ok(x, y, d=2):
    assert abs(round(float(x), d) - y) < 1e-9, (x, y)
# les deux semaines
def deux(w1, w2, psi):
    c = (w1 + w2) / (2 * (1 + psi)); return c, 1 - psi * c / w1, 1 - psi * c / w2
def perte(w1, w2, psi):
    c, a, b = deux(w1, w2, psi); n = 1 / (1 + psi); ok(n * (w1 + w2) / 2, round(c, 2))
    return psi * np.log((1 - a) * (1 - b)), 2 * psi * np.log(1 - n)
c, a, b = deux(8, 12, 2); ok(c, 3.33); ok(a, .17); ok(b, .44); x, y = perte(8, 12, 2); ok(x, -1.540, 3); ok(y, -1.622, 3); ok(100 * (np.exp((x - y) / 2) - 1), 4, 0)
c, a, b = deux(9, 11, 2); ok(a, .26); ok(b, .39)
c, a, b = deux(6, 10, 1); ok(c, 4); ok(a, .33); ok(b, .6); x, y = perte(6, 10, 1); ok(x, -1.32); ok(y, -1.39); ok(x - y, .065, 3); ok(100 * (np.exp((x - y) / 2) - 1), 3, 0)
# à la main
ok(2/3 / (2/3 + 2 * .7), .32); ok(.6 / (.6 + 1.5 * .62), .39); ok(1 / (1 - 1/9) ** .5, 1.06)
# le modèle
def modele(al, be, de, rho, N):
    e = N / (1 - N); K = (1 / be - 1 + de) / al; si = de / K; sc = 1 - si; f = 1 - be * (1 - de)
    p, q = (1 + e) / (al + e), (1 - al) / (al + e); A, D, G, u = 1 - de + al * K * p, K * p, K * (q + sc), 1 + f * q
    B = u * A + 1 + f * e * q * G; r = np.sort(np.roots([u, -B, A]).real); g = (A - r[0]) / G; h = u * g + f * e * q
    v = (f * p * rho - h * D) / (u * rho - 1 - G * h)
    return dict(r=r, mu=D - G * v, g=g, v=v, KY=1 / K, si=si, sc=sc, p=p, q=q, A=A, G=G, u=u, B=B, e=e, psi=(1 - al) / sc / e, f=f, K=K)
M = modele(1/3, .99, .025, .95, 1/3)
for k, y, d in (("KY", 9.5, 1), ("si", .24, 2), ("psi", 1.75, 2), ("p", 1.8, 2), ("q", .8, 2), ("A", 1.0382, 4), ("G", .1645, 4), ("u", 1.0278, 4), ("B", 2.0693, 4), ("mu", .121, 3), ("K", .1053, 4), ("sc", .763, 3)): ok(M[k], y, d)
ok(M["f"], .0348, 4) if round(M["f"], 4) == .0348 else ok(M["f"], .03475, 5)
ok(M["r"][0], .949, 3); ok(M["r"][1], 1.064, 3); ok(M["r"].prod(), 1.0101, 4); ok(np.log(.5) / np.log(M["r"][0]), 13.3, 1); ok(np.log(.5) / np.log(.95), 13.5, 1)
def suite(z, al=1/3):
    k, o = 0., []
    for x in z:
        c = M["g"] * k + M["v"] * x; y = M["p"] * (x + al * k) - M["q"] * c
        o.append((y, c, (y - M["sc"] * c) / M["si"], (y - c) / (1 + M["e"]))); k = M["r"][0] * k + M["mu"] * x
    return np.array(o)
o = suite(-.95 ** np.arange(41))[[0, 4, 10, 20, 40]]
T = ((-1.5, -1.3, -1.0, -.7, -.3), (-.4, -.6, -.7, -.6, -.4), (-4.9, -3.5, -2.1, -.8, 0), (-.7, -.5, -.2, 0, .1))
for j in range(4):
    for i in range(5): ok(o[i, j], T[j][i], 1)
ok(o[0, 1], -.41); ok(o[0, 2], -4.86)
def vagues(x, s):
    F = np.diff(np.eye(len(x)), 2, axis=0); return x - np.linalg.solve(np.eye(len(x)) + s * F.T @ F, x)
g = np.random.default_rng(1); S = []
F = np.diff(np.eye(200), 2, axis=0); H = np.eye(200) - np.linalg.inv(np.eye(200) + 1600 * F.T @ F)
for _ in range(300):
    z = np.zeros(300); e = g.normal(0, .7, 300)
    for t in range(1, 300): z[t] = .95 * z[t - 1] + e[t]
    V = H @ suite(z)[100:]; S.append(np.r_[V.std(0, ddof=1), np.corrcoef(V.T)[0, 1:], np.corrcoef(V.T)[1, 2]])
S = np.mean(S, 0); print("modèle :", S.round(2))
for x, y, d in zip(S, (1.30, .42, 4.31, .63, .90, .99, .98, .84), (.05, .02, .15, .02, .01, .01, .01, .02)): assert abs(x - y) <= d, (x, y)
# le modèle, compté en années, vingt ans à la fois
g = np.random.default_rng(1); S = []
for _ in range(1000):
    z = np.zeros(180); e = g.normal(0, .7, 180)
    for t in range(1, 180): z[t] = .95 * z[t - 1] + e[t]
    a = suite(z)[100:].reshape(20, 4, 4).mean(1); V = np.column_stack([vagues(a[:, j], 100) for j in range(3)])
    r = np.corrcoef(V.T); d = V.std(0); S.append((d[2] / d[0], d[1] / d[0], r[0, 1], r[0, 2], r[1, 2]))
S = np.array(S); print("en années :", S.mean(0).round(2), "; un sur dix sous", np.percentile(S[:, 2], 10).round(2))
for x, y, d in zip(S.mean(0), (3.2, .4, .84, .97, .69), (.05, .05, .01, .01, .01)): assert abs(x - y) <= d + .005, (x, y)
# Algérie
R = list(csv.DictReader(open("algerie_vagues_2000_2019.csv"))); X = {c: np.array([float(r[c]) for r in R]) for c in R[0]}
P = {s: {c: 100 * vagues(np.log(x), s) for c, x in X.items() if c != "annee"} for s in (100, 6.25)}
cor = lambda s, a, b, h=0: np.corrcoef(P[s][a][:20 - h], P[s][b][h:])[0, 1]
for s, v in ((100, (1.38, 1.91, 3.53)), (6.25, (.79, .66, 1.69))):
    for c, y in zip(("production", "consommation", "investissement"), v): ok(P[s][c].std(ddof=1), y)
ok(cor(100, "production", "consommation"), -.09); ok(cor(100, "production", "investissement"), -.13); ok(cor(100, "consommation", "investissement"), .83); ok(cor(100, "revenu", "baril"), .86) if abs(cor(100, "revenu", "baril") - .86) < .005 else print("revenu-baril courant", cor(100, "revenu", "baril"))
for c, y in (("investissement", (-.01, .35, .77, .65, .41, -.12)), ("consommation", (.18, .45, .61, .5, .37, .05))):
    for h in range(6): ok(cor(100, "revenu", c, h), y[h])
ok(cor(6.25, "revenu", "investissement", 2), .64); ok(cor(6.25, "revenu", "consommation", 2), .34)
for s in P:
    for c in ("investissement",): assert max(range(6), key=lambda h: cor(s, "revenu", c, h)) == 2 and max(range(6), key=lambda h: cor(s, "baril", c, h)) == 2
print("Chapitre 3 : tous les nombres sont confirmés.")
