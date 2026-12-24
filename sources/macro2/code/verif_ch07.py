"""Contrôle des nombres du chapitre 7 (Mundell-Fleming, triangle, porte, exercices). Lancer : python3 verif_ch07.py"""
import numpy as np
A = np.array; S = np.linalg.solve
def ok(a, b, d=.0501): assert np.allclose(a, b, atol=d), (a, b)
def pays(s=.4, m=.1, d=500, a=.5, h=1000, b=1, A0=190, X0=40, M=140, rs=.06):
    """Résout les niveaux, puis renvoie les fonctions de chaque régime (aucune formule du texte n'est employée)."""
    B = lambda Y, e: X0 - m * Y + b * (e - 100)
    def fixe(dG=0, dr=0, de=0, dX=0):
        r = rs + dr; e = 100 + de; Y = (A0 + dG + X0 + dX + b * (e - 100) - d * r) / (s + m); Mn = a * Y - h * r; return Y, Mn, B(Y, e) + dX, (Mn - M) - (B(Y, e) + dX)
    def flot(dG=0, dM=0, dr=0, dX=0):
        r = rs + dr; Y = (M + dM + h * r) / a; e = 100 + ((s + m) * Y + d * r - A0 - dG - X0 - dX) / b; return Y, e, B(Y, e) + dX
    def pfixe(k, dG):  # inconnues Y, r : IS et B + F = 0
        Y, r = S(A([[s + m, d], [-m, k]]), A([A0 + dG + X0, k * rs - X0])); return Y
    def pflot(k, dG=0, dM=0):  # inconnues Y, r, e
        Y, r, e = S(A([[s + m, d, -b], [a, -h, 0], [-m, k, b]]), A([A0 + dG + X0 - 100 * b, M + dM, k * rs - X0 + 100 * b])); return Y
    clos = lambda dG: S(A([[s + m, d], [a, -h]]), A([A0 + dG + X0, M]))
    return fixe, flot, pfixe, pflot, clos
fx, fl, pf, pl, cl = pays()
ok(fx(), [400, 140, 0, 0]); ok(cl(20), [426.67, .0733], .006); ok(fx(20), [440, 160, -4, 24]); ok(fl(20), [400, 80, -20]); ok(fl(dM=10), [420, 110, 8]); ok(fx(dr=.01)[:2], [390, 125]); ok(fl(dr=.01)[:2], [420, 115])
ok([pf(k, 20) - 400 for k in (1e-9, 200, 1000, 1e9)], [0, 26.7, 36.4, 40]); ok([pl(k, 20) - 400 for k in (0, 200, 1000, 1e9)], [30.8, 26.7, 17.4, 0])
def deux(Y, k): r = .06 + .1 * (Y - 400) / k; return 100 * r, .5 * Y + 500 * r - 230, .5 * Y - 1000 * r
ok(deux(440, 1000), [6.4, 22, 156]); ok(deux(420, 500), [6.4, 12, 146]); ok(pf(1000, 22), 440)
ok([1.025 / 1.0414, 40 - 42.67, 45 / 2.667], [.984, -2.67, 16.9]); assert all(abs(x - y - .5) < 1e-9 for x, y in ((4.75, 4.25), (4.25, 3.75), (4, 3.5), (4.25, 3.75)))
# exercices
ok(fx(10), [420, 150, -2, 12]); ok(fl(10), [400, 90, -10]); ok(fl(dM=-14)[:2], [372, 86]); ok(fx(dr=-.01)[:2], [410, 155]); ok(fl(dr=-.01)[:2], [380, 85])
ok([pf(300, 20) - 400, pl(300, 20) - 400, pf(100, 20) - 400, pl(100, 20) - 400], [30, 25, 20, 28.6]); ok(fx(de=10)[:3], [420, 150, 8]); ok(fx(dX=-10)[:2], [380, 130]); ok(fl(dX=-10)[:2], [400, 110])
D = S(A([[.5, -1], [.5, .2 * 140 / 100]]), A([20, 0])); ok(D, [8.75, -15.6]); ok([200 * -.0164, 42.2 / 3.28, 100 * (139.9 / 130.3 - 1)], [-3.3, 12.9, 7.4])
fx, fl, pf, pl, cl = pays(.3, .2, 400, .4, 800, 2, 170, 100, 160, .05)
ok(fx(), [500, 160, 0, 0]); ok(fx(15), [530, 172, -6, 18]); ok(fl(15)[:2], [500, 92.5]); ok(fl(dM=8)[:2], [520, 105]); ok([pf(800, 15) - 500, pl(800, 15) - 500], [25, 16.7])
print("Chapitre 7 : tous les nombres sont confirmés.")
