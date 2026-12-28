/* el-Mihrâb Zikirmatik: mihrap biçiminde dizilmiş tesbih. window.Zikirmatik.ac() ile açılır (Namaz menüsü ve ezan vakti ekranının menüsü).
   Orta alanın neresine dokunulursa bir tane çekilir (ekrana bakmadan da çekilebilir): sıradaki tane altın olur, 33 tanede bir tur tamamlanır.
   Hedefe gelince titreşir. Sayaç kendiliğinden HİÇ sıfırlanmaz: her zikrin sayısı ayrı saklanır (S.k), yalnız Sıfırla ile silinir.
   "Namaz tesbihi" (anahtar 'n'): 33 Sübhânallah, 33 Elhamdülillah, 33 Allâhu ekber, sonunda kelime-i tevhid; kendiliğinden sıradakine geçer.
   Kişi kendi zikrini ekleyebilir: S.oz = [{i:'o1', ad, h}].
   Durum localStorage "mihrab.zm": z seçili zikir (sıra, 'n' ya da 'o…'), k sayılar ve hedefler, tit/ses, gun (son 14 gün), top.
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
  var TEVHID = ['لَا إِلٰهَ إِلَّا اللّٰهُ وَحْدَهُ لَا شَرِيكَ لَهُ', 'Lâ ilâhe illallâhü vahdehû lâ şerîke leh', 1];
  var HEDEF = [33, 99, 100, 500, 1000, 0], TANE = 33;
  function gk(d) { return d.getFullYear() + '-' + (d.getMonth() + 1) + '-' + d.getDate(); }
  function bugun() { return gk(new Date()); }
  function sonGunler(n) { var L = []; for (var i = n - 1; i >= 0; i--) { var d = new Date(); d.setHours(12, 0, 0, 0); d.setDate(d.getDate() - i); L.push(d); } return L; }
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function oku() { try { var v = JSON.parse(localStorage.getItem('mihrab.zm') || 'null'); if (v && typeof v === 'object') return v; } catch (e) {} return null; }
  var S = oku() || { z: 'n', tit: 1, ses: 0, gun: {}, top: 0, k: {} };
  /* Eski kayıtta (n: tur içindeki sayı, tur) ikisi birleştirilir; seçili zikir, sayılar ve toplam aynen kalır */
  function duzelt() {
    if (!S.gun || typeof S.gun !== 'object') S.gun = {};
    if (!Array.isArray(S.oz)) S.oz = [];
    S.oz = S.oz.filter(function (o) { return o && /^o\d+$/.test(o.i) && o.ad; });
    if (!bul(S.z)) S.z = 0;
    if (!S.k || typeof S.k !== 'object') { S.k = {}; S.k[S.z] = { n: (S.n || 0) + (S.tur || 0) * (S.h || 0), h: S.h == null ? bul(S.z)[2] : S.h }; }
    S.top = S.top || 0;
  }
  function bul(k) { if (k === 'n') return ['', 'Namaz tesbihi', 100]; if (Z[k]) return Z[k]; var o = (S.oz || []).filter(function (x) { return x.i === k; })[0]; return o ? ['', o.ad, +o.h || 0] : null; }
  function sira() { return ['n'].concat(Z.map(function (z, i) { return i; }), S.oz.map(function (o) { return o.i; })); }
  function kz() { return S.k[S.z] || (S.k[S.z] = { n: 0, h: bul(S.z)[2] }); }
  duzelt();
  var kt = 0, kirli = false;
  function kaydet(hemen) {
    clearTimeout(kt); kirli = true;
    var f = function () { try { var g = {}; sonGunler(14).forEach(function (d) { var b = gk(d); if (S.gun[b]) g[b] = S.gun[b]; }); S.gun = g; localStorage.setItem('mihrab.zm', JSON.stringify(S)); kirli = false; } catch (e) {} };
    if (hemen) f(); else kt = setTimeout(f, 150);
  }
  /* Şu an görünen: zikir metni, tur içindeki tane, tur boyu */
  function an() {
    var k = kz(), n = k.n;
    if (S.z === 'n') {
      var a = Math.min(3, Math.floor(n / 33)), bit = n >= 100;
      if (bit) return { z: TEVHID, t: TANE, b: TANE, y: 'Tamam, Allah kabul etsin', bit: 1 };
      return a === 3 ? { z: TEVHID, t: 0, b: 1, y: 'son bir kere' } : { z: Z[a], t: n - a * 33, b: 33, y: (a + 1) + '. zikir · 33' };
    }
    var h = k.h, b = h && h <= 40 ? h : TANE, t = n ? (n % b || b) : 0;
    return { z: bul(S.z), t: t, b: b, y: h ? (n && n % h === 0 ? 'hedef tamam · ' + h : (n % h) + ' / ' + h) : 'sınırsız' };
  }
  var ac_ = null;
  function tik(son) {
    if (!S.ses) return;
    try {
      ac_ = ac_ || new (window.AudioContext || window.webkitAudioContext)(); if (ac_.state === 'suspended') ac_.resume();
      /* tahta tane sesi: kısa, tok bir vuruş; tur sonunda iki notalı yumuşak ses */
      var t = ac_.currentTime, ses = function (f, b, s, v, tip) { var o = ac_.createOscillator(), g = ac_.createGain(); o.type = tip; o.frequency.setValueAtTime(f, t + b); if (tip === 'triangle') o.frequency.exponentialRampToValueAtTime(f * 0.55, t + b + s); g.gain.setValueAtTime(v, t + b); g.gain.exponentialRampToValueAtTime(0.0001, t + b + s); o.connect(g); g.connect(ac_.destination); o.start(t + b); o.stop(t + b + s + 0.02); };
      if (son) { ses(523, 0, 0.7, 0.16, 'sine'); ses(784, 0.14, 0.9, 0.13, 'sine'); } else ses(900, 0, 0.045, 0.26, 'triangle');
    } catch (e) {}
  }
  function titre(p) { if (S.tit && navigator.vibrate) try { navigator.vibrate(p); } catch (e) {} }

  /* Mihrap yolu (300×352): taneler alt ortadaki imâmeden sağa doğru dizilir */
  var YOL = 'M150 318H222Q262 318 262 280V150C262 94 196 76 150 22C104 76 38 94 38 150V280Q38 318 78 318Z';
  var IC = 'M58 278V152C58 108 112 92 150 50C188 92 242 108 242 152V278Q242 298 222 298H78Q58 298 58 278Z';
  var IC2 = 'M66 276V154C66 115 116 98 150 62C184 98 234 115 234 154V276Q234 290 220 290H80Q66 290 66 276Z';
  var CSS = '#zm{--z:var(--mx-bg,#F6F0E3);--k:var(--mx-kart,#FCF8EF);--i:var(--mx-ink,#25261F);--s:var(--mx-ink2,#4D4A3F);--c:var(--mx-altin2,#D8BE86);--y:var(--mx-koyu,#1E5A44);--a:var(--mx-koyuS,#E3EDE5);--g:#fff;--bos:#EFE3C8;' +
    'position:fixed;inset:0;z-index:2147483100;display:flex;flex-direction:column;background:var(--z) var(--mx-desen,none);color:var(--i);opacity:0;transition:opacity .18s;-webkit-tap-highlight-color:transparent;user-select:none;-webkit-user-select:none;touch-action:manipulation}' +
    'html.slv-gece #zm{--z:#121614;--k:#1b211e;--i:#f1f0ea;--s:#b9beb6;--c:#4a554f;--y:#d9b86c;--a:#262a22;--g:#17130a;--bos:#2b332f;background:var(--z)}' +
    '#zm.ac{opacity:1}#zm *{box-sizing:border-box}#zm,#zm button,#zm input{font-family:"MX Sans",system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}' +
    '#zm button{-webkit-appearance:none;appearance:none;cursor:pointer;color:inherit}#zm svg{display:block}' +
    '#zm .zm-ar{font-family:Amiri,"Amiri Quran","Scheherazade New",serif;direction:rtl}' +
    '#zm .zm-u,#zm .zm-c,#zm .zm-h7,#zm .zm-a{flex:none;width:100%;max-width:520px;margin:0 auto}' +
    '#zm .zm-u{display:flex;align-items:center;gap:8px;padding:calc(8px + env(safe-area-inset-top,0px)) 12px 6px}' +
    '#zm .zm-u b{flex:1;text-align:center;font:700 22px "MX Serif",Georgia,serif;color:var(--y)}' +
    '#zm .zm-b{height:46px;min-width:46px;border:1.5px solid var(--c);border-radius:23px;background:var(--k);color:var(--y);display:inline-flex;align-items:center;justify-content:center;padding:0 10px}#zm .zm-b svg{width:21px;height:21px}' +
    '#zm .zm-c{display:flex;align-items:center;gap:8px;padding:4px 12px}' +
    '#zm .zm-sc{flex:1;min-width:0;min-height:50px;display:flex;align-items:center;justify-content:center;gap:8px;border:1.5px solid var(--c);border-radius:16px;background:var(--k);padding:0 12px;font-size:16.5px;font-weight:600}#zm .zm-sc span{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}#zm .zm-sc svg{width:18px;height:18px;flex:none;color:var(--y)}' +
    '#zm .zm-o{flex:1;min-height:0;display:flex;align-items:center;justify-content:center;padding:2px 8px;cursor:pointer;touch-action:manipulation}' +
    '#zm .zm-d{position:relative;height:100%;max-height:min(520px,104vw);aspect-ratio:300/352;max-width:100%;border:0;background:none;padding:0;border-radius:20px}#zm .zm-d:focus-visible{outline:3px solid var(--y)}' +
    '#zm .zm-d>svg{position:absolute;inset:0;width:100%;height:100%;overflow:visible}' +
    '#zm .zm-t{fill:var(--bos);stroke:#B8924A;stroke-width:1.3}#zm .zm-t.on{fill:url(#zmAl);stroke:#8A6A2A}#zm .zm-t.ns{stroke-width:2.6}' +
    '#zm .zm-t.yn{animation:zmT .26s ease-out;transform-box:fill-box;transform-origin:center}@keyframes zmT{0%{transform:scale(1.55)}100%{transform:none}}' +
    '#zm .zm-ip{fill:none;stroke:#B8924A;stroke-width:1.5}' +
    '#zm.tur .zm-ic{animation:zmP .7s ease-out}@keyframes zmP{0%{filter:brightness(1.55)}100%{filter:none}}' +
    '#zm .zm-y{position:absolute;left:23%;right:23%;top:27%;bottom:17%;display:flex;flex-direction:column;align-items:center;justify-content:space-evenly;text-align:center;color:#FFF8E6;pointer-events:none}' +
    '#zm .zm-y .zm-ar{font-size:clamp(20px,6.3vw,32px);line-height:1.45}#zm .zm-y .uz{font-size:clamp(17px,4.9vw,25px)}#zm .zm-y .ad{font-size:clamp(17px,5vw,23px);font-weight:600;line-height:1.3;overflow-wrap:anywhere}' +
    '#zm .zm-n{font-size:clamp(50px,17vw,86px);font-weight:600;line-height:1;font-variant-numeric:tabular-nums lining-nums}#zm .zm-n.bk{font-size:clamp(36px,11vw,56px)}' +
    '#zm .zm-hd{font-size:clamp(13.5px,3.8vw,16px);color:#EBD9A8;line-height:1.3}' +
    '#zm .zm-h7{display:flex;align-items:center;gap:14px;padding:4px 18px}#zm .zm-h7 p{margin:0;flex:1;font-size:14px;line-height:1.35;color:var(--s)}#zm .zm-h7 p b{display:block;font-size:17px;color:var(--i);font-variant-numeric:tabular-nums}' +
    '#zm .zm-kn{display:flex;gap:5px}#zm .zm-kn i{display:flex;flex-direction:column;align-items:center;gap:2px;font:500 12px "MX Sans",system-ui,sans-serif;color:var(--s)}#zm .zm-kn svg{width:20px;height:26px}#zm .zm-kn path{fill:var(--bos);stroke:#B8924A;stroke-width:1.3}#zm .zm-kn .on path{fill:var(--y)}#zm .zm-kn .bu{font-weight:700;color:var(--i)}' +
    '#zm .zm-a{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;padding:8px 12px calc(12px + env(safe-area-inset-bottom,0px))}' +
    '#zm .zm-a button{min-height:58px;border:1.5px solid var(--c);border-radius:16px;background:var(--k);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3px;font-size:13.5px;font-weight:600;color:var(--s);padding:4px}#zm .zm-a svg{width:21px;height:21px;color:var(--y)}#zm .zm-a button.on{background:var(--y);border-color:var(--y);color:var(--g)}#zm .zm-a button.on svg{color:var(--g)}' +
    '#zm .zm-p{position:absolute;inset:0;background:rgba(10,18,14,.45);display:flex;align-items:flex-end;justify-content:center;z-index:3}' +
    '#zm .zm-pk{width:100%;max-width:520px;max-height:86%;overflow-y:auto;overscroll-behavior:contain;background:var(--z);border-radius:24px 24px 0 0;padding:18px 16px calc(18px + env(safe-area-inset-bottom,0px))}#zm .zm-pk h3{margin:0 2px 12px;font:700 21px "MX Serif",Georgia,serif;color:var(--y)}' +
    '#zm .zm-pk p{margin:0 2px 14px;font-size:16px;line-height:1.5;color:var(--s)}#zm .zm-g{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}#zm .zm-g.iki{grid-template-columns:1fr 1fr}' +
    '#zm .zm-g button,#zm .zm-tm{min-height:52px;border:1.5px solid var(--c);background:var(--k);border-radius:14px;font-size:16.5px;font-weight:600}#zm .zm-g button.on,#zm .zm-tm{background:var(--y);color:var(--g);border-color:var(--y)}#zm .zm-tm{width:100%;margin-top:10px}' +
    '#zm .zm-pk input{width:100%;min-height:52px;margin-top:10px;padding:0 14px;border:1.5px solid var(--c);border-radius:14px;font-size:16.5px;background:var(--k);color:var(--i)}' +
    '#zm .zm-ls{display:grid;gap:8px}#zm .zm-ls>div{display:flex;gap:8px}#zm .zm-ls [data-z]{flex:1;min-width:0;min-height:60px;display:flex;align-items:center;gap:10px;border:1.5px solid var(--c);border-radius:16px;background:var(--k);padding:8px 14px;text-align:left;font-size:16.5px;font-weight:600}#zm .zm-ls [data-z].on{border-color:var(--y);box-shadow:inset 4px 0 0 var(--y)}' +
    '#zm .zm-ls [data-z] span{flex:1;min-width:0}#zm .zm-ls small{display:block;font-size:13.5px;font-weight:400;color:var(--s)}#zm .zm-ls .zm-ar{flex:none;max-width:44%;font-size:20px;line-height:1.5;font-weight:400;color:var(--y);overflow:hidden;text-overflow:ellipsis;white-space:nowrap}' +
    '#zm .zm-ls [data-x]{flex:none;width:52px;border:1.5px solid var(--c);border-radius:16px;background:var(--k);font-size:22px;color:#a83a32}#zm .zm-ek{margin-top:18px;border-top:1px solid var(--c);padding-top:14px;font-size:16px;font-weight:600}' +
    '@media(max-height:600px){#zm .zm-h7{display:none}#zm .zm-a button{min-height:48px}}@media(prefers-reduced-motion:reduce){#zm,#zm *{animation:none!important;transition:none!important}}';
  function sv(p, k) { return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="' + (k || 1.8) + '" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + p + '</svg>'; }
  var IK = {
    geri: sv('<path d="M19 12H5M11 6l-6 6 6 6"/>', 2), eks: sv('<path d="M6 12h12"/>', 2), ok: sv('<path d="m6 9 6 6 6-6"/>'), on: sv('<path d="m14.5 6-6 6 6 6"/>', 2), son: sv('<path d="m9.5 6 6 6-6 6"/>', 2),
    sif: sv('<path d="M4 12a8 8 0 1 0 2.4-5.7"/><path d="M4 4v4.500h4.500"/>'), hed: sv('<circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="3.500"/>'),
    tit: sv('<rect x="8" y="4" width="8" height="16" rx="2"/><path d="M4 9v6M20 9v6"/>'), ses: sv('<path d="M4 10v4h4l5 4V6L8 10z"/><path d="M16.500 9a4 4 0 0 1 0 6"/>')
  };
  var d = null, gecmis = false, T = [], tb = 0, tn = 0;
  /* Taneleri diz: tane sayısı değişirse yeniden çizilir */
  function diz(b) {
    if (tb === b) return; tb = b; tn = 0;
    var g = d.querySelector('.zm-tl'), y = d.querySelector('.zm-ip'), L = y.getTotalLength(), bos = 26, ar = (L - bos * 2) / Math.max(1, b - 1), r = Math.min(10.5, Math.max(8.4, ar * 0.42)), h = '';
    for (var i = 0; i < b; i++) { var p = y.getPointAtLength(b === 1 ? L / 2 : L - bos - ar * i); h += '<circle class="zm-t' + (b === 33 && (i === 10 || i === 21) ? ' ns' : '') + '" cx="' + p.x.toFixed(1) + '" cy="' + p.y.toFixed(1) + '" r="' + (b === 1 ? 14 : r).toFixed(1) + '"/>'; }
    g.innerHTML = h; T = g.children;
  }
  function yaz(yeni) {
    var A = an(), n = kz().n; diz(A.b);
    if (A.t < tn) for (var j = A.t; j < tn; j++) T[j] && T[j].classList.remove('on', 'yn');
    for (var i = tn < A.t ? tn : A.t; i < A.t; i++) T[i] && T[i].classList.add('on');
    tn = A.t;
    if (yeni && A.t && T[A.t - 1]) { var x = T[A.t - 1]; x.classList.remove('yn'); void x.getBoundingClientRect(); x.classList.add('yn'); }
    var m = d.querySelector('.zm-zk'), im = A.z[1];
    if (m.dataset.m !== im) { m.dataset.m = im; m.innerHTML = A.z[0] ? '<span class="zm-ar' + (A.z[0].length > 34 ? ' uz' : '') + '">' + A.z[0] + '</span>' : '<span class="ad">' + esc(im) + '</span>'; }
    var N = d.querySelector('.zm-n'), g = S.z === 'n' ? (A.bit ? 100 : A.b === 1 ? 0 : A.t) : n; N.textContent = g; N.classList.toggle('bk', g > 999);
    d.querySelector('.zm-hd').textContent = A.y;
    var h = kz().h, tur = S.z === 'n' ? 0 : h ? Math.floor(n / h) : Math.floor(n / TANE);
    d.querySelector('[data-i=gun]').textContent = (S.gun[bugun()] || 0).toLocaleString('tr-TR');
    d.querySelector('[data-i=top]').textContent = (tur ? tur + ' tur · ' : '') + 'toplam ' + S.top.toLocaleString('tr-TR');
  }
  function hafta() {
    var G = ['Pz', 'Pt', 'Sa', 'Ça', 'Pe', 'Cu', 'Ct'], b = bugun();
    d.querySelector('.zm-kn').innerHTML = sonGunler(7).map(function (x) { var k = gk(x); return '<i class="' + (S.gun[k] ? 'on' : '') + (k === b ? ' bu' : '') + '"><svg viewBox="0 0 20 26"><path d="M2 24.500V10C2 6 7 5 10 1.500 13 5 18 6 18 10v14.500z"/></svg>' + G[x.getDay()] + '</i>'; }).join('');
  }
  function ciz() {
    if (!d) return;
    d.querySelector('.zm-sc span').textContent = bul(S.z)[1];
    d.querySelector('[data-a=tit]').classList.toggle('on', !!S.tit); d.querySelector('[data-a=tit]').setAttribute('aria-pressed', !!S.tit);
    d.querySelector('[data-a=ses]').classList.toggle('on', !!S.ses); d.querySelector('[data-a=ses]').setAttribute('aria-pressed', !!S.ses);
    d.querySelector('[data-a=hed]').disabled = S.z === 'n'; d.querySelector('[data-a=hed]').style.opacity = S.z === 'n' ? .45 : '';
    yaz(); hafta();
  }
  function say() {
    var k = kz(), b = bugun(), ilk = !S.gun[b];
    if (S.z === 'n' && k.n >= 100) k.n = 0;
    k.n++; S.top++; S.gun[b] = (S.gun[b] || 0) + 1;
    var son = S.z === 'n' ? k.n === 33 || k.n === 66 || k.n === 99 || k.n === 100 : k.h ? k.n % k.h === 0 : k.n % TANE === 0;
    if (son) { titre(S.z === 'n' && k.n === 100 ? [90, 60, 90, 60, 160] : [90, 60, 90]); tik(1); d.classList.remove('tur'); void d.offsetWidth; d.classList.add('tur'); }
    else { titre(14); tik(0); }
    yaz(1); if (ilk) hafta(); kaydet();
  }
  function panel(h, f) { var p = document.createElement('div'); p.className = 'zm-p'; p.innerHTML = '<div class="zm-pk" role="dialog">' + h + '</div>'; d.appendChild(p); p.addEventListener('click', function (e) { if (e.target === p) p.remove(); else f(e, p); }); return p; }
  function panelHedef() {
    panel('<h3>Hedef sayı</h3><div class="zm-g">' + HEDEF.map(function (n) { return '<button data-h="' + n + '" class="' + (kz().h === n ? 'on' : '') + '">' + (n || 'Sınırsız') + '</button>'; }).join('') + '</div><input type="number" min="1" max="100000" inputmode="numeric" placeholder="Başka bir sayı yaz" aria-label="Hedef sayı"><button class="zm-tm" data-k>Tamam</button>', function (e, p) {
      var b = e.target.closest('[data-h]'), v; if (b) v = +b.dataset.h; else if (e.target.closest('[data-k]')) { v = +p.querySelector('input').value; if (!(v > 0)) return p.remove(); v = Math.min(100000, Math.round(v)); } else return;
      kz().h = v; kaydet(1); p.remove(); ciz();
    });
  }
  function panelSifirla() {
    panel('<h3>Sıfırlansın mı?</h3><p>' + esc(bul(S.z)[1]) + ': ' + kz().n + '. Yalnız bu zikrin sayısı silinir, toplamın kalır.</p><div class="zm-g iki"><button data-v>Vazgeç</button><button data-s class="on">Sıfırla</button></div>', function (e, p) {
      if (e.target.closest('[data-s]')) { kz().n = 0; kaydet(1); ciz(); p.remove(); } else if (e.target.closest('[data-v]')) p.remove();
    });
  }
  function panelListe() {
    var satir = function (k) { var z = bul(k), n = (S.k[k] || {}).n || 0, h = S.k[k] ? S.k[k].h : z[2], alt = k === 'n' ? '33 + 33 + 33 ve kelime-i tevhid' : h ? 'Hedef ' + h : 'Sınırsız';
      return '<div><button data-z="' + k + '" class="' + (k === S.z ? 'on' : '') + '"><span>' + esc(z[1]) + '<small>' + alt + (n ? ' · çekilen ' + n : '') + '</small></span>' + (z[0] ? '<i class="zm-ar" style="font-style:normal">' + z[0] + '</i>' : '') + '</button>' + (String(k)[0] === 'o' ? '<button data-x="' + k + '" aria-label="' + esc(z[1]) + ': sil">×</button>' : '') + '</div>'; };
    var p = panel('<h3>Zikir seç</h3><div class="zm-ls">' + sira().map(satir).join('') + '</div><div class="zm-ek">Kendi zikrini ekle<input data-ad maxlength="60" placeholder="Zikrin adı" aria-label="Zikrin adı"><input data-sy type="number" min="1" max="100000" inputmode="numeric" placeholder="Hedef (boşsa sınırsız)" aria-label="Hedef"><button class="zm-tm" data-ekle>Ekle ve başla</button></div>', function (e, p) {
      var b = e.target.closest('[data-z]'), x = e.target.closest('[data-x]');
      if (b) { var v = b.dataset.z; S.z = /^\d+$/.test(v) ? +v : v; }
      else if (x) { if (!x.dataset.em) { x.dataset.em = 1; x.textContent = 'Sil?'; x.style.fontSize = '15px'; return; } var i = x.dataset.x; S.oz = S.oz.filter(function (o) { return o.i !== i; }); delete S.k[i]; if (S.z === i) S.z = 0; kaydet(1); ciz(); p.remove(); return panelListe(); }
      else if (e.target.closest('[data-ekle]')) { var ad = p.querySelector('[data-ad]').value.trim(), h = +p.querySelector('[data-sy]').value; if (!ad) return p.querySelector('[data-ad]').focus(); var no = S.oz.reduce(function (m, o) { return Math.max(m, +o.i.slice(1)); }, 0) + 1; S.oz.push({ i: 'o' + no, ad: ad, h: h > 0 ? Math.min(100000, Math.round(h)) : 0 }); S.z = 'o' + no; }
      else return;
      kaydet(1); p.remove(); ciz();
    });
    var o = p.querySelector('.on'); if (o) o.scrollIntoView({ block: 'center' });
  }
  function kaydir(y) { var L = sira(), i = L.indexOf(S.z); S.z = L[(i + y + L.length) % L.length]; kaydet(1); ciz(); }
  function kapat(geri) {
    if (!d) return; if (kirli) kaydet(1);
    var x = d; d = null; tb = 0; T = []; x.classList.remove('ac'); x.classList.add('kapan'); setTimeout(function () { x.remove(); }, 200);
    document.removeEventListener('keydown', tus);
    var p = x.querySelector('.zm-p'); if (p) p.remove();
    if (gecmis && !geri) { gecmis = false; try { history.back(); } catch (e) {} } else gecmis = false;
  }
  function tus(e) {
    if (!d) return;
    if (e.key === 'Escape') { var p = d.querySelector('.zm-p'); if (p) p.remove(); else kapat(); }
    else if ((e.key === ' ' || e.key === 'Enter') && !d.querySelector('.zm-p') && !(document.activeElement && document.activeElement.closest('.zm-u,.zm-c,.zm-a'))) { e.preventDefault(); say(); }
  }
  addEventListener('popstate', function (e) { if (d && gecmis) { gecmis = false; e.stopImmediatePropagation(); var p = d.querySelector('.zm-p'); if (p) p.remove(); kapat(true); } }, true);
  function ac() {
    if (d) return;
    /* Başka sayfada ya da hesap eşitlemesiyle değişmiş olabilir: her açılışta kayıttan okunur */
    if (!kirli) { var v = oku(); if (v) { S = v; duzelt(); } }
    if (!document.getElementById('zm-css')) { var s = document.createElement('style'); s.id = 'zm-css'; s.textContent = CSS; document.head.appendChild(s); }
    d = document.createElement('div'); d.id = 'zm'; d.setAttribute('role', 'dialog'); d.setAttribute('aria-label', 'Zikirmatik');
    d.innerHTML = '<div class="zm-u"><button class="zm-b" data-a="geri" aria-label="Geri">' + IK.geri + '</button><b>Zikirmatik</b><button class="zm-b" data-a="geriAl" aria-label="Bir eksilt">' + IK.eks + '</button></div>' +
      '<div class="zm-c"><button class="zm-b" data-y="-1" aria-label="Önceki zikir">' + IK.on + '</button><button class="zm-sc" aria-haspopup="dialog"><span></span>' + IK.ok + '</button><button class="zm-b" data-y="1" aria-label="Sonraki zikir">' + IK.son + '</button></div>' +
      '<div class="zm-o"><button class="zm-d" aria-label="Bir tane çek"><svg viewBox="0 0 300 352" aria-hidden="true"><defs><radialGradient id="zmAl" cx=".36" cy=".3" r=".8"><stop stop-color="#F4DFA6"/><stop offset=".5" stop-color="#CFA552"/><stop offset="1" stop-color="#94702B"/></radialGradient><linearGradient id="zmYs" x2="0" y2="1"><stop stop-color="#2D6E55"/><stop offset="1" stop-color="#123F30"/></linearGradient></defs>' +
      '<g class="zm-ic"><path d="' + IC + '" fill="url(#zmYs)" stroke="#B8924A" stroke-width="2"/><path d="' + IC2 + '" fill="none" stroke="#D8BE86" stroke-opacity=".55"/><path d="M150 74v9M150 83l-7 10h14zM145 95h10" fill="none" stroke="#E8C878" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round"/></g>' +
      '<path class="zm-ip" d="' + YOL + '"/><g class="zm-tl"></g><g fill="url(#zmAl)" stroke="#8A6A2A"><path d="M143 309h14l-3 21h-8z"/><path d="M147 330h6l5 19h-16z" fill="#1E5A44" stroke="none"/></g></svg>' +
      '<span class="zm-y"><span class="zm-zk"></span><span class="zm-n">0</span><span class="zm-hd"></span></span></button></div>' +
      '<div class="zm-h7"><p>Bugün <b data-i="gun">0</b><span data-i="top"></span></p><div class="zm-kn" aria-hidden="true"></div></div>' +
      '<div class="zm-a"><button data-a="sif">' + IK.sif + 'Sıfırla</button><button data-a="hed">' + IK.hed + 'Hedef</button><button data-a="tit">' + IK.tit + 'Titreşim</button><button data-a="ses">' + IK.ses + 'Ses</button></div>';
    document.body.appendChild(d);
    requestAnimationFrame(function () { d && d.classList.add('ac'); });
    if (!window.__geri) try { history.pushState({ zm: 1 }, ''); gecmis = true; } catch (e) {}
    document.addEventListener('keydown', tus);
    /* pointerdown: hızlı art arda dokunuşlarda da her biri sayılır, gecikme olmaz */
    var O = d.querySelector('.zm-o');
    O.addEventListener('pointerdown', function (e) { if (e.button > 0) return; e.preventDefault(); say(); });
    O.addEventListener('click', function (e) { if (e.detail === 0) say(); });
    d.querySelector('.zm-c').addEventListener('click', function (e) { var b = e.target.closest('[data-y]'); if (b) kaydir(+b.dataset.y); else if (e.target.closest('.zm-sc')) panelListe(); });
    d.querySelector('.zm-u').addEventListener('click', function (e) {
      var b = e.target.closest('[data-a]'); if (!b) return;
      if (b.dataset.a === 'geri') kapat();
      else if (kz().n > 0) { kz().n--; S.top = Math.max(0, S.top - 1); var g = bugun(); S.gun[g] = Math.max(0, (S.gun[g] || 0) - 1); yaz(); kaydet(); }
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
