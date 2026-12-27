"""Contrôle des nombres du chapitre 3. Lancer : python3 verif_ch03.py (demande numpy)"""
import csv, numpy as np
from math import log
def ok(a, b, d): assert np.allclose(a, b, atol=d), (a, b)
# la chaîne : le parent essaie tous les héritages
def her(Yp, Ye, R=1.5, be=.8):
    b = np.linspace(0, Yp-1, 1000001); return b[np.argmax(np.log(Yp-b)+be*np.log(Ye+R*b))]
D = lambda Ye, d: her(100+d, Ye-1.5*d)
ok([D(60, 0), D(60, 10), 100-D(60, 0), D(150, 0), D(150, 10), D(150, 20), 20-D(150, 20)], [22.2, 32.2, 77.8, 0, 0, 8.9, 11.1], .05)
ok([her(80, 40, 1.25, .6), her(85, 40-6.25, 1.25, .6), her(80, 70, 1.25, .6), her(88, 60, 1.25, .6)], [10, 15, 0, 3], .01)
# l'horizon, en additionnant
t = np.arange(1, 20001.); th = lambda mu, r: 1-np.sum(r*(1-mu)**(t-1)*np.exp(-t*log(1+r)))
ok([th(.02, .04), th(.1, .04), th(0, .04), th(.03, .03)], [1/3, .714, 0, .5], .001); ok([60/3, 60*.714], [20, 43], .2); ok([.9**4, 1-.98**20], [.66, .33], .006)
# le travail : on essaie toutes les heures, puis on cherche l'impôt
h = np.linspace(0, 1.2, 120001); L = lambda T: h[np.argmax((1-T)*h-h**3/3)]
ok([L(.2), L(.1), L(.318)], [.894, .949, .826], .001); R = lambda T: T*(1-T)**.5; T = np.linspace(.2, .5, 300001); T = T[np.argmin(abs(R(T)-(2*R(.2)-R(.1))))]
ok([T, R(.2), R(.1), R(T)], [.318, .179, .095, .263], .0006); ok([.949/.894, .826/.894, (.9487+.8256)/(2*.8944)], [1.06, .92, .992], .004)
# le mélange
psi = lambda l, m, th: (1-l)*(1-m*th); ok([psi(.4, .05, 1/3), psi(.4, .05, 1), psi(0, .05, 1/3)], [.59, .57, .98], .004); ok(50+.05*30, 51.5, 0)
# le larron, dans un monde inventé
g = np.random.default_rng(1); n = 2_000_000
def monde(ps, al, b, Vx, Vv):
    x, v, w = g.standard_normal((3, n)); x *= Vx**.5; G = al*x+v*Vv**.5; A = -ps*G+b*x+w; X = np.c_[np.ones(n), G, x]
    return np.polyfit(G, A, 1)[0], np.linalg.lstsq(X, A, rcond=None)[0][1]
ok(monde(.6, 1, .7, 3, 1), [-.075, -.6], .003); ok(monde(.5, 1, .4, 2, 2), [-.3, -.5], .003)
G0, e = g.standard_normal((2, n)); e *= .5; G = G0+e; ok(np.polyfit(G, G0*(1-.3)-G, 1)[0], -.3-.7*.2, .003)
# l'Algérie
Z = np.array([[float(r[k]) for k in ('annee', 'etat', 'pays', 'brent')] for r in csv.DictReader(open('algerie_soldes_brent_2000_2025.csv'))])
dG, dA, dP = np.diff(Z[:, 1]), np.diff(Z[:, 2]-Z[:, 1]), np.diff(Z[:, 3])
def mco(y, *X):
    X = np.column_stack([np.ones(len(y)), *X]); b = np.linalg.lstsq(X, y, rcond=None)[0]; e = y-X@b; s = e@e/(len(y)-X.shape[1]); return b, np.sqrt(np.diag(s*np.linalg.inv(X.T@X))), 1-e@e/np.sum((y-y.mean())**2)
b, s, r = mco(dA, dG); ok([b[1], s[1]], [-.09, .17], .005); assert len(dG) == 25
b, s, r = mco(dA, dG, dP); ok([*b, *s[1:], r], [-.91, -.518, .193, .16, .04, .48], .005); k = mco(dP, dG)[0][1]; ok([k, b[2]*k, b[1]+b[2]*k], [2.24, .43, -.09], .005); ok(10*mco(dG, dP)[0][1], 1.6, .05)
u = [mco(*(np.delete(z, i) for z in (dA, dG, dP)))[0][1] for i in range(25)]; ok([min(u), max(u)], [-.63, -.40], .006); assert Z[1+np.argmax(np.abs(np.array(u)-b[1])), 0] == 2025
i = list(Z[1:, 0]).index(2024); ok([dG[i], dP[i], dA[i], b@[1, dG[i], dP[i]]], [-8.5, -1, 4.8, 3.3], .05); ok([.52*4, 4-.52*4, .518-.32, .518+.32], [2.1, 1.9, .20, .84], .03)
print("chapitre 3 : tous les nombres sont confirmés")
