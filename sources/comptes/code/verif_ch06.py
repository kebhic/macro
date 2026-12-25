"""Contrôle des nombres du chapitre 6 (résidence, erreurs, rue, miroir, fuite, Algérie, exercices). Lancer : python3 verif_ch06.py"""
import csv, os
import numpy as np
D_ = os.path.dirname(os.path.abspath(__file__)); A = np.array
def ok(a, b, d=.051): assert np.allclose(a, b, atol=d), (a, b)
E = lambda a, x, y: (A(a)*(A(y)-A(x))).sum()
ok([E([5,-4,20],[1,0,0],[0,1,0]), 5+4+20], [-9,29], 0); ok(E([8,8],[1,0],[0,1]), 0, 0); ok(-(70-100), 30, 0)
def vrai(B, F, W, l): return [B+(1-l)*W, F-(1-l)*W, B+F]
ok(vrai(100-120+10, 7, 20, .6), [-2,-1,-3], 1e-9); ok(vrai(-10,7,30,.5), [5,-8,-3], 1e-9); ok(vrai(80-110+12,3,24,.25), [0,-15,-15], 1e-9); ok([100-132+30, 20-12, -120-12], [-2,8,-132], 0)
th = lambda M, X, c: 100*(1-M/((1+c)*X))
ok([th(44,50,.1), 100*(1-44/50), th(190,200,.1), th(54,60,.08)], [20,12,13.6,16.7]); ok([th(10.58,11.68,.08), th(10.58,11.68,.05), 1.08*11.68, 1.08*11.68-10.58], [16,14,12.61,2.0], .4)
a, b = A([3,-2,1,-3,2,-1]), A([-3,-2,-4,-2,-3,-4]); ok([a.mean(), b.mean(), b.std(ddof=1), b.std(ddof=1)/6**.5], [0,-3,.89,.37], .006); assert 3/(b.std(ddof=1)/6**.5) > 8
c = A([-3,-1,-4,-2]); ok([c.mean(), c.std(ddof=1), c.std(ddof=1)/2, c.mean()/(c.std(ddof=1)/2)], [-2.5,1.29,.65,-3.9], .04); ok(100/256, .4)
# prix de décembre 2026
ok([300*149.96, 300*276, 300*(276-149.96), 500*149.96, 500*276, 500*(276-149.96), 276/149.96-1], [44988,82800,37812,74980,138000,63020,.84], .01); ok(.95/.98-1, -.03, .001)
# deux balances
L = [{k: float(v) for k, v in l.items()} for l in csv.DictReader(open(D_+"/algerie_deux_balances_2021_2024.csv", encoding="utf-8"))]
S = A([l["ons_exportations"]-l["ons_importations"]+l["ons_revenus"]+l["ons_transferts"] for l in L]); e = A([l["dinars_par_dollar"] for l in L]); ba = A([l["ba_courant"] for l in L])
ok(S, [-129.6,2959.4,1160.4,-495.9]); ok(S/e, [-1.0,20.8,8.5,-3.7]); ok(S/e-ba, [3.5,1.4,2.0,-.8]); ok([sum([-1,20.8,8.5,-3.7]), ba.sum(), 6.1/4], [24.6,18.5,1.5], .03)
ok([8012.185/135.8, 55.55+3.86, 682.765/134.1, 342.08/134.1, 20.84/19.4-1], [59.0,59.4,5.1,2.6,.07]); ok([-5.1+3.1, 2.6-1.4], [-2,1.2], 1e-9)
ok([1.8/.3, 1.8/.3-1.8], [6,4.2], 1e-9); ok([4.2*134.1, 18*134.1], [563,2414], .5); ok([100*563.2/36103.5, 100*2413.8/36103.5], [1.6,6.7]); ok([35762.8+563, 14342+281.5, 100*281.5/14342], [36326,14623.5,2], .3)
ok(-5+12-9, -2, 0)
print("chapitre 6 : tous les nombres sont confirmés")
