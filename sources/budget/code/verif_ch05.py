"""Contrôle des nombres du chapitre 5. Lancer : python3 verif_ch05.py (demande numpy)"""
import csv, pathlib
import numpy as np
def ok(a, b, d): assert np.allclose(a, b, atol=d), (a, b)
ici = pathlib.Path(__file__).parent
# le gouvernement pressé, par essai
def pres(W, q): g = np.linspace(W/1e5, W*(1-1e-5), 1_000_000); x = g[np.argmax(np.log(g)+q*np.log(W-g))]; return x, W-x, np.sqrt(x*(W-x))
ok(pres(200, .5), [133.3, 66.7, 94.3], .06); ok(pres(200, .2), [166.7, 33.3, 74.5], .06); ok(pres(300, .25), [240, 60, 120], .02)
ok([1-2*q**.5/(1+q) for q in (.5, .2)], [.057, .255], .001)
# la corde, par essai de tous les plafonds
def corde(S, b):
    t = np.linspace(-S, S, 20001); M = np.arange(-S, S+b, .01); L = [np.mean((np.minimum(t+b, m)-t)**2) for m in M]; i = int(np.argmin(L)); return M[i], L[i], np.mean(t+b > M[i])
ok(corde(3, 1), [2, .778, 1/3], .006); ok(corde(3, 2), [1, 2.222, 2/3], .006); ok(corde(4, 1), [3, .833, .25], .006); ok(corde(2, 3), [0, 1.333, 1], .006); ok(3**2/3, 3, 1e-9)
# le baril lissé : tirages, puis chute durable, puis chute d'un an
P = np.cumsum(np.random.default_rng(1).standard_normal(3_000_000)); C = np.insert(np.cumsum(P), 0, 0)
for n in (1, 3, 5):
    m = (C[n:-1]-C[:-n-1])/n; ok(np.var(np.diff(m)), 1/n, .004); ok(np.var(P[n:]-m), (n+1)*(2*n+1)/6/n, .02)
def paie(h, D, n, dur=60):
    p = [0.]*n+[-D]*dur+[0.]*(60-dur)*(dur < 60); return [h*(np.mean(p[t-n:t])-p[t]) for t in range(n, len(p))]
ok([sum(paie(40, 30, n)) for n in (1, 3, 5)], [1200, 2400, 3600], 1e-6); ok(paie(50, 20, 4)[:5], [1000, 750, 500, 250, 0], 1e-6); ok(sum(paie(40, 30, 5, 1)), 0, 1e-6)
ok([sum(paie(55, 10, n)) for n in (3, 4, 5)], [1100, 1375, 1650], 1e-6); ok(sum(paie(55, 47, 5)), 7755, 1e-6); ok([3558/70, 3558/60], [51, 59], .5); ok([50*10/n**.5 for n in (1, 4)], [500, 250], 1e-9)
ok([sum(paie(20, 50, n)) for n in (3, 4)], [2000, 2500], 1e-6)
# la crise, tour par tour
def cri(u, k, t):
    y = -u
    for _ in range(500): y = -u+k*t*y
    return -y
ok([cri(3, 1, .25), cri(3, 1.5, .25), cri(4, 1.2, .3), cri(1000, 1, .2)], [4, 4.8, 6.25, 1250], 1e-6); ok([.25*4, .25*4.8, .3*6.25], [1, 1.2, 1.875], 1e-9)
# la parole
s = lambda b: sum(b**j for j in range(1, 3000)); ok([s(.855), s(.475), s(.7695), 2*s(.57)], [5.9, .905, 3.34, 2.65], .01)
b, p = .855, .1; ok(s(b*(1-p))/s(b), (1-p)*(1-b)/(1-b*(1-p)), 1e-9)
# l'Algérie
B = {int(r["annee"]): float(r["brent"]) for r in csv.DictReader(open(ici/"algerie_soldes_brent_2000_2025.csv"))}
F = {int(r["annee"]): r for r in csv.DictReader(open(ici/"algerie_budget_dette_fonds_1999_2025.csv"))}
f = lambda a: float(F[a]["fonds"])
ok([f(a) for a in (2008, 2013, 2014, 2015, 2016, 2017, 2023, 2025)], [4280, 5564, 4408, 2074, 784, 0, 2660, 0], .6)
ok([100*f(a)/float(F[a]["pib"]) for a in (2008, 2013, 2014, 2015, 2016, 2023)], [36.7, 30.5, 22.9, 11, 4, 7.9], .06)
ok(f(2016)-740, 44, .6); ok(f(2014)-f(2008), 128, .5); ok(np.mean([B[a] for a in range(2009, 2015)]), 95, .5); assert all(float(F[a]["solde"]) < 0 for a in range(2009, 2015))
g = np.cumsum([B[t]-np.mean([B[t-j] for j in range(1, 6)]) for t in range(2005, 2026)]); ok([g[9], g[15], g[9]-g[15]], [221, 75, 147], .6); ok(np.mean([B[a] for a in range(2008, 2013)]), 92, .5); ok(B[2014]-B[2015], 47, .5)
ok([.16*37775, 52.1-48+16, 16/1.4], [6044, 20.1, 11.43], .01); ok(17882.6-9251.1, 8632, .6)
print("chapitre 5 : tous les nombres sont confirmés")
