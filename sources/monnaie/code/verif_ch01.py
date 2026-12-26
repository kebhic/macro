"""Contrôle des nombres du chapitre 1. Lancer : python3 verif_ch01.py (demande numpy)"""
import csv, os
import numpy as np
D0 = os.path.dirname(os.path.abspath(__file__)); L = np.log
def ok(a, b, d): assert np.allclose(a, b, atol=d), (a, b)
t = lambda N: ((N-1)**2, 2*(N-1)); ok([*t(10), *t(100), *t(6), *t(8)], [81,18,9801,198,25,10,49,14], 0); ok([81/18, 9801/198], [4.5,49.5], 1e-9)
e = lambda N: N*(N-1)//2; ok([e(100), e(10000), e(20)], [4950,49995000,190], 0)
s = lambda c, u, b: c*(1-b)/(b*(u-c)); V = lambda x, u, b: b*x*u/(1-b+b*x)
ok([s(80,100,.95), s(60,100,.9), s(40,50,.96)], [.2105,.167,.167], .001); ok([V(1,100,.95), V(.3,100,.95), V(.1,100,.95), V(.5,100,.9)], [95,85,66,82], .55)
ok(V(s(80,100,.95),100,.95), 80, 1e-9)
ok([110-100, 4*22, 8*24, 8*26], [10,88,192,208], 0)
ok([1e5/1.05**10, L(2)/L(1.05), L(2)/L(1.5), 5e4/1.04**20], [61391,14.2,1.7,22819], .6); ok([L(2)/L(1+q) for q in (.02,.07,.1)], [35.0,10.2,7.3], .05)
ok([8894.5/46.8, 8894.5/46.8/2, 5*8894.5/46.8, 64380/14901.7, 939/643.8, 939*(939/643.8)**2, 939*1.459**2], [190,95,950,4.32,1.46,1998,1999], 1.1)
r = {int(a): float(b)/100 for a, b in list(csv.reader(open(D0+'/algerie_prix_1999_2025.csv')))[1:]}
n = np.prod([1+r[y] for y in range(2001, 2026)]); m = n**(1/25)-1; ok([n, 1000/n, 100*m, L(2)/L(1+m)], [2.97,336,4.46,15.9], .2); ok(n, 2.975, .001)
ok([1e7/100, 2.5e8/100/2000], [1e5,1250], 0)
print("chapitre 1 : tous les nombres sont confirmés")
