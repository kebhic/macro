"""Contrôle des nombres du chapitre 3. Lancer : python3 verif_ch03.py (demande numpy)"""
import csv, os
import numpy as np
D0 = os.path.dirname(os.path.abspath(__file__))
def ok(a, b, d): assert np.allclose(a, b, atol=d), (a, b)
ok([30+40+10, 30+40+100, 50+30+20-10, 90+15+5], [80, 170, 90, 110], 0)
# qui peut être sauvé
def s(R, K, D): return R+K-D, (D-R)/K, (R+K-D)/(D-R)
ok(s(10, 100, 100), [10, .9, .111], .001); ok(s(10, 85, 100)[0], -5, 0); ok(s(8, 92, 90), [10, .891, .122], .001); ok(s(5, 75, 70), [10, .867, .154], .001)
def fin(w, R, K, D, rho): return K-(1-w)*D-(1+rho)*(w*D-R)
w = np.linspace(.1, 1, 50); ok(fin(w, 10, 100, 100, .05).min(), 5.5, 1e-9); assert (np.diff(fin(w, 10, 100, 100, .05)) < 0).all(); assert fin(1, 10, 85, 100, 0) < 0
ok([.05*90, .03*90, (1/.6-1)*90, 1/.6-1, .06*82, 10-.06*82, .04*65, 5/70+10/70, (10+60)/100], [4.5, 2.7, 60, .667, 4.9, 5.1, 2.6, .214, .7], .03)
# couloir
def r(X, m, b, h): return b+np.clip((m-X)/(2*m), 0, 1)*(h-b)
ok([r(0, 10, 1, 5), r(5, 10, 1, 5), r(10, 10, 1, 5), r(-10, 10, 1, 5), 2+.3*4, r(-4, 20, 2, 6), r(-10, 20, 2, 6), 1+3/3], [3, 2, 1, 5, 3.2, 4.4, 5, 2], 1e-9)
ok(20*(1-2*(5-2)/4), -10, 1e-9)
# devises
ok([30/.2, 90/5, 90*.8, 30/.5, 45/2, 60/.4, 150*.6, 1-15/22.5], [150, 18, 72, 60, 22.5, 150, 90, 1/3], 1e-9)
# Algérie
t = {int(q['annee']): {k: float(v) for k, v in q.items()} for q in csv.DictReader(open(D0+'/banque_algerie_2020_2024.csv'))}
for q in t.values(): ok(q['exterieur']+q['etat']+q['banques']+q['autres'], q['base'], .11)
d = lambda a: [t[a][k]-t[a-1][k] for k in ('exterieur', 'etat', 'banques', 'autres', 'base')]
ok(d(2024), [1854, 2254, -1299, -1997, 813], 1); ok(d(2023), [757, -942, -5, 449, 259], 1); ok(d(2021)[2], 1474, 1); ok(d(2024)[4]/t[2023]['base'], .09, .005)
ok([2.5/4.5, 1295.3/178.7, 712+270, 982/333.2], [.56, 7.2, 982, 2.95], .05)
B = 16246.4-1295.3; ok([B, 11256.5+7306.6, B/(11256.5+7306.6), 2071/B, 11327.2/B], [14951, 18563, .81, .14, .76], .6); ok([B/18563.1, 2071/B, 11327.2/B], [.81, .14, .76], .005)
print("chapitre 3 : tous les nombres sont confirmés")
