"""Contrôle des nombres du chapitre 1 (cahier, village, école, banque, deux mesures, Algérie, exercices). Lancer : python3 verif_ch01.py"""
import csv, os
import numpy as np
D = os.path.dirname(os.path.abspath(__file__))
def ok(a, b, d=.051): assert np.allclose(a, b, atol=d), (a, b)
# cahier
ok([500-(180+30+40+100+15+120+12+40), 510-(160+30+40), 280-115, -37+20+10+120+12+40], [-37, 280, 165, 165], 0)
# village
P = np.array([320,510,50,110,100,40]); m = np.array([60,0,0,20,40,0]); Z = np.zeros((6,6)); Z[0,1]=160; Z[4,1]=30; Z[5,1]=40; Z[4,2]=10
VA = P-Z.sum(0)-m; W = np.array([40,100,15,90,25,0]); T = np.array([5,15,5,0,5,0]); ok(VA, [260,280,40,90,60,40], 0); ok(VA-W-T, [215,165,20,0,30,40], 0)
ok([P.sum(), P.sum()-VA.sum(), VA.sum(), W.sum(), T.sum()], [1130,360,770,270,30], 0)
R = np.array([[180,0,0,0,160,0,0,0,20],[140,0,50,0,0,190,0,0,0],[510,0,0,25,0,535,0,0,0],[100,0,0,5,40,65,0,0,0],[50,0,-50,0,0,0,0,0,0],[110,0,0,0,0,0,110,0,0],[40,0,0,0,40,0,0,0,0],[0,110,0,10,0,0,0,120,0],[0,120,0,0,120,0,0,0,0]])
ok(R[:,:4].sum(1), R[:,4:].sum(1), 0); s = R.sum(0); ok(s, [1130,230,0,40,360,790,110,120,20], 0); ok([s[:4].sum(), VA.sum()+40, s[5:].sum()-s[1], W.sum()+T.sum()+40+470], [1400,810,810,810], 0)
ok([1130-810, 360-40, 110/50, 110/60], [320, 320, 2.2, 1.83], .004)
# banque
def sif(iD, iL, r, D_, L): return (iL-r)*L, (r-iD)*D_
ok(sum(sif(.02,.07,.04,1000,800)), 44, 1e-9); ok([sum(sif(.02,.07,.04,100,600)), sum(sif(.02,.07,.04,900,200)), 56-20+.04*200], [20,24,44], 1e-9); a, b = sif(.01,.06,.03,500,400); ok([a+b, .8*b+.25*a], [22,11], 1e-9)
# deux mesures : poids cherché par essais, sans formule
def best(y1, s1, y2, s2):
    w = np.linspace(0,1,100001); v = w**2*s1**2+(1-w)**2*s2**2; i = v.argmin(); return w[i], w[i]*y1+(1-w[i])*y2, v[i]**.5
ok(best(800,10,850,20), [.8,810,8.94], .006); ok([825, .5*500**.5], [825,11.2]); ok(best(500,5,520,15), [.9,502,4.74], .006); ok(best(335,10,360,20), [.8,340,8.94], .006); ok(40/1.6, 25)
# exercices
ok([300+15-130-10, 175-65, 300-120-10-60-5-50, 520-370-20, 300/1000, 300/1200], [175,110,55,130,.3,.25], 1e-9); ok([680+40, 790+120+20-210, 180+70+470], [720]*3, 0)
ok([170+90+70+10, 310+80+60-110, 150+10+180, 200+100+10], [340,340,340,310], 0)
# Algérie
L = list(csv.DictReader(open(D+"/algerie_comptes_2021_2024.csv"))); C = ["production","conso_interm","valeur_ajoutee","salaires","impots_production","excedent"]
A = {(l["annee"], l["branche"], l["secteur"]): np.array([int(l[c]) for c in C])/1000 for l in L}; assert len(A) == len(L) == 352
for v in A.values(): ok([v[0]-v[1], v[3:].sum()], v[2], .0011)
for an in ("2021","2022","2023","2024"):
    br = sorted({k[1] for k in A if k[0]==an} - {"Ensemble"}); se = {k[2] for k in A} - {"Total"}; assert len(br) == 27, len(br)
    ok(sum(A[an,x,"Total"] for x in br), A[an,"Ensemble","Total"], .0011)
    for x in se: ok(sum(A[an,b_,x] for b_ in br if (an,b_,x) in A), A[an,"Ensemble",x], .0011)
G = {}; S = {}; X = {}
for l in csv.DictReader(open(D+"/algerie_pib_2021_2024.csv")):
    for an in ("2021","2022","2023","2024"): G[an,l["optique"]] = G.get((an,l["optique"]),0)+int(l[an]); X[an,l["poste"]] = int(l[an])/1000
for an in ("2021","2022","2023","2024"): assert G[an,"production"] == G[an,"dépense"] == G[an,"revenu"]; S[an] = 100*X[an,"Variation des stocks"]*1000/G[an,"production"]
ok([S["2021"], S["2022"], S["2023"], S["2024"]], [4.0, 4.7, 4.9, 5.9]); ok(100*(G["2024","revenu"]/G["2021","revenu"]-1), 43.5)
E = lambda b_, s_="Total", an="2024": A[an, b_, s_]; tot = E("Ensemble")[2]
ok([100*E("Ensemble",x)[2]/tot for x in ("SNF publiques","Entreprises privées","Sociétés financières","Administrations")], [27.8,56.7,.7,14.8])
ok([100*E("Ensemble",x)[3]/E("Ensemble",x)[2] for x in ("SNF publiques","Entreprises privées","Administrations","Total")], [13.0,13.8,90.2,25.1]); v = E("Ensemble","Entreprises privées"); ok(100*v[5]/v[2], 83.3)
nom = lambda d: [b_ for b_ in {k[1] for k in A} if b_.startswith(d)][0]
part = lambda d: 100*E(nom(d))[3]/E(nom(d))[2]
ok([part(x) for x in ("Extraction","Agriculture","Activités fin","Transports","Commerce","Construction","Industries alim","Électricité","ducation" if 0 else "Éducation","Administration")], [4.3,10.4,14.1,14.5,17.0,17.2,22.2,27.9,87.4,92.4])
p = E("Ensemble","SNF publiques")-E(nom("Extraction"),"SNF publiques")-E(nom("Raffinage"),"SNF publiques"); q = E("Ensemble","SNF publiques"); ok([p[2],p[3],100*p[3]/p[2]], [3692.5,1042.1,28.2]); ok([100*(1-p[2]/q[2]), 100*(1-p[3]/q[3])], [61.3, 15.8])
ok(100*706.9/36103.5, 2.0); ok([100*-E(nom("Branche"),"Total",an)[2]*1000/G[an,"production"] for an in ("2021","2022","2023","2024")], [1.9,1.5,1.8,2.0]); ok([100*6316.2/25153.2, 100*8621.6/36103.5, 100*6316.2/23690.9], [25.1,23.9,26.7]); ok(25153.2-6316.2-3126.0, 15711.0)
ok([100*E(nom(x))[1]/E(nom(x))[0] for x in ("Raffinage","Construction","Industries alim")], [23.5,36.9,74.0])
for x, r in (("Commerce",[4885.0,852.5,4032.5,683.8,143.7,3205.0,17.0,3.6]),("Extraction",[6257.0,1953.5,4303.5,184.5,1186.4,2932.6,4.3,27.6])): v = E(nom(x)); ok(list(v)+[100*v[3]/v[2],100*v[4]/v[2]], r, .11)
ok(100*3205/4032.5, 79.5); print("chapitre 1 : tous les nombres sont confirmés")
