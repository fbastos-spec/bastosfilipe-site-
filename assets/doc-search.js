/* Recherche de documents du corpus ARC (dossiers, volumes, articles).
   Index : /assets/documents.json, régénéré à chaque publication (_travail/pages/index_documents.py).
   1. Par le titre : chaque mot cherché doit se trouver dans le document ; le titre pèse le plus.
   2. Dans le texte des dossiers seulement (Pagefind, filtré aux pages /arc/dossiers/lire/). */
(function () {
  var root = document.getElementById('doc-search');
  if (!root) return;
  var L = (root.getAttribute('data-lang') || 'fr').slice(0, 2);
  var DICT = {
    fr: { ph: 'Titre, mot ou idée (ex. Modulo, Goldbach, zéros, 225)', all: 'Tous', dos: 'Dossiers', vol: 'Volumes', art: 'Articles',
      langs: 'Toutes les langues', found: function (n) { return n + (n > 1 ? ' documents' : ' document'); },
      none: 'Aucun document ne porte tous ces mots.', latest: 'Derniers documents publiés', older: 'Versions antérieures',
      intext: 'Dans le texte des dossiers', intextNone: 'Aucun passage de dossier ne contient ces mots.', pdf: 'PDF', more: 'Tout afficher', v: 'v' },
    en: { ph: 'Title, word or idea (e.g. Modulo, Goldbach, zeros, 225)', all: 'All', dos: 'Papers', vol: 'Volumes', art: 'Articles',
      langs: 'All languages', found: function (n) { return n + (n > 1 ? ' documents' : ' document'); },
      none: 'No document carries all these words.', latest: 'Latest documents', older: 'Earlier versions',
      intext: 'Inside the papers', intextNone: 'No passage of a paper contains these words.', pdf: 'PDF', more: 'Show all', v: 'v' },
    pt: { ph: 'Título, palavra ou ideia (ex. Modulo, Goldbach, zeros, 225)', all: 'Todos', dos: 'Dossiês', vol: 'Volumes', art: 'Artigos',
      langs: 'Todas as línguas', found: function (n) { return n + (n > 1 ? ' documentos' : ' documento'); },
      none: 'Nenhum documento contém todas estas palavras.', latest: 'Últimos documentos', older: 'Versões anteriores',
      intext: 'No texto dos dossiês', intextNone: 'Nenhuma passagem de dossiê contém estas palavras.', pdf: 'PDF', more: 'Mostrar tudo', v: 'v' }
  };
  var T = DICT[L] || DICT.fr;
  var MOIS = { fr: ['janvier','février','mars','avril','mai','juin','juillet','août','septembre','octobre','novembre','décembre'],
    en: ['January','February','March','April','May','June','July','August','September','October','November','December'],
    pt: ['janeiro','fevereiro','março','abril','maio','junho','julho','agosto','setembro','outubro','novembro','dezembro'] }[L];
  var STOP = { le:1, la:1, les:1, de:1, des:1, du:1, un:1, une:1, et:1, a:1, au:1, aux:1, en:1, d:1, l:1, on:1, y:1,
    the:1, of:1, and:1, an:1, in:1, is:1, o:1, os:1, as:1, e:1, do:1, da:1, dos:1, das:1 };

  function norm(s) {
    return (s || '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/œ/g, 'oe').replace(/æ/g, 'ae')
      .toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim();
  }
  function esc(s) { return (s || '').replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function dateTxt(d) {
    if (!d) return '';
    var p = d.split('-');
    var m = MOIS[+p[1] - 1];
    if (!p[2]) return m + ' ' + p[0];
    var j = +p[2];
    return L === 'en' ? j + ' ' + m + ' ' + p[0] : (j === 1 && L === 'fr' ? '1er' : j) + ' ' + m + ' ' + p[0];
  }
  function vnum(v) { var m = /(\d+)(?:\.(\d+))?/.exec(v || ''); return m ? (+m[1]) * 1000 + (+(m[2] || 0)) : -1; }

  root.innerHTML =
    '<div class="ds-bar"><input id="ds-q" type="search" autocomplete="off" placeholder="' + esc(T.ph) + '" aria-label="' + esc(T.ph) + '">' +
    '<div class="ds-f"><span class="ds-types">' +
    ['all', 'Dossier', 'Volume', 'Article'].map(function (k, i) {
      var lab = [T.all, T.dos, T.vol, T.art][i];
      return '<button type="button" data-t="' + k + '"' + (i === 0 ? ' class="on"' : '') + '>' + lab + '</button>';
    }).join('') + '</span>' +
    '<select id="ds-l"><option value="">' + esc(T.langs) + '</option><option value="fr">FR</option><option value="en">EN</option><option value="pt">PT</option><option value="zh">ZH</option></select></div></div>' +
    '<p class="ds-count" id="ds-c"></p><ol class="ds-list" id="ds-r"></ol>' +
    '<section class="ds-in" id="ds-in" hidden><h2 class="ds-h">' + esc(T.intext) + '</h2><ol class="ds-list" id="ds-ir"></ol></section>';

  var q = document.getElementById('ds-q'), sel = document.getElementById('ds-l'), out = document.getElementById('ds-r'),
    cnt = document.getElementById('ds-c'), inS = document.getElementById('ds-in'), inR = document.getElementById('ds-ir');
  var type = 'all', groupes = [], showAll = false;

  root.querySelectorAll('.ds-types button').forEach(function (b) {
    b.addEventListener('click', function () {
      root.querySelectorAll('.ds-types button').forEach(function (x) { x.classList.remove('on'); });
      b.classList.add('on'); type = b.getAttribute('data-t'); showAll = false; run();
    });
  });
  sel.addEventListener('change', function () { showAll = false; run(); });

  fetch('/assets/documents.json', { cache: 'no-cache' }).then(function (r) { return r.json(); }).then(function (j) {
    var map = {};
    j.documents.forEach(function (d) {
      d._t = norm(d.titre); d._s = norm(d.sous_titre); d._r = norm(d.resume); d._x = norm(d.texte);
      d._tw = d._t.split(' '); d._sw = d._s.split(' '); d._rw = d._r.split(' '); d._xw = d._x.split(' ');
      var m = /\/arc\/dossiers\/lire\/([^/]+)\//.exec(d.url);
      var k = m ? 'D|' + m[1].replace(/_v\d+_\d+(_[a-z]{2})?$/, '$1') : d.type + '|' + d.langue + '|' + d._t;
      d._k = k;
      (map[k] = map[k] || []).push(d);
    });
    groupes = Object.keys(map).map(function (k) {
      var g = map[k].sort(function (a, b) { return vnum(b.version) - vnum(a.version) || (b.date > a.date ? 1 : -1); });
      return { doc: g[0], autres: g.slice(1) };
    });
    try { var u = new URLSearchParams(location.search).get('q'); if (u) q.value = u; } catch (e) {}
    run();
  });

  function has(words, tok) {
    for (var i = 0; i < words.length; i++) {
      var w = words[i];
      if (w === tok) return 2;
      if (w.indexOf(tok) === 0 && tok.length >= 2) return 1;
      if (/^\d+$/.test(tok) && w.indexOf(tok) >= 0) return 1;
    }
    return 0;
  }
  function score(d, toks, phrase) {
    var s = 0, body = false;
    if (phrase && (' ' + d._t + ' ').indexOf(' ' + phrase + ' ') >= 0) s += 80;
    else if (phrase && d._t.indexOf(phrase) >= 0) s += 50;
    if (phrase && d._t === phrase) s += 40;
    for (var i = 0; i < toks.length; i++) {
      var t = toks[i], a;
      if ((a = has(d._tw, t))) s += 18 + 4 * a;
      else if ((a = has(d._sw, t))) s += 9;
      else if ((a = has(d._rw, t))) s += 4;
      else if ((a = has(d._xw, t))) { s += 2; body = true; }
      else return 0;
    }
    if (d.type === 'Dossier') s += 1;
    return body ? -s : s;
  }

  var timer = null, seq = 0;
  q.addEventListener('input', function () { clearTimeout(timer); timer = setTimeout(function () { showAll = false; run(); }, 160); });

  function card(g, extra) {
    var d = g.doc, meta = [];
    meta.push(d.type === 'Dossier' ? T.dos.replace(/s$/, '') : d.type === 'Volume' ? 'Volume' : T.art.replace(/s$/, ''));
    if (d.version) meta.push((/^\d/.test(d.version) ? T.v : '') + d.version);
    if (d.date) meta.push(dateTxt(d.date));
    meta.push(d.langue.toUpperCase());
    var h = '<li class="ds-item"><a class="ds-t" href="' + esc(d.url) + '">' + esc(d.titre) + '</a>';
    if (d.sous_titre) h += '<div class="ds-st">' + esc(d.sous_titre) + '</div>';
    h += '<div class="ds-m">' + esc(meta.join(' · ')) + (d.pdf ? ' · <a href="' + esc(d.pdf) + '">' + T.pdf + '</a>' : '') + '</div>';
    if (extra) h += '<div class="ds-x">' + extra + '</div>';
    else if (d.resume) h += '<div class="ds-x">' + esc(d.resume) + '</div>';
    if (g.autres && g.autres.length) {
      h += '<div class="ds-o">' + esc(T.older) + (L === 'fr' ? ' : ' : ': ') + g.autres.map(function (o) {
        return '<a href="' + esc(o.url) + '">' + esc(o.version ? T.v + o.version : o.titre) + '</a>';
      }).join(', ') + '</div>';
    }
    return h + '</li>';
  }

  function run() {
    var raw = q.value.trim(), lang = sel.value;
    try { var u = new URL(location.href); if (raw) u.searchParams.set('q', raw); else u.searchParams.delete('q'); history.replaceState(null, '', u); } catch (e) {}
    var toks = norm(raw).split(' ').filter(Boolean);
    var sig = toks.filter(function (t) { return !STOP[t]; });
    if (sig.length) toks = sig;
    toks = toks.map(function (t) { return t.length > 3 && /[a-z]s$/.test(t) ? t.slice(0, -1) : t; });
    var phrase = norm(raw);
    var pool = groupes.filter(function (g) { return (type === 'all' || g.doc.type === type) && (!lang || g.doc.langue === lang); });
    var res;
    if (!toks.length) {
      res = pool.filter(function (g) { return g.doc.type === 'Dossier' || type !== 'all'; })
        .sort(function (a, b) { return (b.doc.date || '') > (a.doc.date || '') ? 1 : -1; });
      cnt.textContent = T.latest;
    } else {
      var all = pool.map(function (g) { return { g: g, s: score(g.doc, toks, phrase) }; });
      var strict = all.filter(function (x) { return x.s > 0; });
      if (!strict.length) strict = all.filter(function (x) { return x.s < 0; }).map(function (x) { return { g: x.g, s: -x.s }; });
      res = strict
        .sort(function (a, b) { return b.s - a.s || ((b.g.doc.date || '') > (a.g.doc.date || '') ? 1 : -1); })
        .map(function (x) { return x.g; });
      cnt.textContent = res.length ? T.found(res.length) : T.none;
    }
    var lim = showAll ? res.length : 25;
    out.innerHTML = res.slice(0, lim).map(function (g) { return card(g); }).join('') +
      (res.length > lim ? '<li class="ds-more"><button type="button" id="ds-more">' + esc(T.more) + ' (' + res.length + ')</button></li>' : '');
    var mb = document.getElementById('ds-more');
    if (mb) mb.addEventListener('click', function () { showAll = true; run(); });
    inText(raw, lang);
  }

  var pf = null;
  function inText(raw, lang) {
    var my = ++seq;
    if (norm(raw).length < 2 || (type !== 'all' && type !== 'Dossier')) { inS.hidden = true; return; }
    (pf ? Promise.resolve(pf) : import('/pagefind/pagefind.js').then(function (m) { pf = m; return pf.options({ excerptLength: 26 }).then(function () { return pf; }); }))
      .then(function (p) { return p.search(raw); })
      .then(function (s) { return Promise.all(s.results.slice(0, 80).map(function (r) { return r.data(); })); })
      .then(function (data) {
        if (my !== seq) return;
        var byUrl = {};
        groupes.forEach(function (g) { [g].concat(g.autres.map(function (o) { return { doc: o, autres: [] }; })).forEach(function (x) { byUrl[x.doc.url] = x; }); });
        var latest = {};
        groupes.forEach(function (g) { latest[g.doc._k] = g.doc.url; });
        var best = {}, order = [];
        data.filter(function (d) { return d.url.indexOf('/arc/dossiers/lire/') >= 0; }).forEach(function (d) {
          var u = d.url.replace(/index\.html$/, '').replace(/#.*$/, ''), g = byUrl[u];
          if (lang && g && g.doc.langue !== lang) return;
          var k = g ? g.doc._k : u;
          if (!(k in best)) { best[k] = d; order.push(k); }
          else if (latest[k] === u && best[k].url.replace(/#.*$/, '').replace(/index\.html$/, '') !== u) best[k] = d;
        });
        var hits = order.map(function (k) { return best[k]; }).slice(0, 12);
        inS.hidden = false;
        inR.innerHTML = hits.length ? hits.map(function (d) {
          var u = d.url.replace(/index\.html$/, '').replace(/#.*$/, ''), g = byUrl[u];
          var first = (d.sub_results && d.sub_results[0]) || null;
          var ex = first ? first.excerpt : d.excerpt;
          var href = first && first.url ? first.url : d.url;
          if (g) { var c = { doc: Object.assign({}, g.doc, { url: href }), autres: [] }; return card(c, ex); }
          return '<li class="ds-item"><a class="ds-t" href="' + esc(href) + '">' + esc((d.meta && d.meta.title) || d.url) + '</a><div class="ds-x">' + ex + '</div></li>';
        }).join('') : '<li class="ds-none">' + esc(T.intextNone) + '</li>';
      })
      .catch(function () { inS.hidden = true; });
  }
})();
