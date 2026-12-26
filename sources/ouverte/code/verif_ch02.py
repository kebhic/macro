"""Contrôle des nombres du chapitre 2. Lancer : python3 verif_ch02.py (demande numpy)"""
import csv, numpy as np
from math import log, sqrt
def ok(a, b, d): assert np.allclose(a, b, atol=d), (a, b)
# régimes
def fixe(s, m, A, X): y = (A+X)/(s+m); return y, X-m*y
def flot(s, m, A, X, b): y = A/s; return y, 100+(m*y-X)/b
ok([fixe(.4, .1, 160, 40), fixe(.4, .1, 160, 20), fixe(.4, .1, 160, 10), fixe(.3, .2, 120, 80), fixe(.3, .2, 120, 50)], [(400, 0), (360, -16), (340, -24), (400, 0), (340, -18)], 1e-6)
ok([flot(.4, .1, 160, 20, 1), flot(.4, .1, 160, 10, 1), flot(.3, .2, 120, 50, 2)], [(400, 120), (400, 130), (400, 115)], 1e-6)
# coffre
n = lambda R, D, l: log(1-R*(1-l)/D)/log(l)
ok([n(50, 16, .75), 50/16, n(90, 20, .8), n(30, 18, .5), 16/.25, 16/.5, 20/.3, 195/30], [5.3, 3.1, 10.3, 2.6, 64, 32, 66.7, 6.5], .05); ok(n(50, 16, .99999), 50/16, .001); ok(1/log(2), 1.44, .005)
# corde
def corde(su, sv, k, a): B, M = (su/k)**2, (sv/a)**2; w = M/(B+M); return sqrt(B), sqrt(M), w, B*M/(B+M), w*a/((1-w)*k)
ok(corde(10, 5, .5, .5), [20, 10, .2, 80, .25], 1e-6); ok(corde(6, 8, .4, .5), [15, 16, .532, 119.8, 1.42], .06); ok([sqrt(80), sqrt(119.8)], [8.9, 10.9], .06)
# panier
ok([1.1**-.6, 1.1**.4, 1.2**-.5, 1.2**.5], [.944, 1.039, .913, 1.095], .001)
ok([152.09/129.55, 149.96/139.90, 139.90/129.55, 149.96/152.09], [1.174, 1.072, 1.080, .986], .0006); ok(log(139.90/129.55)/log((152.09/129.55)/(149.96/139.90)), .845, .001)
# Algérie
d = {int(r['annee']): r for r in csv.DictReader(open('algerie_reserves_dollar_2002_2025.csv'))}; v = lambda t, k: float(d[t][k])
p = [100*(v(t, 'dollar')/v(t-1, 'dollar')-1) for t in range(2014, 2022)]; c = [100*(v(t-1, 'reserves')-v(t, 'reserves'))*v(t, 'dollar')/v(t-1, 'base') for t in range(2014, 2022)]
ok([p[1], c[1], p[1]+c[1], c[1]/(p[1]+c[1]), sum(c)/(sum(c)+sum(p)), c[2]/(c[2]+p[2])], [25, 75.3, 100.3, .75, .84, .88], .06); ok([p[2], c[2]], [8.7, 63.5], .05)
ok([v(2013, 'reserves')-v(2021, 'reserves'), 100*(v(2021, 'dollar')/v(2013, 'dollar')-1)], [149, 70], .5)
f = lambda a, b: sum((v(t, 'reserves')-v(t-1, 'reserves'))*v(t, 'dollar') for t in range(a+1, b+1))
ok([f(2005, 2013), -f(2013, 2021)], [9800, 16200], 40); ok(v(2013, 'reserves')-v(2005, 'reserves'), 138, .5)
e = {int(r['annee']): float(r['credit_etat']) for r in csv.DictReader(open('algerie_base_credit_etat.csv'))}
ok([e[2021]-e[2013], e[2005], e[2013], v(2013, 'base'), v(2021, 'base'), v(2013, 'base')-v(2005, 'base')], [11800, -1987, -5647, 4138, 8143, 3000], 40)
ok([194.7/65.7*12, 52.5/74.3*12], [35.6, 8.5], .05)
g = lambda k: np.array([100*log(v(t, k)/v(t-1, k)) for t in range(2003, 2026)]); x, z = g('euro_en_dollars'), g('dollar')
b, a = np.polyfit(x, z, 1); ok([b, a, np.corrcoef(x, z)[0, 1]**2], [-.66, 2.7, .57], .01); m = np.arange(2003, 2026) != 2015; ok(np.polyfit(x[m], z[m], 1)[0], -.48, .005)
print("chapitre 2 : tous les nombres sont confirmés")
