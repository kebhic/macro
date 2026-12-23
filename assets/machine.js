/* La machine de Phillips, simplifiée : économie fermée avec État.
   C = 20 + c (Y - T), T = t Y ; dY/dt = v (C + I + G - Y). Largeur d'un courant = son débit. */
(function () {
  'use strict';
  var S = document.getElementById('machine'); if (!S) return;
  var NS = 'http://www.w3.org/2000/svg', calme = matchMedia('(prefers-reduced-motion: reduce)').matches, E = {}, L = 0.17, X = 330;
  var P = { G: 100, I: 40, t: 0.25, c: 0.8 }, Y = 400, trace = [], ph = 0, vu = true, dernier = 0;
  if (innerWidth < 600) S.setAttribute('viewBox', '26 8 630 584');
  function el(t, a, p) { var e = document.createElementNS(NS, t); for (var k in a) e.setAttribute(k, a[k]); (p || S).appendChild(e); return e; }
  function txt(x, y, s, c, anc) { var e = el('text', { x: x, y: y, 'class': c || '', 'text-anchor': anc || 'start' }); e.textContent = s; return e; }
  function tuyau(d, w) { el('path', { d: d, fill: 'none', stroke: '#0f4736', 'stroke-width': w + 4, 'stroke-linejoin': 'round' }); el('path', { d: d, fill: 'none', stroke: '#fbfdfb', 'stroke-width': w, 'stroke-linejoin': 'round' }); }
  function eau(n) { E[n] = el('path', { fill: '#e4577f' }); E[n + 'r'] = el('path', { fill: 'none', stroke: '#fff', 'stroke-opacity': .55, 'stroke-width': 2, 'stroke-dasharray': '16 30' }); }
  function bac(x, y, w, h) { el('rect', { x: x, y: y, width: w, height: h, fill: '#fbfdfb', stroke: '#0f4736', 'stroke-width': 3 }); return el('rect', { x: x + 1.5, width: w - 3, fill: '#e4577f' }); }
  /* plexiglas */
  tuyau('M330 30V470', 118); tuyau('M280 118H112V212', 38); tuyau('M380 200H560V262', 38); tuyau('M112 330V404H280', 38); tuyau('M560 380V404H380', 38);
  el('path', { d: 'M440 566H640V22H330V34', fill: 'none', stroke: '#0f4736', 'stroke-width': 13, 'stroke-linejoin': 'round' }); el('path', { d: 'M440 566H640V22H330V34', fill: 'none', stroke: '#e4577f', 'stroke-width': 7, 'stroke-linejoin': 'round' });
  el('rect', { x: 273, y: 28, width: 114, height: 446, fill: '#fbfdfb' });
  el('path', { d: 'M273 101V135M273 387V421M387 183V217M387 387V421', stroke: '#fbfdfb', 'stroke-width': 9 });
  ['T', 'S', 'G', 'I', 'M'].forEach(eau);
  var bE = bac(52, 212, 120, 118), bF = bac(500, 262, 120, 118), bY = bac(190, 466, 280, 118);
  [[52, 271, 'État'], [500, 321, 'fonds']].forEach(function (r) { el('path', { d: 'M' + r[0] + ' ' + r[1] + 'h12m96 0h12', stroke: '#0f4736', 'stroke-width': 2 }); });
  [0, 200, 400, 600].forEach(function (v) { var y = 584 - v * 118 / 650; el('path', { d: 'M178 ' + y + 'h12', stroke: '#0f4736', 'stroke-width': 2 }); txt(172, y + 5, v, 'pale masque-mobile', 'end'); });
  function vanne(x, y) { el('circle', { cx: x, cy: y, r: 11, fill: '#b98a22', stroke: '#0f4736', 'stroke-width': 2.5 }); el('path', { d: 'M' + (x - 17) + ' ' + y + 'h34', stroke: '#0f4736', 'stroke-width': 4, 'stroke-linecap': 'round' }); }
  vanne(222, 92); vanne(440, 174); vanne(222, 430); vanne(440, 430);
  E.lT = txt(96, 88, '', 'fort'); E.lS = txt(464, 170, '', 'fort'); E.lG = txt(44, 434, '', 'fort'); E.lI = txt(462, 434, '', 'fort');
  E.lC = txt(330, 312, '', 'fort', 'middle'); E.lC.style.fill = '#163027'; E.lY = txt(330, 536, '', 'fort', 'middle');
  E.lE = txt(112, 202, '', 'pale', 'middle'); E.lE.setAttribute('y', 352); E.lE.setAttribute('x', 40); E.lE.setAttribute('text-anchor', 'start'); E.lF = txt(594, 352, '', 'pale', 'end'); E.lF.setAttribute('y', 400); E.lF.setAttribute('x', 628);
  /* enregistreur à plume */
  el('rect', { x: 680, y: 52, width: 200, height: 420, fill: '#fbfdfb', stroke: '#0f4736', 'stroke-width': 2 });
  for (var i = 1; i < 7; i++) el('path', { d: 'M680 ' + (472 - i * 60) + 'h200', stroke: '#d3ded8' });
  [200, 400, 600].forEach(function (v) { txt(888, 477 - v * 0.6 - 0, v, 'pale masque-mobile'); });
  txt(680, 500, 'Le tracé du revenu', 'pale'); E.tr = el('path', { fill: 'none', stroke: '#b3224f', 'stroke-width': 2.6, 'stroke-linejoin': 'round' }); E.pl = el('path', { fill: '#b98a22', stroke: '#0f4736', 'stroke-width': 1.5 });
  function fr(x) { x = Math.round(x * 10) / 10; if (Object.is(x, -0)) x = 0; return x.toLocaleString('fr-FR').replace('-', '−'); }
  function calc() { var T = P.t * Y, Yd = Y - T, C = 20 + P.c * Yd; return { T: T, C: C, S: Yd - C, D: C + P.I + P.G }; }
  function bande(n, d, r) { E[n].setAttribute('d', d); E[n + 'r'].setAttribute('d', r); E[n + 'r'].setAttribute('stroke-dashoffset', -ph); }
  function niv(b, y0, h, p) { p = Math.max(.03, Math.min(.97, p)); b.setAttribute('y', y0 + h * (1 - p)); b.setAttribute('height', h * p - 1.5); return y0 + h * (1 - p); }
  function dessine() {
    var f = calc(), w = Y * L, a = X - w / 2, b = X + w / 2, wT = f.T * L, wS = Math.max(0, f.S * L), wG = P.G * L, wI = P.I * L, g = a + wT, d = b - wS;
    var yE = niv(bE, 212, 118, .5 + (f.T - P.G) / 130), yF = niv(bF, 262, 118, .5 + (f.S - P.I) / 130), yY = niv(bY, 466, 118, Y / 650);
    var h = 118, k = 200, j = 404, G0 = g - wG, I1 = d + wI, x1 = 112, x2 = 560;
    bande('M', 'M' + a + ' 34H' + b + 'V' + (k + wS / 2) + 'H' + d + 'V' + (j - wI / 2) + 'H' + I1 + 'V' + yY + 'H' + G0 + 'V' + (j - wG / 2) + 'H' + g + 'V' + (h + wT / 2) + 'H' + a + 'Z', 'M' + (g + 9) + ' 34V' + yY + 'M' + (d - 9) + ' 40V' + yY);
    var tq = wT / 2, sq = wS / 2, gq = wG / 2, iq = wI / 2;
    bande('T', 'M' + (g) + ' ' + (h - tq) + 'H' + (x1 - tq) + 'V' + yE + 'H' + (x1 + tq) + 'V' + (h + tq) + 'H' + g + 'Z', 'M' + a + ' ' + h + 'H' + x1 + 'V' + yE);
    bande('S', 'M' + d + ' ' + (k - sq) + 'H' + (x2 + sq) + 'V' + yF + 'H' + (x2 - sq) + 'V' + (k + sq) + 'H' + d + 'Z', 'M' + b + ' ' + k + 'H' + x2 + 'V' + yF);
    bande('G', 'M' + (x1 - gq) + ' 330V' + (j + gq) + 'H' + g + 'V' + (j - gq) + 'H' + (x1 + gq) + 'V330Z', 'M' + x1 + ' 332V' + j + 'H' + (g - gq));
    bande('I', 'M' + (x2 - iq) + ' 380V' + (j - iq) + 'H' + d + 'V' + (j + iq) + 'H' + (x2 + iq) + 'V380Z', 'M' + x2 + ' 382V' + j + 'H' + (d + iq));
    E.lT.textContent = 'Impôts ' + fr(f.T); E.lS.textContent = 'Épargne ' + fr(f.S); E.lG.textContent = ''; E.lI.textContent = '';
    E.vG.textContent = 'publiques ' + fr(P.G); E.vI.textContent = 'Investissement ' + fr(P.I);
    E.lC.textContent = 'Conso. ' + fr(f.C); E.lY.textContent = 'Revenu ' + fr(Y); E.lE.textContent = ''; E.lF.textContent = '';
    E.sE.textContent = 'budget ' + (f.T - P.G > .05 ? '+' : '') + fr(f.T - P.G); E.sF.textContent = 'solde ' + (f.S - P.I > .05 ? '+' : '') + fr(f.S - P.I);
    var y = function (v) { return Math.max(56, Math.min(468, 472 - v * .6)); };
    E.tr.setAttribute('d', trace.map(function (v, q) { return (q ? 'L' : 'M') + (862 - (trace.length - 1 - q) * 1.05).toFixed(1) + ' ' + y(v).toFixed(1); }).join(''));
    E.pl.setAttribute('d', 'M862 ' + y(Y) + 'l13 -6v12z');
    var eq = (20 + P.I + P.G) / (1 - P.c * (1 - P.t));
    document.getElementById('m-eq').textContent = fr(eq); document.getElementById('m-mu').textContent = (1 / (1 - P.c * (1 - P.t))).toLocaleString('fr-FR', { maximumFractionDigits: 2 });
  }
  /* étiquettes posées sous les tuyaux et sur les bacs */
  txt(142, 352, 'Dépenses', 'fort'); E.vG = txt(142, 372, '', 'fort'); E.vI = txt(464, 452, '', 'fort'); E.sE = txt(112, 250, '', '', 'middle'); E.sF = txt(560, 300, '', '', 'middle');
  function pas(dt) { var f = calc(); Y += (f.D - Y) * 1.15 * dt; if (Math.abs(f.D - Y) < .01) Y = Y; }
  var acc = 0;
  function boucle(ts) {
    if (!vu) { dernier = 0; return; }
    var dt = Math.min(.05, dernier ? (ts - dernier) / 1000 : .016); dernier = ts;
    pas(dt); ph = (ph + 62 * dt) % 46; acc += dt;
    if (acc > .06) { acc = 0; trace.push(Y); if (trace.length > 170) trace.shift(); }
    dessine(); requestAnimationFrame(boucle);
  }
  function fixe() { trace = []; for (var i = 0; i < 170; i++) { pas(.06); trace.push(Y); } dessine(); }
  document.querySelectorAll('.pupitre input').forEach(function (r) {
    r.oninput = function () { P[r.name] = +r.value; r.parentNode.querySelector('output').textContent = fr2(r); if (calme) fixe(); };
    r.maj = function () { r.value = P[r.name]; r.parentNode.querySelector('output').textContent = fr2(r); };
  });
  function fr2(r) { return r.name === 't' ? Math.round(r.value * 100) + ' %' : (+r.value).toLocaleString('fr-FR'); }
  function tous() { document.querySelectorAll('.pupitre input').forEach(function (r) { r.maj(); }); if (calme) fixe(); }
  document.getElementById('relance').onclick = function () { P.G = Math.min(140, P.G + 20); tous(); };
  document.getElementById('remettre').onclick = function () { P = { G: 100, I: 40, t: .25, c: .8 }; tous(); };
  for (var q = 0; q < 170; q++) trace.push(400);
  dessine();
  if (!calme) new IntersectionObserver(function (e) { var av = vu; vu = e[0].isIntersecting; if (vu && (!av || !dernier)) requestAnimationFrame(boucle); }).observe(S);
})();
