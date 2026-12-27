"""Contrôle des nombres du chapitre 7. Lancer : python3 verif_ch07.py (demande numpy)"""
import csv, pathlib
import numpy as np
def ok(a, b, d): assert np.allclose(a, b, atol=d), (a, b)
ici = pathlib.Path(__file__).parent; lire = lambda f: {int(r["annee"]): r for r in csv.DictReader(open(ici/f))}
# le pays têtu, année par année
def tetu(T, s, d, r, p):
    for _ in range(T): d = (1+r)*d+p-s
    return p+r*d
S = lambda T: tetu(T, 1, 50, .04, 1); px = lambda s, m: 100*(s/m)/(1-s/m)
ok([S(0), S(10), S(20)], [3, 3.96, 5.38], .005); ok([px(1, 25), px(S(0), 25), px(S(10), 25), px(S(20), 25), px(4, 20)], [4.2, 13.6, 18.8, 27.4, 25], .05)
ok([tetu(10, 2, 40, .05, 2), tetu(15, 1, 60, .05, 1), tetu(15, 1, 60, .05, 0)], [5.26, 7.24, 5.16], .006)
v = 1/1.04; pv = lambda s, T: sum(s*v**t for t in range(1, T+1))+sum(tetu(T, s, 50, .04, 1)*v**t for t in range(T+1, 3000)); ok([pv(1, 10), pv(0, 20), pv(2.5, 5)], [75]*3, 1e-6)
# le prix qui sort du budget
V = lambda s, r: sum(s/(1+r)**t for t in range(1, 5000)); ok([50/V(2, .04), 55/V(2, .04), 55/V(2.2, .04), 50/V(1.6, .04), 60/V(3, .05), 60/V(2.4, .05)], [1, 1.1, 1, 1.25, 1, 1.25], 1e-6)
# deux chefs, par essai
def tient(ph, ga, d=50, x=2, r=.04):
    L = []
    for k in range(0, 9):
        a, b = k/100, x-d*k/100
        for _ in range(3000): a *= ph; b *= 1+r-ga
        if abs(a) < 1e-6 and abs(b) < 1e-6: L.append(k)
    return L
assert tient(1.5, .1) == [0] and tient(.5, 0) == [4] and tient(1.5, 0) == [] and len(tient(.5, .1)) == 9 and tient(1.2, .02) == [] and len(tient(.9, .06)) == 9
ok([sum(4*.5**t for t in range(500)), sum(4*.8**t for t in range(500)), 100*3/40, sum(7.5*.6**t for t in range(500))], [8, 20, 7.5, 18.75], 1e-6); ok(np.log(.5)/np.log(.94), 11.2, .1); ok(2*.94**np.arange(3), [2, 1.88, 1.77], .005)
# deux poches
def deux(D, H, i, j, w=0): return i*D-(i*H-w*i*H-(1-w)*j*H)
ok([deux(50, 20, .04, 0), 2-deux(50, 20, .04, 0, .9), deux(80, 30, .05, .01)], [1.2, .08, 2.8], 1e-9)
# le plafond
def st(a, n, R=100., g=.05): return sum(a*R/(1+g)**k for k in range(n))
ok([st(.1, 1), st(.2, 1), st(.2, 5), .2*(100-100/1.05**5), st(.15, 3, 200, 0), st(.2, 4000)/100], [10, 20, 90.9, 4.33, 90, 4.2], .02)
# l'Algérie
E, C = lire("algerie_budget_dette_fonds_1999_2025.csv"), lire("algerie_base_credit_etat.csv")
D = lambda t: -float(E[t]["solde"])/100*float(E[t]["pib"]); M = lambda t: float(C[t]["credit_etat"])-float(C[t-1]["credit_etat"])
ok([D(t) for t in (2017, 2018, 2019, 2020, 2024)], [1580, 1406, 1963, 2195, 5054], .8); ok([M(t) for t in (2017, 2018, 2019, 2020, 2024)], [2837, 1890, 925, 1698, 2254], .8)
Y, Z = range(2017, 2021), range(2021, 2024); ok([sum(map(D, Y)), sum(map(M, Y)), sum(map(D, Z)), sum(map(M, Z))], [7144, 7350, 4398, -2615], .8); ok([sum(map(M, Y))/sum(map(D, Y)), M(2024)/D(2024), M(2018)/D(2018)], [1.03, .45, 1.34], .006)
x = 100*M(2024)/float(E[2024]["pib"]); ok([x, x/float(E[2023]["dette"])*100], [6.2, 13], .2); ok(((1.0723*1.0927*1.0932)**(1/3)-1)*100, 8.6, .05); ok([.25/(9.27-1.42), 9.27-1.42, 9.6-1.42], [.03, 7.9, 8.2], .06)
ok([.2*9251, .2*9251/8632*100, .6*9251, 9251/37775], [1850, 21.4, 5551, .245], .5); ok(102.5/1.096, 93.5, .05)
ok((sum(map(M, Y))-float(E[2016]["fonds"]))/sum(map(D, Y)), .92, .002); assert float(E[2020]["fonds"]) == 0
print("chapitre 7 : tous les nombres sont confirmés")
