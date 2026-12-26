"""Contrôle des nombres du chapitre 3 (café, marché, Euler, rumeur, plafonds, exercices). Lancer : python3 verif_ch03.py (demande numpy et scipy)"""
import os
import numpy as np
from scipy.optimize import curve_fit
D = os.path.dirname(os.path.abspath(__file__)); L, E = np.log, np.exp
def ok(a, b, d=.051): assert np.allclose(a, b, atol=d), (a, b)
h = np.array([5,1,.5,1/60]); q = (1-.1*h)**(10/h); ok(q, [.25,.3487,.3585,.3676], 6e-5); ok(20+70*q, [37.5,44.4,45.1,45.7]); ok(20+70*E(-1), 45.75, .003)
ok([10*L(70/40), L(2)/.1], [5.6,6.9]); ok(20+70*E(-1.8), 31.6); ok([.5*176, .5*2.2, 88/1.1], [88,1.1,80], 1e-9)
S = lambda t, K, r, C: K/(1+C*E(-r*t)); ok([S(5,1000,.5,99), 2*L(99), S(15,1000,.5,99)], [110,9.2,948], .5)
def solve(f, x, T, n=200000):
    d = T/n
    for _ in range(n): x += d*f(x)
    return x
ok(solve(lambda P: .5*P*(1-P/1000), 10., 5), S(5,1000,.5,99), .01); ok(solve(lambda p: .5*(176-2.2*p), 90., 2), 80+10*E(-2.2), .001)
d = np.loadtxt(D+"/algerie_population_1960_2024.csv", delimiter=",", skiprows=1); y, P = d.T; ok([P[0], P[-1]], [11.4,46.8])
K = {}
for b, k, p in ((2000,96,51.4),(2005,58,43.8),(2010,53,42.4),(2015,57,43.5),(2024,72,46.1)):
    m = y <= b; c, _ = curve_fit(S, y[m]-1960, P[m], p0=(70,.036,5), maxfev=20000); ok(c[0], k, .5); ok(S(64,*c), p); K[b] = c
ok(S(90,*K[2024]), 59.2)
m = y <= 1995; g = np.polyfit(y[m]-1960, L(P[m]), 1); c, _ = curve_fit(lambda t, A, r: A*E(r*t), y[m]-1960, P[m], p0=(11,.028)); ok(c[0]*E(64*c[1]), 66.7, .1)
s1 = min(((S(y[m]-1960,k,*curve_fit(lambda t,r,C: S(t,k,r,C), y[m]-1960, P[m], p0=(.029,k/11), maxfev=20000)[0])-P[m])**2).sum() for k in (100,200,500,2000)); assert ((c[0]*E(c[1]*(y[m]-1960))-P[m])**2).sum() < s1   # en 1995 : aucun plafond
n = dict(zip(y[1:].astype(int), 100*np.diff(L(P)))); ok([n[i] for i in (1970,1976,1985,1995,2003,2016,2024)], [2.3,4.6,3.4,2.1,1.3,2.1,1.4], .06)
ok([20+60/E(1), L(2)/.05, L(2)/.0455, L(2)/.014, 300-200/E(1), L(.8), L(9)/.3, S(10,500,.3,9), L(3)/.02], [42.1,13.9,15.2,49.5,226.4,-.223,7.3,345,54.9], .4)
ok(sorted(np.roots([1,-1000,160000])), [200,800], 1e-6); ok([200-150*E(-.6), L(2)/.06, 1/.06, 2/.06], [117.7,11.6,16.7,33.3])
def pl(a, b, c): u, v, w = 1/a, 1/b, 1/c; return (u+w-2*v)/(u*w-v*v)
ok([pl(18.607,30.904,44.042), pl(18.607,30.904,43.2)], [67.7,61.8])
print("chapitre 3 : tous les nombres sont confirmés")
