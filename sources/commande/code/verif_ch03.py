"""Contrôle des nombres du chapitre 3. Lancer : python3 verif_ch03.py (demande numpy)"""
import csv, pathlib
import numpy as np
def ok(a, b, d): assert np.allclose(a, b, atol=d), (a, b)
ici = pathlib.Path(__file__).parent; lire = lambda f: {int(r["annee"]): r for r in csv.DictReader(open(ici/f))}
# un troupeau que l'on suit pas à pas, sans formule
def marche(c0, r, g, T, x=100., n=200000):
    d = T/n; c = c0
    for k in range(n):
        x = x*np.exp(r*d)-c*d*np.exp((r+g)*d/2); c *= np.exp(g*d)
        if x <= 0: return (k+1)*d, 0
    return T, x
ok(marche(12, .1, 0, 40)[0], 17.9, .03); ok(marche(8, .1, 0, 30)[1], 481.7, .1); ok(marche(10, .1, 0, 60)[1], 100, .01); ok(marche(11, .1, 0, 40)[0], 24, .05); ok(marche(9, .1, 0, 20)[1], 164, .2)
ok(marche(15, .1, -.05, 10)[1], 60.7, .1); ok(marche(5, .1, .05, np.log(2)/.05)[1], 200, .1); ok(np.log(2)/.05, 13.9, .05)
ok([100-8/.1, 20/8, 100/15], [20, 2.5, 6.67], .01); ok([100-9/.1], [10], 1e-9)
# le tir : le plus grand repas que l'on peut suivre longtemps
def tir(rho, th, T=150):
    a, b = 0, 100
    for _ in range(25): m = (a+b)/2; a, b = (a, m) if marche(m, .1, (.1-rho)/th, T, n=4000)[1] <= 0 else (m, b)
    return a
ok([tir(.1, 1), tir(.15, 1), tir(.05, 1), tir(.2, 2)], [10, 15, 5, 15], .02)
# Ouardia
t = (np.arange(400000)+.5)*1e-4; Y = lambda T: 100*np.sum(np.exp(-.05*t[t < T]))*1e-4; ok([Y(10), .05*Y(10), Y(20), .05*Y(20)], [787, 39.3, 1264, 63.2], .4); ok(marche(-100+39.35, .05, 0, 10, x=1e-9)[1], 787, .5)
# mine, forêt
ok([np.log(2)/.02, 28*np.exp(-.2), np.log(15)/.07, 400-21/.07], [34.7, 22.9, 38.7, 100], .06); ok(marche(30, .06, -.01, 60, x=400.)[0], 38.7, .05); ok(marche(28, .06, -.01, 20, x=400.)[1], 400*np.exp(-.2), .05)
# le mur
def mur(u, T=400, d=.01):
    x = 0
    for k in range(int(T/d)): x += (1-x)*u(k*d)*d
    return x
ok([mur(lambda t: 1), mur(lambda t: .5), mur(lambda t: 1/(1+t))], [1, 1, .9975], .0002)
# l'Algérie
A = lire("algerie_tresors_1998_2024.csv"); v = {t: float(A[t]["brent"])*float(A[t]["production"])*.365/1000 for t in A}; P = sum(x/1.05**(t-1997) for t, x in v.items()); c = .05*P
ok([sum(v.values()), P, c, c/.05, .05*sum(v.values())], [1004, 496, 24.8, 496, 50.2], .6)
a = n = 0; H = {}
for t, x in v.items(): a = 1.05*a+x-c; n = n+x; H[t] = (a, .05*(n-x), n)
ok([min(h[0] for h in H.values()), H[2004][0], H[2024][0], H[2024][2]], [-81, -81, 496, 1004], .6); assert H[2007][0] < 0 < H[2008][0] and H[2000][1] < 1; ok(float(A[2024]["reserves"]), 68, .5)
E = lire("algerie_epargne_ajustee_2005_2019.csv"); ok([sum(float(E[t]["epargne"]) for t in E), sum(v[t] for t in E)], [600, 703], .6)
ok([2300*.03, 69e3/5.6, 1004*.03, 1004*.03*1e3/46.8, 46.8/5.6], [69, 12321, 30.1, 643.6, 8.36], .5)
print("chapitre 3 : tous les nombres sont confirmés")
