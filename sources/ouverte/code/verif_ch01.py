"""Contrôle des nombres du chapitre 1. Lancer : python3 verif_ch01.py (demande numpy)"""
import csv, numpy as np
from math import log, exp, sqrt
def ok(a, b, d): assert np.allclose(a, b, atol=d), (a, b)
# bande
ok([150*5/600, 600*1.2, 750-720, 120/1.2, 120*1.2, 1.2**2], [1.25, 720, 30, 100, 144, 1.44], 1e-6)
ok([1040/900, 1040-900*1.15, 112.5/1.15, 112.5*1.15, 160/1.02, 160*1.02, 140*1.07], [1.156, 5, 97.8, 129.4, 156.9, 163.2, 149.8], .05)
# retour
ok([.5**(1/3), .5**(1/5), 20*.85, 20*.85**5, 20*.85**10, 1/sqrt(1-.85**2)], [.79, .87, 17, 8.9, 3.9, 1.9], .04)
ok([log(2)/-log(.8), 30*.8**5, log(2)/-log(.75), 1+.25*.75**4], [3.1, 9.8, 2.4, 1.08], .05)
# coiffeur
ok([.5**.6, .6**.5, .4**.5], [.66, .77, .63], .005)
# intérêt
ok([100*(1.08/1.05-1), 100*(1.03/1.02-1), 100*(1.05*1.03/1.02-1), 100*(1.08/1.05/(1.03/1.02)-1)], [2.9, 1.0, 6.0, 1.9], .05)
ok([100*(1.1/1.07-1), 100*(1.04/1.02-1), 100*(1.1/1.07/(1.04/1.02)-1)], [2.8, 2.0, .8], .05)
# facture
p = 275/150-1; ok([100*p, 150*(p-.05), 150*(p-.3), 100*(1-150/275)], [83, 117.5, 80, 45], .5)
p = 276/149.71-1; ok([100*p, 149.71*.79, 200*149.71, 200*275, 100*(1-149.71/275)], [84, 119, 29942, 55000, 46], .9)
# Algérie : change réel
d = {int(r['annee']): [float(r[k]) for k in ('dollar', 'prix_algerie', 'prix_usa')] for r in csv.DictReader(open('algerie_change_prix_1970_2024.csv'))}
q = {a: v[0]*v[2]/v[1] for a, v in d.items()}; q = {a: 100*v/q[1970] for a, v in q.items()}
g = [d[2024][i]/d[1970][i] for i in range(3)]; ok(g, [27.2, 75.4, 8.08], .05); ok([g[1]/g[2], q[2024]/100, q[1991]/q[1988]], [9.3, 2.9, 2.2], .06)
assert all(199 <= q[a] < 330 for a in range(1995, 2025)) and max(q[a] for a in range(1971, 1989)) < 102
base = lambda a: d[a][0]*(d[2024][1]/d[a][1])/(d[2024][2]/d[a][2])
ok([base(a) for a in (1970, 1990, 2000, 2010, 2021)], [46, 50, 121, 107, 145], .5)
ok([d[2024][1]/d[2000][1], d[2024][2]/d[2000][2], 75.26*2.934/1.822, d[2024][1]/d[1990][1], d[2024][2]/d[1990][2], 8.96*13.32/2.401], [2.934, 1.822, 121, 13.32, 2.401, 49.7], .3)
y = np.log([q[a] for a in range(1995, 2025)]); b = np.polyfit(y[:-1], y[1:], 1)[0]; ok(log(2)/-log(b), 5.3, .1)
# Algérie : niveau des prix
P = {r['pays']: (float(r['revenu']), float(r['ppa'])/float(r['change'])) for r in csv.DictReader(open('niveaux_prix_2024.csv'))}; assert len(P) == 180
X = np.log([v[0] for v in P.values()]); Z = np.log([v[1] for v in P.values()]); b, a = np.polyfit(X, Z, 1); s = np.std(Z-a-b*X, ddof=2)
f = lambda k: exp(a+b*log(P[k][0])); n = [v for u, v in P.values() if 14000 <= u <= 22000]; assert len(n) == 28
ok([P['DZA'][1], 1/P['DZA'][1], f('DZA'), np.median(n), P['TUN'][1], P['EGY'][1], P['MAR'][1], f('MAR'), 43.7/134.1], [.33, 3.07, .46, .41, .29, .14, .40, .415, .33], .006)
ok([43.7/f('DZA'), 134.05*1.7, 43.7/228, np.corrcoef(X, Z)[0, 1]**2], [95, 228, .19, .26], .3); assert -1 < (log(P['DZA'][1])-log(f('DZA')))/s < 0
assert sum(v[1] < 43.7/228 for v in P.values()) == 2
print("chapitre 1 : tous les nombres sont confirmés")
