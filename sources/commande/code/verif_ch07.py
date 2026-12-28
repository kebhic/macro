"""Contrôle des nombres du chapitre 7. Lancer : python3 verif_ch07.py (demande numpy)"""
import csv, pathlib
import numpy as np
def ok(a, b, d=1e-9): assert np.allclose(a, b, atol=d), (a, b)
ici = pathlib.Path(__file__).parent
# le four, par corrections
def four(n, continuer=False):
    b = u = 0.
    for _ in range(n): b, u = 10+.45*(b+u), (4+.9*u if continuer else max(4+.9*u, .9*b))
    return b, u
b, u = four(2000); ok([b, u, 4+.9*u], [69.0, 62.1, 59.9], .05); b, u = four(2000, True); ok([b, u, .9*b], [50.9, 40, 45.8], .05)
# le blé : la part, par une grille de récoltes ; puis un long hasard
r = np.exp(np.linspace(0, np.log(90), 500)); p = np.arange(.01, 1, .01); V = np.log(r); L = np.log(r); K = np.outer(r, p)
for _ in range(200):
    Q = np.log(r[:, None]-K)+.45*(np.interp(np.log(5*np.sqrt(K)), L, V)+np.interp(np.log(15*np.sqrt(K)), L, V)); V = Q.max(1)
ok([p[Q[abs(r-x).argmin()].argmax()] for x in (10, 30, 45)], .45, .0101)
ok([.45*30, .55*30, .45*10, .55*10], [13.5, 16.5, 4.5, 5.5]); h = np.random.default_rng(0); k = np.full(200000, 20.25)
for _ in range(60): R = 10*np.sqrt(k)*h.choice([.5, 1.5], len(k)); k = .45*R
ok([np.exp(np.log(k).mean()), np.exp(np.log(.55*R).mean())], [15.2, 18.6], .1); ok([.45*45, 5*4.5, .45*22.5], [20.25, 22.5, 10.1], .03)
# la peur
def peur(a, c):
    s = np.arange(0, 60, .001); return s[(np.log(100-s)+.5*np.log(a+s)+.5*np.log(c+s)).argmax()]
ok([peur(50, 150), peur(80, 120), peur(90, 110), peur(100, 100)], [11.2, 2.0, .50, 0], .05)
# le magasin et le forage
A = lambda m, e, I: .45*(max(m+e-I, 0)+max(m-e-I, 0))
ok([10+90-90, A(100, 50, 90), A(100, 12.2, 90), A(100, 10, 90)], [10, 27, 10, 9], .02); assert all(np.diff([A(100, x, 90) for x in np.arange(0, 80, .5)]) >= -1e-12)
ok([.5*(10+135-90), 10+45-90], [27.5, -35]); ok([5+54-60, A(60, 40, 60), 5+54-40, A(60, 40, 40), 5+54-10, A(60, 40, 10)], [-1, 18, 19, 27, 49, 45])
# le dé du pétrole
D = {int(q["annee"]): q for q in csv.DictReader(open(ici/"algerie_prix_ventes_1990_2024.csv"))}
prix = {t: float(D[t]["brent"])*float(D[2024]["prix_usa"])/float(D[t]["prix_usa"]) for t in D}; z = {t: int(prix[t] >= 60)+int(prix[t] >= 100) for t in D}
X = {t: float(D[t]["exportations"]) for t in range(2003, 2023)}; S = {t: float(D[t]["reserves"]) for t in range(2002, 2023)}
def de(fin):
    N = np.zeros((3, 3))
    for t in range(1990, fin): N[z[t], z[t+1]] += 1
    return N
ok(de(2024), [[13, 3, 0], [2, 4, 3], [0, 3, 6]]); ok(de(2013), [[13, 1, 0], [0, 1, 2], [0, 1, 5]])
ok([np.mean([X[t] for t in X if z[t] == j]) for j in range(3)], [26, 39, 65], .5)
P = de(2024)/de(2024).sum(1, keepdims=True); ok([(P@P)[2, 2], (P@P)[0, 0]], [.56, .70], .005); ok(P@[26, 39, 65], [28.4, 45, 56], .4)
def regle(N, beta=.95, th=2, pas=.25, F=20):
    P = N/N.sum(1, keepdims=True); G = np.arange(0, 400+pas, pas); n = len(G); c = G[:, None]-G; c1 = np.maximum(c, 1e-9)
    U = np.where(c > 0, np.log(c1) if th == 1 else c1**(1-th)/(1-th), -1e12); V = np.zeros((3, n)); g = None
    dem = lambda V: P@np.array([np.interp(np.minimum(G+y, 400), G, V[j]) for j, y in enumerate((26, 39, 65))])
    while True:
        h = np.array([(U+beta*w).argmax(1) for w in dem(V)])
        if g is not None and (h == g).all(): return lambda m, i: float(np.interp(m-F, G, G-G[g[i]]))
        g = h
        for _ in range(60): W = dem(V); V = np.array([U[np.arange(n), g[i]]+beta*W[i][g[i]] for i in range(3)])
vrai = {t: X[t]+S[t-1]-S[t] for t in X}; an = (2005, 2008, 2010, 2013, 2014, 2015, 2016, 2018, 2020); f = regle(de(2024)); R = {t: f(S[t-1]+X[t], z[t]) for t in X}
ok([R[t] for t in an], [44, 58, 59, 63, 63, 56, 48, 50, 38], .55); ok([vrai[t] for t in an], [33, 46, 43, 62, 78, 70, 60, 59, 38], .5)
assert all(vrai[t] < R[t] for t in range(2005, 2012)) and all(vrai[t] > R[t] for t in range(2014, 2020)); ok([vrai[t]-R[t] for t in (2012, 2013, 2020)], 0, 1.1)
ok(regle(de(2013))(S[2013]+X[2014], 2), 82, .55); s = S[2013]
for t in range(2014, 2022): s += X[t]-f(s+X[t], z[t])
ok([s, S[2021]], [76, 46], .5); N14 = []
for be in (.95, .97):
    for th in (1, 2, 4):
        q = regle(de(2024), be, th); e = {t: vrai[t]-q(S[t-1]+X[t], z[t]) for t in range(2005, 2020)}; N14.append(q(S[2013]+X[2014], 2))
        assert all(e[t] < 0 for t in (2005, 2006, 2007, 2009, 2010)) and all(e[t] > 0 for t in (2014, 2015, 2016, 2018))
ok([min(N14), max(N14)], [49, 77], .5)
print("Chapitre 7 : tous les nombres sont confirmés.")
