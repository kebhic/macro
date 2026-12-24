"""Contrôle des nombres du chapitre 3 (attentes, crédibilité, tentation, Algérie, exercices). Lancer : python3 verif_ch03.py"""
import numpy as np
A = np.array
def ok(a, b, d=.0051): assert np.allclose(a, b, atol=d), (a, b)
def adap(p, lam, e0=0):
    e = [e0]
    for x in p[:-1]: e.append(e[-1] + lam * (x - e[-1]))
    return A(e)
ok(adap([8] * 5, .5), [0, 4, 6, 7, 7.5]); q = A([4, 8, 12, 16, 20.]); ok(adap(q, .5), [0, 2, 5, 8.5, 12.25]); ok(q - adap(q, .5), [4, 6, 7, 7.5, 7.75]); g = 4. * np.arange(1, 60); ok((g - adap(g, .5))[-1], 8)
e = .75 * 4 + .25 * 12; ok([e, 10 - (4 - e) / 4, 10 - (12 - e) / 4, .75 * (4 - e) + .25 * (12 - e)], [6, 10.5, 8.5, 0])
c = A([0, .25, .5, .75, 1]); e = c * 4 + (1 - c) * 12; ok(e, [12, 10, 8, 6, 4]); ok(10 + (e - 4) / 4, [12, 11.5, 11, 10.5, 10])
def choix(pe, un=10, uh=8, al=4, be=1/16):
    x = np.linspace(-5, 30, 3500001); f = (un - (x - pe) / al - uh)**2 + be * x**2; i = f.argmin(); return x[i], un - (x[i] - pe) / al, f[i]
ok(choix(0), [4, 9, 2], 1e-3); ok(choix(8), [8, 10, 8], 1e-3); ok([choix(x)[0] for x in (4, 6, 7)], [6, 7, 7.5], 1e-3)
p = A([4.5, 8.9, 3.3, 2.9, 4.8, 6.4, 5.6, 4.3, 2.0, 2.4, 7.2, 9.3, 9.3, 4.0]); h = np.r_[3.9, p[:-1]]; P, H = p[:9], h[:9]
ok(abs(P - H), [.6, 4.4, 5.6, .4, 1.9, 1.6, .8, 1.3, 2.3]); ok(abs(P - 4), [.5, 4.9, .7, 1.1, .8, 2.4, 1.6, .3, 2]); ok([abs(P - H).sum(), abs(P - 4).sum(), abs(P - H).mean(), abs(P - 4).mean()], [18.9, 14.3, 2.1, 1.589])
ok([H.sum(), (H**2).sum(), P.sum(), (H * P).sum(), 9 * (H**2).sum() - H.sum()**2, 9 * (H * P).sum() - H.sum() * P.sum()], [44.6, 247.82, 42.7, 209.70, 241.22, -17.12])
b, a = np.polyfit(H, P, 1); r = P - a - b * H; ok([a, b, (r @ r / 7 / ((H - H.mean())**2).sum())**.5], [5.10, -.07, .42])
ok([((P - H) * (4 - H)).sum(), ((4 - H)**2).sum(), 30.52 / 35.02], [30.52, 35.02, .87]); P, H = p[9:], h[9:]; ok([abs(P - H).sum(), abs(P - 4).sum(), abs(P - H).mean(), abs(P - 4).mean()], [12.6, 15.4, 2.52, 3.08])
# exercices
ok(1 - .5**3, .875); d = adap([4.] * 80, .5, 12); ok(((d - 4) / 4).sum(), 4); x = 0
for t in range(1, 8): x = (8 + x) / 2; ok(x, 8 * (1 - 2.**-t)); assert (x > 7.9) == (t >= 7)
ok(adap([8] * 4, .25), [0, 2, 3.5, 4.625]); e = 1 + 9; ok([10 - (4 - e) / 4, 10 - (12 - e) / 4], [11.5, 9.5]); ok([7 / 2, .4 * 3.5, 1 - 1 / 3.5], [3.5, 1.4, .714])
ok(choix(0, 6, 4, 2, .5)[2], 8 / 3, 1e-3); ok(choix(2, 6, 4, 2, .5), [2, 6, 6], 1e-3); ok((4 - 8 / 3) / (6 - 4), 2 / 3); ok(choix(4, be=1/8)[:2], [4, 10], 1e-3); ok(4 + 16 / 16, 5)
ok([.2 * 12 + .4 * 2 + .4, 632 / 70], [3.6, 9.03]); ok([.5 * 8 + .5 * 12, 10 + 2 / 4, .5 * 4 + .5 * 8], [10, 10.5, 6])
ok([6 / 2, 2 / 3 * 3], [3, 2]); e = adap([3.] * 60, .5, 9); ok(e[:3], [9, 6, 4.5]); ok(8 + (e[:3] - 3) / 2, [11, 9.5, 8.75]); ok(((e - 3) / 2).sum(), 6); ok([2 / 3 * 3 + 9 / 3, 8 + 2 / 2], [5, 9])
print("Chapitre 3 : tous les nombres sont confirmés.")
