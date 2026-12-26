"""Contrôle des nombres du chapitre 6 (lac, oignons, pré, centre, Algérie, exercices). Lancer : python3 verif_ch06.py (demande numpy ; environ une minute)"""
import os
import numpy as np
D0 = os.path.dirname(os.path.abspath(__file__)); L = np.log
def ok(a, b, d=1e-9): assert np.allclose(a, b, atol=d), (a, b)
def pente(f, x, h=1e-5): return (f(x+h)-f(x-h))/2/h
def jac(f, z, h=1e-5): return np.array([(np.array(f(*(np.array(z)+h*e)))-np.array(f(*(np.array(z)-h*e))))/2/h for e in np.eye(2)]).T
def suite(g, x, n):
    r = [x]
    for _ in range(n): r.append(g(r[-1]))
    return r
lac = lambda H: lambda P: .2*P*(1-P/1000)-H
ok([lac(32)(200), lac(32)(800), lac(42)(300), lac(42)(700), lac(50)(500)], 0); ok([pente(lac(32),200), pente(lac(32),800), pente(lac(42),700)], [.12,-.12,-.08], 1e-6); ok([L(2)/.12, L(2)/.08], [5.8,8.7], .05)
ok(suite(lambda p: 1+6/p, 2, 5), [2,4,2.5,3.4,2.76,3.17], .006); ok(pente(lambda p: 1+6/p, 3), -2/3, 1e-6); ok(suite(lambda p: 1+20/p, 4, 3), [4,6,4.33,5.62], .006); ok(suite(lambda x: np.sqrt(6+x), 10, 3), [10,4,3.16,3.03], .006)
pre = lambda e: lambda l, r: (l*(2-r-e*l), r*(l-3)); J = jac(pre(.1), (3,1.7)); ok(J, [[-.3,-3],[1.7,0]], 1e-6); T, D = np.trace(J), np.linalg.det(J); ok([T, D], [-.3,5.1], 1e-6); ok([2*np.pi/np.sqrt(D-T*T/4), L(2)/.15], [2.8,4.6], .05)
J = jac(pre(.2), (3,1.4)); ok([np.trace(J), np.linalg.det(J)], [-.6,4.2], 1e-6)
for J in (np.array([[-.3,-3],[1.7,0]]), np.array([[-1,0],[0,-2.]])):      # la matrice P de la preuve
    T, D = np.trace(J), np.linalg.det(J); B = T*np.eye(2)-J; P = (D*np.eye(2)+B.T@B)/(-2*T*D); ok(J.T@P+P@J, -np.eye(2)); assert np.linalg.eigvalsh(P).min() > 0
ok(P, [[.5,0],[0,.25]]); ok([1/np.sqrt(1+100), 1/np.sqrt(1+10000)], [.1,.01], .001); ok([1/(1+24), 1/2], [.04,.5])
f = lambda x: x*(x-1)*(3-x); ok([pente(f,0), pente(f,1), pente(f,3)], [-3,2,-6], 1e-6)
ep = lambda x, y: (x*(6-2*x-y), y*(6-x-2*y)); ok(jac(ep,(2,2)), [[-4,-2],[-2,-4]], 1e-6); ok(jac(ep,(3,0)), [[-6,-3],[0,3]], 1e-6)
ok(suite(lambda x: (x+2/x)/2, 1, 3), [1,1.5,1.41667,1.414216], 5e-6); ok([(2-np.exp(-1))**2, 4-3*np.exp(-1)], [2.66,2.90], .005); ok([L(2)/3, L(2)/.1], [.23,6.9], .04); ok([-L(2)/L(a) for a in (.82,.49,.38)], [3.5,1.0,.7], .05)
an, p = np.loadtxt(D0+"/algerie_monnaie_prix_1970_2025.csv", delimiter=",", skiprows=1, usecols=(0,2)).T; x, y = p[:-1], p[1:]; a, b = np.polyfit(x, y, 1)
ok([b, a, b/(1-a), -L(2)/L(a)], [1.47,.82,8.0,3.4], .05); c = np.polyfit(x, y, 3); r = np.sort(np.roots(c-[0,0,1,0]).real); ok(r, [5.1,12.8,23.8], .05); ok(np.polyval(np.polyder(c), r), [.67,1.19,.54], .005)
for (d, e), v in (((1971,1989),(.49,8.9)), ((1990,1997),(.34,22.0)), ((1998,2025),(.38,4.2))):
    k = (an[1:] >= d) & (an[1:] <= e); s, o = np.polyfit(x[k], y[k], 1); ok(s, v[0], .005); ok(o/(1-s), v[1], .05); assert -L(2)/L(s) < 1.05
g = np.random.default_rng(1); u = y-a*x-b; n = 0
for _ in range(20000):
    z = [p[0]]
    for q in g.choice(u, 55): z.append(b+a*z[-1]+q)
    z = np.array(z); r = np.roots(np.polyfit(z[:-1], z[1:], 3)-[0,0,1,0]); r = r[abs(r.imag) < 1e-9].real; n += ((r > z.min()) & (r < z.max())).sum() == 3
print("trois points calmes par hasard : %.1f %%" % (n/200)); ok(n/200, 7, .5)
print("chapitre 6 : tous les nombres sont confirmés")
