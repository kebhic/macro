"""Construit le site à partir de donnees/ et de codes/.

    python3 outils/construire.py            refait toutes les pages
    python3 outils/construire.py --codes    relance d'abord les codes R et Python et garde leurs sorties

Module requis : pyyaml. Rscript n'est nécessaire qu'avec --codes.
"""
import html, json, math, re, subprocess, sys
from pathlib import Path
import yaml

R = Path(__file__).resolve().parent.parent
lire = lambda f: yaml.safe_load((R / "donnees" / f).read_text(encoding="utf-8"))
e = html.escape
V, X, MOD, REFS, JOURNAL = lire("volumes.yml"), lire("externes.yml"), lire("modeles.yml"), lire("references.yml"), lire("journal.yml")
ref = {r["clef"]: r for r in REFS}
mod = {m["id"]: m for m in MOD}
NIV = ["L1", "L2", "L3", "Master", "Doctorat"]
NOMNIV = {"L1": "Licence 1", "L2": "Licence 2", "L3": "Licence 3"}
HOR = {"court": ("Court terme", "Les prix bougent peu. Trimestres et années."),
       "moyen": ("Moyen terme", "Les prix s'ajustent, les politiques comptent. Une décennie."),
       "long": ("Long terme", "Le capital, la technique, les générations.")}
SER = {"mesurer": ("Mesurer", '<path d="M4 26h24M7 26V15h4v11M14 26V9h4v17M21 26V4h4v22"/>'),
       "histoire": ("Histoire et débats", '<path d="M16 7c-3-2.500-7-3-12-2.500v20c5-.500 9 0 12 2.500 3-2.500 7-3 12-2.500v-20C23 4 19 4.500 16 7zM16 7v20"/>'),
       "methodes": ("Méthodes", '<path d="M4 28V4M4 28h24M6 24c5 0 5-14 9-14s3 10 7 10 4-4 6-4"/>'),
       "algerie": ("Économie algérienne", '<path d="M16 29s9-8.500 9-16a9 9 0 0 0-18 0c0 7.500 9 16 9 16z"/><circle cx="16" cy="13" r="3.200"/>'),
       "exercices": ("Exercices", '<path d="M5 27l1.500-6L22 5.500l4.500 4.500L11 25.500zM18.500 9l4.500 4.500"/>')}
ico = lambda s: f'<svg class="ico" viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{SER[s][1]}</svg>'
NAV = [("volumes.html", "Volumes"), ("parcours.html", "Parcours"), ("modeles.html", "Modèles"), ("histoire.html", "Chronologie"), ("en-classe.html", "En classe"), ("codes.html", "R et Python"), ("references.html", "Références"), ("projet.html", "Le projet")]
ETAT = {"projet": "au programme", "redaction": "en rédaction", "ligne": "en ligne"}


def nbsp(t):
    """Espaces insécables du français, hors balises, scripts et formules."""
    return "".join(x if re.match(r"<|\\\(|\\\[", x) else re.sub(r" ([:;?!»%])", "\u00a0\\1", x.replace("« ", "«\u00a0"))
                   for x in re.split(r"(<script.*?</script>|<pre.*?</pre>|\\\(.*?\\\)|\\\[.*?\\\]|<[^>]+>)", t, flags=re.S))


def page(chemin, titre, desc, corps, scripts=(), actif=None, tex=False):
    h = "../" * chemin.count("/")
    nav = "".join(f'<li><a href="{h}{u}"{" aria-current=page" if u == (actif or chemin) else ""}>{t}</a></li>' for u, t in NAV)
    s = "".join(f'<script src="{h}assets/{x}" defer></script>' for x in ("site.js", *scripts))
    if tex: s += f'<script>window.MathJax={{tex:{{inlineMath:[["\\\\(","\\\\)"]]}},options:{{enableMenu:false}}}}</script><script src="{h}assets/mathjax/tex-chtml.js" defer></script>'
    t = titre if chemin == "index.html" else f"{titre} | Bibliothèque de macroéconomie"
    f = R / chemin; f.parent.mkdir(exist_ok=True)
    f.write_text(f"""<!doctype html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(t)}</title><meta name="description" content="{e(desc)}"><meta property="og:title" content="{e(t)}"><meta property="og:description" content="{e(desc)}"><meta property="og:locale" content="fr_FR"><meta name="theme-color" content="#0f4736">
<link rel="icon" href="{h}assets/icone.svg" type="image/svg+xml"><link rel="stylesheet" href="{h}assets/site.css">{s}</head>
<body><a class="saut" href="#contenu">Aller au contenu</a>
<header class="tete"><div class="cadre"><a class="marque" href="{h}index.html">{(R / 'assets/icone.svg').read_text().strip().replace('<svg ', '<svg aria-hidden="true" ')}<span>Bibliothèque de macroéconomie</span></a>
<button class="btn menu" type="button" aria-expanded="false">Menu</button><nav aria-label="Rubriques"><ul>{nav}</ul></nav></div></header>
<main id="contenu">{nbsp(corps)}</main>
<footer class="pied"><div class="cadre"><p><b>Hicham Kebieche</b><br>Faculté des sciences économiques, commerciales et des sciences de gestion, Université Abderrahmane Mira de Béjaïa</p>
<p><b>Bibliothèques sœurs</b><br><a href="https://kebhic.github.io/micro/">Microéconomie</a><br><a href="https://kebhic.github.io/mathematics/">Mathématiques</a><br><a href="https://github.com/kebhic/econometrics">Économétrie</a></p>
<p>Les nombres des exemples sont fictifs, sauf mention d'une source.<br><a href="{h}projet.html">Méthode, règles et feuille de route</a></p></div></footer></body></html>
""", encoding="utf-8")


for c, v in {**V, **X}.items():
    v["code"] = c; v.setdefault("pre", []); v["url"] = v.get("url") or f"volumes/{c.lower()}.html"
ordre = lambda v: NIV.index(v["niveau"])
court = lambda t: t.split(" : ")[0] if t.startswith("Macroéconomie") else t

# ---------------------------------------------------------------- vignettes, calculées avec les équations des modèles
def vignette(i):
    W, H = 280, 168
    T = lambda P, x, y, c, w=3, d="": f'<path d="M{"L".join(f"{16 + 248 * (a - x[0]) / (x[1] - x[0]):.1f} {154 - 140 * (b - y[0]) / (y[1] - y[0]):.1f}" for a, b in P)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round"{d}/>'
    R_, G_, S_, L_ = "#e4577f", "#1c6b45", "#9fb2a8", "#b98a22"
    tir = ' stroke-dasharray="5 5"'
    if i == "circuit":
        P, y = [(400, 400)], 400
        for _ in range(9): z = 180 + .6 * y; P += [(y, z), (z, z)]; y = z
        o = T([(385, 385), (460, 460)], (385, 460), (385, 460), S_, 2) + T([(385, 411), (460, 456)], (385, 460), (385, 460), R_) + T(P, (385, 460), (385, 460), L_, 2)
    elif i == "oscillateur":
        Y = [0, 0]
        for _ in range(26): Y.append(1 + .6 * 2.4 * Y[-1] - .84 * Y[-2])
        o = T([(0, 2.5), (26, 2.5)], (0, 26), (-.1, 5.4), S_, 2, tir) + T(list(enumerate(Y[1:])), (0, 26), (-.1, 5.4), R_)
    elif i == "is-lm":
        D = (330, 520), (1, 9); f = lambda g: [(Y, 4 + (60 + g - .4 * Y) / 10) for Y in (330, 520)]
        o = T(f(100), *D, S_, 2, tir) + T(f(120), *D, R_) + T([(Y, .025 * Y - 6) for Y in (330, 520)], *D, G_)
    elif i == "taylor":
        D = (0, 20), (0, 14.500); g = lambda t: 8 / 1.25 ** t
        o = T([(0, 2), (20, 2)], *D, S_, 2, tir) + T([(t, 2 + g(t)) for t in range(21)], *D, R_) + T([(t, 4 + 1.5 * g(t)) for t in range(1, 21)], *D, G_)
    elif i == "dette":
        o = ""
        for r, g, c in ((5, 3, R_), (2, 4, G_)):
            o += T([(t, 60 * ((1 + r / 100) / (1 + g / 100)) ** t) for t in range(31)], (0, 30), (24, 112), c)
        o = T([(0, 60), (30, 60)], (0, 30), (24, 112), S_, 2, tir) + o
    elif i == "chomage":
        u, P = 10, [(0, 10), (6, 10)]
        for t in range(7, 43): u += 2 - .1 * u if t < 24 else 2 - .2 * u; P.append((t, u))
        o = T([(0, 20), (42, 20)], (0, 42), (6, 22), S_, 2, tir) + T(P, (0, 42), (6, 22), R_)
    elif i == "solow":
        K = [k / 4 for k in range(0, 61)]; D = (0, 15), (0, 1.02)
        o = T([(k, .24 * k ** (1 / 3) * 1.6) for k in K], *D, R_) + T([(k, .06 * k * 1.6) for k in K if .096 * k < 1.02], *D, G_) + T([(8, 0), (8, .768)], *D, S_, 2, tir)
    else:
        def tir_(c0, n):
            k, c, P = 9., c0, [(9., c0)]
            for _ in range(n):
                k, c = k + .05 * (math.sqrt(k) - c - .06 * k), c + .05 * c * (.5 / math.sqrt(k) - .1)
                if k < .5 or c > 5.3 or k > 44: break
                P.append((k, c))
            return P
        b, h = .1, 2.4
        for _ in range(50):
            m = (b + h) / 2; k, c = 9., m
            while True:
                dk, dc = math.sqrt(k) - c - .06 * k, c * (.5 / math.sqrt(k) - .1)
                if dk < 0: h = m; break
                if dc < 0: b = m; break
                k, c = k + .05 * dk, c + .05 * dc
        D = (2, 44), (.6, 5.3)
        o = T([(25, .6), (25, 5.3)], *D, S_, 2) + T([(k, math.sqrt(k) - .06 * k) for k in range(2, 45)], *D, S_, 2) + T(tir_(1.95, 4000), *D, "#e9a3b7", 2) + T(tir_(1.3, 4000), *D, "#e9a3b7", 2) + T([p for p in tir_(b, 900)], *D, R_, 3.500)
    return f'<svg viewBox="0 0 {W} {H}" aria-hidden="true">{o}</svg>'


galerie = lambda L, h="": '<div class="galerie">' + "".join(f'<a class="{m["h"]}" href="{h}modeles/{m["id"]}.html">{vignette(m["id"])}<h3>{e(m["titre"])}</h3><p>{e(m["accroche"])}</p></a>' for m in L) + "</div>"

# ---------------------------------------------------------------- accueil
carte = '<div></div>' + "".join(f'<div class="axe {h}">{t}<small>{s}</small></div>' for h, (t, s) in HOR.items())
for n in NIV:
    g = next(v for c, v in V.items() if c[0] == "G" and v["niveau"] == n)
    cases = "".join(f'<div class="case {h}">' + "".join(f'<a class="vol" href="{v["url"]}">{e(v["titre"])}</a>' for v in V.values() if v.get("horizon") == h and v["niveau"] == n) + "</div>" for h in HOR)
    carte += f'<div class="niv">{NOMNIV.get(n, n)}</div><a class="vol large" href="{g["url"]}">{e(g["titre"])}</a>'
    if "<a" in cases: carte += "<div></div>" + cases

autour = "".join(f'<div><h3>{ico(s)}{t}</h3><ul>' + "".join(f'<li><a href="{v["url"]}">{e(v["titre"])}</a> <span class="niveau">{v["niveau"]}</span></li>' for v in V.values() if v.get("serie") == s) + "</ul></div>" for s, (t, _) in SER.items())
MOIS = "janvier février mars avril mai juin juillet août septembre octobre novembre décembre".split()
jl = '<ul class="journal">' + "".join(f'<li><time datetime="{j["date"]}">{j["date"].day} {MOIS[j["date"].month - 1]} {j["date"].year}</time><span>{e(j["texte"])}</span></li>' for j in JOURNAL) + "</ul>"
cur = lambda n, t, a, b, s, v, o: f'<label>{t} <output>{o}</output><input type="range" name="{n}" min="{a}" max="{b}" step="{s}" value="{v}"></label>'
page("index.html", "Bibliothèque de macroéconomie", "Des manuels, des modèles à manipuler et des textes fondateurs de la macroéconomie, de la licence au doctorat, avec R et Python.", f"""
<div class="cadre ouv"><div><h1>Bibliothèque de macroéconomie</h1>
<p class="chapo">De la première année de licence au doctorat : des manuels à lire, des diaporamas pour la classe et des modèles à faire tourner.</p>
<dl class="mes"><dt>Le revenu se dirige vers</dt><dd id="m-eq">400</dd><dt>Multiplicateur</dt><dd id="m-mu">2,5</dd></dl>
<div class="boutons"><button class="btn plein" type="button" id="relance">Dépenser 20 de plus</button><button class="btn" type="button" id="remettre">Revenir au départ</button></div></div>
<figure class="machine"><svg id="machine" viewBox="26 8 900 584" role="img" aria-label="Machine hydraulique : le revenu descend, l'impôt et l'épargne en détournent une partie, les dépenses publiques et l'investissement la ramènent. Le niveau du bassin du bas est le revenu national."></svg>
<figcaption>L'économie en circuit hydraulique, d'après la machine que Bill Phillips montra à la London School of Economics en 1949. L'eau est la monnaie, la largeur d'un courant est son débit. <a href="modeles/circuit.html">Le modèle, pas à pas</a> <a href="livres/macro1/chapitres/ch07-multiplicateur.html">Le chapitre complet</a></figcaption></figure>
<div class="pupitre">{cur("G", "Dépenses publiques", 60, 140, 5, 100, 100)}{cur("I", "Investissement", 10, 80, 5, 40, 40)}{cur("t", "Taux d'impôt", .1, .4, .01, .25, "25 %")}{cur("c", "Propension à consommer", .6, .88, .01, .8, "0,8")}</div></div>
<section class="bande"><div class="cadre"><h2>La carte des horizons</h2><p>En macroéconomie, la réponse dépend du temps qu'on se donne. Les volumes sont donc rangés par horizon, et par niveau. Les cinq cours généraux traversent les trois colonnes. <a href="volumes/g1.html">Macroéconomie 1</a>, <a href="volumes/g2.html">Macroéconomie 2</a> et <a href="volumes/g3.html">Macroéconomie 3</a> sont complets. Un quatrième livre l'est aussi, <em>Comptes nationaux</em>, en sept chapitres. Un cinquième aussi, <em>Mathématiques du temps</em>, en sept chapitres. Un sixième aussi, <em>Lire l'économie algérienne par ses comptes</em>, en six chapitres. Un septième aussi, <em>Monnaie, banque et inflation</em>, en six chapitres. Un huitième aussi, <em>Économie ouverte et taux de change</em>, en six chapitres. Un neuvième aussi, <em>Budget et dette publique</em>, en sept chapitres. Un dixième aussi, <em>Commande optimale et programmation dynamique</em>, en sept chapitres. Un onzième s'ouvre, <em>Macroéconomie avancée 1</em> : ses quatre premiers chapitres sont en ligne. Pour le reste, chaque fiche donne le plan.</p>
<div class="carte">{carte}</div><div class="autour">{autour}</div></div></section>
<section class="pli"><div class="cadre"><h2>Huit modèles à manipuler</h2><p>Un problème, les équations, le calcul à la main, puis les curseurs. Le code R et Python vient en dernier.</p>{galerie(MOD)}</div></section>
<section class="bande"><div class="cadre"><h2>Dernières nouveautés</h2>{jl}</div></section>""", ("machine.js",))

# ---------------------------------------------------------------- en classe
DIA = yaml.safe_load((R / "donnees/diaporamas.yml").read_text(encoding="utf-8"))
def exposes(d, h):
    p = lambda x, m: f'{h}pdf/diaporamas/{x["id"]}-{m}.pdf'
    return '<ul class="exposes">' + "".join(f'<li><a href="{p(x, "clair")}"><img src="{h}assets/vignettes/{x["id"]}.webp" width="693" height="388" alt="" loading="lazy"><b>{e(x["titre"])}</b></a><p>{e(x["texte"])}</p><p class="note">{x["pages"]} diapositives. Projeter en <a href="{p(x, "clair")}">clair</a> ou en <a href="{p(x, "sombre")}">sombre</a>, ou <a href="{p(x, "imprimer")}">imprimer</a>.</p></li>' for x in d["exposes"]) + "</ul>"
page("en-classe.html", "En classe", "Les diaporamas de cours de macroéconomie, en version claire, sombre et à imprimer.", '<div class="cadre page"><h1>En classe</h1><p class="chapo">Chaque chapitre est découpé en exposés courts, de moins de quinze minutes. Le calcul se fait au tableau, le code vient à la fin.</p>'
     + "".join(f'<h2>{e(V[d["volume"]]["titre"].split(" : ")[0])}, chapitre {d["chapitre"]} : {e(d["titre"])}</h2>{exposes(d, "")}<div class="boutons"><a class="btn plein" href="{d["lire"]}">Lire le chapitre</a><a class="btn" href="telechargements/{d["sources"]}">Sources des diaporamas (.zip)</a></div>' for d in DIA)
     + '<h2>Projeter ou imprimer</h2><p>Les versions claire et sombre avancent étape par étape. La claire convient à une salle éclairée, la sombre à une salle obscure. La version à imprimer tient chaque diapositive sur une seule page.</p></div>')

# ---------------------------------------------------------------- volumes
rang = lambda v: "Cours général" if v["code"][0] == "G" else HOR[v["horizon"]][0] if v.get("horizon") else SER[v["serie"]][0]
lig = "".join(f'<tr data-filtre><td><a href="{v["url"]}">{e(v["titre"])}</a></td><td>{rang(v)}</td><td>{v["niveau"]}</td><td>{e(v["question"])}</td><td>{ETAT[v.get("etat", "projet")]}</td></tr>' for v in V.values())
page("volumes.html", "Volumes", "Les volumes de la collection, avec la question que chacun traite.", f"""<div class="cadre page"><h1>Les {len(V)} volumes</h1><p class="chapo">Chaque volume répond à une question. Un résultat n'est démontré qu'une fois, dans le livre qui en a la charge.</p>
<label for="filtre">Chercher un titre, un niveau ou un mot</label><br><input class="champ" id="filtre" type="search" autocomplete="off"> <p id="compte" aria-live="polite" class="note">{len(V)} résultats</p>
<div class="defile"><table><thead><tr><th>Titre</th><th>Domaine</th><th>Niveau</th><th>La question</th><th>État</th></tr></thead><tbody>{lig}</tbody></table></div></div>""")
for c, v in V.items():
    lien = lambda p: f'<a href="{"" if p in X else "../"}{ {**V, **X}[p]["url"]}">{e({**V, **X}[p]["titre"])}</a>'
    suite = [k for k, w in V.items() if c in w["pre"]]
    ec = v.get("ecrits", {})
    pl = "".join(f'<li><a href="../livres/{v["web"]}/chapitres/{ec[i]}.html"><b>{e(x)}</b></a>, à lire</li>' if i in ec else f"<li>{e(x)}</li>" for i, x in enumerate(v["chap"], 1))
    b = ""
    if v.get("web"): b += f'<a class="btn plein" href="../livres/{v["web"]}/chapitres/{list(ec.values())[0]}.html">Lire en ligne</a>'
    if v.get("pdf"): b += f'<a class="btn" href="../pdf/{v["pdf"]}">PDF</a>'
    if v.get("sources"): b += f'<a class="btn" href="../telechargements/{v["sources"]}">Sources Quarto (.zip)</a>'
    if b: b = f'<p>{e(v["resume"])}</p><div class="boutons">{b}</div>'
    mm = galerie([mod[i] for i in v["mod"]], "../") if v["mod"] else ""
    dd = "".join(f'<h3>Chapitre {d["chapitre"]} : {e(d["titre"])}</h3>{exposes(d, "../")}' for d in DIA if d["volume"] == c)
    if dd: dd = "<h2>En classe</h2>" + dd
    page(v["url"], v["titre"], v["question"], f"""<div class="cadre page"><p class="fil"><a href="../volumes.html">Tous les volumes</a></p><div class="fiche {v.get("horizon", "")}"><div><h1>{e(v["titre"])}</h1><p class="chapo">{e(v["question"])}</p>{b}
<h2>{"Les chapitres" if v.get("etat") == "ligne" else "Plan prévu"}</h2><ol class="plan-ch">{pl}</ol>{"" if v.get("etat") == "ligne" else '<p class="note">Plan provisoire. Le plan détaillé de chaque chapitre est arrêté avant sa rédaction.</p>'}
{dd}{"<h2>Déjà en ligne pour ce volume</h2>" + mm if mm else ""}</div>
<div><div class="cote-page"><dl><dt>État</dt><dd>{ETAT[v.get("etat", "projet")]}</dd><dt>Domaine</dt><dd>{rang(v)}</dd><dt>Niveau</dt><dd>{NOMNIV.get(v["niveau"], v["niveau"])}</dd><dt>À lire avant</dt><dd>{"".join(map(lien, v["pre"])) or "aucun volume"}</dd><dt>Ouvre sur</dt><dd>{"".join(map(lien, suite)) or "aucun autre volume"}</dd></dl>
<p style="margin:1.1rem 0 .3rem"><a class="btn" href="../parcours.html#{c}">Voir le parcours</a></p></div></div></div></div>""", actif="volumes.html")

# ---------------------------------------------------------------- parcours
gr = "".join(f'<optgroup label="{NOMNIV.get(n, n)}">' + "".join(f'<option value="{c}"{" selected" if c == "G4" else ""}>{e(v["titre"])}</option>' for c, v in V.items() if v["niveau"] == n) + "</optgroup>" for n in NIV)
jv = json.dumps({c: {k: v[k] for k in ("titre", "niveau", "pre", "url", "question", "ou") if k in v} for c, v in {**V, **X}.items()}, ensure_ascii=False)
page("parcours.html", "Parcours", "Choisir un volume et voir tout ce qu'il faut lire avant.", f"""<div class="cadre page"><h1>Où voulez-vous arriver ?</h1><p class="chapo">Choisissez un volume. La route montre ce qu'il faut lire avant, dans l'ordre. Les points pleins sont des livres tenus par les bibliothèques sœurs.</p>
<div class="choix"><label for="but">Arriver à<br><select id="but">{gr}</select></label></div><p id="bilan" aria-live="polite"></p><ol class="route"></ol></div><script type="application/json" id="volumes">{jv}</script>""")

# ---------------------------------------------------------------- références
def cite(r, h=""):
    d = f' <a href="https://doi.org/{r["doi"]}">doi.org/{r["doi"]}</a>' if r["doi"] else ""
    return f'{e(r["auteurs"])} ({r["annee"]}). {"<i>" + e(r["titre"]) + "</i>. " + e(r["revue"]) if r["type"] == "book" else e(r["titre"]) + ". <i>" + e(r["revue"]) + "</i>"}.{d}'
tri = sorted(REFS, key=lambda r: (r["auteurs"], r["annee"]))
page("references.html", "Références", "Les textes cités par la bibliothèque, notice contrôlée.", f"""<div class="cadre page"><h1>Références</h1><p class="chapo">{len(REFS)} textes. Pour chacun, l'auteur, le titre, l'année et la revue ou l'éditeur ont été contrôlés en ligne.</p>
<div class="boutons"><a class="btn plein" href="references.bib" download>Télécharger en BibTeX</a></div><label for="filtre">Chercher un auteur, un mot, une année</label><br><input class="champ" id="filtre" type="search" autocomplete="off"><p id="compte" aria-live="polite" class="note">{len(REFS)} résultats</p>
<ul class="refs">{"".join(f'<li data-filtre id="{r["clef"]}">{cite(r)}</li>' for r in tri)}</ul></div>""")
champ = {"article": "journal", "book": "publisher", "incollection": "booktitle", "report": "note"}
bib = ""
for r in tri:
    ty = {"report": "misc"}.get(r["type"], r["type"]); au = " and ".join(re.split(r"\s+et\s+|(?<=\.),\s+", r["auteurs"]))
    bib += f'@{ty}{{{r["clef"]},\n  author = {{{au}}},\n  title = {{{{{r["titre"]}}}}},\n  year = {{{r["annee"]}}},\n  {champ[r["type"]]} = {{{r["revue"]}}}' + (f',\n  doi = {{{r["doi"]}}}' if r["doi"] else "") + "\n}\n\n"
(R / "references.bib").write_text(bib, encoding="utf-8")

# ---------------------------------------------------------------- chronologie
F = [r for r in REFS if r["horizon"]]
px = lambda a: 130 + (a - 1908) / (2022 - 1908) * 1180
Y0 = {"court": 84, "moyen": 234, "long": 384}
COUL = {"court": "#b3224f", "moyen": "#80590a", "long": "#1c6b45"}
def nom(r):
    n = re.findall(r"([^\W\d_][\w'’-]+), (?:[A-Z]\. ?)+", r["auteurs"])
    return n[0] if len(n) == 1 else f"{n[0]} et {n[1]}" if len(n) == 2 else f"{n[0]} et al."
g = "".join(f'<path d="M{px(a):.0f} 30V500" stroke="#d3ded8"/><text x="{px(a):.0f}" y="22" text-anchor="middle" class="pale">{a}</text>' for a in range(1910, 2021, 10))
for h, (t, _) in HOR.items():
    g += f'<path d="M118 {Y0[h]}H1330" stroke="{COUL[h]}" stroke-width="9" opacity=".22"/><text x="4" y="{Y0[h] + 5}" class="fort" style="fill:{COUL[h]}">{t}</text>'
    pris = []
    for r in sorted((r for r in F if r["horizon"] == h), key=lambda r: r["annee"]):
        x, w = px(r["annee"]), len(nom(r)) * 7.6 + 46
        for dy in (28, -20, 48, -40, 68, -58):
            if all(d != dy or x - w / 2 > b or x + w / 2 < a for d, a, b in pris): break
        pris.append((dy, x - w / 2, x + w / 2))
        g += f'<g role="button" tabindex="0" aria-pressed="false" data-k="{r["clef"]}" aria-label="{e(nom(r))}, {r["annee"]}"><path d="M{x:.0f} {Y0[h]}V{Y0[h] + (dy - 12 if dy > 0 else dy + 4)}" stroke="{COUL[h]}"/><circle cx="{x:.0f}" cy="{Y0[h]}" r="8" fill="#fbfdfb" stroke="{COUL[h]}" stroke-width="4"/><text x="{x:.0f}" y="{Y0[h] + dy}" text-anchor="middle" style="paint-order:stroke;stroke:#fbfdfb;stroke-width:5px">{e(nom(r))} {r["annee"]}</text></g>'
page("histoire.html", "Chronologie", "Les textes fondateurs de la macroéconomie, par horizon de temps.", f"""<div class="cadre page"><h1>Un siècle de réponses</h1><p class="chapo">{len(F)} textes sur trois lignes de temps. Choisissez-en un : vous verrez ce qu'il apporte, et la question qu'il laisse aux suivants.</p>
<div class="temps" tabindex="0" role="region" aria-label="Frise des textes, de 1911 à 2018"><svg viewBox="0 0 1340 472" role="group">{g}</svg></div><div class="lu" aria-live="polite"></div>
<p class="note">Le classement par horizon est un choix de lecture : plusieurs de ces textes parlent à deux époques à la fois.</p></div>
<script type="application/json" id="textes">{json.dumps({r["clef"]: r for r in F}, ensure_ascii=False)}</script>""")

# ---------------------------------------------------------------- modèles et codes
if "--codes" in sys.argv:
    S = {}
    for m in MOD:
        for ext, prog in (("R", "Rscript"), ("py", sys.executable)):
            r = subprocess.run([prog, f'{m["id"]}.{ext}'], cwd=R / "codes", capture_output=True, text=True)
            if r.returncode: sys.exit(f'{m["id"]}.{ext} : {r.stderr}')
            S[f'{m["id"]}.{ext}'] = r.stdout.rstrip()
    (R / "donnees/sorties.json").write_text(json.dumps(S, ensure_ascii=False, indent=1), encoding="utf-8")
SORT = json.loads((R / "donnees/sorties.json").read_text(encoding="utf-8"))
def colore(t):
    def f(m):
        c = "c" if m[1] else "k" if m[2] else "n"
        return f'<span class="{c}">{m[0]}</span>'
    return re.sub(r"(#.*)|\b(function|for|in|if|else|repeat|return|while|def|import|as|break)\b|(?<![\w.;&#])(\d+\.?\d*)", f, e(t, quote=False))
def codes(i, h):
    b = ""
    for ext, l in (("R", "R"), ("py", "Python")):
        n = f"{i}.{ext}"
        b += f'<div><h3>{l}</h3><pre tabindex="0" aria-label="Code {l}">{colore((R / "codes" / n).read_text(encoding="utf-8").strip())}</pre><pre class="sortie" tabindex="0" aria-label="Résultat {l}">{e(SORT[n])}</pre><p class="note"><a href="{h}codes/{n}" download>Télécharger {n}</a></p></div>'
    return f'<div class="codes">{b}</div>'
par = lambda t: f'<div class="eq">{t}</div>' if t.startswith("\\[") else f"<p>{t}</p>"
page("modeles.html", "Modèles", "Huit modèles macroéconomiques à manipuler, du circuit au sentier de Ramsey.", '<div class="cadre page"><h1>Les modèles</h1><p class="chapo">Chaque fiche part d\'un problème, pose les équations et les résout à la main. On déplace ensuite les curseurs. Le code vient à la fin.</p>'
     + "".join(f'<h2>{HOR[h][0]}</h2>{galerie([m for m in MOD if m["h"] == h])}' for h in HOR) + "</div>")
for k, m in enumerate(MOD):
    vs = "".join(f'<li><a href="../{v["url"]}">{e(v["titre"])}</a></li>' for v in V.values() if m["id"] in v["mod"])
    av, ap = MOD[k - 1] if k else None, MOD[k + 1] if k + 1 < len(MOD) else None
    page(f'modeles/{m["id"]}.html', m["titre"], m["accroche"], f"""<div class="cadre page"><p class="fil"><a href="../modeles.html">Tous les modèles</a></p><h1>{e(m["titre"])}</h1><p class="chapo">{e(m["accroche"])}</p>
<div class="atelier {m["h"]}"><div><h2>Le problème</h2><p>{m["probleme"]}</p><h2>Les équations</h2>{"".join(map(par, m["equations"]))}<h2>À la main</h2><div class="main">{"".join(map(par, m["main"]))}</div></div>
<aside data-modele="{m["id"]}"><h2>Manipuler</h2><svg class="plan" role="img" aria-label="{e(m["titre"])} : graphique du modèle, commenté sous l'image"></svg><p class="verdict" aria-live="polite"></p><div class="regl"></div><dl class="mes"></dl><p class="note"><b>À vous.</b> {m["essai"]}</p></aside></div>
<h2>Ce que le modèle ne dit pas</h2><p>{m["limites"]}</p><h2>Vérifier en R et en Python</h2>{codes(m["id"], "../")}
<h2>Pour aller plus loin</h2><ul class="refs">{"".join(f"<li>{cite(ref[s])}</li>" for s in m["sources"])}</ul><h3>Ce modèle sert dans</h3><ul>{vs}</ul>
<div class="boutons">{f'<a class="btn" href="{av["id"]}.html">Précédent : {e(av["titre"])}</a>' if av else ""}{f'<a class="btn" href="{ap["id"]}.html">Suivant : {e(ap["titre"])}</a>' if ap else ""}</div></div>""", ("modeles.js",), "modeles.html", True)
page("codes.html", "R et Python", "Les codes des modèles, en R et en Python, exécutés avant publication.", f"""<div class="cadre page"><h1>R et Python</h1><p class="chapo">Le calcul se fait d'abord à la main. Le code vérifie, puis permet d'aller plus loin. Les deux langages donnent les mêmes nombres.</p>
<div class="defile"><table><thead><tr><th>Modèle</th><th>Ce que le code vérifie</th><th>R</th><th>Python</th></tr></thead><tbody>{"".join(f'<tr><td><a href="modeles/{m["id"]}.html">{e(m["titre"])}</a></td><td>{e(m["accroche"])}</td>' + "".join(f'<td><a href="codes/{m["id"]}.{x}" download>{m["id"]}.{x}</a></td>' for x in ("R", "py")) + "</tr>" for m in MOD)}</tbody></table></div>
<h2>Exécuter un fichier</h2><p>R n'a besoin d'aucun paquet. Python utilise seulement NumPy.</p><div class="codes"><div><h3>R</h3><pre>source("solow.R")</pre></div><div><h3>Python</h3><pre>python solow.py</pre></div></div></div>""")

# ---------------------------------------------------------------- le projet
page("projet.html", "Le projet", "Méthode, règles, architecture et feuille de route de la bibliothèque.", f"""<div class="cadre page"><h1>Le projet</h1>
<p class="chapo">Une question guide la collection : que peut-on démontrer sur une économie entière, sous quelles hypothèses, et à quel horizon ?</p>
<h2>L'ordre d'un chapitre</h2><p>Tous les chapitres suivent le même chemin, celui des fiches de modèles.</p>
<ol class="etapes"><li>Un problème économique, posé sans formule.</li><li>Les définitions et les hypothèses, chacune avec sa raison d'être.</li><li>Les équations, expliquées terme par terme, avec les matrices écrites en entier.</li><li>Les théorèmes et leurs démonstrations. Un résultat admis est signalé comme tel.</li><li>Des exemples résolus à la main, dont un contre-exemple.</li><li>Les figures, cohérentes avec les calculs.</li><li>Le code R, puis Python, qui vérifie les mêmes nombres.</li><li>Une application sur données réelles, avec leur source.</li><li>Les limites, les débats, le problème suivant.</li><li>Les exercices, corrigés.</li></ol>
<h2>Une économie de référence</h2><p>Dans les cours de licence, les exemples de court terme partent de la même économie fictive : un revenu de 400, une consommation de 260, un investissement de 40, des dépenses publiques de 100, un taux d'intérêt de 4 %. Le circuit et IS-LM l'utilisent déjà. Le lecteur voit ainsi ce que chaque hypothèse nouvelle change au même résultat.</p>
<h2>Une bibliothèque parmi quatre</h2><p>La macroéconomie s'appuie sur les bibliothèques sœurs et ne réécrit pas leurs livres.</p>
<div class="defile"><table><thead><tr><th>Bibliothèque</th><th>Ce que la macroéconomie y prend</th></tr></thead><tbody><tr><td>Mathématiques</td><td>Algèbre linéaire, dont les valeurs propres</td></tr><tr><td>Microéconomie</td><td>Analyse, optimisation, choix du consommateur et du producteur</td></tr><tr><td>Économétrie</td><td>Séries temporelles, VAR, estimation</td></tr></tbody></table></div>
<h2>Feuille de route</h2><ol class="etapes"><li>Le site, son programme et ses premiers modèles. En ligne.</li><li>Un chapitre pilote de Macroéconomie 1, « Le multiplicateur », pour fixer la forme, avec ses trois diaporamas. En ligne.</li><li>Macroéconomie 1, ses dix chapitres et leurs trente diaporamas. En ligne.</li><li>Macroéconomie 2, ses huit chapitres et leurs vingt-quatre diaporamas. En ligne.</li><li>Macroéconomie 3, ses huit chapitres et leurs vingt-quatre diaporamas. En ligne.</li><li>Comptes nationaux et indicateurs, ses sept chapitres et leurs vingt et un diaporamas. En ligne. Mathématiques du temps, ses sept chapitres et leurs vingt et un diaporamas. En ligne.</li><li>La série sur l'économie algérienne. Lire l'économie algérienne par ses comptes, ses six chapitres et leurs dix-huit diaporamas. En ligne.</li><li>Monnaie, banque et inflation, ses six chapitres et leurs dix-huit diaporamas. En ligne.</li><li>Économie ouverte et taux de change, ses six chapitres et leurs dix-huit diaporamas. En ligne.</li><li>Budget et dette publique, ses sept chapitres et leurs vingt et un diaporamas. En ligne.</li><li>Commande optimale et programmation dynamique, ses sept chapitres et leurs vingt et un diaporamas. En ligne.</li><li>Macroéconomie avancée 1, en sept chapitres : les quatre premiers sont en ligne, avec leurs douze diaporamas.</li><li>Les autres volumes de master.</li><li>Les volumes de doctorat.</li></ol>
<h2>Les règles</h2><ul class="etapes"><li>Une référence entre dans la liste après contrôle de sa notice.</li><li>Les nombres d'un exemple sont fictifs. Une donnée observée porte sa source.</li><li>Un code est exécuté avant d'être publié, et sa sortie est celle qui s'affiche.</li><li>Une théorie contestée est présentée avec ses critiques.</li><li>Un plan de chapitre est arrêté avant la rédaction.</li></ul>
<h2>L'auteur</h2><p>Hicham Kebieche est professeur et chercheur en économie quantitative à l'Université Abderrahmane Mira de Béjaïa.</p><h2>Toutes les nouveautés</h2>{jl}</div>""")
print(len(V), "volumes ;", len(MOD), "modèles ;", len(REFS), "références ;", len(F), "dans la chronologie")
