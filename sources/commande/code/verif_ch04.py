"""Contrôle des nombres du chapitre 4. Lancer : python3 verif_ch04.py (demande numpy)"""
import csv, itertools, pathlib
import numpy as np
def ok(a, b, d=1e-9): assert np.allclose(a, b, atol=d), (a, b)
ici = pathlib.Path(__file__).parent
# le camion : la table, puis tous les plans
def table(e, P, N):
    V = np.zeros((N+2, len(e)+1)); V[1:N+1, -1] = 1e9
    for t in range(N, 0, -1):
        for a in range(len(e)): V[t, a] = min(e[a]+V[t+1, a+1], P+e[0]+V[t+1, 1])
    return V
def plans(e, P, N, a0):
    r = []
    for p in itertools.product("GR", repeat=N):
        a, s = a0, 0
        for g in p:
            if g == "R": s += P; a = 0
            s += e[a]; a += 1
        r.append((s, "".join(p)))
    return sorted(r)
e = [10, 20, 40, 80, 120, 160, 200, 240]; V = table(e, 60, 5)
ok(V[5:0:-1, :4], [[10,20,40,70],[30,60,90,90],[70,110,130,130],[120,150,170,180],[160,190,220,220]])
p = plans(e, 60, 5, 2); ok(p[0][0], 220); assert [x[1] for x in p if x[0] == 220] == ["GRGRG", "RGGRG", "RGRGG"]
ok([dict((b, a) for a, b in p)[k] for k in ("GGGGG", "RRRRR")], [600, 350]); ok(table(e, 60, 6)[1, 2], 260); ok(V[3, 1], 110)
# sans fin
v = np.zeros(8)
for _ in range(3000): v = np.array([min(e[a]+.9*v[min(a+1, 7)], 70+.9*v[1]) for a in range(8)])
ok(v[:4], [384.3, 415.9, 439.9, 444.3], .05)
cycle = lambda e, P, n: (P+sum(.9**i*e[i] for i in range(n)))/(1-.9**n)
ok([cycle(e, 60, n) for n in (1, 2, 3)], [700, 463.2, 444.3], .05); ok(80+.9*444.28, 480, .2)
# la chaudière
h = [5, 15, 30, 60, 1e6]; W = table(h, 30, 4)
ok(W[4:0:-1, :4], [[5,15,30,35],[20,45,50,50],[50,65,80,80],[70,95,100,100]]); ok(plans(h, 30, 4, 1)[0][0], 95); ok([cycle(h, 30, 2), cycle(h, 30, 3)], [255, 269], .5)
# la semence, par une grille, sans la formule
s = .45; k, L = 4., []
for _ in range(200): r = 10*k**.5; L.append((r, s*r, r-s*r)); k = s*r
ok(L[:3], [[20,9,11],[30,13.5,16.5],[36.7,16.5,20.2]], .05); ok(L[-1], [45, 20.25, 24.75], 1e-6); ok(10*5-25, 25)
def gain(x):
    k, g = 4., 0
    for t in range(400): r = 10*k**.5; g += .9**t*np.log((1-x)*r); k = x*r
    return g
xs = np.arange(.01, 1, .01); ok(xs[np.argmax([gain(x) for x in xs])], .45); a = .5/.55
ok(a, .909, 5e-4); b = (np.log(.55*10)+.9*a*np.log(.45*10))/.1; ok(gain(.45), a*np.log(4)+b, 1e-6)
ok([a/4, 2.5/11], .227, 5e-4); ok([1/11, .9*(5/3)/16.5], .0909, 1e-4)
ok([.4, 2.4**2, 6*2.4, 6*2.4-5.76, .5/.6/5.76], [.4, 5.76, 14.4, 8.64, .145], 5e-4); ok(100.**10/1e9/3.156e7, 3169, 2)
c = 70/1.75; ok([c, 30/1.5, 10], [40, 20, 10])
# l'Algérie
A = {int(r["annee"]): r for r in csv.DictReader(open(ici/"algerie_dollars_2013_2025.csv"))}
R = {t: float(A[t]["reserves"]) for t in A}; X = {t: float(A[t]["exportations"]) for t in range(2014, 2022)}; F = R[2021]
vrai = [X[t]+R[t-1]-R[t] for t in X]; regle = [(R[t-1]-F+sum(X[u] for u in range(t, 2022)))/(2022-t) for t in X]
ok(vrai, [78.0,69.6,60.3,51.5,59.2,52.8,38.2,42.1], .051); ok(regle, [56.5,53.4,50.7,48.8,48.1,44.4,40.2,42.1], .051)
r, d = R[2013], []
for t in X: d.append(X[t]+(r-F)/(2022-t)); r += X[t]-d[-1]
ok(d, [81.5,53.3,48.6,53.3,60.4,54.4,42.4,57.9], .051); ok(r, F)
egal = lambda z: np.mean(np.array(z)**-4.)**-.25
ok([egal(vrai), egal(d)], [50.0, 52.7], .051); ok(X[2017]+(R[2016]-F)/5, 48.4, .05); ok([22.2/5, 12.2/4], [4.44, 3.05])
ok(np.array(vrai[1:6])-regle[1:6], [16.2, 9.6, 2.7, 11.1, 8.4], .1)
print("Chapitre 4 : tous les nombres sont confirmés.")
