"""Contrôle des nombres du chapitre 5 (lapins, poison, Goodwin, dessins, Algérie, exercices). Lancer : python3 verif_ch05.py (demande numpy)"""
import os
import numpy as np
D0 = os.path.dirname(os.path.abspath(__file__)); L = np.log
def ok(a, b, d=1e-9): assert np.allclose(a, b, atol=d), (a, b)
f = lambda x, y, h=0: (x*(2-h-y), y*(x-3-h))
ok([f(4,2), f(3,3), f(2,2), f(3,1)], [(0,2),(-3,0),(0,-2),(3,0)]); ok([f(5,2), f(3,4), f(1,2), f(1,1)], [(0,4),(-6,0),(0,-4),(1,-2)])
H = lambda x, y: x-3*L(x)+y-2*L(y); ok([H(4,2), H(3,1)], [.455,.704], .001)
def tour(x, h=0, eps=0, dt=.001, F=f):
    g = lambda z: np.array([z[0]*(2-h-z[1]-eps*z[0]), z[1]*(z[0]-3-h)])
    z = np.array(x, float); S = [z]; bas = False
    while True:
        a = g(z); b = g(z+dt/2*a); c = g(z+dt/2*b); d = g(z+dt*c); v = z+dt/6*(a+2*b+2*c+d); y = 2-h-3*eps
        if v[1] < y: bas = True
        if bas and z[1] < y <= v[1]: return np.array(S), len(S)*dt
        S.append(v); z = v
for a in (3.5, 4.2, 5.2):
    S, T = tour((a,2)); ok(S.mean(0), [3,2], .005); ok(H(*S[len(S)//3]), H(a,2), 1e-6); assert 2.5 < T < 3
S, T = tour((4.5,1.5), h=.5); ok(S.mean(0), [3.5,1.5], .005)
S, T = tour((4,1.7), eps=.1); assert S[-1][0] < 3.9            # le pré limité : la boucle se resserre
def dessin(T, D): return "col" if D < 0 else "centre" if T == 0 else ("noeud" if T*T > 4*D else "foyer")+("-" if T < 0 else "+")
def m(a, b, c, d): return a+d, a*d-b*c
assert [dessin(*m(*q)) for q in ((-2,1,1,-2),(-1,-2,2,-1),(0,-1,1,0),(-1,2,2,-1))] == ["noeud-","foyer-","centre","col"]
assert [dessin(*q) for q in ((3,2),(1,4),(-5,-1),(0,9),(-2,2),(-.256,.0198),(-4,3))] == ["noeud+","foyer+","col","centre","foyer-","foyer-","noeud-"]
ok([.3/.5, .35/.5, 2*np.pi/3], [.6,.7,2.1], .01); ok(.05*np.exp(4)+.95*np.exp(-12), 2.73, .005); ok(np.linalg.solve([[2,1],[1,2]], [6,6]), [2,2])
g = lambda x, y: (6-2*x-y, 6-x-2*y); ok([g(0,0), g(4,0), g(0,4), g(4,4)], [(6,6),(-2,2),(2,-2),(-6,-6)]); A = np.array([[-2,-1],[-1,-2]]); ok(A@[1,1], [-3,-3]); ok(A@[1,-1], [-1,1])
d = np.loadtxt(D0+"/algerie_chomage_prix_1991_2025.csv", delimiter=",", skiprows=1); X = d[:,1:]; y = d[:,0].astype(int); v = dict(zip(y, X))
ok([v[1991][0], v[1995][0], v[2000][0], v[2010][0]], [20.6,31.8,29.8,10.0], .05); ok([v[1995][1], v[2000][1]], [29.8,.3], .05); r = X[y >= 2010]; assert 9.8 < r[:,0].min() and r[:,0].max() < 14.1 and 1.4 < r[:,1].min() and r[:,1].max() < 9.4
k = lambda a, b, p: np.sign((b-a)[0]*(p-a)[1]-(b-a)[1]*(p-a)[0]); C = [(y[i], y[j]) for i in range(34) for j in range(i+2, 34) if k(X[i],X[i+1],X[j]) != k(X[i],X[i+1],X[j+1]) and k(X[j],X[j+1],X[i]) != k(X[j],X[j+1],X[i+1])]
assert len(C) == 16 and min(C)[0] == 2005 and (2008,2015) in C
ok([np.corrcoef(X.T)[0,1], np.corrcoef(X[y >= 2000].T)[0,1]], [.46,-.38], .005)
B = np.linalg.lstsq(np.c_[np.ones(34), X[:-1]], np.diff(X, axis=0), rcond=None)[0].T; M = B[:,1:]; ok([np.trace(M), np.linalg.det(M)], [-.256,.0198], .0005); ok(-np.linalg.solve(M, B[:,0]), [11.7,5.8], .05)
print("chapitre 5 : tous les nombres sont confirmés")
