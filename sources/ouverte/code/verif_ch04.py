"""Contrôle des nombres du chapitre 4. Lancer : python3 verif_ch04.py (demande numpy)"""
import csv, numpy as np
from math import log, sqrt
from datetime import date
def ok(a, b, d): assert np.allclose(a, b, atol=d), (a, b)
saut = lambda mu, k: mu*(1+1/k); vit = lambda dl, et: (dl+sqrt(dl*dl+4*dl/et))/2
# fil rouge, sans formule
def suivre(mu, et, dl, e, n):
    p, o = 0, []
    for _ in range(n): o.append((p, 6-(mu-p)/et, e)); g = (mu-p)/et; p += dl*(e-p); e -= g
    return o
ok(suivre(10, 2, .25, 20, 4), [(0, 1, 20), (5, 3.5, 15), (7.5, 4.75, 12.5), (8.75, 5.375, 11.25)], 1e-9); ok(suivre(10, 2, .25, 20, 30)[-1][2], 10, 1e-3)
assert suivre(10, 2, .25, 21, 13)[-1][2] > 11 and suivre(10, 2, .25, 19, 13)[-1][2] < 9
ok([saut(10, 1), vit(.25, 2), vit(.1, 2), 1+1/(2*vit(.1, 2)), log(.5)/log(1-vit(.1, 2))], [20, .5, .28, 2.8, 2.1], .05)
S = lambda mu, k, fb: mu*(k+1)/(k+fb); ok([S(10, 1, .3), S(10, 1, 1.5), S(10, 1, .6), S(8, 1, .5)], [15.4, 8, 12.5, 10.7], .04)
ok([.75*20, 3+2+1, 4+3+2+1-7], [15, 6, 3], 1e-9)
# exercices
ok([saut(6, 1.5), 6/3, 6+4*.5, saut(10, .4), log(.5)/log(.8), vit(.2, 4), 1+1/(4*vit(.2, 4)), 1/(2*2)], [10, 2, 8, 35, 3.1, .345, 1.72, .25], .01)
ok([saut(8, 1), 8/2.5, 8*.4, 6-3.2*.6, 8+8*.6, .4*16], [16, 3.2, 3.2, 4.1, 12.8, 6.4], .03)
# Algérie : change et prix
C = {int(r['annee']): r for r in csv.DictReader(open('algerie_change_prix_1970_2024.csv'))}
v = lambda k: np.std([100*log(float(C[t][k])/float(C[t-1][k])) for t in range(2003, 2025)], ddof=1); ok([v('dollar'), v('prix_algerie'), v('dollar')/v('prix_algerie')], [6.6, 2.2, 3], .1)
# rue et banque
R = list(csv.DictReader(open('algerie_euro_rue_banque_2017_2024.csv'))); a, b = [np.array([float(r[k]) for r in R]) for k in ('rue', 'banque')]
ok(100*(a/b-1), [62, 54, 56, 45, 33, 46, 55, 81], .7); g = lambda x: 100*(x[1:]/x[:-1]-1); ok([g(a).std(ddof=1), g(b).std(ddof=1), g(a)[-1], 100*(b[4]/b[2]-1)], [5.3, 6.9, 15, 20], .5); ok([g(a).std(ddof=1), g(b).std(ddof=1)], [5.3, 6.9], .05)
D = {int(r['annee']): r for r in csv.DictReader(open('algerie_reserves_dollar_2002_2025.csv'))}; ok(b, [float(D[t]['dollar'])*float(D[t]['euro_en_dollars']) for t in range(2017, 2025)], .1)
A = {r['date']: float(r['euro']) for r in csv.DictReader(open('algerie_euro_rue_2025_2026.csv'))}; but = np.mean([x for d, x in A.items() if d >= '2026-06'])
ok([but, max(A.values())-260, 276-260, 32/16, 27/11], [276, 32, 16, 2, 2.45], .2)
print("chapitre 4 : tous les nombres sont confirmés")
