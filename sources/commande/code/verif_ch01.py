"""Contrôle des nombres du chapitre 1. Lancer : python3 verif_ch01.py (demande numpy)"""
import csv, pathlib
import numpy as np
def ok(a, b, d): assert np.allclose(a, b, atol=d), (a, b)
ici = pathlib.Path(__file__).parent; A = {int(r["annee"]): r for r in csv.DictReader(open(ici/"algerie_dollars_2013_2025.csv"))}
# les plans en jours entiers, tous essayés (pas de 2,5 gâteaux si besoin)
C = lambda u, a=1, b=20: a*sum(x*x for x in u)+b*sum((len(u)-1-k)*x for k, x in enumerate(u))
def mieux(B, a, b, p=1): return min((C((i*p, j*p, B-(i+j)*p), a, b), i*p, j*p) for i in range(int(B/p)+1) for j in range(int(B/p)+1-i))
ok([C((30, 30, 30)), C((0, 0, 90)), *mieux(90, 1, 20)], [4500, 8100, 4300, 20, 30], 1e-9); ok(mieux(60, 1, 20), [2200, 10, 20], 1e-9); ok(mieux(90, 2, 20)[1:], [25, 30], 1e-9)
q = np.array([17.5, 22.5, 27.5, 32.5]); rng = np.random.default_rng(1)
for _ in range(2000): v = rng.normal(size=4); v -= v.mean(); assert C(q+v, 1, 10) > C(q, 1, 10)
# la ligne : intégrales numériques
def J(x, dx, T, b, n=300000): t = (np.arange(n)+.5)*T/n; return np.sum(dx(t)**2+b*x(t))*T/n
P = lambda k: (lambda t: 5*t*t+k*t, lambda t: 10*t+k); V = lambda B: J(*P((B-45)/3), 3, 20)
ok([V(90), J(lambda t: 30*t, lambda t: 30+0*t, 3, 20), V(75), 75**2/3+30*75-225], [5175, 5400, 3900, 3900], .01)
ok([(V(90.1)-V(89.9))/.2, (V(60.1)-V(59.9))/.2], [90, 70], .01); f = lambda p: max(range(200), key=lambda B: p*B-V(B)); assert (f(100), f(80)) == (105, 75)
# la musique
s = lambda T: J(lambda t: -np.sin(np.pi*t/T)**2, lambda t: np.pi/T*np.cos(np.pi*t/T), T, 1); ok(s(4), -.766, .001); assert s(3.1) > 0 > s(3.2)
# Da Arezki
def c0(W, T, r, rho, th): n = 200000; t = (np.arange(n)+.5)*T/n; g = (r-rho)/th; return W/(np.sum(np.exp((g-r)*t))*T/n)
ok([c0(600, 10, 0, 0, 1), c0(600, 10, 0, .1, 1), c0(600, 10, 0, .1, 2), c0(600, 10, .05, .05, 1), c0(600, 10, 0, .1, 4)], [60, 94.9, 76.2, 76.2, 67.8], .06); ok([94.92*np.exp(-1), 76.25*np.exp(-.5), 67.81*np.exp(-.25)], [34.9, 46.2, 52.8], .06)
# l'Algérie
R = lambda t: float(A[t]["reserves"]); X = lambda t: float(A[t]["exportations"]); Y = range(2014, 2022); D = np.array([X(t)+R(t-1)-R(t) for t in Y])
ok(D, [78, 69.6, 60.3, 51.5, 59.2, 52.8, 38.2, 42.1], .06); ok([R(2013)-R(2021), sum(map(X, Y)), D.sum(), D.mean()], [148.7, 303, 451.7, 56.5], .06); ok([D.mean()/D[0]-1, (R(2014)-R(2015))/D[1], 2.8/42.1], [-.28, .50, .07], .005)
ok(R(2013)+X(2014)+X(2015)-2*D.mean(), 179.3, .1); g = np.polyfit(np.arange(8), np.log(D), 1)[0]; ok(g, -.09, .001); e = np.exp(g*np.arange(8)); ok((D.sum()*e/e.sum())[[0, 7]], [75.8, 40.3], .1)
ok([np.exp(np.log(D).mean()), np.mean(D**-4.)**(-.25)], [55.1, 50], .06); ok([(42.2-20)/((R(2025)-42.2)/7), 22.2/5, (R(2025)-42.2)/7*12], [15.2, 4.44, 17.6], .1); ok(.02-2*np.log(.74)/3, .22, .002)
# la route
ok(J(lambda t: 30*t, lambda t: 30+0*t, 4, 10)-J(lambda t: 2.5*t*t+20*t, lambda t: 5*t+20, 4, 10), 133.3, .1)
# un plan que l'on refait chaque année
w = 600; d = []
for n in (3, 2, 1): c = w/(1+.5*(n-1)); d.append(c); w -= c
ok(d, [300, 200, 100], 1e-9)
print("chapitre 1 : tous les nombres sont confirmés")
