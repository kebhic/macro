(function () {
  'use strict';
  var m = document.querySelector('.menu'), n = document.querySelector('.tete nav');
  if (m) m.onclick = function () { m.setAttribute('aria-expanded', n.classList.toggle('ouvert')); };
  function plat(s) { return s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, ''); }

  /* parcours : la route jusqu'au volume choisi */
  var sel = document.getElementById('but');
  if (sel) {
    var V = JSON.parse(document.getElementById('volumes').textContent), R = document.querySelector('.route'), NIV = ['L1', 'L2', 'L3', 'Master', 'Doctorat'];
    var route = function () {
      var vu = {}, L = [];
      (function va(c) { if (vu[c]) return; vu[c] = 1; V[c].pre.forEach(va); L.push(c); })(sel.value);
      var i = {}; L.forEach(function (c, k) { i[c] = k; });
      L.sort(function (a, b) { return a === sel.value ? 1 : b === sel.value ? -1 : NIV.indexOf(V[a].niveau) - NIV.indexOf(V[b].niveau) || i[a] - i[b]; });
      R.textContent = '';
      L.forEach(function (c) {
        var v = V[c], li = document.createElement('li'); if (v.ou) li.className = 'ext';
        li.innerHTML = '<span class="n"></span><span class="p"></span><span><a></a><small></small></span>';
        li.querySelector('.n').textContent = v.niveau; var a = li.querySelector('a'); a.href = v.url; a.textContent = v.titre; li.querySelector('small').textContent = v.ou || v.question; R.appendChild(li);
      });
      var x = L.filter(function (c) { return V[c].ou; }).length;
      document.getElementById('bilan').textContent = L.length === 1 ? 'Ce volume ne suppose aucun autre livre.' : L.length + ' volumes en tout' + (x ? ', dont ' + x + (x > 1 ? ' tenus par les bibliothèques sœurs.' : ' tenu par une bibliothèque sœur.') : '.');
      try { history.replaceState(null, '', '#' + sel.value); } catch (e) {}
    };
    if (V[location.hash.slice(1)] && !V[location.hash.slice(1)].ou) sel.value = location.hash.slice(1);
    sel.onchange = route; route();
  }

  /* catalogue et références : filtre par mots */
  var f = document.getElementById('filtre');
  if (f) f.addEventListener('input', function () {
    var q = plat(f.value).split(/\s+/), k = 0;
    document.querySelectorAll('[data-filtre]').forEach(function (e) { e.hidden = !q.every(function (w) { return plat(e.textContent).indexOf(w) >= 0; }); if (!e.hidden) k++; });
    document.getElementById('compte').textContent = k ? k + (k > 1 ? ' résultats' : ' résultat') : 'Aucun résultat. Essayez un mot plus court.';
  });

  /* chronologie */
  var T = document.querySelectorAll('.temps g[role=button]');
  if (T.length) {
    var D = JSON.parse(document.getElementById('textes').textContent), lu = document.querySelector('.lu');
    var montre = function (g) {
      T.forEach(function (x) { x.setAttribute('aria-pressed', x === g); });
      var d = D[g.dataset.k]; lu.innerHTML = '<p class="t"></p><p class="s"></p><p><b>Ce que le texte apporte. </b><span></span></p><p><b>Ce qui reste ouvert. </b><span></span></p>';
      lu.querySelector('.t').textContent = d.titre; lu.querySelector('.s').textContent = d.auteurs + ', ' + d.annee + '. ' + d.revue + '.';
      var s = lu.querySelectorAll('span'); s[0].textContent = d.probleme + '.'; s[1].textContent = d.ouvert + '.'; s[1].textContent = s[1].textContent.replace('?.', '?'); s[0].textContent = s[0].textContent.replace('?.', '?');
    };
    T.forEach(function (g) { g.onclick = function () { montre(g); }; g.onkeydown = function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); montre(g); } }; });
    montre(document.querySelector('.temps g[data-k=Keynes1936]'));
  }
})();
