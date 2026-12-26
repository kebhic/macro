"""Contrôle des nombres du chapitre 2 (village, racines, carte, loterie, fausses vagues, Algérie, exercices). Lancer : python3 verif_ch02.py"""
import csv, os
import numpy as np
D = os.path.dirname(os.path.abspath(__file__)); L = np.log
def ok(a, b, d=.051): assert np.allclose(a, b, atol=d), (a, b)
def s(a, b, x, n):
    x = list(x)
    for _ in range(n): x.append(a*x[-1]+b*x[-2])
    return x
def carte(a, b):
    if a*a+4*b >= 0: r = (a+np.array([1,-1])*np.sqrt(a*a+4*b))/2; return "racines", *r
    r = np.sqrt(-b); th = np.arccos(a/2/r); return "vague", r, np.degrees(th), 2*np.pi/th
def dans(a, b): return a+b < 1 and b-a < 1 and b > -1
ok(s(1.3,-.8,[0,100],8)[1:], [100,130,89,11.7,-56.0,-82.1,-62.0,-14.9,30.3]); k = carte(1.3,-.8); ok(k[1:], [.894,43.4,8.3]); ok([L(2)/-L(k[1]), 1-k[1]], [6.2,.106], .06)
ok(carte(1,1)[1:], [1.618,-.618], .001); ok(4*1.6/2.6**2, .95, .004); assert dans(1.3,-.8) and not dans(1,1)
# la carte, vérifiée au hasard contre les racines
rng = np.random.default_rng(0)
for a, b in rng.uniform([-2.5,-1.5],[2.5,1.5],(4000,2)): assert dans(a, b) == (np.abs(np.roots([1,-a,-b])).max() < 1)
for al, be in rng.uniform([0,0],[1,4],(4000,2)):
    a, b = al*(1+be), -al*be; assert dans(a, b) == (al*be < 1) and (carte(a, b)[0] == "vague") == (al < 4*be/(1+be)**2)
R = list(csv.DictReader(open(D+"/algerie_pib_investissement_brent.csv", encoding="utf-8"))); an = [int(r["annee"]) for r in R]; y = np.array([float(r["pib"]) for r in R]); I = np.array([float(r["investissement"]) for r in R]); t = np.arange(46)
def mes(x): return np.linalg.lstsq(np.c_[x[1:-1], x[:-2], np.ones(len(x)-2)], x[2:], rcond=None)[0]
g = 100*(y[1:]/y[:-1]-1); gi = 100*(I[1:]/I[:-1]-1); e = 100*(L(y)-np.polyval(np.polyfit(t, L(y), 1), t))
k = mes(g); ok(k, [.432,.055,1.48], .005); ok(carte(*k[:2])[1:], [.53,-.10], .006); k = mes(e); ok(k[:2], [1.386,-.505], .001); ok(carte(*k[:2])[1:], [.711,12.8,28], .06)
G, H = dict(zip(an[1:], g)), dict(zip(an[1:], gi)); E = [(1975,1985),(1986,1994),(1995,2005),(2006,2014),(2015,2019)]
ok([np.mean([G[i] for i in range(a,b+1)]) for a, b in E], [5.5,.2,4.2,3.0,2.2]); ok([np.mean([H[i] for i in range(a,b+1)]) for a, b in E], [6.0,-4.9,4.9,8.7,2.2])
B = {int(r["annee"]): float(r["brent"]) for r in R if r["brent"]}; dB = {i: B[i]/B[i-1]-1 for i in range(1991,2020)}
ok(np.corrcoef([dB[i] for i in range(1991,2020)], [G[i] for i in range(1991,2020)])[0,1], .30, .005); ok(np.corrcoef([dB[i-2] for i in range(1993,2020)], [H[i] for i in range(1993,2020)])[0,1], .48, .006)
rng, P = np.random.default_rng(1), []
for _ in range(2000):
    h = [3.]
    for _ in range(45): h.append(1.6+.46*h[-1]+2.3*rng.normal())
    q = np.cumsum(h); a, b = mes(q-np.polyval(np.polyfit(t, q, 1), t))[:2]
    if a*a+4*b < 0: P.append(carte(a, b)[3])
ok([len(P)/2000, np.median(P)/100], [.60,.21], .005)
ok(carte(.5,.24)[1:], [.8,-.3], 1e-9); ok(s(.5,.24,[2,.5],1)[2], .73, 1e-9); ok(s(1,-.5,[1,1],5)[2:], [.5,0,-.25,-.25,-.125], 1e-9); ok(carte(1,-.5)[1:], [.707,45,8], .001)
ok(.8/1.44, .56, .005); ok(carte(.96,-.16)[1:], [.75,.21], .006); ok([8/9, 100*(1.2**.5-1)], [.89,9.5]); assert [dans(1.2,-.3), dans(-.5,.6), dans(.4,-1.1)] == [True, False, False] and [carte(1.2,-.3)[0], carte(-.5,.6)[0], carte(.4,-1.1)[0]] == ["racines","racines","vague"]
F = s(1,1,[1,1],9); assert F[9:11] == [55,89]; ok(89/55, 1.618, .001); ok(.432*.9+.055*1.4+1.48, 1.9); ok((3-2*2**.5)/1.6, .11, .004); ok((.6+.8)**2, 1.96, 1e-9)
ok(s(1.2,-.72,[0,100],7)[2:], [120,72,0,-51.8,-62.2,-37.3,0]); k = carte(1.2,-.72); ok(k[1:], [.849,45,8], .001); ok(L(2)/-L(k[1]), 4.2)
print("chapitre 2 : tous les nombres sont confirmés")
