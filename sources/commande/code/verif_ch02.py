"""Contrôle des nombres du chapitre 2. Lancer : python3 verif_ch02.py (demande numpy)"""
import csv, pathlib
import numpy as np
def ok(a, b, d): assert np.allclose(a, b, atol=d), (a, b)
ici = pathlib.Path(__file__).parent; A = {int(r["annee"]): r for r in csv.DictReader(open(ici/"algerie_petrole_1998_2024.csv"))}
# la semaine : coût d'un plan u(t), par petits pas
def cout(u, T, b=20, n=200000):
    d = T/n; t = (np.arange(n)+.5)*d; v = u(t); x = np.cumsum(v)*d; return np.sum(v*v+b*x)*d, x[-1]
def plan(t0): return lambda t: np.maximum(10*(t-t0), 0)
t0 = 7-2*np.sqrt(90/20); ok([t0, 10*(7-t0)], [2.76, 42.4], .03); ok(cout(plan(t0), 7), [5091, 90], .6); ok(cout(lambda t: 90/7+0*t, 7), [7457, 90], .6); ok([7*(90/7)**2, 20*90*3.5], [1157, 6300], .5)
rng = np.random.default_rng(0); t = (np.arange(700)+.5)/100; C = lambda v: np.sum(v*v+20*np.cumsum(v)/100)/100; u = plan(t0)(t); u *= 90/(u.sum()/100)
for _ in range(500): w = np.maximum(u+rng.normal(size=700)*rng.choice([1, 5]), 0); w *= 90/(w.sum()/100); assert C(w) > C(u)-1e-6
ok([(90-245)/7, 5*2.2143**2-22.143*2.2143], [-22.14, -24.5], .05); ok([20*(0-t0), 20*(7-t0)], [-55, 85], .3)
g = lambda s, P: P*cout(plan(s), 7)[1]-cout(plan(s), 7)[0]; S = np.arange(0, 6.9, .05); ok([S[np.argmax([g(s, P) for s in S])] for P in (100, 60)], [2, 4], .03); ok([cout(plan(2), 7)[1], cout(plan(4), 7)[1]], [125, 45], .01)
s2 = 7-2*np.sqrt(2); ok([s2, 10*(7-s2)], [4.17, 28.3], .03); ok(cout(plan(s2), 7), [1508.5, 40], .3); ok(5-(7-t0), .76, .01)
# les poules : on choisit en partant de la fin
def poules(k, T, x0, n=20000):
    d = T/n; V = 0; bati = 0
    for _ in range(n): a, b = d+V, (1+k*d)*V; bati += b > a; V = max(a, b)
    return bati*d, x0*V
ok(poules(.5, 6, 10), [4, 147.8], .06); ok(poules(.4, 10, 5), [7.5, 251], .2); ok(poules(.1, 8, 1), [0, 8], 1e-6); ok(poules(.25, 10, 100), [6, 1793], 1.5); ok(poules(.25, 3, 1), [0, 3], 1e-6); ok([20*(np.exp(1.5)-1), 10*np.e**2, 2*np.e**2], [69.6, 73.9, 14.8], .06)
# la citerne
def vend(P, m, S):
    R = 0
    for p in sorted(P, reverse=True):
        q = min(m, S); R += p*q; S -= q
        if S <= 0: return R, p
P = [4, 7, 3, 9, 6, 5, 8, 2, 6.5, 10]; ok(vend(P, 10, 55), [435, 6], 0); ok([5.5*sum(P), 435/332.75], [332.75, 1.307], .001); ok(vend([5, 9, 4, 7, 6], 10, 25)+vend([5, 9, 4, 7, 6], 10, 33), [190, 6, 235, 5], 0)
# le pétrole
p = {t: float(A[t]["brent"]) for t in A}; q = {t: float(A[t]["production"]) for t in A}; v = {t: p[t]/1.05**(t-1998) for t in A}; Y = sum(q.values())/1992
ok([Y, sum(q.values())*.365/1000, 27-Y], [21.96, 15.96, 5.04], .006); ok(sorted(v.values())[:6], [12.8, 14.3, 17.0, 18.1, 20.6, 21.1], .06); assert sorted(v, key=v.get)[:6] == [1998, 2020, 1999, 2016, 2002, 2001]
def best(bas):
    reste = sum(q.values())-27*bas; G = 0
    for t in sorted(v, key=lambda t: -v[t]): a = min(1992-bas, reste); reste -= a; G += v[t]*(bas+a)
    return G*.365/1000
R = sum(v[t]*q[t] for t in v)*.365/1000; ok([R, best(0), best(1000)], [521, 564, 553], .6); ok([best(0)/R, best(1000)/R], [1.08, 1.06], .005)
lam = v[2001]; ok([lam*1.05**(t-1998) for t in (1998, 2002, 2008, 2012, 2016, 2020, 2022, 2024)], [21.1, 25.7, 34.4, 41.8, 50.85, 61.8, 68.14, 75.13], .035)
for t in v: assert (p[t] < lam*1.05**(t-1998)-1e-9) == (t in (1998, 1999, 2002, 2016, 2020))
ok(np.corrcoef(list(p.values()), list(q.values()))[0, 1], -.02, .005); ok([81*1.05**10, 81*1.02**10, 69*1.05**10, 21.1*1.05**12], [132, 99, 112, 38], .6)
print("chapitre 2 : tous les nombres sont confirmés")
