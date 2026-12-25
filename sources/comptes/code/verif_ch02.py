"""Contrôle des nombres du chapitre 2 (ventes, double déflation, chaîne, pouvoir d'achat, erreurs, Algérie, exercices). Lancer : python3 verif_ch02.py"""
import csv, os
import numpy as np
D_ = os.path.dirname(os.path.abspath(__file__))
def ok(a, b, d=.051): assert np.allclose(a, b, atol=d), (a, b)
A = np.array
# ventes
q0, q1, p0, p1 = A([12,4]), A([10,6]), A([25,50]), A([30,60]); ok([p0@q0, p1@q1, p0@q1], [500,660,550], 0); ok([500/16, 660/16, 550/16, 550/500], [31.25,41.25,34.375,1.1], 1e-9)
# double et simple déflation
def dd(P, p, C): return P/p - sum(c/g for c, g in C)
ok([dd(660,1.2,[(264,1.5),(77,1.1)]), 660-264-77, 319/1.2, 100*(319/1.2/270-1), 100*(304/270-1)], [304,319,265.8,-1.5,12.6]); ok([480/430, 441.8/430, 264/1.5+304, 264/1.5+319/1.2, 550-70], [1.116,1.028,480,441.8,480], .06); ok([100*(480/430-1), 100*(441.833/430-1)], [11.6,2.8])
g = 341/246; ok([341*(1/g-1/1.2), g, 319/304], [-38.2,1.39,1.05], .04); ok(264/1.2+319/1.2, 485.8); ok(77/1.1-77/1.2, 5.8)
ok(100/2-60, -10)
# aller-retour
def LP(p0,p1,q0,q1): W = A([[p0@q0,p0@q1],[p1@q0,p1@q1]]); return W, W[0,1]/W[0,0], W[1,1]/W[1,0]
W, L, P = LP(A([10,10]),A([5,10]),A([10,10]),A([20,5])); ok(W, [[200,250],[150,150]], 0); ok([L, P, L/P, 1.25**6, 1.25**.5], [1.25,1,1.25,3.8,1.118], .02)
W, L, P = LP(A([4,4]),A([2,4]),A([10,10]),A([16,8])); ok(W, [[80,96],[60,64]], 0); ok([L, P, L/P], [1.2,1.067,1.125], .0006)
# pouvoir d'achat
def pa(D, X, M, d, x, m): v = D/d+X/x-M/m; Y = D+X-M; return v, Y, Y/d, (X-M)/d-(X/x-M/m), X*(1/d-1/x)+M*(1/m-1/d)
ok(pa(110,60,50,1,1.5,1), [100,120,120,20,20], 1e-9); r = pa(231,90,66,1.05,1.5,1.1); ok(r, [220,255,242.9,22.9,22.9]); ok(r[2]/200, 1.214, .001)
ok(-.4*-.02/.98*100, .8)
# exercices
ok([264/1.1+342/.95, 606/500, 606/600], [600,1.212,1.01], 1e-9); ok([110/40, 140/40, 140/110], [2.75,3.5,1.273], .001); ok([1500/1.5-1080/1.8, 420/1.5], [400,280], 1e-9)
ok([1.044*1.043*1.048, 1.141**(1/3)], [1.141,1.045], .0006)
ok([330/1.1-180/1.5-33/1.1, 117/1.1, 100*(117/1.1/120-1), 100*(270/220-1), 100*((120+117/1.1)/220-1), 150-213/1.1], [150,106.4,-11.4,22.7,2.9,-43.6])
# Algérie
h, j = {}, {}
for l in csv.DictReader(open(D_+"/algerie_volumes_2021_2024.csv", encoding="utf-8")): k = (l["tableau"], l["poste"], int(l["annee"])); h[k] = int(l["prix_precedents"])/1000; j[k] = int(l["prix_courants"])/1000
n = sum(1 for _ in open(D_+"/algerie_volumes_2021_2024.csv", encoding="utf-8"))-1; print(n, "lignes")
Y, HC, HY, DI, X, M, C, I = "Produit Intérieur Brut", "Produit Intérieur Brut hors hydrocarbures", "Hydrocarbures", "Dépense intérieure brute", "Exportations", "Importations", "Consommation finale des ménages", "Formation brute de capital fixe"
for d in (h, j):
    for an in range(2021, 2025):
        z = lambda t, k: d[t, k, an]
        ok(sum(v for (t,k,a),v in d.items() if t=="production" and a==an and k not in ("Sous Total", Y)), z("production",Y), .0011); ok(z("dépense",DI)+z("dépense",X)-z("dépense",M), z("dépense",Y), .0011); ok(z("secteurs",HY)+z("secteurs",HC), z("secteurs",Y), .0011)
def ch(t, k):
    v = 1
    for an in (2022,2023,2024): v *= h[t,k,an]/j[t,k,an-1]
    return v
S = "secteurs"; E = "dépense"
for k, vol, pr, niv in ((HY,2.2,41.7,4327),(HC,14.1,25.6,23870),(Y,11.8,28.3,28132)): v = ch(S,k); ok([100*v-100, 100*j[S,k,2024]/j[S,k,2021]/v-100], [vol,pr]); ok(v*j[S,k,2021], niv, .6)
ok([4228.0/4235.5, 8518.0/8218.3, 6354.8/6435.4], [.9982,1.0365,.9875], .0001); ok(4327.4+23869.9-28131.8, 65.5); ok(65.5/28132*100, .2, .04)
def prix(k): return [100*(j[E,k,a]/h[E,k,a]-1) for a in (2022,2023,2024)] + [100*(j[E,k,2024]/j[E,k,2021]/ch(E,k)-1)]
ok(prix(X), [67.3,-21.2,-8.4,20.8]); ok(prix(M), [11.3,-11.4,-2.6,-4.1]); ok(prix(DI), [10.2,5.2,4.8,21.5]); ok(prix(C)[1], 8.2)
v = [100*(h[E,Y,a]/j[E,Y,a-1]-1) for a in (2022,2023,2024)]; ok(v, [3.6,4.1,3.7]); r = [j[E,Y,a]/(j[E,DI,a]/h[E,DI,a])/j[E,Y,a-1] for a in (2022,2023,2024)]; ok([100*x-100 for x in r]+[100*np.prod(r)-100], [15.5,-.1,2.3,18.1]); ok([100*r[0]*r[1]-100], [15.4]); ok(100*(h[E,Y,2022]/j[E,Y,2021]*h[E,Y,2023]/j[E,Y,2022]-1), 7.9)
ok(33678.7/1.0524, 32002, .6); ok(100*(h[E,M,2023]/j[E,M,2022]-1), 16.1); m = 6718.8/.95; ok([m, 7586.8-m, 100*(7586.8-m)/32031.5, 4.13+1.606], [7072.4,514.4,1.6,5.7])
ad = [k for k in j if k[1].startswith("Administration publique")][0][1]; ok(100*(j["production",ad,2023]/h["production",ad,2023]-1), 12.5)
ok([14219.6/13685.8, 14901.7/14219.6, 36258.7/34608.3], [1.039,1.048,1.0477], .0006); ok(36103.5/1.0477, 34460, .6); ok([12707.7/1.08, 12100.5-12707.7/1.08, 100*334.1/33678.7, 3.65-.99], [11766.4,334.1,1.0,2.7]); ok(h[E,I,2024], 12100.5)
ok([26043.3+5893.8-5872.8, 28702.4+9863.0-6533.9, 25140.2+5897.0-5884.0], [26064.3,32031.5,25153.2]); ok(32031.5/1.1021, 29064, .6); ok(3000/25153.2*100, 11.9)
print("chapitre 2 : tous les nombres sont confirmés")
