"""Contrôle des nombres du chapitre 3. Lancer : python3 verif_ch03.py (demande numpy)"""
import csv, numpy as np
from math import log
def ok(a, b, d): assert np.allclose(a, b, atol=d), (a, b)
def jum(G, M, s=.4, d=500, a=.5, h=1000, G2=0, M2=0): return np.linalg.solve([[s, 0, d, -1], [0, s, d, 1], [a, 0, -h, 0], [0, a, -h, 0]], [G, G2, M, M2])
def anc(Ga, Gb, s=.4, m=.1, d=500, a=.5, h=1000): return np.linalg.solve([[s+m, -m, d], [-m, s+m, d], [0, a, -h]], [Ga, Gb, 0])
ok(jum(20, 0), [15.4, 15.4, .0077, -10], .02); ok(jum(0, 10)[:2], [13.8, -6.2], .05); ok(jum(0, 10, M2=10)[:2], [7.7, 7.7], .01)
ok(jum(20, 0, G2=20)[0], 20000/650, 1e-6); ok(jum(20, 0, G2=20)[3], 0, 1e-9)
s, d, a, h = .4, 500, .5, 1000; ok(jum(0, 10)[:2], [(s*h+2*a*d)*10/(2*a*(s*h+a*d)), -s*h*10/(2*a*(s*h+a*d))], 1e-9)
ok(jum(30, 0), [23.1, 23.1, .0115, -15], .03); ok(jum(0, 20)[:2], [27.7, -12.3], .02)
ok(anc(0, 20)[:2], [-7.7, 25.6], .05); ok(anc(20, 0)[:2], [38.5, 5.1], .05); ok(anc(0, 39)[:2], [-15, 50], 1e-6); ok(anc(0, 39, d=100)[:2], [7.2, 72.2], .05)
z = anc(0, 20); ok(z[0]/z[1], (.1-.25)/.5, 1e-9)
# dette
D = lambda b, f, F, k, x: (b-f*F/100)*x/k
ok([D(1, .5, 100, .5, 10), D(1, .5, 300, .5, 10), D(1, .5, 200, .5, 10), D(2, .4, 300, .5, 10), 200/.4], [10, -10, 0, 16, 500], 1e-9)
# rôles
rho = lambda k, m=.1, d=500, q=.5: m*d/(q*k+m*d); ok([rho(200), rho(400), rho(400)**3, log(100)/log(3)], [1/3, .2, .008, 4.2], .01)
def tours(bon, n):
    r, o = 0, []
    for _ in range(n):
        if bon: g = 20+500*r; r = .1*g/150
        else: g = 150*r/.1; r = (g-20)/500
        o.append(100*r-2)
    return o
ok(tours(True, 3), [-.67, -.22, -.07], .01); ok(tours(False, 3), [-6, -18, -54], 1e-6); ok([.1*40/200, 20+500*.02, .1*30/200, 15+7.5], [.02, 30, .015, 22.5], 1e-9)
# valises
ok([60*150/30000, 1.4*.3, 46.1*135/20000, 1.5*46.1*135/20000], [.30, .42, .31, .47], .004)
# sujet A
q = dict(s=.25, d=400, a=.5, h=800); ok(jum(40, 0, **q), [40, 40, .025, -20], 1e-6); ok(jum(0, 10, **q)[:2], [15, -5], 1e-6); u = anc(0, 40, m=.1, **q); ok(u[0]/u[1], -.43, .002)
# Algérie
L = lambda f: {int(r['annee']): {k: float(v) for k, v in r.items()} for r in csv.DictReader(open(f))}
A = L('algerie_dette_exterieure_1980_2024.csv'); w = lambda t: A[t]['dette']*A[t]['dollar']; g = lambda a, b, k: A[b][k]/A[a][k]
ok([A[1988]['dette'], A[1995]['dette'], g(1988, 1995, 'dette'), g(1988, 1995, 'prix'), w(1995)/w(1988), w(1995)/w(1988)/g(1988, 1995, 'prix')], [26.1, 33.0, 1.27, 4.27, 10.2, 2.4], .06); ok([w(1988), w(1995), w(1994)], [154, 1575, 1060], .6)
p = lambda t: 100*A[t]['dette']/A[t]['pib']; ok([p(1988), p(1995), p(2024), A[2024]['dette']], [44, 79, 2.6, 6.9], .3); assert max(A, key=p) == 1995
ok([w(1995)/w(1994), g(1994, 1995, 'prix'), w(1995)/w(1994)/g(1994, 1995, 'prix')], [1.486, 1.298, 1.14], .006)
V = L('algerie_monnaie_coffre_2002_2025.csv'); f = lambda t: 100*V[t]['reserves']*V[t]['dollar']/V[t]['monnaie']
ok([f(2025), f(2013), V[2025]['monnaie'], V[2013]['monnaie'], 100*52.453*129.55/28387], [24, 129, 28387, 11942, 24], .6)
print("chapitre 3 : tous les nombres sont confirmés")
