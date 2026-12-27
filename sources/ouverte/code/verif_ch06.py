"""Contrôle des nombres du chapitre 6. Lancer : python3 verif_ch06.py (demande numpy)"""
import csv, numpy as np
def ok(a, b, d): assert np.allclose(a, b, atol=d), (a, b)
# le bouton : on essaie tous les taux
def bouton(w, r, k=.1):
    g = np.linspace(0, 10, 100001); c = sum(p*k*(g-x)**2 for p, x in zip(w, r)); m = g[c.argmin()]; return [m]+[k*(m-x)**2 for x in r]
ok(bouton([.75, .25], [2, 6]), [3, .1, .9], 1e-3); ok(bouton([2/3, 1/3], [1, 7]), [3, .4, 1.6], 1e-3); ok([bouton([.5, .3, .2], [2, 4, 7])[i] for i in (0, 3)], [3.6, 1.156], 1e-3)
# le seuil : gain et perte moyenne, par tirage
rng = np.random.default_rng(1); a, e = rng.standard_normal((2, 2_000_000))
def perte(rho, s=2, m=0, k=.1): return np.mean(k*((1-m)*s*(a-rho*a-np.sqrt(1-rho*rho)*e))**2)
S = lambda cx, s=2, m=0, k=.1: 1-cx/(2*k*s*s*(1-m)**2)
for cx, s, m, r in ((.4, 2, 0, .5), (.2, 2, 0, .75), (.4, 2, .5, -1), (.3, 2, 0, .625), (.3, 2, .3, .235), (.5, 2.5, 0, .6), (.5, 2.5, .4, -.11), (.02, 2, 0, .975)):
    ok(S(cx, s, m), r, .006); ok(perte(S(cx, s, m), s, m), cx, .004)
ok([20/2, 20/4, 100/.98**5, 15/1.5, 12/1.5, np.exp(.2), 1-np.sqrt(.4/1.6)], [10, 5, 111, 10, 8, 1.22, .5], .4)
# la dette
B = lambda s, r, g, h: (s/(r+h-g), s/(r-g)); ok([*B(4, 4, 2, 6), *B(3, 3, 1, 4), 2*1.2, 8*1.2, 1.5*5.5, 1.5*29.2], [.5, 2, .5, 1.5, 2.4, 9.6, 8.25, 43.8], 1e-6)
# données
def lire(f):
    L = list(csv.DictReader(open(f))); return {c: {int(r['annee']): float(r[c]) for r in L} for c in L[0] if c != 'annee'}
M, E, U = (lire(f) for f in ('maghreb_croissance_1995_2025.csv', 'euro_croissance_1995_2025.csv', 'euro_chomage_1999_2025.csv'))
def c(x, y, sans=()): A = [t for t in x if t not in sans]; assert len(A) == 31-len(sans); return np.corrcoef([x[t] for t in A], [y[t] for t in A])[0, 1]
P = [(M['algerie'], M['tunisie']), (M['algerie'], M['maroc'])]+[(E['allemagne'], E[k]) for k in ('france', 'espagne', 'grece')]
ok([c(*p) for p in P], [.59, .51, .79, .63, .30], .005); ok([c(*p, (2020, 2021)) for p in P], [.08, .17, .75, .43, .05], .005)
ok([80*(1-c(*P[0])), 80*(1-c(*P[0], (2020, 2021))), 80*(1-c(*P[1])), 80*(1-c(*P[1], (2020, 2021)))], [33, 74, 39, 66], .8)
ok(np.prod([1+E['grece'][t]/100 for t in range(2008, 2014)]), .73, .001); ok([U[p][t] for p in ('allemagne', 'espagne', 'grece') for t in (2007, 2013, 2025)], [8.7, 5.3, 3.7, 8.2, 26.1, 10.4, 8.4, 27.7, 8.5], 1e-9)
assert min(M['libye'].values()) < -50 and max(M['libye'].values()) > 86
print("chapitre 6 : tous les nombres sont confirmés")
