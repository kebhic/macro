"""Contrôle des nombres du chapitre 3. Lancer : python3 verif_ch03.py (demande numpy)"""
import csv, os
import numpy as np
D0 = os.path.dirname(os.path.abspath(__file__)); L = np.log
lire = lambda f: list(csv.DictReader(open(D0+'/'+f, encoding='utf-8')))
def ok(a, b, d): assert np.allclose(a, b, atol=d), (a, b)
g = lire('algerie_prix_groupes_oct2026.csv'); h = np.array([float(r['hausse_an']) for r in g]); p1 = np.array([float(r['part_2011']) for r in g]); p2 = np.array([float(r['part_2022']) for r in g])
ok([p1.sum(), p2.sum()], [100, 100], .01)
r1 = np.average(h[[1,3,4,6,7]], weights=p1[[1,3,4,6,7]]); r2 = np.average(h[[1,3,4,5,6,7]], weights=p2[[1,3,4,5,6,7]]); ok([r1, r2], [7.15, 5.27], .006)
H = np.array([8.27,.83,1.66,r1]); f = lambda w: np.array(w)@H/100
a, b, c = f([54.1,20.3,6.3,19.3]), f([28,18.5,24,29.5]), f([41.8,20.4,12,25.8]); ok([a,b,c,a-b,(54.1-28)*.0827], [6.13,4.98,5.67,1.15,2.2], .05)
ok(np.array([.541,.203,.063,.193])*H, [4.47,.17,.10,1.38], .006); ok(np.array([.28,.185,.24,.295])*H, [2.32,.15,.40,2.11], .006); ok(np.array([.418,.204,.12,.258])*H, [3.46,.17,.20,1.84], .006)
m = (c-.035*a-.26*b)/.705; ok([m, .1*a+.1*b+.8*m, .1*a+.1*b+.8*m-c], [5.90,5.83,.16], .006)
be = .261/L(26/3.5); rn = (c-.418*8.27)/.582; ok([26/3.5, L(26/3.5), be, be*L(2), rn, be*L(2)*(8.27-rn), .261*(8.27-rn)], [7.43,2.005,.130,.090,3.80,.40,1.17], .006)
v = lire('algerie_ipc_alger_national_2025_2026.csv'); A = np.array([float(x['alger']) for x in v]); B = np.array([float(x['national']) for x in v])
ok([A[-1]/A[0], B[-1]/B[0], B[0]/A[0], B[-1]/A[-1], 100*(A[5]/A[4]-1), 100*(B[5]/B[4]-1)], [1.094,1.076,1.078,1.060,3.5,3.4], .04); assert .37 < (A[5]/A[4]-1)/(A[-1]/A[0]-1) < .5 and .4 < (B[5]/B[4]-1)/(B[-1]/B[0]-1) < .5
P = {int(x['annee']): float(x['prix']) for x in lire('algerie_prix_1999_2025.csv')}; I = lambda s,e: np.prod([1+P[y]/100 for y in range(s+1,e+1)])
d = {int(x['annee']): (float(x['prive']), float(x['public'])) for x in lire('algerie_public_prive_1999_2021.csv')}; q = np.array(d[2021])/np.array(d[1999]); Z = I(1999,2021)
ok([Z, *q, *(q/Z), *(100*L(q/Z)/22)], [2.37,8.02,3.40,3.39,1.43,5.5,1.6], .05)
S = I(2020,2025); ok([S, 24000/S, 20000*S, 1.2/S], [1.352,17755,27034,.89], 6); ok(1.2/S, .888, .001)
ok([I(2004,2022), 1.2e6/I(2004,2022), I(2011,2022), 175461/122274/I(2011,2022)], [2.25,533261,1.74,.83], 10); ok(175461/122274/I(2011,2022), .826, .001)
al = 100*.28*2753.1/2414.2; ok(al, 31.9, .05); T = lambda x,l: (x*8.27+l*.83+(100-x-l)*r2)/100; U = lambda x,l: (x*8.27+(100-x-l)*r2)/(100-l)
ok([T(35.8,34.2), T(31.9,22.1), U(35.8,34.2), U(31.9,22.1), 35.8/.658, 31.9/.779], [4.83,5.25,6.90,6.50,54.4,40.9], .06)
ok([.039/L(10), .130/.0169, 100*.0169*L(2)], [.017,7.7,1.2], .06); ok(-L(.9)/.01, 10.5, .05)
ok([.6*8.27+.1*.83+.2*1.66+.1*7.15, .541*-1.7, .28*-1.7, .07*20.72, 100*.07*20.72/5.67, np.exp(.22), 3.39/1.25, 3.39*1.25], [6.1,-.92,-.48,1.45,26,1.25,2.7,4.2], .5)
ok([L(1.078), L(1.060), .058/.017], [.075,.058,3.4], .1); w = np.array([.6,.5,.2]); D = np.array([20,40,140.]); x = 2+8*w; ok([*x, D@w/200, D@x/200, x.mean(), np.mean(D*x)-D.mean()*x.mean()], [6.8,6,3.6,.3,4.4,5.47,-1.067*66.7], .2)
print("chapitre 3 : tous les nombres sont confirmés")
