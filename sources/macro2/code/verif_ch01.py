"""Contrôle des nombres du chapitre 1 (demande et offre globales, dynamique, chocs, Algérie, exercices). Lancer : python3 verif_ch01.py"""
import numpy as np
from math import log
def ok(a, b, d=.0051): assert np.allclose(a, b, atol=d), (a, b)
class Pays:
    def __init__(s, A=190, M=140, s_=.4, d=500, a=.5, h=1000, Yb=400, phi=2):
        s.A, s.M, s.d, s.a, s.h, s.Yb, s.phi, s.N, s.s = A, M, d, a, h, Yb, phi, s_ * h + a * d, s_
    def Y(s, P, A=None, M=None): return (s.h * (A or s.A) + s.d * (M or s.M) / P) / s.N
    def r(s, P, A=None, M=None): return (s.a * s.Y(P, A, M) - (M or s.M) / P) / s.h
    def an(s, E, A=None, M=None, z=0):
        lo, hi = .01, 50
        for _ in range(100):
            P = (lo + hi) / 2
            if P > E * (1 + z) * (1 + s.phi * (s.Y(P, A, M) / s.Yb - 1)): hi = P
            else: lo = P
        return P
    def lin(s): b = s.d * s.M / s.N; B = s.phi / s.Yb; return b, B, 1 / (1 + b * B)
    def Pet(s, A=None, M=None): return s.d * (M or s.M) / (s.N * s.Yb - s.h * (A or s.A))
R = Pays()
for P, m, y, r in ((1, 140, 400, 6), (1.25, 112, 378.5, 7.7), (1.4, 100, 369.2, 8.5)): ok([140 / P, R.Y(P), 100 * R.r(P)], [m, y, r], .051)
b, B, th = R.lin(); ok([b, B, th, 1 / th], [107.7, .005, .65, 1.538], .01); ok(np.linalg.solve([[1, b], [-B, 1]], [20 * 1000 / 650, 0]), [20, .1], 1e-6); ok([20 * th, 20 * th**2, 20 * th**3], [13, 8.45, 5.5], .01)
P, T = 1, {}
for t in range(1, 101): Q = P; P = R.an(Q, 210); T[t] = (R.Y(P, 210), P, 100 * (P / Q - 1), 70 - 500 * R.r(P, 210))
for t, v in {1: (420.7, 1.10, 10.3, 28.3), 2: (414.2, 1.18, 7.1, 25.7), 3: (409.9, 1.24, 5, 24), 5: (405, 1.32, 2.5, 22), 10: (400.9, 1.38, .5, 20.4)}.items(): ok(T[t], v, .051)
ok([R.Pet(210), P, R.r(1.4, 210)], [1.4, 1.4, .10], 1e-6); P1 = R.an(1, 190, 154); ok(R.Y(P1, 190, 154), 406.9, .051); ok(R.Pet(190, 154), 1.1, 1e-9)
ok([-b * .1 * th, .1 * th, -7 * th, -7 * th**2], [-7, .065, -4.55, -2.96]); ok(R.Y(1.1, 190, 154), 400, 1e-9); ok([R.Pet(170), R.Y(1, 170)], [.78, 369.2], .04)
h = np.array([7.226, 9.266, 9.322, 4.046, 1.4]); p = np.cumprod(1 + h / 100); ok(p, [1.072, 1.172, 1.281, 1.333, 1.351], 6e-4); ok(20000 / p, [18652, 17070, 15615, 15008, 14800], .51)
ok([1 - 1 / p[-1], 20000 * p[-1], 24000 / p[-1], (24000 / p[-1] - 20000 / p[-1]) / (20000 - 20000 / p[-1]), 20000 * p[1]], [.26, 27025, 17760, .57, 23430], 5)
# exercices
ok([(210 - 30) / .4, 2 * 50 / 400, log(2) / log(1 / th), 20 / (1 - th), 400 * (1 + (1 / .98 - 1) / 2)], [450, .25, 1.6, 57.1, 404.1], .05)
D = Pays(248, 136, .4, 600, .4, 800, 500, 1); ok([D.Y(1), D.Y(1.2), D.Y(.8)], [500, 475.7, 536.4], .051); b, B, t2 = D.lin(); ok([b, B, 1 / t2, t2], [145.7, .002, 1.291, .774], .02); y = 40 * t2; ok([y, B * y, y * t2, y * t2**2, y * t2**3, log(2) / log(1 / t2)], [31, .062, 24, 18.6, 14.4, 2.7], .051)
Q = D.Pet(276); ok([Q, 136 / Q, 100 * D.r(Q, 276), 98 - 600 * D.r(Q, 276)], [1.378, 98.7, 12.7, 22], .051)
ok([R.Y(1, 190, 175), R.Pet(190, 175)], [426.9, 1.25], .03); y = [-20 * th**k for k in (1, 2, 3)]; ok(y, [-13, -8.45, -5.49]); ok(np.cumsum(y) * .005, [-.065, -.107, -.135], 6e-4)
ok([1.08 / 1.04 - 1, 1.08 / 1.1 - 1, 540 * 1.1 / 1.04 / 1000], [.038, -.018, .571], 6e-4); ok([1 / .211, 1 / .266, .789**4, .734**4], [4.7, 3.8, .39, .29], .051)
S = Pays(300, 245, .4, 1000, .5, 2000, 650, 1.3); b, B, t3 = S.lin(); ok([S.Y(1), S.r(1), b, B, 1 / t3, t3, 40 * t3, 40 * t3 * B], [650, .04, 188.5, .002, 1.377, .726, 29.1, .058], .051); Q = S.Pet(326); ok([Q, 245 / Q, S.r(Q, 326), 100 - 1000 * S.r(Q, 326)], [1.269, 193, .066, 34], .01); ok([(326 - 40) / .4, 1.3 * 65 / 650], [715, .13])
print("Chapitre 1 : tous les nombres sont confirmés.")
