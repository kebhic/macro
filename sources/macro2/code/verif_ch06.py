"""Contrôle des nombres du chapitre 6 (parités, dévaluation, course, marché parallèle, Algérie, exercices). Lancer : python3 verif_ch06.py"""
import numpy as np
from scipy.optimize import brentq
A = np.array; exp = np.exp
def ok(a, b, d=.0501): assert np.allclose(a, b, atol=d), (a, b)
ok([100 * 80 / 6000, 6000 / 80, 109 / 1.04], [1.33, 75, 104.8]); Ea = 108 / 1.03; ok([Ea, Ea * 1.03 / 1.1, 115 * 1.03 / 1.08], [104.9, 98.2, 109.7])
bal = lambda q, x, m, ex, em: x * q**ex - q * m * q**-em
ok([bal(1.1, 40, 50, 0, 0), bal(1.1, 40, 50, .9, .7), 40 * 1.1**.9, 50 * 1.1**-.7, .9 * .8 + .7], [-15, -7.9, 43.6, 46.8, 1.42])
J = lambda t: bal(1.1, 40, 50, .9 * (1 - exp(-t)), .7 * (1 - exp(-t))); m = 12 * brentq(lambda t: J(t) + 10, 0, 5); print("J repasse a -10 apres", round(m, 2), "mois ;", [round(J(t), 2) for t in (0, .5, 1, 2, 4)])
# theoreme de Marshall-Lerner et variante avec petrole, par derivee numerique
h = 1e-6
for ex, em in ((.3, .5), (.6, .5), (1, .8)): ok((bal(1 + h, 80, 80, ex, em) - bal(1 - h, 80, 80, ex, em)) / 2 / h, 80 * (ex + em - 1), 1e-3)
f = lambda q, H, M, ex, em: q * H + (M - H) * q**ex - q * M * q**-em
ok((f(1 + h, 92, 100, .5, .3) - f(1 - h, 92, 100, .5, .3)) / 2 / h, 100 * (.92 + .08 * .5 + .3 - 1), 1e-3)
# course : le prix est continu, et la solution flottante verifie l'equation
def course(R, mu, k, beta=1., E=100.):
    T = R / mu - k; D = beta * E - R + mu * T; Ep = (D + k * mu) / beta; ok(Ep, E, 1e-9); ok(beta * (Ep - k * mu / beta), D, 1e-9); return T, k * mu
ok(course(45, 5, 2), [7, 10]); ok(course(60, 8, 1.5), [6, 12]); ok(course(60, 4, 1.5), [13.5, 6]); ok(course(24, 3, 1), [7, 3])
jeu = lambda R, d=6, g=.5, f=1: (d * g * (R <= d) - f, min(d, R / 2) * g * (R <= 2 * d) - f)
ok(jeu(10), [-1, 1.5]); ok(jeu(20), [-1, -1]); ok(jeu(6), [2, .5])
par = lambda s: (120 - s) / .4; ok([120 / .8, .4 * 150, par(40), par(50), 175 / 125 - 1], [150, 60, 200, 175, .4], 1e-9)
# Algerie
dz = np.cumprod([1, 1.093, 1.093, 1.04, 1.014]); us = A([270.970, 292.655, 304.702, 313.689, 321.943]) / 270.970; p = 135.1 * dz / us
ok(p, [135.1, 136.7, 143.5, 145, 143.3]); ok([dz[4], us[4]], [1.260, 1.188], .0006); ok(100 * (131.6 / p[4] - 1), -8.1); ok(us * 270.97, [271, 292.7, 304.7, 313.7, 321.9])
ok([254 / 139.8989 - 1, 278 / 149.9577 - 1], [.82, .85], .0051); ok([254000 - 139900, 27600, 14996], [114100, 27600, 100 * 149.9577], .3)
# exercices
ok([100 * (151.3 / 140.1 - 1), 100 * (130.3 / 135.6 - 1)], [8, -3.9]); ok([140.1 / 135.6, 151.3 / 130.3, 149.96 / 139.9, 278 / 254, 276 / 254], [1.03, 1.16, 1.072, 1.094, 1.087], .0051)
ok([150 * 1.2 / 15, 277 * 1.2 / 15, 135 * 1.06 / 1.04, 1040 * 140 - 143100, 110 * 1.05 / 1.03], [12, 22.2, 137.6, 2500, 112.1])
ok([80 * 1.2**.3, 80 * 1.2**.5, bal(1.2, 80, 80, .3, .5), 80 * 1.2**.2, bal(1.2, 80, 80, 1, .8)], [84.5, 87.6, -3.1, 83, 13]); ok([750 * 149.96, 750 * 276, 750 * (276 - 149.96)], [112470, 207000, 94530])
ok([1.25 * 1.02 / 1.1, 30 * 1.1**.2, 30 * 1.1**.8, bal(1.1, 30, 30, .2, .2), 30 * 1.1**.4, bal(1.1, 30, 30, .8, .6)], [1.16, 30.6, 32.4, -1.8, 31.2, 1.2])
print("Chapitre 6 : tous les nombres sont confirmés.")
