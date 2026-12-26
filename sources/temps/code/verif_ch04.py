"""Contrôle des nombres du chapitre 4 (pain et paie, village, glacière, Algérie, exercices). Lancer : python3 verif_ch04.py (demande numpy)"""
import os
import numpy as np
D = os.path.dirname(os.path.abspath(__file__)); M = lambda *a: np.array(a, float).reshape(2, 2); vp = lambda A: sorted(np.linalg.eigvals(A).real, reverse=True)
def ok(a, b, d=1e-9): assert np.allclose(a, b, atol=d), (a, b)
A = M(.6,.3,.4,.5); x = [np.array([7.,0])]
for _ in range(8): x.append(A@x[-1])
ok(np.array(x[:5]).T, [[7,4.2,3.36,2.94,2.63],[0,2.8,3.08,2.88,2.62]], .0055); ok(vp(A), [.9,.2]); ok(A@[1,1], [.9,.9]); ok(A@[3,-4], [.6,-.8])
for t in range(9): ok(x[t], [4*.9**t+3*.2**t, 4*.9**t-4*.2**t]); ok(np.linalg.matrix_power(A,t)@[0,7], [3*.9**t-3*.2**t, 3*.9**t+4*.2**t])
ok([4,3]@A, [3.6,2.7]); ok(vp(M(.6,.3,.2,.5))[0], .8); ok(vp(M(.6,.5,.4,.5)), [1,.1]); ok(M(.6,.5,.4,.5)@[5,4], [5,4]); ok(np.array([5,4])+4*np.array([1,-1]), [9,0]); ok(np.linalg.matrix_power(M(.6,.5,.4,.5),60)@[9,0], [5,4])
V = np.linalg.eigvals(M(1.3,-.8,1,0)); ok([abs(V[0]), 360/np.degrees(abs(np.angle(V[0])))], [.894,8.3], .05)
G = M(-.3,.3,.1,-.1); ok(vp(G), [0,-.4]); ok(G@[3,-1], [-1.2,.4]); ok([1,3]@G, [0,0]); ok(30+30*np.exp(-2), 34.1, .05)
ok(vp(M(.5,.2,.3,.4)), [.7,.2]); ok(M(.5,.2,.3,.4)@[2,-3], [.4,-.6]); ok(np.linalg.solve(np.eye(2)-A, [.8,0]), [5,4]); ok(vp(M(-1,2,2,-1)), [1,-3]); ok(vp(M(1,1,1,0)), [1.618,-.618], .001)
W = M(.9,.2,.1,.8); ok(vp(W), [1,.7]); ok(np.linalg.matrix_power(W,3)@[300,300], [365.7,234.3]); ok(W@[2,1], [2,1])
d = np.loadtxt(D+"/algerie_monnaie_prix_1970_2025.csv", delimiter=",", skiprows=1); y = d[:,0]
def var(a, b, saut=None):
    k = [i for i in range(len(y)-1) if a <= y[i] and y[i+1] <= b and saut not in (y[i], y[i+1])]
    X = np.c_[np.ones(len(k)), d[k,1:]]; Y = d[[i+1 for i in k],1:]; B = np.linalg.lstsq(X, Y, rcond=None)[0]; e = Y-X@B
    s = np.sqrt(np.outer(np.diag(np.linalg.inv(X.T@X)), (e**2).sum(0)/(len(k)-3))); return len(k), B.T, s.T, np.linalg.eigvals(B.T[:,1:])
n, B, s, v = var(1970, 2025, 2001); assert n == 53; ok(B, [[8.80,.361,.052],[1.09,.029,.813]], .0051); ok(sorted(v), [.36,.82], .005); ok(sorted(np.roots([1,-1.174,.292])), [.358,.816], .0006); ok(10*1.96*s[1,1], 1.6, .1)
ok([np.trace(B[:,1:]), np.linalg.det(B[:,1:]), np.log(2)/-np.log(max(v))], [1.174,.292,3.4], .06); ok(np.linalg.solve(np.eye(2)-B[:,1:], B[:,0])[1], 8.1, .1)
for q, w in (((1970,2000),(-.06,.79,.80)), ((2002,2025),(.10,.41,.44))):
    n, C, z, v = var(*q); ok([C[1,1], C[1,2], max(abs(v))], w, .0051); assert abs(C[1,1]) < 2*z[1,1]; print(q, n, v.round(3), "tour", (2*np.pi/abs(np.angle(v[0]))).round(1) if np.iscomplex(v[0]) else "-")
print("chapitre 4 : tous les nombres sont confirmés")
