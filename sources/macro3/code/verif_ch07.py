"""Contrôle des nombres du chapitre 7 (deux âges, excès, retraite, passage, Algérie, exercices). Lancer : python3 verif_ch07.py"""
import csv, os
import numpy as np
from math import log as l
D = os.path.dirname(os.path.abspath(__file__))
def ok(a, b, d=.051): assert np.allclose(a, b, atol=d), (a, b)
def Rp(a, be, N): return N * a * (1 + be) / (be * (1 - a))
def best(w, be, R, T=0, P=0):                      # épargne par essais, sans formule
    s = np.linspace(1e-6, w - T - 1e-6, 400001); return s[(np.log(w - T - s) + be * np.log(R * s + P)).argmax()]
ok([1.5**(1/30), 2.25**(1/30)], [1.014, 1.027], .0006)
# fil rouge
ok(best(120, .5, 2.25), 40, .01); ok([40/1.5, 60/(40/1.5), Rp(1/3, .5, 1.5)], [26.67, 2.25, 2.25], .01); ok([.5**(1/3), .5**(1/9), .5**(1/27), 120*.5**(1/3)], [.79, .93, .97, 95], .3); ok([.5**(1/3), .5**(1/9), .5**(1/27)], [.79, .93, .97], .0051)
# trop de capital
k = np.linspace(1, 60, 590001); y = 150 * (k/40)**.2; r = y - 1.5*k; i = r.argmax(); ok([Rp(.2, 1, 1.5), 90, k[i], y[i], r[i]], [.75, r[np.abs(k-40).argmin()], 16.8, 126.1, 100.9]); ok(100.9/90, 1.12, .005); ok(1.5*16.82, 25.2)
# retraite : palier trouvé par itération, sans la formule
A = 180 / (80/3)**(1/3)
def palier(t, be=.5, N=1.5, a=1/3):
    k = 80/3
    for _ in range(200):
        w = (1-a)*A*k**a; lo, hi = 1e-9, (1-t)*w/N
        for _ in range(80):
            m = (lo+hi)/2; y2 = A*m**a; R = a*y2/m; e = R*N*m + N*t*(1-a)*y2 - be*R*((1-t)*w - N*m); lo, hi = (m, hi) if e < 0 else (lo, m)
        k = m
    y = A*k**a; w = (1-a)*y; R = a*y/k; T = t*w; return np.array([k, w, R, T, N*T, w-T-N*k, R*N*k+N*T])
ok(palier(0), [26.67, 120, 2.25, 0, 0, 80, 90]); ok(palier(.125), [17.3, 103.9, 3, 13.0, 19.5, 65.0, 97.4]); ok(103.9/120, .87, .005); ok(palier(.2)[:2]/palier(0)[:2], [.50, .79], .006); ok(.8/(1+.8/3), .632, .0006)
# passage
def somme(T, N, R): return sum((N/R)**t * (T - N*T/R) for t in range(400))
ok([12-18/2.25, somme(12, 1.5, 2.25), 20-24/2, somme(20, 1.2, 2), 30-36/1.8, somme(30, 1.2, 1.8)], [4, 12, 8, 20, 10, 30], 1e-9); ok([30*1.8/1.2-30, sum(15*(2/3)**t for t in range(1, 200))], [15, 30], 1e-9)
# Algérie
ok([.1825*2.2, .8/.1825, .6/.1825], [.40, 4.4, 3.3]); ok([.05/.025, .06/.025, .08/.025, 5*2.5-5, .07/.025], [2, 2.4, 3.2, 7.5, 2.8]); ok(l(2)/l(1.075), 9.6)
def ratio(h, a=.025, b=.05):
    x = np.array([2.2, 1.])
    for _ in range(3000): x = np.array([[1+h, 0], [a, 1-b]]) @ x; x /= x[1]
    return x[0]
ok([ratio(0), ratio(.01), ratio(.03), ratio(.075)], [2, 2.4, 3.2, 5], 1e-6)
v = {int(z["annee"]): float(z["vieux_pour_100_adultes"]) for z in csv.DictReader(open(D + "/algerie_ages_onu.csv"))}
ok([100/v[a] for a in (2000, 2022, 2026, 2030, 2040, 2050)], [14.1, 10.2, 9.0, 7.9, 5.7, 3.9]); ok([2.2*v[2026]/v[2050], v[2050]/v[2026], 48.03*.636, 2.2*3.5, 7.7/30.5, 4.84/30.5, .25*2.315], [.95, 2.3, 30.5, 7.7, .25, .16, .58], .06)
# exercices
ok([best(90, .8, 2), 100**0], [40, 1], .01); ok(l(100)/l(3), 4.2); ok([Rp(.3, .6, 1.2), Rp(.2, .9, 1.4)], [1.37, .74], .006); ok([(1.01*1.015)**30, 1.04**30, 1.02**30], [2.11, 3.24, 1.81], .006)
ok(41/40*20/19, 1.079, .0006); ok([.95/1.01, l(2)/-l(.95/1.01)], [.941, 11.3]); ok([8/3.5, 8.16/3.525, 162000/3.5, 162*12, 1944/377.75], [2.29, 2.31, 46286, 1944, 5.1], .06)
ok([Rp(1/3, 1, 1.25), Rp(1/3, .5, 1.25), (2/3)**1.5], [1.25, 1.875, .544], .001); e = 30; ok(best(100, .5, 2, 0, e), 100/3 - e/2/1.5, .01)
print("Chapitre 7 : tous les nombres sont confirmés.")
