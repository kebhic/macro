"""Contrôle des nombres du chapitre 1 (Karim, Yamina, Samia, chocs, mesure, Algérie, exercices). Lancer : python3 verif_ch01.py"""
import csv, os
import numpy as np
D = os.path.dirname(os.path.abspath(__file__)); L = np.log
def ok(a, b, d=.051): assert np.allclose(a, b, atol=d), (a, b)
def s(a, b, u, n):
    v = [u]
    for _ in range(n): v.append(a*v[-1]+b)
    return np.array(v)
f = lambda a, b, u, t: b/(1-a)+a**t*(u-b/(1-a)); hl = lambda a: L(2)/-L(abs(a))
ok([L(3)/L(1.02), f(1.02,-2,100,36), f(1.02,-1.9,100,60), f(1.02,-3,100,36)], [55.5,100,111.4,48.0]); ok(s(1.02,-3,100,36)[-1], 48.0)
ok(s(.8,40,100,3), [100,120,136,148.8]); ok([40/.2, hl(.8), 100*.5**5], [200,3.1,3], .13)
ok(s(-.5,120,110,4)[1:], [65,87.5,76.3,81.9]); ok(s(-1.2,176,90,4)[1:], [68,94.4,62.7,100.7]); ok([120/1.5,176/2.2], 80)
ok([10*.8**6, 10/np.sqrt(.36), 10/np.sqrt(1-.95**2)], [2.6,16.7,32], .06)
def droite(x):
    x = np.array(x, float); X, Y = x[:-1], x[1:]; e = X-X.mean(); a = (e@Y)/(e@e); b = Y.mean()-a*X.mean(); return a, b, b/(1-a), hl(a)
ok(droite([10,6,5,2,3]), [.43,1.54,2.7,.8], .02); ok([hl(.9), hl(.53)], [6.6,1.1])
rng, a, n, N = np.random.default_rng(1), .9, 10, 20000; u = np.zeros((N, n+1)); u[:,0] = rng.normal(size=N)/np.sqrt(1-a*a)
for t in range(n): u[:,t+1] = a*u[:,t]+rng.normal(size=N)
x, y = u[:,:-1], u[:,1:]; e = x-x.mean(1, keepdims=True); ok([((e*y).sum(1)/(e**2).sum(1)).mean(), .9-3.7/10, 1-4/10], [.53,.53,.6], .005)
R = {int(r["annee"]): float(r["dette"]) for r in csv.DictReader(open(D+"/algerie_dette_1999_2025.csv", encoding="utf-8"))}
P = lambda i, j: droite([R[k] for k in range(i, j+1)])
ok(P(1999,2025), [.885,2.77,24.1,5.7], .04); ok(P(1999,2014), [.829,.39,2.3,3.7], .02); ok(P(2015,2025), [.747,13.80,54.6,2.4], .03)
ok([R[2005], R[2006], R[2016], R[2017]], [25.4,22.5,18.1,24.0], 0)
ok(L(100)/L(2), 6.6); ok(.8**12, .07, .002); ok(2/2.2, .91, .002); ok(L(2)/L(1.02), 35.0); ok([30/.1, hl(.9)], [300,6.6])
ok(s(.9,2,90,10)[-1], 44.4); ok(s(.6,10,50,3), [50,40,34,30.4]); ok(s(-.6,200,150,3), [150,110,134,119.6]); ok([10*.343, 10/.3], [3.4,33.3])
m = 5/(1-1.005**-120); ok([m, 120*m], [11.10,1332], .4); ok((.83+1/15)/.8, 1.12, .002); ok([.747*52.1+13.80, .885*52.1+2.77], [52.7,48.9])
ok([L(2)/L(1.01), hl(.8)], [69.7,3.1]); ok(s(-.8,90,60,3), [60,42,56.4,44.9]); ok((.5+1/7)/(4/7), 1.13, .006)
q = 0; v = 99.
while v > 0: v = 1.02*v-2; q += 1
ok(q/12, 19.4, .2); print("chapitre 1 : tous les nombres sont confirmés")
