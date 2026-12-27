"""Contrôle des nombres du chapitre 1. Lancer : python3 verif_ch01.py (demande numpy)"""
import csv, numpy as np
from math import log
def ok(a, b, d): assert np.allclose(a, b, atol=d), (a, b)
# les robinets
f = lambda G, I, T, M, V, E=0: (G+I-T, G+I-T-M-V+E)
ok([*f(30, 2.5, 25.5, 2, 1), f(30, 2.5, 25.5, 2, 1, 3)[1], *f(40, 3, 35, 2, 5)], [7, 4, 7, 8, 1], 1e-9)
# la valeur : on déroule le cahier
def cahier(S, B=50, R=1.05, n=600):
    s = 0
    for t in range(1, n+1): B = R*B-S; s += S/R**t
    return s, B/R**n
ok(cahier(2.5), [50, 0], 1e-6); ok(cahier(0), [0, 50], 1e-6); ok(cahier(1), [20, 30], 1e-6); ok(cahier(3.2, 80, 1.04), [80, 0], 1e-3); ok(cahier(2, 80, 1.04), [50, 30], 1e-6)
# le dernier prêteur : on compte
def T(W, r, g):
    B, t = 1, 0
    while B <= W: B *= 1+r; W *= 1+g; t += 1
    return t
ok([T(6, .05, .02), T(6, .03, .02), T(4, .06, .03)], [62, 184, 49], 0); ok([log(6)/log(1.05/1.02), log(4)/log(1.06/1.03), log(2)/log(1.05/1.02)], [61.8, 48.3, 23.9], .06)
# le cadeau
def cad(g, r0, phi):
    d = np.linspace(0, 1, 100001); p = (g-r0)*d-phi*d*d; return d[p.argmax()], p.max()
ok(cad(.03, .01, .02), [.5, .005], 1e-6); ok(cad(.04, .01, .03), [.5, .0075], 1e-6)
ok(np.roots([1, -1, .16]), [.8, .2], 1e-9); ok(np.roots([1, -1, .21]), [.7, .3], 1e-9)
def suite(d, n=3000):
    for _ in range(n):
        d += (.01+.02*d-.03)*d+.0032
        if d > 5: return 99
    return d
ok([suite(.7), suite(.79), suite(.81), suite(.85)], [.2, .2, 99, 99], 1e-3)
ok([suite(.7, 200), suite(.85, 200)], [.39, 3.53], .005)
# le passé
ok([t*(t+1)/2/1.05**t for t in (100, 200, 300)], [38.4, 1.16, .0199], .05); ok([1.05**100, 1.04**100, 1000*(1.05/1.04)**100], [131.5, 50.5, 2600], 5)
# Price : un penny depuis dix-sept cent soixante-douze ans, en Terres d'or (or pur, 4,25 livres l'once)
ok(1.05**1772/240/4.25*.0311035/(1.0832e21*19300)/1e6, 51, 2)
# l'Algérie
A = {int(r['annee']): r for r in csv.DictReader(open('algerie_budget_dette_fonds_1999_2025.csv'))}
v = lambda t, k: float(A[t][k] or 0)*(1 if k == 'fonds' else float(A[t]['pib'])/100)
def q(a, b):
    D = -sum(v(t, 'solde') for t in range(a, b+1)); d = v(b, 'dette')-v(a-1, 'dette'); F = v(a-1, 'fonds')-v(b, 'fonds'); return D, d, F, D-d-F
ok(q(2000, 2008), [-4768, -1372, -4280, 884], 1); ok(q(2009, 2016), [8233, 2696, 3496, 2041], 1.2); ok(q(2017, 2021), [8729, 10279, 102, -1652], 1); ok(q(2022, 2025), [11834, 5822, 682, 5330], 1.2); ok(q(2014, 2015), [3991, 269, 3490, 232], 1.2)
D, d, F, r = q(2009, 2016); ok([F/D, d/D, r/D], [.42, .33, .25], .006); D, d, F, r = q(2014, 2015); ok([F/D, d/D, r/D], [.87, .07, .06], .006); D, d, F, r = q(2022, 2025); ok(r/D, .45, .005)
net = lambda t: float(A[t]['dette'])-100*v(t, 'fonds')/float(A[t]['pib']); ok([net(2008), net(2016), net(2025), net(2025)-net(2008), 52.1-7.6], [-29.1, 14.1, 52.1, 81.2, 44.5], .1)
ok([3*.521/1.055, 52.1*.055/1.055, 52.1*.03/1.03, 1.03**10*100, 1.01**10*100, 1.03**10*100-1.01**10*100], [1.5, 2.7, 1.5, 134.4, 110.5, 23.9], .06); ok(23.9/60, .4, .002)
print("chapitre 1 : tous les nombres sont confirmés")
