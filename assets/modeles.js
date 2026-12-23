/* Les huit modèles à manipuler. Chaque modèle : réglages, dessin, mesures, verdict. */
(function () {
  'use strict';
  var boite = document.querySelector('[data-modele]'); if (!boite) return;
  var NS = 'http://www.w3.org/2000/svg', svg = boite.querySelector('.plan'), regl = boite.querySelector('.regl'), mes = boite.querySelector('.mes'), ver = boite.querySelector('.verdict');
  var EAU = '#b3224f', VERT = '#1c6b45', LAI = '#8a6410', GRIS = '#6d8178', PALE = '#d3ded8', NOIR = '#163027';
  function el(t, a) { var e = document.createElementNS(NS, t); for (var k in a) e.setAttribute(k, a[k]); svg.appendChild(e); return e; }
  function n(x, d) { d = d == null ? 1 : d; var s = x.toLocaleString('fr-FR', { minimumFractionDigits: 0, maximumFractionDigits: d }); return (s === '-0' ? '0' : s).replace('-', '−'); }
  function txt(x, y, s, a, c, f) { var e = el('text', { x: x, y: y, 'text-anchor': a || 'start' }); e.style.fill = c || NOIR; if (f) e.style.fontWeight = 700; e.style.paintOrder = 'stroke'; e.style.stroke = '#fbfdfb'; e.style.strokeWidth = '4px'; e.textContent = s; return e; }
  function repere(o) {
    var X0 = 46, X1 = 540, Y0 = o.haut + 26, Y1 = o.haut + o.h - 40, id = 'c' + o.haut;
    var px = function (x) { return X0 + (x - o.x[0]) / (o.x[1] - o.x[0]) * (X1 - X0); }, py = function (y) { return Y1 - (y - o.y[0]) / (o.y[1] - o.y[0]) * (Y1 - Y0); };
    var cp = document.createElementNS(NS, 'clipPath'); cp.id = id; var r = document.createElementNS(NS, 'rect'); r.setAttribute('x', X0); r.setAttribute('y', Y0 - 4); r.setAttribute('width', X1 - X0 + 4); r.setAttribute('height', Y1 - Y0 + 8); cp.appendChild(r); svg.appendChild(cp);
    (o.gy || []).forEach(function (v) { el('path', { d: 'M' + X0 + ' ' + py(v) + 'H' + X1, stroke: PALE }); txt(X0 - 7, py(v) + 5, n(v, 2), 'end', '#4b6158'); });
    (o.gx || []).forEach(function (v) { txt(px(v), Y1 + 19, n(v, 2), 'middle', '#4b6158'); });
    el('path', { d: 'M' + X0 + ' ' + Y0 + 'V' + Y1 + 'H' + X1, fill: 'none', stroke: NOIR, 'stroke-width': 1.5 });
    txt(X0, Y0 - 10, o.ty, 'start', NOIR, 1); txt(X1, Y1 + 36, o.tx, 'end', NOIR, 1);
    return {
      px: px, py: py, X0: X0, X1: X1, Y0: Y0, Y1: Y1,
      inv: function (e) { var p = svg.createSVGPoint(); p.x = e.clientX; p.y = e.clientY; p = p.matrixTransform(svg.getScreenCTM().inverse()); return [o.x[0] + (p.x - X0) / (X1 - X0) * (o.x[1] - o.x[0]), o.y[0] + (Y1 - p.y) / (Y1 - Y0) * (o.y[1] - o.y[0])]; },
      ligne: function (P, c, w, t) { return el('path', { d: P.map(function (p, i) { return (i ? 'L' : 'M') + px(p[0]).toFixed(1) + ' ' + Math.max(-9e3, Math.min(9e3, py(p[1]))).toFixed(1); }).join(''), fill: 'none', stroke: c, 'stroke-width': w || 3, 'stroke-dasharray': t || 'none', 'stroke-linejoin': 'round', 'clip-path': 'url(#' + id + ')' }); },
      courbe: function (f, c, w, t) { var P = []; for (var i = 0; i <= 140; i++) { var x = o.x[0] + (o.x[1] - o.x[0]) * i / 140, y = f(x); if (isFinite(y)) P.push([x, y]); } return this.ligne(P, c, w, t); },
      aire: function (P, c) { el('path', { d: P.map(function (p, i) { return (i ? 'L' : 'M') + px(p[0]) + ' ' + py(p[1]); }).join('') + 'Z', fill: c, 'clip-path': 'url(#' + id + ')' }); },
      point: function (x, y, c, r) { return el('circle', { cx: px(x), cy: py(y), r: r || 6, fill: c || NOIR, stroke: '#fbfdfb', 'stroke-width': 2 }); },
      mot: function (x, y, s, a, c, dx, dy) { return txt(px(x) + (dx || 0), py(y) + (dy || 0), s, a, c, 1); }
    };
  }
  function suite(f, k, x0) { var P = [[0, x0]], x = x0; for (var t = 1; t <= k; t++) { x = f(x, t); P.push([t, x]); } return P; }
  var der = function (P) { return P[P.length - 1]; };
  var pct = function (v) { return n(v, 1) + ' %'; }, nb = function (d) { return function (v) { return n(v, d); }; };

  var M = {
    circuit: {
      h: 640, r: [['c', 'Propension à consommer', .5, .9, .01, .8, nb(2)], ['t', "Taux d'impôt", 0, .4, .01, .25, function (v) { return n(v * 100) + ' %'; }], ['d', 'Relance de G', -40, 40, 5, 20, nb(0)]],
      f: function (p) {
        var b = p.c * (1 - p.t), Y0 = 160 / (1 - b), Y1 = (160 + p.d) / (1 - b), lo = Math.max(0, Math.floor((Math.min(Y0, Y1) - 45) / 50) * 50), m = Math.ceil((Math.max(Y0, Y1) + 45) / 50) * 50;
        var G = [0, 1, 2, 3, 4].map(function (i) { return lo + (m - lo) * i / 4; }), R = repere({ haut: 0, h: 400, x: [lo, m], y: [lo, m], gx: G, gy: G, tx: 'revenu Y', ty: 'demande' });
        R.courbe(function (x) { return x; }, GRIS, 1.8); R.courbe(function (Y) { return 160 + b * Y; }, GRIS, 3); R.courbe(function (Y) { return 160 + p.d + b * Y; }, EAU, 3.5);
        var P = [[Y0, Y0]], y = Y0; for (var i = 0; i < 14; i++) { var z = 160 + p.d + b * y; P.push([y, z]); P.push([z, z]); y = z; } R.ligne(P, LAI, 1.8);
        R.point(Y0, Y0, GRIS); R.point(Y1, Y1, EAU); R.mot(m - (m - lo) * .06, m - (m - lo) * .06, 'demande = revenu', 'end', GRIS, -8, -4);
        var S = repere({ haut: 400, h: 240, x: [-.5, 11.5], y: p.d < 0 ? [p.d, 0] : [0, Math.max(5, p.d)], gx: [0, 2, 4, 6, 8, 10], gy: p.d < 0 ? [p.d, 0] : [0, Math.max(5, p.d)], tx: 'tour de dépense', ty: 'revenu ajouté à chaque tour' });
        for (i = 0; i < 12; i++) { var v = p.d * Math.pow(b, i), a = S.py(Math.max(0, v)); el('rect', { x: S.px(i - .33), y: a, width: S.px(.33) - S.px(-.33), height: Math.abs(S.py(0) - S.py(v)), fill: '#e4577f' }); }
        return { m: [['Multiplicateur', n(1 / (1 - b), 2)], ['Revenu avant', n(Y0)], ['Revenu après', n(Y1)], ['Solde budgétaire après', n(p.t * Y1 - 100 - p.d)]], v: p.d === 0 ? 'Sans relance, le revenu reste où il est.' : 'Une relance de ' + n(p.d) + ' change le revenu de ' + n(Y1 - Y0) + '. Les six premiers tours en font ' + n(100 * (1 - Math.pow(b, 6)), 0) + ' %.' };
      }
    },
    oscillateur: {
      h: 640, r: [['a', 'Propension à consommer α', .05, .98, .01, .5, nb(2)], ['b', 'Accélérateur β', 0, 4, .05, 1, nb(2)]],
      f: function (p, fixe) {
        var R = repere({ haut: 0, h: 330, x: [0, 4], y: [0, 1], gx: [0, 1, 2, 3, 4], gy: [0, .5, 1], tx: 'accélérateur β', ty: 'propension α' });
        var A = [], B = []; for (var i = 0; i <= 100; i++) { var b = .001 + 4 * i / 100; A.push([b, Math.min(1, 1 / b)]); B.push([b, 4 * b / Math.pow(1 + b, 2)]); }
        var osc = B.map(function (q) { return [q[0], Math.min(q[1], 1)]; });
        R.aire(osc.concat([[4, 0], [0, 0]]), '#f6dbe3');
        var iD = A.filter(function (q) { return q[0] >= 1; }); R.aire([[1, 1]].concat(iD, [[4, 1]]), '#e4577f55');
        R.ligne(B, EAU, 2.5); R.ligne(A, NOIR, 2.5);
        R.mot(.12, .86, 'retour direct', 'start', NOIR); R.mot(.62, .32, 'oscillations amorties', 'start', EAU); R.mot(1.9, .7, 'oscillations explosives', 'start', EAU); R.mot(3.94, .93, 'explosion', 'end', NOIR);
        var c = R.point(p.b, p.a, NOIR, 10); c.style.cursor = 'grab'; svg.onpointerdown = function (e) { var q = R.inv(e); if (q[1] < -.02 || q[1] > 1.04 || q[0] < -.05 || q[0] > 4.05) return; svg.setPointerCapture(e.pointerId); var bouge = function (e) { var q = R.inv(e); fixe({ b: Math.max(0, Math.min(4, q[0])), a: Math.max(.05, Math.min(.98, q[1])) }); }; bouge(e); svg.onpointermove = bouge; svg.onpointerup = svg.onpointercancel = function () { svg.onpointermove = null; }; };
        var y1 = 0, y2 = 0, P = [[0, 0]], hi = 0, lo = 0; for (var t = 1; t <= 30; t++) { var y = 1 + p.a * (1 + p.b) * y1 - p.a * p.b * y2; P.push([t, y]); y2 = y1; y1 = y; hi = Math.max(hi, y); lo = Math.min(lo, y); }
        var et = 1 / (1 - p.a), top = Math.min(hi, Math.max(12, et * 4)) * 1.08, bas = lo < -.01 ? Math.max(lo, -top) : 0;
        var gy = bas < 0 ? [Math.round(bas), 0, Math.round(top)] : [0, Math.round(top * 5) / 10, Math.round(top * 10) / 10];
        var S = repere({ haut: 330, h: 310, x: [0, 30], y: [bas, top], gx: [0, 5, 10, 15, 20, 25, 30], gy: gy, tx: 'période', ty: 'revenu Y' });
        S.ligne([[0, et], [30, et]], GRIS, 1.6, '5 5'); S.ligne(P, EAU, 3);
        var o = p.a < 4 * p.b / Math.pow(1 + p.b, 2), s = p.a * p.b < 1;
        return { m: [['Produit α β', n(p.a * p.b, 2)], ["Revenu d'équilibre", n(et, 2)]], v: o ? (s ? 'Le revenu oscille, et chaque vague est plus petite que la précédente.' : p.a * p.b - 1 < .005 ? 'Cas limite : les vagues gardent la même hauteur.' : 'Le revenu oscille de plus en plus fort : le modèle explose.') : (s ? "Le revenu rejoint l'équilibre sans osciller." : "Le revenu s'éloigne sans osciller.") };
      }
    },
    'is-lm': {
      h: 460, r: [['G', 'Dépenses publiques', 60, 150, 5, 120, nb(0)], ['m', 'Monnaie réelle M/P', 40, 90, 5, 60, nb(0)], ['h', "Sensibilité de la demande de monnaie à i", 2, 40, 1, 10, nb(0)], ['b', "Sensibilité de l'investissement à i", 0, 25, 1, 10, nb(0)]],
      f: function (p) {
        /* I = 40 - b (i - 4) ; L = 0,25 Y - h i + (h - 10) 4 : le départ reste (400, 4) quand on change une pente */
        var IS = function (G, Y) { return p.b ? 4 + (60 + G - .4 * Y) / p.b : NaN; }, LM = function (m, Y) { return 4 + (.25 * Y - 40 - m) / p.h; };
        var den = .4 + .25 * p.b / p.h, Y = (60 + p.G + p.b * (40 + p.m) / p.h) / den, i = LM(p.m, Y);
        var R = repere({ haut: 0, h: 460, x: [250, 600], y: [0, 10], gx: [300, 400, 500, 600], gy: [0, 2, 4, 6, 8, 10], tx: 'revenu Y', ty: "taux d'intérêt i (%)" });
        var vert = function (Y, c, w, t) { R.ligne([[Y, 0], [Y, 10]], c, w, t); };
        if (p.b) { R.courbe(function (Y) { return IS(100, Y); }, GRIS, 1.8, '6 5'); R.courbe(function (Y) { return IS(p.G, Y); }, EAU, 3.5); } else { vert(400, GRIS, 1.8, '6 5'); vert((60 + p.G) / .4, EAU, 3.5); }
        R.courbe(function (Y) { return LM(60, Y); }, GRIS, 1.8, '6 5'); R.courbe(function (Y) { return LM(p.m, Y); }, VERT, 3.5);
        R.point(400, 4, GRIS); if (i >= 0) R.point(Y, i, NOIR, 8);
        var yi = p.b ? Math.max(262, (60 + p.G - p.b * 5) / .4) : (60 + p.G) / .4; R.mot(yi, p.b ? Math.min(9.3, IS(p.G, yi)) : 9.3, 'IS', 'start', EAU, 10, 4);
        var yl = Math.min(585, 40 / .25 + p.m / .25 + p.h * 5 / .25); R.mot(yl, LM(p.m, yl), 'LM', 'end', VERT, -10, -4);
        var sans = (p.G - 100) / .4, avec = (p.G - 100) / den;
        var v = i < 0 ? "Le taux d'équilibre serait négatif : le modèle sort de son domaine." : p.G === 100 ? (p.m === 60 ? "L'économie est à son point de départ." : "La monnaie seule déplace LM. Le revenu passe de 400 à " + n(Y) + '.') : 'À taux constant, G aurait changé le revenu de ' + n(sans) + '. ' + (p.b ? (p.G > 100 ? 'La hausse' : 'La baisse') + ' du taux ramène ce chiffre à ' : 'Le taux bouge, mais l\'investissement n\'y réagit pas : l\'effet reste de ') + n(avec) + '.';
        return { m: [['Revenu', n(Y)], ["Taux d'intérêt", pct(i)], ['Investissement', n(40 - p.b * (i - 4))], ['Multiplicateur de G', n(1 / den, 2)]], v: v };
      }
    },
    taylor: {
      h: 640, r: [['f', 'Réaction à l\'inflation φ', -.4, 2, .1, .5, nb(1)], ['k', 'Pente de Phillips κ', .1, 1, .05, .5, nb(2)], ['c', "Cible d'inflation", 0, 6, .5, 2, pct]],
      f: function (p) {
        var q = 1 / (1 + p.k * p.f), e = 10 - p.c, P = [[0, 10]], I = [], A = [], g = e, s = 0; for (var t = 1; t <= 24; t++) { g *= q; P.push([t, p.c + g]); I.push([t, 2 + p.c + (1 + p.f) * g]); A.push([t, -p.f * g]); } s = -e / p.k;
        var R = repere({ haut: 0, h: 370, x: [0, 24], y: [0, 24], gx: [0, 4, 8, 12, 16, 20, 24], gy: [0, 6, 12, 18, 24], tx: 'trimestre', ty: 'inflation et taux directeur (%)' });
        R.ligne([[0, p.c], [24, p.c]], GRIS, 1.6, '5 5'); R.ligne(I, VERT, 3); R.ligne(P, EAU, 3.5); R.mot(2.2, Math.min(22.5, I[1][1]), 'taux directeur', 'start', VERT, 8, -8); R.mot(24, p.c, 'cible', 'end', '#4b6158', 0, 18); R.mot(0, 10, 'inflation', 'start', EAU, 6, 32);
        var S = repere({ haut: 370, h: 270, x: [0, 24], y: [-10, 4], gx: [0, 4, 8, 12, 16, 20, 24], gy: [-10, -5, 0], tx: 'trimestre', ty: "écart d'activité (%)" }); S.ligne([[0, 0], [24, 0]], GRIS, 1.4);
        A.forEach(function (d) { var a = S.py(Math.min(4, Math.max(0, d[1]))), b = S.py(Math.max(-10, Math.min(0, d[1]))); el('rect', { x: S.px(d[0] - .36), y: a, width: 14.5, height: Math.max(.5, b - a), fill: '#e4577f' }); });
        return { m: [['Écart gardé chaque trimestre', n(100 * q, 0) + ' %'], ['Taux directeur au trimestre 1', pct(I[0][1])], ["Perte d'activité cumulée", p.f > 0 ? n(-s) + ' points' : 'sans fin']], v: Math.abs(p.f) < .01 ? "Le taux suit l'inflation point pour point : le taux réel ne bouge pas, l'inflation non plus." : p.f < 0 ? "Le taux monte moins que l'inflation. Le taux réel baisse, l'activité s'emballe et l'inflation s'éloigne." : 'Plus φ est grand, plus la désinflation est rapide, mais la perte totale reste la même : ' + n(e) + ' points à perdre, divisés par ' + n(p.k, 2) + '.' };
      }
    },
    dette: {
      h: 460, r: [['r', "Taux d'intérêt réel r", -2, 8, .5, 5, pct], ['g', 'Croissance réelle g', -2, 8, .5, 3, pct], ['s', 'Excédent primaire s (% du PIB)', -4, 5, .1, 0, nb(1)], ['d', 'Dette de départ (% du PIB)', 10, 120, 5, 60, nb(0)]],
      f: function (p) {
        var L = (1 + p.r / 100) / (1 + p.g / 100), P = suite(function (d) { return L * d - p.s; }, 30, p.d), st = (L - 1) * p.d, S = suite(function (d) { return L * d; }, 30, p.d), hi = Math.max(p.d, der(P)[1], 60), lo = Math.min(0, der(P)[1]);
        var top = Math.ceil(hi * 1.1 / 40) * 40, bas = lo < 0 ? Math.max(-top, Math.floor(lo / 40) * 40) : 0, gy = []; for (var v = bas; v <= top; v += Math.max(20, Math.ceil((top - bas) / 200) * 40)) gy.push(v);
        var R = repere({ haut: 0, h: 460, x: [0, 30], y: [bas, top], gx: [0, 5, 10, 15, 20, 25, 30], gy: gy, tx: 'année', ty: 'dette publique (% du PIB)' });
        R.ligne([[0, p.d], [30, p.d]], GRIS, 1.6, '5 5'); if (Math.abs(p.s) > .01) { R.ligne(S, LAI, 2, '2 5'); } R.ligne(P, EAU, 3.5); R.point(30, der(P)[1], EAU);
        var c = der(P)[1] - p.d;
        return { m: [['Excédent qui stabilise', n(st, 2) + ' % du PIB'], ['Dette dans 10 ans', n(P[10][1]) + ' %'], ['Dette dans 30 ans', n(der(P)[1]) + ' %']], v: Math.abs(c) < .5 ? 'La dette reste au même niveau.' : L > 1 ? (c > 0 ? 'Le taux dépasse la croissance et l\'excédent est trop faible : la dette monte, de plus en plus vite.' : "L'excédent dépasse " + n(st, 2) + ' : la dette recule malgré un taux supérieur à la croissance.') : p.r === p.g ? (c > 0 ? 'Taux et croissance se compensent : la dette monte du montant du déficit, année après année.' : 'Taux et croissance se compensent : la dette baisse du montant de l\'excédent, année après année.') : (c > 0 ? 'La croissance dépasse le taux. La dette monte encore, mais vers un plafond.' : 'La croissance dépasse le taux : le poids de la dette fond.') };
      }
    },
    chomage: {
      h: 460, r: [['s', "Perte d'emploi par mois", .5, 5, .1, 2, pct], ['f', "Retour à l'emploi par mois", 2, 45, 1, 8, pct], ['u', 'Chômage de départ', 0, 40, 1, 10, pct]],
      f: function (p) {
        var s = p.s / 100, f = p.f / 100, P = suite(function (u) { return u + s * (1 - u) - f * u; }, 48, p.u / 100).map(function (q) { return [q[0], 100 * q[1]]; }), e = 100 * s / (s + f), top = Math.max(20, Math.ceil(Math.max(e, p.u) * 1.15 / 10) * 10), gy = []; for (var v = 0; v <= top; v += top > 50 ? 20 : top > 20 ? 10 : 5) gy.push(v);
        var R = repere({ haut: 0, h: 460, x: [0, 48], y: [0, top], gx: [0, 6, 12, 18, 24, 30, 36, 42, 48], gy: gy, tx: 'mois', ty: 'taux de chômage (%)' });
        R.ligne([[0, e], [48, e]], GRIS, 1.6, '5 5'); R.ligne(P, EAU, 3.5); R.mot(48, e, 'équilibre ' + pct(e), 'end', '#4b6158', 0, P[24][1] <= e ? -9 : 20);
        var dv = Math.log(.5) / Math.log(1 - s - f), pe = s * (100 - p.u), pr = f * p.u;
        return { m: [["Entrées au chômage, 1er mois", n(pe, 2) + ' points'], ["Sorties du chômage, 1er mois", n(pr, 2) + ' points'], ["Moitié de l'écart comblée en", n(dv) + ' mois'], ['Durée moyenne du chômage', n(1 / f) + ' mois']], v: Math.abs(pe - pr) < .005 ? 'Entrées et sorties se compensent : le taux ne bouge pas, alors que des personnes changent de situation chaque mois.' : pe > pr ? "Il entre plus de monde qu'il n'en sort : le chômage monte jusqu'à ce que les deux flux s'égalisent." : "Il sort plus de monde qu'il n'en entre : le chômage baisse jusqu'à l'équilibre." };
      }
    },
    solow: {
      h: 660, r: [['s', "Taux d'épargne", .05, .6, .01, .24, function (v) { return n(v * 100, 0) + ' %'; }], ['u', 'Usure du capital par tête n + g + δ', .03, .12, .005, .06, function (v) { return pct(v * 100); }], ['k', 'Capital de départ', .5, 24, .5, 1, nb(1)]],
      f: function (p) {
        var F = Math.cbrt, ke = Math.pow(p.s / p.u, 1.5), kor = Math.pow(1 / 3 / p.u, 1.5), mx = Math.max(16, Math.min(60, Math.ceil(ke * 1.5 / 8) * 8)), my = Math.ceil(F(mx) * 10) / 10 * 1.05, q = mx / 4;
        var R = repere({ haut: 0, h: 380, x: [0, mx], y: [0, my], gx: [0, q, 2 * q, 3 * q, mx], gy: [0, 1, 2, 3].filter(function (v) { return v < my; }), tx: 'capital par tête efficace k', ty: 'par tête efficace' });
        R.courbe(F, GRIS, 2.5); R.courbe(function (k) { return p.s * F(k); }, EAU, 3.5); R.courbe(function (k) { return p.u * k; }, VERT, 3);
        R.ligne([[ke, 0], [ke, F(ke)]], GRIS, 1.6, '5 5'); R.point(ke, p.s * F(ke), NOIR, 7); R.mot(mx * .97, F(mx * .97), 'production', 'end', '#4b6158', 0, -9); R.mot(mx * .97, p.s * F(mx * .97), 'épargne', 'end', EAU, 0, p.s * F(mx) < p.u * mx ? 20 : -9); R.mot(mx * .8, p.u * mx * .8, 'usure', 'end', VERT, -10, p.s * F(mx) < p.u * mx ? -8 : 20);
        var P = suite(function (k) { return k + p.s * F(k) - p.u * k; }, 100, p.k), hy = Math.max(ke, p.k) * 1.15, gy = [0, Math.round(hy / 2), Math.round(hy)];
        var S = repere({ haut: 380, h: 280, x: [0, 100], y: [0, hy], gx: [0, 20, 40, 60, 80, 100], gy: gy, tx: 'année', ty: 'capital k dans le temps' }); S.ligne([[0, ke], [100, ke]], GRIS, 1.6, '5 5'); S.ligne(P, EAU, 3);
        var c = (1 - p.s) * F(ke), co = 2 / 3 * F(kor);
        return { m: [['Capital stationnaire', n(ke, 2)], ['Production', n(F(ke), 2)], ['Consommation', n(c, 3)], ["Moitié de l'écart comblée en", n(Math.log(2) / (2 / 3 * p.u)) + ' ans']], v: Math.abs(p.s - 1 / 3) < .006 ? "Vous êtes à la règle d'or : aucune autre épargne ne permet de consommer davantage pour toujours." : p.s > 1 / 3 ? "On épargne trop : en épargnant moins, on consommerait plus aujourd'hui et plus tard." : "Épargner davantage ferait monter la consommation de long terme de " + n(c, 2) + ' à ' + n(co, 2) + ' au mieux, mais il faudrait se priver au début.' };
      }
    },
    ramsey: {
      h: 520, r: [['c', 'Consommation de départ c(0)', .4, 5, .002, 1.9, nb(3)], ['k', 'Capital de départ k(0)', 4, 40, 1, 9, nb(0)], ['rho', "Impatience ρ", .02, .08, .005, .04, function (v) { return pct(v * 100); }]],
      bouton: ['Trouver le sentier', function (p) { return { c: SELLE(p.rho, p.k) }; }],
      f: function (p) {
        var D = .06, ke = Math.pow(.5 / (p.rho + D), 2), ce = Math.sqrt(ke) - D * ke, mk = Math.max(48, Math.ceil(ke * 1.3 / 10) * 10), mc = 5.5;
        var R = repere({ haut: 0, h: 520, x: [0, mk], y: [0, mc], gx: [0, Math.round(mk / 4), Math.round(mk / 2), Math.round(3 * mk / 4), mk], gy: [0, 1, 2, 3, 4, 5], tx: 'capital k', ty: 'consommation c' });
        R.courbe(function (k) { return Math.sqrt(k) - D * k; }, VERT, 2.5); R.ligne([[ke, 0], [ke, mc]], LAI, 2.5); R.mot(mk * .985, Math.sqrt(mk * .8) - D * mk * .8, 'k constant', 'end', VERT, 0, 26); R.mot(ke, mc * .95, 'c constant', 'start', LAI, 8, 0);
        var k = p.k, c = p.c, h = .02, P = [[k, c]], fin = 0, t = 0, dm = 9; while (t < 160) { var dk = Math.sqrt(k) - c - D * k, dc = c * (.5 / Math.sqrt(k) - D - p.rho); k += h * dk; c += h * dc; t += h; if (!(k > .02)) { fin = 1; break; } if (c > mc * 1.3) { fin = 1; break; } P.push([k, c]); var d = Math.hypot((k - ke) / ke, (c - ce) / ce); if (d < dm) dm = d; if (d < .012) { fin = 2; break; } if (dk > 0 && k > ke * 1.02 && c < ce) fin = -1; if (dk < 0 && p.k <= ke && c > 0) fin = fin || 1; if (P.length > 9000) break; }
        if (fin !== 2 && p.k > ke) fin = c < ce ? -1 : 1;
        R.ligne(P, EAU, 3.5); R.point(p.k, p.c, EAU, 8); R.point(ke, ce, NOIR, 7); R.mot(ke, ce, 'équilibre', 'start', NOIR, 12, 20);
        svg.style.cursor = 'default';
        return { m: [["Capital d'équilibre", n(ke, 1)], ["Consommation d'équilibre", n(ce, 2)]], v: fin === 2 ? "La trajectoire atteint l'équilibre : c'est le sentier selle. Une seule consommation de départ y mène." : fin === 1 ? 'On consomme trop : le capital finit par s\'épuiser. Baissez c(0).' : 'On consomme trop peu : le capital s\'accumule sans profiter à personne. Augmentez c(0).' };
      }
    }
  };
  function SELLE(rho, k0) {
    var D = .06, ke = Math.pow(.5 / (rho + D), 2), bas = .01, haut = Math.max(6, Math.sqrt(k0) * 1.5);
    for (var i = 0; i < 60; i++) {
      var m = (bas + haut) / 2, k = k0, c = m, r = 0;
      for (var t = 0; t < 40000 && !r; t++) { var dk = Math.sqrt(k) - c - D * k, dc = c * (.5 / Math.sqrt(k) - D - rho); if (k0 <= ke) { if (dk < 0) r = 1; else if (dc < 0) r = -1; } else { if (dk > 0) r = -1; else if (dc > 0) r = 1; } k += .02 * dk; c += .02 * dc; if (!(k > .01)) r = 1; }
      if (r >= 0) haut = m; else bas = m;
    }
    return (bas + haut) / 2;
  }
  var m = M[boite.dataset.modele], p = {}, champs = {};
  svg.setAttribute('viewBox', '0 0 560 ' + m.h);
  m.r.forEach(function (d) {
    var l = document.createElement('label'), o = document.createElement('output'), i = document.createElement('input');
    p[d[0]] = d[5]; l.textContent = d[1] + ' '; i.type = 'range'; i.min = d[2]; i.max = d[3]; i.step = d[4]; i.value = d[5]; o.textContent = d[6](d[5]); l.appendChild(o); l.appendChild(i); regl.appendChild(l);
    i.oninput = function () { p[d[0]] = +i.value; o.textContent = d[6](p[d[0]]); maj(); }; champs[d[0]] = function (v) { p[d[0]] = v; i.value = v; o.textContent = d[6](v); };
  });
  var bt = document.createElement('div'); bt.className = 'boutons'; regl.appendChild(bt);
  if (m.bouton) { var b = document.createElement('button'); b.className = 'btn plein'; b.type = 'button'; b.textContent = m.bouton[0]; b.onclick = function () { fixe(m.bouton[1](p)); }; bt.appendChild(b); }
  var z = document.createElement('button'); z.className = 'btn'; z.type = 'button'; z.textContent = 'Revenir au départ'; z.onclick = function () { m.r.forEach(function (d) { champs[d[0]](d[5]); }); maj(); }; bt.appendChild(z);
  function fixe(o) { for (var k in o) champs[k](o[k]); maj(); }
  function maj() {
    svg.textContent = ''; var r = m.f(p, fixe); mes.textContent = '';
    r.m.forEach(function (x) { var a = document.createElement('dt'), b = document.createElement('dd'); a.textContent = x[0]; b.textContent = x[1]; mes.appendChild(a); mes.appendChild(b); }); ver.textContent = r.v;
  }
  if (boite.dataset.modele === 'oscillateur') svg.style.touchAction = 'pan-y';
  maj();
})();
