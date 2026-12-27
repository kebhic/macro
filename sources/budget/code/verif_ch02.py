"""Contrôle des nombres du chapitre 2. Lancer : python3 verif_ch02.py (demande numpy)"""
import csv, numpy as np
from math import log
def ok(a, b, d): assert np.allclose(a, b, atol=d), (a, b)
def mains(d, p, i, g, pi):
    G = (1+g)*(1+pi); E = d*(1-1/G); s = log(1+g)/log(G); m = [p, i*d/G, -E*s, -E*(1-s)]
    assert abs(d*(1+i)/G+p-d-sum(m)) < 1e-9; return m+[sum(m)]
ok(mains(80, 2, .05, .02, .03), [2, 3.81, -1.55, -2.31, 1.95], .006); ok(mains(60, 1, .03, .01, .04), [1, 1.71, -.58, -2.30, -.17], .006)
ok(log(1.02)/log(1.0506), .40, .002)
# la fonte, en déroulant
def suite(D, g, d=0, n=2000):
    for _ in range(n): d = d/(1+g)+D
    return d
ok([suite(4, .0506), suite(3, .05), suite(10.5, .055)], [83, 63, 201], .5); ok([10/1.0506**20, 1.0506**20, 10/1.07**15], [3.7, 2.68, 3.6], .04)
ok([log(2)/log(1+g) for g in (.0506, .05, .055)], [14, 14, 13], .3)
# la surprise : on additionne les versements
def perte(dl, i, x, n=5000):
    k = np.arange(1, n+1); return 100*(1-np.sum((i+dl)*(1-dl)**(k-1.)/(1+i+x)**k))
ok([perte(1, .05, .03), perte(.1, .05, .03), perte(0, .05, .03), perte(.25, .04, .02), perte(.05, .04, .02), perte(.2, .05, .04)], [2.8, 16.7, 37.5, 6.5, 18.2, 13.8], .06); ok(perte(.1, .08, 0), 0, 1e-9)
ok([80*.0278, 80*.16667, 80*.375, 80*4/29, 80*4/29/.8, log(.5)/log(.9)], [2.2, 13.3, 30, 11, 13.8, 6.6], .05)
# devises
v = lambda d, f, e, p: d*(1+f*e)/(1+p); ok([v(80, .1, .4, .1), v(80, .5, .4, .1), v(60, .3, .5, .1)], [75.6, 87.3, 62.7], .05)
# remède
r = lambda d, t, m, c: 100*(d-c*(1-t*m))/(1-m*c); ok([r(.8, .25, m, .02) for m in (.5, 1, 1.5)]+[r(1.2, .3, 1, .01), r(.521, .26, .8, .02)], [79.0, 80.1, 81.2, 120.5, 51.3], .06); ok([1/1.05, 1/1.5, 1/.781], [.95, .67, 1.28], .005)
# Algérie
A = {int(r['annee']): {k: float(x) if x else 0 for k, x in r.items()} for r in csv.DictReader(open('algerie_quatre_mains_1999_2025.csv'))}
def an(t):
    a, b = A[t-1], A[t]; G = b['pib']/a['pib']; assert abs(G-(1+b['volume']/100)*(1+b['prix']/100)) < 3e-4
    E = a['dette']*(1-1/G); s = log(1+b['volume']/100)/log(G); m = [-b['solde'], -E*s, -E*(1-s)]; return np.array(m+[b['dette']-a['dette']-sum(m), b['dette']-a['dette']])
S = lambda a, b: sum(an(t) for t in range(a, b+1))
ok(an(2022), [3, -1.7, -10.1, 1.8, -7], .06); ok(an(2020), [10.5, 2.2, 2.1, -9.7, 5.1], .06)
ok(S(2000, 2008), [-62.6, -13.9, -33.9, 48.3, -62.1], .06); ok(S(2009, 2014), [20.8, -1.4, -2.7, -17.4, -.7], .06); ok(S(2015, 2020), [58.4, .8, -.2, -19.9, 39.1], .06); ok(S(2021, 2025), [39.3, -8.6, -18.7, -5.9, 6.1], .06)
ok(S(2009, 2020)[:3], [79.2, -.6, -2.9], .06); ok(S(2021, 2022)[2], -16.3, .06); ok(100*(1.0932*1.0405*1.0142-1), 15, .5); ok(100*(1.01002*1.03375*1.00784-1), 5, .3)
D = sum(-A[t]['solde']*A[t]['pib']/100 for t in (2024, 2025)); ok([D, 100*D/19681], [9021, 46], .5); ok([10.5/41.6, 5.5/46.6], [.25, .118], .003)
ok([6.898*134.053/36103.5*100, 6.898*134.053/36103.5/.481*100], [2.6, 5.3], .05)
print("chapitre 2 : tous les nombres sont confirmés")
