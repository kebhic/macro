"""Contrôle des nombres du chapitre 6. Lancer : python3 verif_ch06.py (demande numpy)"""
import numpy as np
def ok(a, b, d): assert np.allclose(a, b, atol=d), (a, b)
# la faim de janvier : deux vies, année par année
t = np.arange(6000)
def tr(a, b): return np.sum(b**t*np.log(np.where(t % 2 == 0, 1+a, 1-a)))
def seuil(a):
    x, y = .01, .9985
    for _ in range(60):
        m = (x+y)/2; x, y = (m, y) if tr(a, m) > 0 else (x, m)
    return x
ok([seuil(a) for a in (.05, .2, .4)], [.95, .82, .66], .005); assert tr(.2, .9) < 0 < tr(.05, .9) and tr(.4, .7) < 0 < tr(.4, .6)
g = np.linspace(.01, .95, 400); b = np.log(1+g)/-np.log(1-g); assert (np.diff(b) < 0).all()
# la peur : on cherche R par balayage, sans la formule
def peur(D, A, B):
    R = np.linspace(A, B, 4_000_001); W = R*(B-R)/(B-A); r = R[np.where(W >= D)[0][-1]]; return r, r/D-1, (r-A)/(B-A)
ok(peur(50, 60, 100), [72.4, .447, .309], .05); ok(peur(50, 60, 100)[1:], [.45, .31], .005); ok(peur(55, 60, 100), [67.3, .224, .183], .03); ok(peur(37.5, 60, 100), [81.6, 1.177, .54], .03); ok(peur(48, 50, 90), [55.2, .151, .131], .05)
def suite(p, D=50, A=60, B=100):
    for _ in range(40):
        if p >= 1: return 1
        p = min(1, max(0, (D/(1-p)-A)/(B-A)))
    return p
assert suite(.30) == 0 and suite(.32) == 1
R = peur(50, 60, 100)[0]; h = 1e-6; f = lambda p: (50/(1-p)-60)/40; p = (R-60)/40; ok((f(p+h)-f(p-h))/2/h, R/(100-R), 1e-3)
# la limite
L = lambda c, r, e: sum(c*((1-e)/(1+r))**j for j in range(5000)); ok([L(.05, .1, .1), L(.05, .1, .02), L(.05, .3, .1), L(.08, .2, .2)], [.275, .4583, .1625, .24], .0005); ok([L(.05, .1, 1)], [.05], 1e-9)
# effacer
def recu(D, T, G, c): return min(D, T+G) if max(T+G-D, 0)-c >= max(T-D, 0) and T+G-D-c > 1e-9 else min(D, T)
ok([recu(100, 60, 30, 10), recu(75, 60, 30, 10), recu(77.5, 60, 30, 10), recu(75+25/4, 60, 30, 10)], [60, 75, 77.5, 60], 1e-9); ok([recu(200, 90, 60, 20), recu(120, 90, 60, 20), recu(136, 90, 60, 20)], [90, 120, 90], 1e-9)
ok([100*(1.04/1.08)**10, (1.05/1.07)**15], [69, .753], .5); ok((1.05/1.07)**15, .753, .001)
# chez soi
G = lambda D, th, s, k: th*D-s*th*D-k*s*th*D; ok([G(100, .45, .2, 1.5), G(100, .45, 1, 1.5), G(1, 1, .625, .6), G(1, 1, .4, 1.5)], [22.5, -67.5, 0, 0], 1e-9); ok([.45*30, .12/.4], [13.5, .3], 1e-9)
# l'Algérie
X = 25.8/2.187; ok([X, .674*X, X-.674*X, .674*X+10-X, 25.8/3, 25.8/11], [11.8, 8.0, 3.8, 6.2, 8.6, 2.3], .06)
s = 1-1.1/48.5; ok([s, (1-s)/s, .228/.45, .42*48.5/20, 26.275/49.9456, 6.898/269.3223], [.977, .023, .507, 1.0185, .526, .0256], .001)
print("chapitre 6 : tous les nombres sont confirmés")
