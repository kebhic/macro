"""Refait les nombres du chapitre 4, « Monnaie et rigidités nominales » (quelques secondes)."""
import csv, os
import numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def ok(x, y, d=2):
    assert abs(round(float(x), d) - y) < 1e-9, (x, y)
gain = lambda P, c, N, P0, e: (P - c) * N * (P / P0) ** -e
# l'ardoise et le village
ok(1000 * 1.05 ** -5, 784, 0); ok(gain(10.5, 8.4, 1000, 10, 5), 1645, 0); ok(gain(10.5, 8.4, 1000, 10, 5) - 1600, 45, 0)
ok(1000 * 1.1 ** -5, 621, 0); ok(gain(11, 8.8, 1000, 10, 5), 1366, 0); ok(gain(11, 8.8, 1000, 10, 5) - 1200, 166, 0)
ok(950 * .95 ** -5, 1228, 0); ok(gain(9.5, 7.6, 950, 10, 5) - 2280, 53, 0); ok(gain(9.9, 7.92, 990, 10, 5) - gain(10, 7.92, 990, 10, 5), 2, 0)
ok(900 * 1.1 ** -3, 676, 0); ok(gain(9.9, 6.6, 900, 9, 3), 2231, 0); ok(gain(440, 330, 100, 400, 4), 7513, 0); ok(gain(480, 360, 100, 400, 4), 5787, 0)
# attendre
T = lambda F, b, p: (6 * F / (b * p * p)) ** (1 / 3)
ok(T(.01, 10, .06), 1.19); ok(T(.01, 10, .48), .30); ok(T(.02, 10, .04), 1.96); ok(T(.02, 10, .32), .49)
# le dé
kap = lambda th, b=.99: (1 - th) * (1 - b * th) / th
k = kap(.75); ok(k, .0858, 4) if round(k, 4) == .0858 else ok(k, .08583, 5)
ok(k * sum(.99 ** np.arange(4)), .34); ok(k * .99 ** 4, .08); ok(kap(.5), .505, 3); ok(k * 1.99, .17); ok(k, .09); ok(.01 / k, .12)
def lam(phi, th=.75, b=.99):
    B = 1 + b + kap(th) * phi; return (B - (B * B - 4 * b) ** .5) / 2 / b
ok(1 + .99 + k, 2.0758, 4); ok(1.99 + k / 4, 2.0115, 4); ok(lam(1), .75, 6); ok(lam(1, .6), .6, 6); ok(lam(.25), .868, 3)
ok(np.log(.5) / np.log(.75), 2.4, 1); ok(np.log(.5) / np.log(lam(.25)), 4.9, 1); ok(np.log(.5) / np.log(.6), 1.4, 1); ok(1 / .99 / .75, 1.35)
for f, v in ((1, (.75, .56, .42, .24, .08)), (.25, (.87, .75, .65, .49, .28))):
    for j, y in zip((1, 2, 3, 5, 9), v): ok(lam(f) ** j, y)
# les durées
ok(-1 / np.log(.79), 4.2, 1); ok(100 * (1 - np.exp(-1 / 11)), 8.7, 1); ok(100 * (1 - np.exp(-1 / 8)), 11.8, 1); ok(-1 / np.log(.91), 10.6, 1); ok(.91 ** 3, .75)
# l'Algérie
r = 209.515 / 61.631; ok(r, 3.4, 1); ok(7.5 * r, 25.5, 1); ok(7.5 / r, 2.2, 1); ok(3.4 ** .1, 1.13)
A = list(csv.DictReader(open("algerie_prix_alger_2015_2024.csv"))); X = {c: np.array([float(a[c]) for a in A]) for c in A[0]}
S = (169.2 * X["frais"] + 262.1 * X["industriels"] + 398.9 * X["manufactures"] + 169.8 * X["services"]) / 1000
assert abs(S - X["ensemble"]).max() < .01
for c, h, m, n in (("electricite", 0, 0, 7), ("postes", 2, 1, 5), ("transports", 13, 10, 1), ("services", 24, 5, 0), ("pain", 25, 11, 1), ("manufactures", 48, 7, 0), ("frais", 63, 22, 2), ("ensemble", 45, 9, 0)):
    x = X[c][2:]; d = 100 * (x[1:] / x[:-1] - 1); ok(100 * (x[-1] / x[0] - 1), h, 0); ok(d.max(), m, 0); assert (d < .005).sum() == n, (c, d)
ok(X["ensemble"][2] / X["ensemble"][9], .69); ok(X["ensemble"][5] / X["ensemble"][9], .75)
M = list(csv.DictReader(open("algerie_ipc_mensuel_2015_2024.csv"))); assert len(M) == 120
for c, n in (("habillement", 11), ("logement", 54), ("sante", 39)):
    z = [M[i]["mois"] for i in range(1, 120) if M[i][c] == M[i - 1][c]]; assert (len(z), z.count("4")) == (n, 10), (c, len(z), z.count("4"))
ok((119 / 39) ** 10 / 1e4, 7, 0)
print("Chapitre 4 : tous les nombres sont confirmés.")
