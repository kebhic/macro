"""Contrôle des nombres du chapitre 2. Lancer : python3 verif_ch02.py (demande numpy)"""
import csv, os
import numpy as np
D0 = os.path.dirname(os.path.abspath(__file__)); L = np.log
def ok(a, b, d): assert np.allclose(a, b, atol=d), (a, b)
R = [r for r in csv.DictReader(open(D0+'/algerie_volumes_2021_2024.csv')) if r['tableau'] == 'secteurs']
G = {(r['poste'], int(r['annee'])): (float(r['prix_precedents'])/1e3, float(r['prix_courants'])/1e3) for r in R}
S = ['Services','Hydrocarbures','Agriculture et pêche','Construction','Industrie',"Production et distribution d'électricité, de gaz"]; Y = 'Produit Intérieur Brut'; H = S[1]
ok([[100*G[s,a][1]/G[Y,a][1] for a in range(2021,2025)] for s in S], [[46.6,41.2,43.7,44.8],[16.8,25.7,19.1,17.0],[11.2,10.6,13.4,14.0],[13.7,12.0,12.8,13.3],[4.3,4.2,4.4,4.6],[1.5,1.2,1.3,1.3]], .051)
ok([100*G[H,a][0]/G[Y,a][0] for a in (2022,2023,2024)], [16.2,25.5,18.2], .051)
v = lambda s,a: G[s,a][0]/G[s,a-1][1]; p = lambda s,a: G[s,a][1]/G[s,a][0]
ok([v(H,2022),p(H,2022),v(Y,2022),p(Y,2022)], [.998,1.944,1.036,1.229], .001); ok([v(H,2022)/v(Y,2022), p(H,2022)/p(Y,2022)], [.963,1.582], .001); ok(16.84*1.524, 25.7, .05)
ok([v(H,2023),p(H,2023),v(Y,2023),p(Y,2023)], [1.0365,.756,1.0413,1.010], .0006); ok(1.0365/1.0413*.756/1.010, .745, .001); assert v('Services',2022) > 1.04
ok([(G[H,2022][1]-G[H,2021][1])/G[Y,2021][1]*100, (G[Y,2022][1]/G[Y,2021][1]-1)*100], [15.8,27.3], .06)
for a, q, n in ((2024,[47.2,17.9,14.7,14.0,4.9,1.3],3.35), (2022,[43.4,27.0,11.2,12.6,4.4,1.3],3.42)):
    x = np.array([G[s,a][1] for s in S]); x /= x.sum(); ok(100*x, q, .06); ok(1/(x**2).sum(), n, .03)
d = np.array([[float(z) for z in r.values()] for r in csv.DictReader(open(D0+'/algerie_public_prive_1999_2021.csv'))]); u, w = d[:,1], d[:,2]; o = w/u; pt = 100*w/(u+w); i = lambda a: a-1999
ok([o[0], o[i(2010)], 100*L(o[i(2010)]/o[0])/11, o[i(2010)]**2/o[0]], [3.07,5.66,5.6,10.4], .05); ok(100*(o[i(2010)]**2/o[0])/(1+o[i(2010)]**2/o[0]), 91.3, .06); ok([pt[0],pt[i(2012)],pt[-1]], [75.4,88.0,87.9], .06)
ok([100*L(w[-1]/w[i(2012)])/9, 100*L(u[-1]/u[i(2012)])/9], [6.4,6.5], .06)
f = lambda s: (16*s*s+(1-s)**2)**.5; ok([100/17, f(.2), f(.4), 135/9.45], [5.9,1.13,1.71,14.3], .05); ok(L(.8*.4/.6/.2)/.04, 24.5, .05)
ok([1359803/312959, 587494/625069, 312959*587494/625069, 1359803/(312959*587494/625069), 762769/225449, 100*L(762769/225449)/18], [4.3,.940,294147,4.6,3.4,6.8], .06)
ok([345902+278576+591, 345902+241001+591, 80531-19179+12088, 720495+37932-4799+9141, 109496+169080], [625069,587494,73440,762769,278576], 0)
ok([100*(519526/410959-1), 100*((519526-70626)/410959-1), 100*37932/720495, 100*4799/720495, 720495/4799, (3307821-1359580)/1359803, 934250*.022-932], [26.4,9.2,5.3,.7,150,1.4,19621], .5)
A = np.array([2455.37,2125.75,2688.32,2620.94,488.95,256.60]); T = {r['poste']: float(r['prix_courants'])/1e3 for r in csv.DictReader(open(D0+'/algerie_volumes_2021_2024.csv')) if r['tableau'] == 'production' and r['annee'] == '2021'}
B = np.array([T[k] for k in ('Construction','Transports et communications','Agriculture et pêche',"Commerce, réparations automobiles et d'articles domestiques",'Industries alimentaires et du tabac','Hôtels et restaurants')])
ok(100*(B/A-1), [40,34,5,5,-3,-20], .6); ok([A.sum(),B.sum(),100*(B.sum()/A.sum()-1)], [10635.9,12527.9,18], .3); e = B-A; ok(e, [986,713,138,120,-13,-52], .6); ok(100*e/e.sum(), [52,38,7,6,-1,-3], .6); ok(e[2]+e[3], 258, .5); ok(e[4]+e[5], -65, .5)
ok(100*T["Commerce, réparations automobiles et d'articles domestiques"]/G[Y,2021][1], 10.9, .1)
ok([190+832, 304/1177.6*100, .95/1.022, 1177.6/1022, 1.6/(1177.6/1022), .2582/.2, 2.25/38.25*100], [1022,25.8,.930,1.152,1.389,1.291,5.9], .02)
print("chapitre 2 : tous les nombres sont confirmés")
