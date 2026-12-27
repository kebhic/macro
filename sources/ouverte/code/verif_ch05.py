"""Contrôle des nombres du chapitre 5. Lancer : python3 verif_ch05.py (demande numpy)"""
import csv, numpy as np
def ok(a, b, d): assert np.allclose(a, b, atol=d), (a, b)
T = lambda R, mu, a: R/mu - a
ok([400/100, T(400, 100, 2), 20*100/10, 100/10], [4, 2, 200, 10], 1e-9)
# l'ombre, calculée en partant de loin, sans la formule
def ombre(be, al, mu, D0, fin=60, dt=.001):
    t = np.arange(0, fin, dt); D = D0+mu*t; s = np.empty_like(t); s[-1] = D[-1]/be
    for k in range(len(t)-1, 0, -1): s[k-1] = s[k]-dt*(be*s[k]-D[k])/al
    k = int(np.argmax(s >= 100)); return s[0], t[k], be*100-D[k]
ok(ombre(10, 20, 100, 600), [80, 2, 200], .2); ok(ombre(15, 45, 75, 900), [75, 5, 225], .2)
ok([100+3*75/15, T(900, 150, 2), T(600, 100, 2), T(400, 50, 2), T(750, 75, 3)-T(600, 75, 3)], [115, 4, 4, 6, 2], 1e-9)
# les trois zones : tous les équilibres, par énumération
def fins(n, w, R, c=1, G=4):
    g = lambda k: (G if k*w >= R else 0)-c; return [k for k in range(n+1) if (k == 0 or g(k) >= 0) and (k == n or g(k+1) <= 0)]
assert [fins(4, 50, R) for R in (40, 120, 250)] == [[4], [0, 4], [0]]; assert [fins(5, 30, R) for R in (25, 100, 160)] == [[5], [0, 5], [0]]
# le brouillard : on cherche le seuil par dichotomie, sans la formule
def seuil(S, c, G, eps=.02):
    def bord(x):
        a, b = 0., 1.
        for _ in range(80): m = (a+b)/2; a, b = (m, b) if np.clip((x-m+eps)/(2*eps), 0, 1) >= m else (a, m)
        return a
    lo, hi = -.5, 1.5
    for _ in range(80):
        x = (lo+hi)/2; gain = G*np.clip((bord(x)-x+eps)/(2*eps), 0, 1)-c; lo, hi = (x, hi) if gain > 0 else (lo, x)
    return S*bord(x)
ok([seuil(200, 1, 4), seuil(200, 2, 4), seuil(300, 1, 5), seuil(300, 2, 5)], [150, 100, 240, 180], .01); ok(seuil(200, 1, 4, .05), 150, .01)
ok([52*.5*15, 500/(52*15), 52*.2*10, 49000/(52*15)], [390, .6, 104, 63], .3)
# Algérie
V = {int(r['annee']): {k: float(x) for k, x in r.items()} for r in csv.DictReader(open('algerie_monnaie_coffre_2002_2025.csv'))}
R = lambda a: V[a]['reserves']; p = lambda a: 100*R(a)*V[a]['dollar']/V[a]['monnaie']; f = lambda a: R(a-1)-R(a)
ok([R(a) for a in (2013, 2016, 2020, 2022, 2025)], [194.7, 114.4, 48.9, 61.7, 52.5], .06); ok([p(a) for a in (2013, 2016, 2020, 2022, 2025)], [129, 91, 35, 38.2, 24.3], .5)
ok([f(2016), f(2015), R(2016)/f(2016), R(2015)/f(2015), R(2025)/f(2025), f(2025)], [30.3, 34.9, 3.8, 4.1, 3.3, 16], .06)
assert all(14 < f(a) < 17.5 for a in range(2017, 2021)); ok([22/f(2015)*12, 1-R(2020)/R(2013), R(2013)-R(2020)], [7.6, .75, 145.8], .05); ok([p(2025)/2, p(2013)/2], [12, 65], .4)
print("chapitre 5 : tous les nombres sont confirmés")
