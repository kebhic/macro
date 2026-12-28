"""Contrôle des nombres du chapitre 5. Lancer : python3 verif_ch05.py (demande numpy)"""
import csv, pathlib
import numpy as np
def ok(a, b, d=1e-9): assert np.allclose(a, b, atol=d), (a, b)
ici = pathlib.Path(__file__).parent
# l'épicerie
def suite(v, a, b, n):
    L = [v]
    for _ in range(n): L.append(a+b*L[-1])
    return np.array(L)
k, w = suite(0., 10, .9, 80), suite(500., 10, .9, 80)
ok(k[:6], [0, 10, 19, 27.1, 34.4, 41.0], .051); ok(w[:6], [500, 460, 424, 391.6, 362.4, 336.2], .051); ok((w-k)[:6], [500, 450, 405, 364.5, 328.0, 295.2], .051)
ok([k[10], k[9]], [65.1, 61.3], .05); premier = lambda e: int(np.argmax(e))
assert premier(100-k < 10) == 22 and premier(100-k < 1) == 44 and premier(w-100 < 10) == 36 and premier(w-100 < 1) == 57
ok(9*(k[10]-k[9]), 100-k[10]); ok(k[10]-k[9], 3.9, .05)
# le camion
e = np.array([10, 20, 40.])
def T(v): c = 70+.9*v[1]; return np.append(np.minimum(e+.9*v[1:], c), c)
v, u = np.zeros(4), np.full(4, 1000.); L = []
for n in range(1, 61): v, u = T(v), T(u); L.append((v, u, abs(v-u).max()))
ok(L[0][0], [10, 20, 40, 70]); ok(L[0][1], [910, 920, 940, 970]); ok(L[1][0], [28, 56, 88, 88]); ok(L[1][1], [838, 866, 898, 898])
ok(L[19][0], [331, 362, 387, 391], .5); ok(L[19][1], [452, 483, 509, 512], .5); ok(L[59][0], [383, 415, 439, 443], .55); ok(L[59][1], [385, 417, 441, 445], .5)
ok([L[i][2] for i in (0, 1, 19, 59)], [900, 810, 122, 2], .5)
for _ in range(3000): v = T(v)
ok(v, [384.3, 415.9, 439.9, 444.3], .05); ok(abs(v-400).max(), 44.3, .05); ok(T(np.full(4, 100.)), [100, 110, 130, 160])
# les deux voisins
P = {int(r["annee"]): float(r["prix"]) for r in csv.DictReader(open(ici/"algerie_prix_1970_2025.csv"))}
def m(d, p):
    L = [d]
    for t in range(2000, 2026): L.append(L[-1]+p*(P[t]-L[-1]))
    return np.array(L)
a, b = m(30, .5), m(0, .5); i = [0, 1, 2, 3, 4, 5, 10]
ok(a[i], [30, 15.2, 9.7, 5.6, 4.9, 4.4, 4.9], .051); ok(b[i], [0, .2, 2.2, 1.8, 3.0, 3.5, 4.8], .051); ok((a-b)[i], 30*.5**np.array(i)); ok(30*.5**10, .03, .001)
ok([m(30, .1)[10], m(30, .1)[20], m(0, .1)[20]], [12.8, 7.4, 3.7], .051); ok([P[2010], P[1995]], [3.9, 29.8], .05)
r = np.array([P[t] for t in range(2006, 2026)]); er = lambda p: np.sqrt(((m(30, p)[6:-1]-r)**2).mean())
ok([er(.3), er(.5), er(1)], [2.64, 2.65, 2.61], .006); z = np.array([P[t] for t in range(2001, 2026)]); ok([z.mean(), z.std()], [4.5, 2.3], .05)
ok([np.log(10)/np.log(2), -np.log(10)/np.log(.9)], [3.3, 21.9], .05); ok(b[22:26], [5.1, 7.2, 8.2, 6.1], .051)
# les exercices
ok(suite(0., 15, .8, 3)[1:], [15, 27, 36.6]); ok([np.log(100)/-np.log(.9), np.log(100)/-np.log(.99)], [43.7, 458.2], .05); ok(.95/.05*2, 38)
x = 1.; h = []
for _ in range(3): x = (x+2/x)/2; h.append(x)
ok(h, [1.5, 1.4167, 1.41422], 5e-5); ok(30*.8**10, 3.2, .03); ok(.85**-50, 3380, 5)
s = np.linalg.solve([[1, -.25, -.5], [-.5, 1, 0], [0, -.25, 1]], [.5]*3); ok(s, [1.15, 1.08, .77], .005); ok(s.sum(), 3)
ok([1/.6, 1+.4+.16+.064], [1.67, 1.624], .004)
def four(B, n):
    q, L = (0., 0.), []
    for _ in range(n): q = (10+B*q[1], max(4+B*q[1], B*q[0])); L.append(q)
    return L
ok(four(.5, 3), [(10, 4), (12, 6), (13, 7)]); ok(four(.5, 99)[-1], (14, 8)); ok(four(.9, 999)[-1], (52.6, 47.4), .05); ok(4+.9*47.37, 46.6, .05)
print("Chapitre 5 : tous les nombres sont confirmés.")
