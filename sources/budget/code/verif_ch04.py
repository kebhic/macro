"""Contrôle des nombres du chapitre 4. Lancer : python3 verif_ch04.py (demande numpy)"""
import numpy as np
def ok(a, b, d): assert np.allclose(a, b, atol=d), (a, b)
# le chemin de l'argent, tour par tour
def che(prem, l, t, m):
    s = 0
    for _ in range(500): s += prem; prem *= l*(1-t)*(1-m)
    return s
ok([che(.6, .4, .25, .2), che(.32, .4, .25, .2), che(.8, .4, .25, .2), che(.28, .4, .25, .2)], [.79, .42, 1.05, .37], .004)
ok([che(.7, .5, .2, .25), che(.375, .5, .2, .25), che(.75, .5, .2, .25)], [1, .54, 1.07], .005); ok([che(.2, .5, .2, .2), che(.8, .5, .2, .2), 90/che(.8, .5, .2, .2)], [.29, 1.18, 76.5], .01)
# la banque centrale : le système, sans la formule
def ban(ph, p, ka, be=1): return np.linalg.solve([[1, -1, 0], [0, 1-p, ph-p], [-ka, 0, 1-be*p]], [1, 0, 0])[0]
ok([ban(1.5, .8, .02), ban(.8, .8, .02), ban(0, .8, .02), ban(0, .5, .02), ban(1.5, .7, .03), ban(0, .7, .03)], [.74, 1, 1.67, 1.04, .79, 1.30], .005); ok(ban(1.5, 0, .02), 1/1.03, 1e-9)
# le plafond
f = lambda k, x, e: (min(k*x, e), k*x); ok([*f(.8, 10, 3), *f(1.2, 10, 5)], [3, 8, 5, 12], 1e-9)
e = np.linspace(0, 20, 2000001); ok(np.minimum(8, e).mean(), 8-64/40, 1e-3)
# la flèche double, par tirage
r = np.random.default_rng(1); n = 4_000_000
def fl(k, b):
    u, w, z = r.standard_normal((3, n)); v = .6*z+.8*w; G = (b*u+v)/(1-b*k); Y = k*G+u; return np.cov(Y, G)[0, 1]/G.var(), np.cov(Y, z)[0, 1]/np.cov(G, z)[0, 1]
ok(fl(.5, .4), [.776, .5], .003); ok(fl(.5, -.4), [.086, .5], .003); ok(fl(.8, -.5)[0], .24, .003); ok(fl(.5, 0)[0], .5, .003)
# la coupe : on déroule les années
def an(k, d, t, c=.001):
    N = 1
    while (d-N*c*(1-t*k))/(1-k*c) >= d: N += 1
    return N
ok([an(k, .8, .25) for k in (.5, 1, 1.5)]+[an(1.2, 1.2, .3), an(.6, .521, .26), an(1.5, .521, .26)], [1, 2, 2, 3, 1, 2], 0)
s = lambda k, d, t: k*d/(1-t*k); ok([s(.5, .8, .25), s(1, .8, .25), s(1.5, .8, .25), s(1.2, 1.2, .3), s(1.5, .521, .26)], [.46, 1.07, 1.92, 2.25, 1.28], .006)
# l'Algérie
ok((52.1-2*(1-.26*.6))/(1-.6*.02), 51.0, .05); ok(1-.26*.6, .844, 1e-9); D = 1-.4*.74*.8; ok([D, 1-.3*D, 1-.6*D], [.763, .77, .54], .003); ok([100*(.2-.6), 100*(.4-1.2)], [-40, -80], 1e-9)
print("chapitre 4 : tous les nombres sont confirmés")
