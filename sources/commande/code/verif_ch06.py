"""Contrôle des nombres du chapitre 6. Lancer : python3 verif_ch06.py (demande numpy)"""
import csv, pathlib
import numpy as np
def ok(a, b, d=1e-9): assert np.allclose(a, b, atol=d), (a, b)
ici = pathlib.Path(__file__).parent; I4 = np.eye(4)
k = np.array([4, 9, 16, 25.]); c = 10*np.sqrt(k)[:, None]-k
F = np.where(c > 0, np.log(np.maximum(c, 1e-9)), -1e9)
ok(F[0, :3], [2.77, 2.40, 1.39], .005); ok(F[1:], [[3.26, 3.04, 2.64, 1.61], [3.58, 3.43, 3.18, 2.71], [3.83, 3.71, 3.53, 3.22]], .006)
v = np.zeros(4); T = {}
for n in range(1, 2001):
    Q = F+.9*v; v = Q.max(1); T[n] = (v[0], list(k[Q.argmax(1)]))
    if n == 1: ok(v, [2.77, 3.26, 3.58, 3.83], .005)
    if n == 2: ok(Q[3], [6.32, 6.65, 6.75, 6.67], .006)
bon = [9, 16, 16, 25]
assert T[1][1] == [4]*4 and T[2][1] == [9, 9, 16, 16] and T[3][1] == [9, 9, 16, 25] and all(T[n][1] == bon for n in range(4, 2001))
ok([T[n][0] for n in (1, 2, 3, 4, 20, 50, 2000)], [2.8, 5.3, 7.8, 10.0, 26.7, 30.4, 30.5], .051)
Q = F+.9*v; s = np.sort(Q, 1); ok((s[:, 3]-s[:, 2]).min(), .060, .0006); ok([Q[3, 3], Q[3, 2]], [32.19, 32.13], .005); ok(v.max(), 32.19, .005)
d = (s[:, 3]-s[:, 2]).min()/1.8; assert int(np.ceil(np.log(v.max()/d)/-np.log(.9))) == 66
ok(.9**100*32.19, .00086, 1e-5); ok(18*.00086, .015, .001)
# Howard
g = np.zeros(4, int); L = []
while True:
    V = np.linalg.solve(I4-.9*I4[g], F[range(4), g]); L.append(V); h = (F+.9*V).argmax(1)
    if (h == g).all(): break
    if len(L) == 1: ok((F+.9*V)[3, 2], 29.21, .005)
    g = h
ok(L, [[27.73, 28.21, 28.54, 28.78], [29.80, 30.45, 31.78, 32.13], [29.99, 31.24, 31.78, 32.19], [30.52, 31.24, 31.78, 32.19]], .006); ok(np.log([21, 24])/.1, [30.45, 31.78], .005)
# les grilles
a = .5/.55; B = (np.log(5.5)+.9*a*np.log(4.5))/.1; R = []
for S in (5, 9, 17, 33, 65, 129):
    x = np.linspace(4, 25, S); G = np.log(np.maximum(10*np.sqrt(x)[:, None]-x, 1e-300)); w = np.zeros(S)
    for _ in range(400): q = G+.9*w; w = q.max(1)
    R.append((abs(x[q.argmax(1)]-4.5*np.sqrt(x)).max(), abs(w-a*np.log(x)-B).max()))
R = np.array(R); ok(R[:, 0], [2.75, 1.54, .90, .41, .18, .09], .006); ok(R[:, 1], [.0190, .0062, .0035, .0012, .0003, .0001], 6e-5)
# l'Algérie
A = {int(r["annee"]): (float(r["pib"]), float(r["investissement"])) for r in csv.DictReader(open(ici/"algerie_pib_investissement_1974_2019.csv"))}
K, X = 3*A[1974][0], {}
for t in range(1974, 2020): X[t] = K/A[t][0]; K = .95*K+A[t][1]
def regle(al, b, S=1500):
    k = np.linspace(1.5**(1/(1-al)), 6.5**(1/(1-al)), S); y = k**al; c = (y+.95*k)[:, None]-1.033*k
    f = np.where(c > 0, np.log(np.maximum(c, 1e-12)), -1e10); v, g, n = np.zeros(S), None, 0
    while True:
        h = (f+b*v).argmax(1); n += 1
        if g is not None and (h == g).all(): return lambda t: float(np.interp(X[t], k/y, 100*(1.033*k[g]-.95*k)/y)), n
        g = h
        for _ in range(500): v = f[np.arange(S), g]+b*v[g]
an = (2000, 2005, 2010, 2015, 2019); r, n = regle(.4, .97); assert 15 <= n <= 25
ok([X[t] for t in an], [3.8, 3.2, 3.4, 3.9, 4.4], .051); ok([100*A[t][1]/A[t][0] for t in an], [23, 26, 36, 43, 42], .5); ok([r(t) for t in an], [27, 31, 30, 26, 22], .5)
ok((A[2019][0]/A[2000][0])**(1/19)-1, .033, .0005); part = lambda t: 100*A[t][1]/A[t][0]
assert all(part(t) < r(t) for t in range(2000, 2008)) and all(part(t) > r(t) for t in range(2008, 2020))
for al, b, z in ((1/3, .95, (9, 4, -2)), (1/3, .97, (20, 16, 11)), (.4, .95, (19, 15, 10)), (.4, .97, (30, 26, 22)), (.5, .95, (32, 29, 23)), (.5, .97, (42, 39, 36))): ok([regle(al, b)[0](t) for t in (2010, 2015, 2019)], z, .55)
rep = lambda al, b: al/(1.033/b-.95); ok([rep(.4, .97), .083*rep(.4, .97), rep(.4, .95), .083*rep(.4, .95)], [3.5, .29, 2.9, .24], .03)
ok([.42/.083, 21/16, 64/64*192], [5.1, 1.31, 3*4*4*4], .05)
print("Chapitre 6 : tous les nombres sont confirmés.")
