"""Contrôle des nombres du chapitre 7 (lac, confiance, boucle, Kaldor, oignons, alarme, Algérie, exercices). Lancer : python3 verif_ch07.py (demande numpy ; environ une minute)"""
import os
import numpy as np
D0 = os.path.dirname(os.path.abspath(__file__)); L = np.log; q = np.sqrt
def ok(a, b, d=1e-9): assert np.allclose(a, b, atol=d), (a, b)
def bol(h): s = q(1-h/50); return 500*(1+s), 500*(1-s), -.2*s, (L(2)/.2/s if s else np.inf)
ok([bol(h)[:3] for h in (32,42,48,49.5,50)], [[800,200,-.12],[700,300,-.08],[600,400,-.04],[550,450,-.02],[500,500,0]], 1e-9); ok([bol(h)[3] for h in (32,42,48,49.5)], [5.8,8.7,17.3,34.7], .05); ok(bol(45), [658,342,-.063,11.0], .5); ok(bol(45)[3], 11.0, .05); ok(q(2*.0004*18), .12)
g = lambda P: .2*P*(1-P/1000); ok([g(100), g(50), g(300)], [18,9.5,42]); assert max(g(np.arange(0,1001))) < 51; k = q(.0002)
ok(np.arctan(500*k)/k, 101, .5); ok([np.tan(k)/k, np.tan(10*k)/k], [1,10], .1); ok(1000/(1+9*np.exp(-.2)), 119.5, .1)
mc = 2/(3*q(3)); ok(mc, .385, .001); ok(np.sort(np.roots([1,0,-1,mc]).real), [-1.155,.577,.577], .001); ok(L(2)/2, .35, .005); ok(.25/(1+24*np.exp(-5)), .215, .001); ok(q(.2152), .464, .001)
def ville(y, k, m=.3, d=.001):
    H = []
    for i in range(200000):
        v = m*y-y**3-k; k += d*y; y += d*v
        if i > 180000: H.append(y)
    H = np.array(H); z = np.where((H[:-1] < 0) & (H[1:] >= 0))[0]; return H.max(), H.min(), np.diff(z).mean()*d
for z in ((.05,0),(2,0)): ok(ville(*z), [.63,-.63,6.3], .05)
ok([2*q(.01), 2*q(.1)], [.20,.63], .005)
f = lambda r, x: r*x*(1-x)
def deux(r): S, Q = (r+1)/r, (r+1)/r/r; e = q(S*S-4*Q); return (S-e)/2, (S+e)/2, 4+2*r-r*r
ok(deux(3.2), [.513,.799,.16], .001); ok(deux(3.4), [.452,.842,-.76], .001); ok(f(3.2, deux(3.2)[0]), deux(3.2)[1]); ok(deux(1+q(6))[2], -1)
a, b = [.2], [.201]
for _ in range(9): a.append(f(4,a[-1])); b.append(f(4,b[-1]))
ok(a[:5], [.2,.64,.922,.289,.822], .0006); ok(b[:5], [.201,.642,.919,.298,.837], .0006); ok([a[9], b[9]], [.96,.45], .005)
mem = lambda X: (lambda Z: (Z[...,1:]*Z[...,:-1]).sum(-1)/(Z**2).sum(-1))(X-X.mean(-1, keepdims=True))
g1 = np.random.default_rng(1)
def alarme(fin, ans, n=20000, d=.05):
    P, R = np.full(n, 800.), []
    for i, h in enumerate(np.r_[np.full(600,32), np.linspace(32,fin,20*ans)]):
        P = P+d*(.2*P*(1-P/1000)-h)+12*q(d)*g1.standard_normal(n)
        if i >= 600 and i%20 == 19: R.append(P)
    X = np.array(R).T; A, B = X[:,:ans//2], X[:,ans//2:]; return 100*((mem(B) > mem(A)) & (B.std(1) > A.std(1))).mean()
r = [[alarme(49,T), alarme(32,T)] for T in (20,60,200)]; print("alarme, avec et sans danger :", np.round(r,1).tolist()); ok(r, [[56,38],[56,41],[67,44]], 1.2)
an, p = np.loadtxt(D0+"/algerie_monnaie_prix_1970_2025.csv", delimiter=",", skiprows=1, usecols=(0,2)).T
ok([mem(p[:10]), mem(p[10:20]), p[:10].std(ddof=1), p[10:20].std(ddof=1), p[:20].mean(), *p[20:23]], [.65,.02,4.5,2.9,8.6,16.7,25.9,31.7], .05)
ok(5.6/(5.6+34.2), .14, .005); ok(np.roots([1,-8,12]), [6,2]); ok(L(2)/.5, 1.4, .02)
print("chapitre 7 : tous les nombres sont confirmés")
