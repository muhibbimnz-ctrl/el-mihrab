/* el-Mihrâb Zikirmatik: dijital tesbih. window.Zikirmatik.ac() ile açılır (Namaz menüsü ve açılış ekranının Hızlı Erişim'i).
   Büyük düğmeye her dokunuşta bir sayar; hedefe (33, 99, 100...) gelince titreşir ve tur sayılır. Sayaç kendiliğinden HİÇ sıfırlanmaz:
   her zikrin sayısı ayrı saklanır (S.k), yalnız Sıfırla düğmesiyle silinir.
   Durum localStorage "mihrab.zm" içinde: seçili zikir, sayaç, tur, hedef, titreşim/ses, günlük ve toplam sayılar.
   Bütün sınıflar "zm-" önekli. */
(function () {
  'use strict';
  var Z = [
    ['سُبْحَانَ اللّٰهِ', 'Sübhânallah', 33],
    ['اَلْحَمْدُ لِلّٰهِ', 'Elhamdülillah', 33],
    ['اَللّٰهُ أَكْبَرُ', 'Allâhu ekber', 34],
    ['لَا إِلٰهَ إِلَّا اللّٰهُ', 'Lâ ilâhe illallah', 100],
    ['أَسْتَغْفِرُ اللّٰهَ', 'Estağfirullah', 100],
    ['اَللّٰهُمَّ صَلِّ عَلٰى سَيِّدِنَا مُحَمَّدٍ', 'Salavât-ı şerîfe', 100],
    ['سُبْحَانَ اللّٰهِ وَبِحَمْدِهِ', 'Sübhânallahi ve bihamdihî', 100],
    ['لَا حَوْلَ وَلَا قُوَّةَ إِلَّا بِاللّٰهِ', 'Lâ havle velâ kuvvete illâ billâh', 100],
    ['', 'Serbest zikir', 0]
  ];
  var HEDEF = [33, 99, 100, 500, 1000, 0];
  function bugun() { var d = new Date(); return d.getFullYear() + '-' + (d.getMonth() + 1) + '-' + d.getDate(); }
  function oku() { try { var v = JSON.parse(localStorage.getItem('mihrab.zm') || 'null'); if (v && typeof v === 'object') return v; } catch (e) {} return null; }
  var S = oku() || { z: 0, n: 0, tur: 0, h: 33, tit: 1, ses: 0, gun: {}, top: 0 };
  /* Kayıt: S.k = {zikir sırası: {n: çekilen sayı, h: hedef}}. Eski kayıtta (n: tur içindeki sayı, tur) ikisi birleştirilir. */
  function duzelt() {
    if (!S.gun || typeof S.gun !== 'object') S.gun = {};
    if (!Z[S.z]) S.z = 0;
    if (!S.k || typeof S.k !== 'object') { S.k = {}; S.k[S.z] = { n: (S.n || 0) + (S.tur || 0) * (S.h || 0), h: S.h == null ? Z[S.z][2] : S.h }; }
    S.top = S.top || 0;
  }
  function kz() { return S.k[S.z] || (S.k[S.z] = { n: 0, h: Z[S.z][2] }); }
  duzelt();
  var kt = 0, kirli = false;
  function kaydet(hemen) {
    clearTimeout(kt); kirli = true;
    var f = function () { try { var g = {}, b = bugun(); g[b] = S.gun[b] || 0; S.gun = g; localStorage.setItem('mihrab.zm', JSON.stringify(S)); kirli = false; } catch (e) {} };
    if (hemen) f(); else kt = setTimeout(f, 150);
  }
  var ac_ = null;
  function tik(son) {
    if (!S.ses) return;
    try {
      ac_ = ac_ || new (window.AudioContext || window.webkitAudioContext)();
      var t = ac_.currentTime, o = ac_.createOscillator(), g = ac_.createGain();
      o.type = 'sine'; o.frequency.value = son ? 880 : 1500;
      g.gain.setValueAtTime(son ? 0.22 : 0.12, t); g.gain.exponentialRampToValueAtTime(0.0001, t + (son ? 0.6 : 0.05));
      o.connect(g); g.connect(ac_.destination); o.start(t); o.stop(t + (son ? 0.65 : 0.07));
    } catch (e) {}
  }
  function titre(p) { if (S.tit && navigator.vibrate) try { navigator.vibrate(p); } catch (e) {} }

  var G = '#C39A45', Y = '#154736';
  var CSS = '#zm{position:fixed;inset:0;z-index:2147483100;display:flex;flex-direction:column;background:radial-gradient(120% 70% at 50% 0%,#1d5a45 0%,#0f3527 60%,#0b281e 100%);color:#F6EEDB;opacity:0;transition:opacity .2s;-webkit-tap-highlight-color:transparent;user-select:none;-webkit-user-select:none;touch-action:manipulation}' +
    '#zm.ac{opacity:1}#zm *{box-sizing:border-box;font-family:"MX Sans",system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}' +
    '#zm .zm-ar{font-family:Amiri,"Amiri Quran","Scheherazade New",serif!important;direction:rtl}' +
    '#zm .zm-u{flex:none;display:flex;align-items:center;gap:10px;padding:calc(10px + env(safe-area-inset-top,0px)) 14px 8px}' +
    '#zm .zm-u b{flex:1;text-align:center;font:600 19px "MX Serif","Cormorant Garamond",Georgia,serif;letter-spacing:.3px;color:#F3DFA8}' +
    '#zm .zm-b{height:42px;min-width:42px;border:1px solid rgba(231,201,134,.35);border-radius:13px;background:rgba(255,255,255,.06);color:#F3DFA8;display:inline-flex;align-items:center;justify-content:center;gap:6px;padding:0 12px;font:600 13.5px system-ui,sans-serif;cursor:pointer}' +
    '#zm .zm-b svg{width:20px;height:20px}#zm .zm-b.on{background:' + G + ';color:#1b2a22;border-color:' + G + '}' +
    '#zm .zm-c{flex:none;display:flex;gap:8px;overflow-x:auto;padding:4px 14px 10px;scrollbar-width:none}#zm .zm-c::-webkit-scrollbar{display:none}' +
    '#zm .zm-c button{flex:none;border:1px solid rgba(231,201,134,.3);background:rgba(255,255,255,.05);color:#EADFC4;border-radius:999px;padding:8px 14px;font:600 13px system-ui,sans-serif;cursor:pointer;white-space:nowrap}' +
    '#zm .zm-c button.on{background:#F3DFA8;color:' + Y + ';border-color:#F3DFA8}' +
    '#zm .zm-o{flex:1;min-height:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:clamp(8px,2vh,18px);padding:0 18px}' +
    '#zm .zm-zk{text-align:center;min-height:5.2em}#zm .zm-zk .zm-ar{display:block;font-size:clamp(26px,8vw,38px);line-height:1.5;color:#FFF6DF}#zm .zm-zk small{display:block;font-size:14px;color:#D9C99F;margin-top:2px}' +
    '#zm .zm-d{position:relative;width:min(72vw,300px,42vh);height:min(72vw,300px,42vh);border-radius:50%;border:0;cursor:pointer;background:radial-gradient(circle at 50% 35%,#2a7358 0%,#195440 55%,#113d2f 100%);box-shadow:0 0 0 2px ' + G + ',0 0 0 9px rgba(195,154,69,.18),0 18px 40px rgba(0,0,0,.45),inset 0 2px 0 rgba(255,255,255,.12);color:#FFF6DF;display:flex;flex-direction:column;align-items:center;justify-content:center;transition:transform .08s}' +
    '#zm .zm-d:active,#zm .zm-d.bas{transform:scale(.965)}' +
    '#zm .zm-d svg.zm-h{position:absolute;inset:-9px;width:calc(100% + 18px);height:calc(100% + 18px);transform:rotate(-90deg);pointer-events:none}' +
    '#zm .zm-n{font:700 clamp(56px,19vw,92px)/1 system-ui,sans-serif;font-variant-numeric:tabular-nums;letter-spacing:-1px}' +
    '#zm .zm-hd{font:600 14px system-ui,sans-serif;color:#E7C986;margin-top:6px}' +
    '#zm .zm-i{display:flex;gap:10px;width:100%;max-width:420px}#zm .zm-i div{flex:1;text-align:center;border:1px solid rgba(231,201,134,.22);border-radius:14px;padding:8px 4px;background:rgba(255,255,255,.04)}' +
    '#zm .zm-i b{display:block;font:700 19px system-ui,sans-serif;color:#FFF6DF;font-variant-numeric:tabular-nums}#zm .zm-i small{font-size:11.5px;color:#CDBE95;letter-spacing:.3px}' +
    '#zm .zm-a{flex:none;display:flex;justify-content:center;gap:7px;padding:8px 10px calc(14px + env(safe-area-inset-bottom,0px))}#zm .zm-a .zm-b{flex:1 1 0;max-width:110px;padding:0 6px;font-size:12.5px;gap:4px}' +
    '#zm .zm-p{position:absolute;inset:0;background:rgba(0,0,0,.45);display:flex;align-items:flex-end;z-index:3}#zm .zm-pk{width:100%;background:#FBF6EA;color:#1C2B24;border-radius:20px 20px 0 0;padding:18px 18px calc(18px + env(safe-area-inset-bottom,0px))}' +
    '#zm .zm-pk h3{margin:0 0 12px;font:700 17px system-ui,sans-serif}#zm .zm-pk .zm-g{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}' +
    '#zm .zm-pk button{border:1px solid #DEC898;background:#fff;color:#1C2B24;border-radius:12px;padding:12px 4px;font:600 15px system-ui,sans-serif;cursor:pointer}#zm .zm-pk button.on{background:' + Y + ';color:#fff;border-color:' + Y + '}' +
    '#zm .zm-pk input{width:100%;margin-top:10px;padding:11px;border:1px solid #DEC898;border-radius:12px;font:16px system-ui,sans-serif}' +
    '#zm .zm-pk .zm-t{width:100%;margin-top:12px;background:' + Y + ';color:#fff;border-color:' + Y + '}';
  var IK = {
    geri: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M15 5l-7 7 7 7"/></svg>',
    sif: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12a8 8 0 1 0 2.4-5.7"/><path d="M4 4v4.5h4.5"/></svg>',
    hed: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9"><circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="4"/><circle cx="12" cy="12" r=".8" fill="currentColor"/></svg>',
    tit: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"><rect x="8" y="4" width="8" height="16" rx="2"/><path d="M4 9v6M20 9v6"/></svg>',
    ses: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M4 10v4h4l5 4V6L8 10z"/><path d="M16.5 9a4 4 0 0 1 0 6"/></svg>',
    geriAl: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M6 12h12"/></svg>'
  };
  var d = null, gecmis = false;
  function hedef() { return kz().h; }
  function ciz() {
    if (!d) return;
    var z = Z[S.z] || Z[0], h = hedef();
    d.querySelector('.zm-zk').innerHTML = (z[0] ? '<span class="zm-ar">' + z[0] + '</span>' : '') + '<small>' + z[1] + '</small>';
    [].forEach.call(d.querySelectorAll('.zm-c button'), function (b, i) { b.classList.toggle('on', i === S.z); });
    sayi();
    d.querySelector('[data-a=tit]').classList.toggle('on', !!S.tit);
    d.querySelector('[data-a=ses]').classList.toggle('on', !!S.ses);
  }
  function sayi() {
    var h = hedef(), n = kz().n, C = 2 * Math.PI * 48, N = d.querySelector('.zm-n');
    N.textContent = n; N.style.fontSize = n > 9999 ? 'clamp(38px,13vw,62px)' : '';
    d.querySelector('.zm-hd').textContent = h ? 'hedef ' + h : 'sınırsız';
    d.querySelector('.zm-hr').setAttribute('stroke-dasharray', (h && n ? C * ((n % h || h) / h) : 0) + ' ' + C);
    d.querySelector('[data-i=tur]').textContent = h ? Math.floor(n / h) : 0;
    d.querySelector('[data-i=gun]').textContent = S.gun[bugun()] || 0;
    d.querySelector('[data-i=top]').textContent = S.top;
  }
  function say() {
    var k = kz(); k.n++; S.top++; var b = bugun(); S.gun[b] = (S.gun[b] || 0) + 1;
    var h = hedef();
    if (h && k.n % h === 0) { titre([90, 60, 90]); tik(1); var D = d.querySelector('.zm-d'); D.animate && D.animate([{ boxShadow: '0 0 0 2px #C39A45,0 0 0 26px rgba(231,201,134,.45)' }, { boxShadow: '0 0 0 2px #C39A45,0 0 0 9px rgba(195,154,69,.18)' }], { duration: 600 }); }
    else { titre(14); tik(0); }
    sayi(); kaydet();
  }
  function panelHedef() {
    var p = document.createElement('div'); p.className = 'zm-p';
    p.innerHTML = '<div class="zm-pk"><h3>Hedef sayı</h3><div class="zm-g">' + HEDEF.map(function (n) { return '<button data-h="' + n + '" class="' + (hedef() === n ? 'on' : '') + '">' + (n || 'Sınırsız') + '</button>'; }).join('') + '</div>' +
      '<input type="number" min="1" max="100000" inputmode="numeric" placeholder="Başka bir sayı yaz"><button class="zm-t" data-k>Tamam</button></div>';
    d.appendChild(p);
    var bit = function (n) { if (n !== undefined) { kz().h = n; kaydet(1); ciz(); } p.remove(); };
    p.addEventListener('click', function (e) { if (e.target === p) bit(); var b = e.target.closest('[data-h]'); if (b) bit(+b.dataset.h); if (e.target.closest('[data-k]')) { var v = +p.querySelector('input').value; bit(v > 0 ? Math.min(100000, Math.round(v)) : undefined); } });
  }
  function panelSifirla() {
    var p = document.createElement('div'); p.className = 'zm-p';
    p.innerHTML = '<div class="zm-pk"><h3>' + Z[S.z][1] + ': ' + kz().n + '</h3><p style="margin:0 0 12px;text-align:center;font-size:14.5px">Bu zikrin sayısı sıfırlansın mı?</p><div class="zm-g" style="grid-template-columns:1fr 1fr"><button data-v>Vazgeç</button><button data-s class="on">Sıfırla</button></div></div>';
    d.appendChild(p);
    p.addEventListener('click', function (e) { if (e.target.closest('[data-s]')) { kz().n = 0; kaydet(1); ciz(); p.remove(); } else if (e.target === p || e.target.closest('[data-v]')) p.remove(); });
  }
  function kapat(geri) {
    if (!d) return; if (kirli) kaydet(1);
    var x = d; d = null; x.classList.remove('ac'); x.classList.add('kapan'); setTimeout(function () { x.remove(); }, 220);
    document.removeEventListener('keydown', tus);
    var p = x.querySelector('.zm-p'); if (p) p.remove();
    if (gecmis && !geri) { gecmis = false; try { history.back(); } catch (e) {} } else gecmis = false;
  }
  function tus(e) {
    if (!d) return;
    if (e.key === 'Escape') { var p = d.querySelector('.zm-p'); if (p) p.remove(); else kapat(); }
    else if ((e.key === ' ' || e.key === 'Enter') && !d.querySelector('.zm-p') && document.activeElement && !/INPUT/.test(document.activeElement.tagName)) { e.preventDefault(); say(); }
  }
  addEventListener('popstate', function (e) { if (d && gecmis) { gecmis = false; e.stopImmediatePropagation(); var p = d.querySelector('.zm-p'); if (p) p.remove(); kapat(true); } }, true);
  function ac() {
    if (d) return;
    /* Başka sayfada ya da hesap eşitlemesiyle değişmiş olabilir: her açılışta kayıttan okunur */
    if (!kirli) { var v = oku(); if (v) { S = v; duzelt(); } }
    if (!document.getElementById('zm-css')) { var s = document.createElement('style'); s.id = 'zm-css'; s.textContent = CSS; document.head.appendChild(s); }
    d = document.createElement('div'); d.id = 'zm'; d.setAttribute('role', 'dialog'); d.setAttribute('aria-label', 'Zikirmatik');
    d.innerHTML = '<div class="zm-u"><button class="zm-b" data-a="geri" aria-label="Geri">' + IK.geri + '</button><b>Zikirmatik</b><button class="zm-b" data-a="geriAl" aria-label="Bir eksilt" title="Bir eksilt">' + IK.geriAl + '</button></div>' +
      '<div class="zm-c">' + Z.map(function (z, i) { return '<button data-z="' + i + '">' + z[1] + '</button>'; }).join('') + '</div>' +
      '<div class="zm-o"><div class="zm-zk"></div>' +
      '<button class="zm-d" aria-label="Say"><svg class="zm-h" viewBox="0 0 100 100"><circle cx="50" cy="50" r="48" fill="none" stroke="rgba(231,201,134,.18)" stroke-width="2.2"/><circle class="zm-hr" cx="50" cy="50" r="48" fill="none" stroke="#E7C986" stroke-width="2.6" stroke-linecap="round" stroke-dasharray="0 302"/></svg><span class="zm-n">0</span><span class="zm-hd"></span></button>' +
      '<div class="zm-i"><div><b data-i="tur">0</b><small>TUR</small></div><div><b data-i="gun">0</b><small>BUGÜN</small></div><div><b data-i="top">0</b><small>TOPLAM</small></div></div></div>' +
      '<div class="zm-a"><button class="zm-b" data-a="sif">' + IK.sif + 'Sıfırla</button><button class="zm-b" data-a="hed">' + IK.hed + 'Hedef</button><button class="zm-b" data-a="tit">' + IK.tit + 'Titreşim</button><button class="zm-b" data-a="ses">' + IK.ses + 'Ses</button></div>';
    document.body.appendChild(d);
    requestAnimationFrame(function () { d && d.classList.add('ac'); });
    if (!window.__geri) try { history.pushState({ zm: 1 }, ''); gecmis = true; } catch (e) {}
    document.addEventListener('keydown', tus);
    var D = d.querySelector('.zm-d');
    /* pointerdown: hızlı art arda dokunuşlarda da her biri sayılır, gecikme olmaz */
    D.addEventListener('pointerdown', function (e) { if (e.button > 0) return; e.preventDefault(); D.classList.add('bas'); say(); });
    ['pointerup', 'pointercancel', 'pointerleave'].forEach(function (t) { D.addEventListener(t, function () { D.classList.remove('bas'); }); });
    D.addEventListener('click', function (e) { if (e.detail === 0) say(); });
    d.querySelector('.zm-c').addEventListener('click', function (e) {
      var b = e.target.closest('[data-z]'); if (!b) return; var i = +b.dataset.z;
      if (i !== S.z) { S.z = i; kaydet(1); ciz(); }
    });
    d.querySelector('.zm-u').addEventListener('click', function (e) {
      var b = e.target.closest('[data-a]'); if (!b) return;
      if (b.dataset.a === 'geri') kapat();
      else if (b.dataset.a === 'geriAl' && kz().n > 0) { kz().n--; S.top = Math.max(0, S.top - 1); var g = bugun(); S.gun[g] = Math.max(0, (S.gun[g] || 0) - 1); sayi(); kaydet(); }
    });
    d.querySelector('.zm-a').addEventListener('click', function (e) {
      var b = e.target.closest('[data-a]'); if (!b) return; var a = b.dataset.a;
      if (a === 'sif') { if (kz().n) panelSifirla(); }
      else if (a === 'hed') panelHedef();
      else if (a === 'tit') { S.tit = S.tit ? 0 : 1; if (S.tit) titre(30); kaydet(1); ciz(); }
      else if (a === 'ses') { S.ses = S.ses ? 0 : 1; if (S.ses) tik(0); kaydet(1); ciz(); }
    });
    ciz();
  }
  addEventListener('pagehide', function () { if (kirli) kaydet(1); });
  document.addEventListener('visibilitychange', function () { if (document.hidden && kirli) kaydet(1); });
  window.Zikirmatik = { ac: ac, kapat: kapat };
})();
