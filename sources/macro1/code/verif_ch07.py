"""Contrôle des nombres du chapitre 7 (exemples et exercices). Lancer : python3 verif_ch07.py"""
import numpy as np

def eco(C0, c, I, G, t=0, T0=0, X=0, m=0, Mdir=0):
    e = c * (1 - t) - m
    Y = (C0 - c * T0 + I + G + X - Mdir) / (1 - e)
    T = T0 + t * Y; C = C0 + c * (Y - T); M = m * Y + Mdir
    assert abs(C + I + G + X - M - Y) < 1e-9 and abs((Y - T - C - I) + (T - G) - (X - M)) < 1e-9
    return dict(Y=Y, C=C, T=T, S=Y - T - C, M=M, B=T - G, k=1 / (1 - e))

def ok(a, b, d=5e-3):
    assert np.allclose(a, b, atol=d), (a, b)

v = lambda r, *n: [r[x] for x in n]
ref = dict(C0=20, c=.8, I=40, G=100, t=.25)
ok(v(eco(**ref), "Y", "C", "T", "S"), [400, 260, 100, 40])
ok(v(eco(**{**ref, "C0": 10}), "Y", "T", "C", "S"), [375, 93.75, 235, 46.25])
ok(v(eco(**{**ref, "G": 120, "X": 40}, m=.1), "Y", "C", "M", "T", "S", "B"), [440, 284, 44, 110, 46, -10])
ok(eco(**{**ref, "G": 120, "t": 120 / 420})["Y"], 420)
ok([20 / (1 - .8 * .75 + m) for m in (.1, .35)], [40, 26.667])
ok(.2 / .3 * 20, 13.333)
# exercices numériques
ok(v(eco(50, .75, 100, 0), "Y", "C"), [600, 500]); ok(eco(50, .75, 150, 0)["Y"], 800)
n2 = dict(C0=40, c=.75, I=80, G=80, t=.2)
ok(v(eco(**n2), "Y", "T", "C", "S", "B"), [500, 100, 340, 60, 20])
ok(v(eco(**{**n2, "G": 100}), "Y", "B"), [550, 10]); ok(v(eco(**n2, T0=-50 / 1.875), "Y", "B"), [550, 20 - 16.6667])
ok(sum(64 * .5**i for i in range(5)) / 128, .96875)
n5 = dict(C0=30, c=.9, I=50, G=90, t=.2, X=80, m=.22)
ok(v(eco(**n5), "Y", "T", "C", "M", "S", "B"), [500, 100, 390, 110, 10, 10])
r = eco(**{**n5, "X": 60}); ok([r["Y"], 60 - r["M"], r["B"]], [460, -41.2, 2])
ok(.4 / .6 * 30, 20); ok(30 - .4 * 40, 14)
E = np.array([[.3, .1, .2], [.1, .3, .2], [.1, .1, .2]]); L = np.linalg.inv(np.eye(3) - E)
ok(L @ [44, 22, 0], [73.75, 46.25, 15]); ok(L.sum(0), [45 / 22, 45 / 22, 25 / 11])
ok(np.linalg.solve([[.5, -.2], [-.1, .5]], [23, 0]), [50, 10])
u, U = 0, []
for i in range(400): u = .75 * u + (16 if i < 3 else 0); U.append(u)
ok(U[:5], [16, 28, 37, 27.75, 20.8125]); ok(sum(U), 192)
# théorie : contrôles numériques
e = .6; n = np.arange(500); ok((n * (1 - e) * e**n).sum(), 1.5)
h1, h2, m1, m2 = .5, .4, .2, .3; D = (1 - h1) * (1 - h2) - m1 * m2
ok(np.linalg.inv([[1 - h1, -m2], [-m1, 1 - h2]])[:, 0], [(1 - h2) / D, m1 / D])
# sujets
s1 = dict(C0=60, c=.8, I=60, G=100, t=.25, T0=25)
ok(v(eco(**s1), "Y", "T", "C", "S", "B"), [500, 150, 340, 10, 50])
ok(v(eco(**{**s1, "G": 120}), "Y", "B"), [550, 42.5]); ok(v(eco(**{**s1, "T0": 0}), "Y", "B"), [550, 37.5])
s2 = dict(C0=30, c=.75, I=70, G=110, t=.2, X=90, m=.1)
ok(v(eco(**s2), "Y", "T", "C", "M", "S", "B"), [600, 120, 390, 60, 90, 10])
ok(v(eco(**{**s2, "G": 140}, Mdir=10), "Y", "T", "C", "S", "M", "B"), [640, 128, 414, 98, 74, -12])
ok(eco(**{**s2, "G": 155}, Mdir=15)["Y"], 660)
print("chapitre 7 : tous les nombres sont confirmés")
