"""Contrôle des nombres du chapitre 5 (tri, erreurs de case, sondage, absents, Algérie, exercices). Lancer : python3 verif_ch05.py"""
import csv, os
import numpy as np
D_ = os.path.dirname(os.path.abspath(__file__)); A = np.array; R = np.sqrt
def ok(a, b, d=.051): assert np.allclose(a, b, atol=d), (a, b)
marge = lambda p, n, e=1: 200*R(e*p*(1-p)/n)
obs = lambda u, a, b: (1-a)*u+b*(1-u)
# tri : (heures, cherche, disponible)
def tri(h, *P):
    c = ["E" if x[0] >= h else "U" if x[1] and x[2] else "I" for x in P]; return c.count("E"), c.count("U"), c.count("I")
M = [(40,0,0),(3,1,1),(0,1,1),(10,0,0),(0,0,1)]; ok(tri(1, *M), [3,1,1], 0); E, U, _ = tri(10, *M); ok(U/(E+U), .5, 0); ok([200/3, 25], [67, 25], .5)
# erreurs
ok([obs(10,0,0), .8*10, .05*90, .8*10+.05*90, (12.5-5)/.75], [10,8,4.5,12.5,10], 1e-9); ok([.75*8+.04*92, (9.68-4)/.71, (14-6)/.84, 14-9.5], [9.68,8,9.5,4.5]); ok(2*.05*.95, .095, 1e-9)
# sondage
ok(R(.09/1000), .0095, 5e-5); ok([marge(.1,1000), 10-marge(.1,1000), 10+marge(.1,1000)], [1.9,8.1,11.9]); ok([99000/99999, 9999000/9999999], [.99,.9999], 1e-4); ok([marge(.1,4000), marge(.1,10000)], [.95,.6], .002)
ok([1+3*.2, 1000/1.6, marge(.1,625)], [1.6,625,2.4], 1e-9); ok(1/R(10000), .01, 1e-12); ok([1/(1-.8), R(5)], [5,2.2])
# vérification exacte du théorème 1 sur une petite population
from itertools import combinations
x = A([1,1,0,0,0,0,0]); m = A([x[list(c)].mean() for c in combinations(range(7), 3)]); p = x.mean(); ok([m.mean(), m.var()], [p, p*(1-p)/3*4/6], 1e-12)
ok([.2*(11-6), .8*11+.2*6, .2*25+.8*5, .4*25+.6*5], [1,10,9,13], 1e-9); ok([900/60, 900/100], [15,9], 0)
# Algérie
L = list(csv.DictReader(open(D_+"/algerie_emploi_2014_2024.csv", encoding="utf-8")))
for l in L:
    if l["actifs"] and l["chomeurs"]: a, o, c, t = [float(l[k]) for k in ("actifs","occupes","chomeurs","taux_publie")]; ok(o+c, a, 1.01); ok(100*c/a, t)
ok([marge(.1,1e4,2), R(2)*marge(.1,1e4,2)], [.85,1.2]); ok([10.6-9.8, 11.7-11.4, 12.3-10.5], [.8,.3,1.8], 1e-9)
ok([1759-337, 142200/13814, 13814-1422, 33700/12392, 33700/13814], [1422,10.3,12392,2.7,2.4])
ok([36103.5/12.055, .61*12.055, 36103.5/(.61*12.055)], [2995,7.35,4910], .6); ok([12730-12463, 11281-11001, 1449-1462], [267,280,-13], 0)
# exercices
ok([marge(.12,2500), 4000/1.9, .7*12+.3*6, 1.8, .3*20+.7*8, .5*20+.5*8], [1.3,2105,10.2,1.8,11.6,14], .3); ok([1200/30, 1260/40, 31.5/40-1, 1200/50, 1260/50, 25.2/24-1], [40,31.5,-.21,24,25.2,.05], .003)
ok(marge(.1,7200)*R(2), 1, 1e-9); ok(marge(.1,14400,2)*R(2), 1, 1e-9); ok([marge(.14,2000), marge(.14,2000,1.75)], [1.55,2.05]); ok([marge(.105,1e4,2)*R(2), 11.2-9.9, 10.5-9.9, 10.5-11.2], [1.2,1.3,.6,-.7])
print("chapitre 5 : tous les nombres sont confirmés")
