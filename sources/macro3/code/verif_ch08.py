"""Contrôle des nombres du chapitre 8 (choix, chemin, rebours, hasard, impôt, rente, exercices). Lancer : python3 verif_ch08.py"""
import csv, os
import numpy as np
D = os.path.dirname(os.path.abspath(__file__))
def ok(a, b, d=.051): assert np.allclose(a, b, atol=d), (a, b)
def route(a, x, n):
    o = [x]
    for _ in range(n): x = 1 + a - a/x; o.append(x)
    return o
ok([.3*400, 400/3/120, 1/.9], [120, 1.111, 1.111], .001); ok(route(.3, .29, 3), [.29, .266, .170, -.46], .004); ok(route(.3, .31, 6), [.31, .332, .397, .545, .749, .900, .966], .0006); ok(route(.4, .5, 3), [.5, .6, .733, .855], .0006); ok(route(.4, .35, 2), [.35, .257, -.16], .005); ok(route(.25, .3, 3), [.3, .417, .65, .865], .0006); ok(route(.25, .2, 1), [.2, 0], 1e-9)
# à rebours : par essais, sans la formule
def rebours(a, N, al=1/3):
    be = a/al; B = al; x = 0
    for _ in range(N): g = np.linspace(1e-4, .9999, 200001); x = g[(np.log(1-g) + be*B*np.log(g)).argmax()]; B = al*(1 + be*B)
    return x
ok([rebours(.3, n) for n in (0, 1, 2, 3, 5)], [0, .231, .281, .294, .2995], .0006); ok([rebours(.4, n, .5) for n in (1, 2, 3, 4)], [.286, .359, .384, .394], .0006)
# le plan a = 0,3 bat tous les plans constants et tous les plans d'Euler
def V(x, T=400, k=60.): 
    A = 400/120**(1/3); s = 0
    for t in range(T): y = A*k**(1/3); s += .9**t*np.log((1-x)*y); k = x*y
    return s
g = np.arange(.2, .4, .005); ok(g[np.argmax([V(x) for x in g])], .3, .0026)
ok([440*.3, 440*.7, 400*1.1**(1/3), 400*1.1**(1/9), 400*1.1**(1/27)], [132, 308, 413, 404, 401], .5); ok(np.linalg.eigvals([[1/3, 1], [0, 1/.3]]), [1/3, 10/3], 1e-9)
# impôt
y = 400*.8**.5; ok([y, .24*y, .76*y], [358, 86, 272], .5); ok([.76/.7, .76/.7*.8**.5], [1.086, .971], .0006)
# rente
def garde(r, N): return (1+r)**-N
R = [float(z["rente_pct_pib"]) for z in csv.DictReader(open(D + "/algerie_rente_2010_2021.csv"))]; ok([np.mean(R), max(R), min(R), R[-1]], [20.5, 28.6, 12.8, 22.6])
ok([4500/103.4, 2500/103.4, 12.2/.42, 12.2/(1.52*.365)], [43.5, 24, 29, 22], .25); ok([garde(.03, 43), garde(.03, 24), garde(.03, 29)], [.28, .49, .42], .005); ok([.2805*20.5, .4919*20.5], [5.8, 10.1]); ok([garde(.02, 29), garde(.05, 29)], [.56, .24], .005)
def fonds(H, r, N): 
    F = 0
    for _ in range(N): F = F*(1+r) + H*garde(r, N)
    return F, H*(1-garde(r, N))
F, X = fonds(100, .04, 20); ok([F, X, .04*F], [1359, 54.4, 54.4], .5); F, X = fonds(60, .03, 30); ok([F, X, 60-X, .03*F], [1176, 35.3, 24.7, 35.3], .5); ok([60*(1-garde(.03, 15)), garde(.03, 15)], [21.5, .642])
# exercices
ok([.38*200, .62*200, 1/.95], [76, 124, 1.053], .001); ok([4**2, 10*4, 40-16, 10*5-25, 3**2, 30-9, 21/24], [16, 40, 24, 25, 9, 21, .875], 1e-9); ok([100*1.2**.5, 100*1.2**.25, 100*1.2**.125], [109.5, 104.7, 102.3]); ok([16**1.5, 64*4, 192, 64*32**(1/3), .75*64*32**(1/3)], [64, 256, 192, 203, 152], .5); ok(1/(1-1/9), 1.125, 1e-9)
print("Chapitre 8 : tous les nombres sont confirmés.")
