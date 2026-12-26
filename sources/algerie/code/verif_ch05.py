"""Contrôle des nombres du chapitre 5. Lancer : python3 verif_ch05.py (demande numpy)"""
import csv, os
import numpy as np
D0 = os.path.dirname(os.path.abspath(__file__))
lire = lambda f: list(csv.DictReader(open(D0+'/'+f, encoding='utf-8')))
def ok(a, b, d): assert np.allclose(a, b, atol=d), (a, b)
H = {}
for r in lire('algerie_hydrocarbures_2020_2024.csv'): H.setdefault(r['produit'], []).append((float(r['valeur_musd']), float(r['volume'])))
H = {k: np.array(v) for k, v in H.items()}; P = {k: v[:,0]/v[:,1] for k, v in H.items()}; noms = list(H)
def part(i, j): return np.array([[(H[k][i,1]+H[k][j,1])/2*(P[k][j]-P[k][i]), (P[k][i]+P[k][j])/2*(H[k][j,1]-H[k][i,1])] for k in noms])/1e3
A = part(2, 4); ok(A, [[-3.18,-.24],[-.31,-.23],[-2.07,.46],[-.91,.02],[-2.12,.57],[-5.79,-.71]], .006); ok(A.sum(0), [-14.4,-.1], .05); ok(A[4:].sum(), -8.05, .01); ok(part(3, 4).sum(0), [-3.2,-2.05], .03)
T = sum(v[:,0] for v in H.values())/1e3; ok(T, [20.0,34.1,59.7,50.5,45.2], .05); assert H['gaz par tuyau'][2,0]+H['gaz liquéfié'][2,0] > H['pétrole brut'][2,0]
ok([146.3*-21.7, 92.85*-2.6, 11888.8-15309.4], [-3175,-241,-3421], 1); ok(3175/3416, .93, .005)
b = P['pétrole brut']; s = np.array([np.polyfit(b, P[k], 1)[0] for k in noms]); ok(s*10, [10,7.26,9.08,5.02,1.62,1.70], .02)
v = np.array([H[k][4,1] for k in noms]); L = s*v/100; liq, gaz = L[:4].sum(), L[4:].sum(); ok([liq, gaz, liq+gaz, liq+gaz*(1-9/24)], [3.0,3.1,6.1,4.9], .06); ok(v[4:].sum(), 1857, 1); ok(gaz*1e3/v[4:].sum(), 1.67, .01)
ok(1450+115.9*9.1+23.8*7.3+66.5*5, 3011, 1); ok([45.228/8.2, 3.0778/45.228, 6.1*(1-.068)], [5.5,.068,5.7], .05)
ok(100*P['gaz par tuyau']/P['gaz par tuyau'][0], [100,105.9,299.6,260.4,208.9], .1); ok(100*np.array([42.1,72.7,103.7,83.7,82.0])/42.1, [100,172.7,246.3,198.8,194.8], .05)
p = np.array([64.4,42.1,72.7,103.7,83.7,82.0]); h = np.array([33.244,20.016,34.058,59.738,50.496,45.228]); S = np.array([-16.911,-18.701,-4.513,19.406,6.475,-2.891]); ok(np.round(p*(1-S/h)), [97,81,82,70,73,87], 0)
C = np.array([[float(x) for x in r.values()] for r in lire('algerie_commerce_2003_2022.csv')]); y, B, X, M = C.T; seuil = B*M/X; k = X/B
ok(seuil[[0,10,19]], [16,92,67], .4); ok(k[[0,10,19]], [853,599,598], .6); ok([M[19]/M[0], M[10]/M[0], k[0]/k[10], seuil[10]/seuil[0]], [3,4.07,1.425,5.8], .04); ok(X[5]-M[5], 39819, 1)
ok(10*np.polyfit(np.diff(B), np.diff(X)/1e3, 1)[0], 6.7, .02); ok(seuil[17]/seuil[11], .66, .01)
f = lambda D, R: D*D/2/R; ok([f(25.3,34), f(31.1,34), 31.1/25.3, f(31.1,1)/f(25.3,1)], [9.4,14.2,1.23,1.51], .03); ok([74.2/4, 10*39.7/68.6], [18.5,5.8], .06); ok([25.3/9.41, 31.1/14.22], [2.688,2.187], .003)
O = lire('algerie_autres_exportations_2020_2024.csv'); V = np.array([float(r['valeur_mda']) for r in O]); W = np.array([float(r['volume_n_moins_1'] or 0) for r in O]); fx = np.array([float(r['dollar_da']) for r in O])
q = np.r_[1, np.cumprod(W[1:]/V[:-1])]; pr = V/V[0]/q; ok(q, [1,1.478,1.428,1.497,1.186], .001); ok(pr[[2,4]], [2.56,1.58], .005); ok(100*pr*fx[0]/fx, [100,192.4,228.5,157.4,149.7], .1); ok([V[2]/V[0], V[4]/V[0]], [3.65,1.88], .006)
ok(np.polyfit(np.log([42.1,72.7,103.7,83.7,82.0]), np.log(pr/fx), 1)[0], .8, .02); ok([V[2]/fx[2], V[4]/fx[4]], [6700,3650], 15)
ok([.92+.08*.8, .7+.3*.8, .75+.25*.4], [.984,.94,.85], 1e-9); ok(45.228/49.066, .92, .003)
g = 25.3/.088; ok([g, .138*g, 45.2-.138*g, .258*g, .258*g-54.4, 25.3-2.9, 19.8+5.5-22.4], [287.5,39.7,5.5,74.2,19.8,22.4,2.9], .06); ok([68.6*(1+25.3/39.7), 68.6*(1+5.5/39.7), .55*13.4], [112,78,7.4], .5); ok([25.3-4.5, 3.732+2.891], [21,6.6], .25)
ok([113.3*-18.3, 88.25*5.2, 666.55*-.1, 10.55*-171.5], [-2073,459,-67,-1809], .6); ok([15/.21, 20/.21, 5.3**2/24, 205*-.02, 80*.01], [71.4,95.2,1.17,-4.1,.8], .05)
print("chapitre 5 : tous les nombres sont confirmés")
