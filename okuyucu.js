/* el-Mihrâb · Medrese › Kelime Kelime Kur'an — okuyucu
   Görünüm türleri (kelime kelime, normal, sürekli, yan yana, mushaf sayfası, meal-okunuş),
   alt çubuk (önceki sûre · görünüm · dinle · ayarlar · sonraki sûre), sayfa/cüz/hizb bilgisi,
   kelime takipli dinleme (quran.com zaman verisi), âyet menüsü (dinle, tekrar, yer imi, not,
   kopyala, tefsir, mealleri karşılaştır, i'râb), gezinti (sûre / âyet / sayfa / cüz), yer imleri ve notlar. */
(function(){
'use strict';
const OKU = window.OKU = {};
const E = s => esc(s);
const toAr = n => String(n).replace(/\d/g, c => '٠١٢٣٤٥٦٧٨٩'[c]);
const pad = n => String(n).padStart(3, '0');
const ST = () => KK.ST(), save = () => KK.save();
const getJ = u => fetch(u).then(r => { if(!r.ok) throw new Error(r.status); return r.json() });
const GOR = [['kk', 'Kelime kelime', 'Her kelimenin altında okunuşu ve anlamı'], ['normal', 'Normal', 'Âyet metni; kelimeye dokununca ayrıntı'], ['skk', 'Sürekli kelime kelime', 'Âyetler ayrılmadan, kelime kelime akış'],
  ['snormal', 'Sürekli normal', 'Mushaf gibi kesintisiz metin'], ['yan', 'Yan yana', 'Arapça ve meal yan yana'], ['mushaf', 'Mushaf sayfası', 'Medine mushafı sayfa düzeni (604 sayfa)'], ['meal', 'Meal ve okunuş', 'Yalnız Türkçe okunuş ve meal']];
const KARI = [[7, 'Mişârî Râşid el-Afâsî'], [6, 'Mahmûd Halîl el-Husarî'], [12, 'Husarî (öğretici, muallim)'], [2, 'Abdülbâsıt Abdüssamed (murattal)'], [1, 'Abdülbâsıt Abdüssamed (mücevved)'],
  [9, 'Muhammed Sıddîk el-Minşâvî (murattal)'], [8, 'Minşâvî (mücevved)'], [3, 'Abdurrahman es-Sudeys'], [10, 'Suûd eş-Şureym'], [4, 'Ebû Bekir eş-Şâtırî'], [5, 'Hânî er-Rifâî']];
const MEDENI = new Set([2, 3, 4, 5, 8, 9, 13, 22, 24, 33, 47, 48, 49, 55, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 76, 98, 99, 110]);
const DIGER_MEAL = [['en.sahih', 'Sahih International (İngilizce)'], ['ar.muyassar', 'et-Tefsîrü’l-müyesser (Arapça)'], ['ar.jalalayn', 'Tefsîrü’l-Celâleyn (Arapça)']];
const MEAL_AD = id => (KK.MEALLER.concat(DIGER_MEAL).find(x => x[0] === id) || [id, id])[1];
let MS = null; const mushaf = () => MS || (MS = getJ('data/kk/mushaf.json').catch(e => { MS = null; throw e }));
let MSD = null;
function konum(s, a){
  if(!MSD) return null;
  const le = x => x[0] < s || (x[0] === s && x[1] <= a);
  const ix = arr => { let lo = 0, hi = arr.length - 1; while(lo < hi){ const m = (lo + hi + 1) >> 1; if(le(arr[m])) lo = m; else hi = m - 1 } return lo + 1 };
  const r = ix(MSD.hizb); return { sayfa: ix(MSD.sayfa), cuz: ix(MSD.cuz), hizb: Math.ceil(r / 4), rub: r };
}
const secde = (s, a) => MSD && MSD.secde.some(x => x[0] === s && x[1] === a);
/* yer imleri ve notlar */
const YI = () => LS.get('medrese.kkYer', []), NOT = () => LS.get('medrese.kkNot', {});
const yerVar = k => YI().includes(k);
function yerDegis(k){ const y = YI(), i = y.indexOf(k); if(i >= 0) y.splice(i, 1); else y.unshift(k); LS.set('medrese.kkYer', y); return i < 0 }

/* ---------------- ses: kelime takipli dinleme ---------------- */
const A = { el: null, s: 0, z: null, cur: 0, bit: null, tekrar: 0, bas: 0, wEl: null, aEl: null, yedek: false };
const zC = {};
function zaman(s){
  const k = ST().kari || 7, key = k + ':' + s;
  return zC[key] || (zC[key] = getJ(`https://api.quran.com/api/v4/chapter_recitations/${k}/${s}?segments=true`).then(d => {
    const f = d.audio_file, ts = {};
    f.timestamps.forEach(t => { const a = +t.verse_key.split(':')[1]; ts[a] = { f: t.timestamp_from, t: t.timestamp_to, seg: (t.segments || []).filter(x => x.length >= 3) } });
    return { url: f.audio_url, ts };
  }).catch(e => { delete zC[key]; throw e }));
}
function el(){ if(!A.el){ A.el = new Audio(); A.el.preload = 'auto'; A.el.addEventListener('timeupdate', izle); A.el.addEventListener('ended', bitti); A.el.addEventListener('error', () => { if(A.s) toast('Ses açılamadı; internet bağlantınızı kontrol edin.'); OKU.dur() }) } return A.el }
function temizle(){ if(A.wEl){ A.wEl.classList.remove('calw'); A.wEl = null } if(A.aEl){ A.aEl.classList.remove('cal'); A.aEl = null } }
function izle(){
  if(!A.z || A.yedek) return;
  const t = A.el.currentTime * 1000, ts = A.z.ts;
  let a = A.cur || 1;
  while(ts[a + 1] && t >= ts[a + 1].f) a++;
  while(a > 1 && ts[a] && t < ts[a].f) a--;
  if(A.bit && t >= A.bit.t){
    if(A.tekrar > 1){ A.tekrar--; A.el.currentTime = A.bit.f / 1000; return }
    return OKU.dur();
  }
  if(a !== A.cur){ A.cur = a; const ae = document.getElementById('oka' + a); if(A.aEl) A.aEl.classList.remove('cal'); A.aEl = ae; if(ae){ ae.classList.add('cal'); if(ST().kaydir) gorunurYap(ae) } }
  const sg = ts[a] && ts[a].seg.find(x => t >= x[1] && t < x[2]);
  const we = sg ? document.querySelector(`.ok-w[data-a="${a}"][data-w="${sg[0] - 1}"]`) : null;
  if(we !== A.wEl){ if(A.wEl) A.wEl.classList.remove('calw'); A.wEl = we; if(we){ we.classList.add('calw'); if(ST().kaydir) gorunurYap(we) } }
}
function gorunurYap(x){ const r = x.getBoundingClientRect(); if(r.top < 110 || r.bottom > innerHeight - 90) x.scrollIntoView({ block: 'center', behavior: 'smooth' }) }
function bitti(){
  if(A.yedek){ const n = A.cur + 1; if(!A.bit && n <= S_CNT[A.s - 1]) return yedekCal(A.s, n); if(A.bit && A.tekrar > 1){ A.tekrar--; return yedekCal(A.s, A.cur) } }
  OKU.dur();
}
function yedekCal(s, a){ A.yedek = true; A.cur = a; const e = el(); temizle(); const ae = document.getElementById('oka' + a); if(ae){ ae.classList.add('cal'); A.aEl = ae; if(ST().kaydir) gorunurYap(ae) } e.src = `https://everyayah.com/data/Alafasy_128kbps/${pad(s)}${pad(a)}.mp3`; e.playbackRate = ST().hiz || 1; e.play().catch(() => {}); dugme() }
async function dinle(s, a, tek, tekrar){
  if(KK.kelimeDur) KK.kelimeDur();
  const e = el(); A.s = s; A.cur = 0; A.tekrar = tekrar || 0; A.yedek = false; temizle();
  try{
    const z = await zaman(s); A.z = z; const t = z.ts[a]; if(!t) throw 0;
    A.bit = tek ? t : null;
    if(e.src !== z.url) e.src = z.url;
    const basla = () => { e.currentTime = Math.max(0, t.f / 1000 - 0.05); e.playbackRate = ST().hiz || 1; e.play().catch(() => {}); dugme() };
    if(e.readyState >= 1) basla(); else { e.addEventListener('loadedmetadata', basla, { once: true }); e.load() }
  }catch(err){ A.z = null; A.bit = tek ? { t: 1 } : null; yedekCal(s, a) }
  dugme();
}
OKU.dur = () => { if(A.el){ A.el.pause() } A.s = 0; A.bit = null; A.tekrar = 0; temizle(); dugme() };
const caliyor = () => A.el && !A.el.paused && A.s;
function dugme(){ const b = document.getElementById('ob-cal'); if(b){ const on = caliyor(); b.innerHTML = on ? '❚❚' : '▶'; b.setAttribute('aria-label', on ? 'Durdur' : 'Dinle') } }

/* ---------------- uyanık tut ---------------- */
let WL = null;
async function uyanik(){ try{ if(ST().uyanik && 'wakeLock' in navigator && !WL){ WL = await navigator.wakeLock.request('screen'); WL.addEventListener('release', () => WL = null) } else if(!ST().uyanik && WL){ WL.release(); WL = null } }catch(e){} }
document.addEventListener('visibilitychange', () => { if(document.visibilityState === 'visible' && location.hash.startsWith('#/kk/s/')) uyanik() });

/* ---------------- çizim ---------------- */
let D = null, S = 0, M = {}, YS = new Set(), NS = {}, dinliyor = false;
const okn = w => ST().ok === 'i' ? w[2] : w[1];
function kel(w, a, i, tip){
  const st = ST(), ipucu = st.ipucu ? ` title="${E(okn(w) + ' — ' + (w[3] || ''))}"` : '';
  if(tip === 'kk') return `<button class="ok-w kk-w" data-a="${a}" data-w="${i}"><span class="kk-ar" lang="ar">${E(w[0])}</span>${st.ok !== '0' ? `<span class="kk-ok">${E(okn(w))}</span>` : ''}${st.an ? `<span class="kk-an">${E(w[3]) || '—'}</span>` : ''}</button>`;
  return `<span class="ok-w ok-n" data-a="${a}" data-w="${i}"${ipucu}>${E(w[0])}</span>`;
}
const isaret = a => `<button class="ok-no" data-m="${a}" aria-label="${a}. âyetin menüsü">${toAr(a)}</button>`;
function mealler(a){
  const st = ST(); if(!st.mealAc) return '';
  return st.mealler.map(id => { const m = M[id], t = m && m.a && m.a[a - 1] ? m.a[a - 1].t : ''; return t ? `<p class="kk-meal ${id.startsWith('ar.') ? 'ar' : ''}" ${id.startsWith('ar.') ? 'lang="ar" dir="rtl"' : ''}>${E(t)}${st.mealler.length > 1 ? `<small> — ${E(MEAL_AD(id))}</small>` : ''}</p>` : '' }).join('');
}
const bitis = (A_) => ST().bitis && ST().ok !== '0' ? `<p class="kk-bit"><span>Okunuşu:</span> ${E(ST().ok === 'i' ? A_.b[1] : A_.b[0])}</p>` : '';
function bas(s, a, cls){
  const done = KK.calisildi(s, a), k = konum(s, a), sec = secde(s, a);
  return `<header><span class="kk-no">${s}:${a}</span>${sec ? '<span class="ok-sec" title="Secde âyeti">۩ secde</span>' : ''}${YS.has(s + ':' + a) ? '<span class="ok-yi" title="Yer imi">🔖</span>' : ''}${NS[s + ':' + a] ? '<span class="ok-yi" title="Not var">✎</span>' : ''}<span class="sp"></span>
   <button class="kk-ib" data-m="${a}" aria-label="Âyet menüsü">⋯</button>
   <button class="kk-ib" data-ses="${a}" aria-label="Âyeti dinle">▶</button>
   <button class="kk-cal ${done ? 'on' : ''}" data-cal="${a}">${done ? '✓ Çalışıldı' : 'Çalıştım'}</button></header>`;
}
function ayetler(){
  const s = S, g = ST().gor;
  if(g === 'kk') return D.a.map((A_, i) => { const a = i + 1; return `<article class="kk-ay ${KK.calisildi(s, a) ? 'done' : ''}" id="oka${a}" data-a="${a}">${bas(s, a)}
     <div class="kk-ws">${A_.w.map((w, j) => kel(w, a, j, 'kk')).join('')}<span class="kk-num" lang="ar">${toAr(a)}</span></div>${bitis(A_)}${mealler(a)}</article>` }).join('');
  if(g === 'normal') return D.a.map((A_, i) => { const a = i + 1; return `<article class="kk-ay ${KK.calisildi(s, a) ? 'done' : ''}" id="oka${a}" data-a="${a}">${bas(s, a)}
     <p class="ok-ar" lang="ar" dir="rtl">${A_.w.map((w, j) => kel(w, a, j)).join(' ')} <span class="kk-num">${toAr(a)}</span></p>${bitis(A_)}${mealler(a)}</article>` }).join('');
  if(g === 'skk') return `<div class="ok-akis kk-ws">${D.a.map((A_, i) => { const a = i + 1; return `<span class="ok-grup" id="oka${a}" data-a="${a}">${A_.w.map((w, j) => kel(w, a, j, 'kk')).join('')}${isaret(a)}</span>` }).join('')}</div>`;
  if(g === 'snormal') return `<p class="ok-ar ok-akis2" lang="ar" dir="rtl">${D.a.map((A_, i) => { const a = i + 1; return `<span id="oka${a}" class="ok-grup" data-a="${a}">${A_.w.map((w, j) => kel(w, a, j)).join(' ')} ${isaret(a)}</span>` }).join(' ')}</p>`;
  if(g === 'yan') return D.a.map((A_, i) => { const a = i + 1; return `<article class="kk-ay ok-yan" id="oka${a}" data-a="${a}">${bas(s, a)}
     <div class="ok-yy"><p class="ok-ar" lang="ar" dir="rtl">${A_.w.map((w, j) => kel(w, a, j)).join(' ')} <span class="kk-num">${toAr(a)}</span></p><div>${bitis(A_)}${mealler(a) || ''}</div></div></article>` }).join('');
  if(g === 'meal') return D.a.map((A_, i) => { const a = i + 1; return `<article class="kk-ay" id="oka${a}" data-a="${a}">${bas(s, a)}${ST().ok !== '0' ? `<p class="kk-bit ok-bb">${E(ST().ok === 'i' ? A_.b[1] : A_.b[0])}</p>` : ''}${mealler(a) || '<p class="knote">Ayarlardan bir meal seçin.</p>'}</article>` }).join('');
  if(g === 'mushaf'){
    const gruplar = []; let son = null;
    D.a.forEach((A_, i) => { const a = i + 1, k = konum(s, a), p = k ? k.sayfa : 0; if(!son || son.p !== p){ son = { p, k, a: [] }; gruplar.push(son) } son.a.push(a) });
    return gruplar.map(g_ => `<section class="ok-sayfa"><p class="ok-ar ok-akis2" lang="ar" dir="rtl">${g_.a.map(a => `<span id="oka${a}" class="ok-grup" data-a="${a}">${D.a[a - 1].w.map((w, j) => kel(w, a, j)).join(' ')} ${isaret(a)}</span>`).join(' ')}</p><footer>${g_.k ? `Sayfa ${g_.k.sayfa} · Cüz ${g_.k.cuz}` : ''}</footer></section>`).join('');
  }
  return '';
}
function ilkGorunen(){ const xs = document.querySelectorAll('[id^="oka"]'); const y = 130; for(const x of xs){ const r = x.getBoundingClientRect(); if(r.bottom > y) return +x.dataset.a } return 1 }
function bilgiGuncelle(){
  const b = document.getElementById('ok-bilgi'); if(!b || !D) return;
  const a = ilkGorunen(), k = konum(S, a);
  b.textContent = (k ? `Sayfa ${k.sayfa} · Cüz ${k.cuz} · Hizb ${k.hizb}` : '') + ` · ${S}:${a}`;
}
let scrollT = null;
function kaydirma(){ if(!document.getElementById('ok-bilgi')){ removeEventListener('scroll', kaydirma); dinliyor = false; return } clearTimeout(scrollT); scrollT = setTimeout(() => { bilgiGuncelle(); if(D){ const st = ST(); st.son = { s: S, a: ilkGorunen() }; save() } }, 150) }

OKU.ac = async (s, focus) => {
  s = Math.min(114, Math.max(1, s));
  V.innerHTML = bar(`${s}. ${S_TR[s - 1]}`, '/kk/liste') + '<div class="wrap"><p class="lead">Yükleniyor…</p></div>';
  const st = ST();
  try{ [D] = await Promise.all([KK.sure(s), mushaf().then(m => MSD = m).catch(() => {})]) }catch(e){ V.querySelector('.lead').textContent = 'Sûre yüklenemedi; internet bağlantınızı kontrol edin.'; return }
  S = s; M = {};
  if(st.mealAc && (st.gor !== 'skk' && st.gor !== 'snormal' && st.gor !== 'mushaf')) await Promise.all(st.mealler.map(id => KK.meal(id, s).then(d => M[id] = d).catch(() => {})));
  ciz(focus);
  uyanik();
  KK.lemmas().catch(() => {});
};
function ciz(focus){
  YS = new Set(YI()); NS = NOT();
  const s = S, st = ST(), c = KK.sureSay(s), t = S_CNT[s - 1], k1 = konum(s, 1);
  V.innerHTML = bar(`${s}. ${S_TR[s - 1]}`, '/kk/liste') + `<div class="wrap kk ok okA${st.boyAr} okK${st.boyKel} okM${st.boyMeal} ${st.sina ? 'kk-g' + st.sina : ''} okG-${st.gor}">
   <div class="ok-ust"><button class="ok-sb" id="ok-git">${s} · ${S_TR[s - 1]} ▾</button><span id="ok-bilgi" class="ok-bilgi">${k1 ? `Sayfa ${k1.sayfa} · Cüz ${k1.cuz} · Hizb ${k1.hizb}` : ''}</span></div>
   <div class="qsh"><div lang="ar">سُورَةُ ${S_AR[s - 1]}</div><small class="knote">${MEDENI.has(s) ? 'Medenî' : 'Mekkî'} · ${t} âyet · ${GOR.find(x => x[0] === st.gor)[1]}</small>${s !== 1 && s !== 9 ? '<div class="qb" lang="ar">بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ</div>' : ''}
    <div class="kk-sb"><span>${c}/${t} âyet çalışıldı</span><a class="btn sm" href="#/kk/test/sure-${s}">Bu sûreden alıştırma</a></div></div>
   <div class="ok-govde">${ayetler()}</div>
   <div class="qnav">${s > 1 ? `<a class="btn" href="#/kk/s/${s - 1}">‹ ${S_TR[s - 2]}</a>` : '<span></span>'}${s < 114 ? `<a class="btn" href="#/kk/s/${s + 1}">${S_TR[s]} ›</a>` : ''}</div>
   <p class="taslak">Okunuş: Tanzil Türkçe transliterasyonundan kelimelere ayrıldı. Kelime anlamı otomatiktir; mânâ için meale bakın. Kelime verisi: Quranic Arabic Corpus (GNU GPL). Sayfa/cüz bilgisi: Tanzil. Ses ve kelime takibi: Quran.com (quranicaudio.com).</p>
  </div>
  <nav class="ok-alt" aria-label="Okuma çubuğu">
   <a href="#/kk/s/${Math.max(1, s - 1)}" class="${s === 1 ? 'dis' : ''}" aria-label="Önceki sûre">‹</a>
   <button id="ob-gor" aria-label="Görünüm türü">◫</button>
   <button id="ob-cal" class="ob-cal" aria-label="Dinle">▶</button>
   <button id="ob-ayar" aria-label="Ayarlar">⚙︎</button>
   <a href="#/kk/s/${Math.min(114, s + 1)}" class="${s === 114 ? 'dis' : ''}" aria-label="Sonraki sûre">›</a>
  </nav>`;
  const W = V.querySelector('.ok');
  $('#ok-git').onclick = gezinti;
  $('#ob-gor').onclick = gorunum;
  $('#ob-ayar').onclick = ayarlar;
  $('#ob-cal').onclick = () => caliyor() ? OKU.dur() : dinle(s, ilkGorunen(), false);
  W.addEventListener('click', e => {
    const w = e.target.closest('.ok-w');
    if(w){ const a = +w.dataset.a, i = +w.dataset.w;
      if(ST().sina && !w.classList.contains('acik')){ w.classList.add('acik'); return }
      const st2 = ST(); st2.son = { s, a }; save();
      if(st2.tik === 'ses'){ KK.kelimeSes(s, a, i + 1); return }
      KK.kelimeKart(s, a, i, D); return }
    const m = e.target.closest('[data-m]'); if(m){ ayetMenu(+m.dataset.m); return }
    const sb = e.target.closest('[data-ses]'); if(sb){ dinle(s, +sb.dataset.ses, true); return }
    const cb = e.target.closest('[data-cal]');
    if(cb){ const a = +cb.dataset.cal, on = !KK.calisildi(s, a); KK.isaretle(s, a, on); const st2 = ST(); st2.son = { s, a: on && a < S_CNT[s - 1] ? a + 1 : a }; save();
      cb.classList.toggle('on', on); cb.textContent = on ? '✓ Çalışıldı' : 'Çalıştım'; cb.closest('.kk-ay').classList.toggle('done', on);
      const sp = W.querySelector('.kk-sb span'); if(sp) sp.textContent = `${KK.sureSay(s)}/${S_CNT[s - 1]} âyet çalışıldı`;
      if(on && KK.bugun() === ST().hedef) toast('Bugünün hedefi tamam! Bârekallâh.');
      if(on && a < S_CNT[s - 1]){ const nx = document.getElementById('oka' + (a + 1)); if(nx) nx.scrollIntoView({ block: 'start', behavior: 'smooth' }) } }
  });
  if(!dinliyor){ addEventListener('scroll', kaydirma, { passive: true }); dinliyor = true }
  if(focus){ const e = document.getElementById('oka' + focus); if(e) { const gotur = () => { if(e.isConnected) e.scrollIntoView({ block: 'start' }) }; setTimeout(() => { gotur(); requestAnimationFrame(() => { gotur(); requestAnimationFrame(() => { gotur(); bilgiGuncelle() }) }) }, 40) } }
  const st3 = ST(); if(!st3.son || st3.son.s !== s){ st3.son = { s, a: focus || 1 }; save() }
  dugme();
}
function yeniden(){ const a = ilkGorunen(); OKU.ac(S, a > 1 ? a : 0) }

/* ---------------- sayfalar: görünüm, ayarlar, gezinti, âyet menüsü ---------------- */
function kapat(){ const sh = $('#sh'); if(sh) sh.classList.add('hide') }
function gorunum(){
  const st = ST();
  sheet(`<h3 class="kk-h3">Görünüm türü</h3><div class="ok-sec-l">${GOR.map(g => `<button class="ok-sc ${g[0] === st.gor ? 'on' : ''}" data-g="${g[0]}"><b>${g[1]}</b><small>${g[2]}</small></button>`).join('')}</div>
   <h3 class="kk-h3" style="margin-top:14px">Hızlı ayarlar</h3>
   <div class="ok-tg">${[['an', 'Kelime anlamı'], ['bitis', 'Âyet okunuşu'], ['mealAc', 'Meal']].map(x => `<button class="pill ${st[x[0]] ? 'on' : ''}" data-t="${x[0]}">${x[1]}</button>`).join('')}
    <span class="seg">${[['k', 'Kolay'], ['i', 'İlmî'], ['0', 'Okunuş yok']].map(x => `<button data-ok="${x[0]}" aria-pressed="${st.ok === x[0]}">${x[1]}</button>`).join('')}</span>
    <button class="pill ${st.sina ? 'on' : ''}" data-t="sina">Sına: ${[['', 'kapalı'], ['an', 'anlam gizli'], ['ok', 'okunuş gizli'], ['ar', 'Arapça gizli']].find(x => x[0] === st.sina)[1]}</button></div>`);
  const sh = $('#sh .shb');
  sh.querySelectorAll('[data-g]').forEach(b => b.onclick = () => { st.gor = b.dataset.g; save(); kapat(); yeniden() });
  sh.querySelectorAll('[data-t]').forEach(b => b.onclick = () => { const k = b.dataset.t; if(k === 'sina'){ const L = ['', 'an', 'ok', 'ar']; st.sina = L[(L.indexOf(st.sina) + 1) % L.length] } else st[k] = st[k] ? 0 : 1; save(); kapat(); yeniden() });
  sh.querySelectorAll('[data-ok]').forEach(b => b.onclick = () => { st.ok = b.dataset.ok; save(); kapat(); yeniden() });
}
function seg(ad, key, ops){ const st = ST(); return `<div class="ok-ar2"><span>${ad}</span><span class="seg">${ops.map(o => `<button data-k="${key}" data-v="${o[0]}" aria-pressed="${String(st[key]) === String(o[0])}">${o[1]}</button>`).join('')}</span></div>` }
function ayarlar(){
  const st = ST();
  sheet(`<h3 class="kk-h3">Okuma ayarları</h3>
   <div class="kk-ayr">
    ${seg('Okunuş tarzı', 'ok', [['k', 'Kolay'], ['i', 'İlmî'], ['0', 'Yok']])}
    <label><input type="checkbox" data-c="an" ${st.an ? 'checked' : ''}> Kelimenin altında anlamı</label>
    <label><input type="checkbox" data-c="bitis" ${st.bitis ? 'checked' : ''}> Âyetin bitişik okunuşu</label>
    <label><input type="checkbox" data-c="ipucu" ${st.ipucu ? 'checked' : ''}> Normal görünümde kelimenin üstüne gelince okunuş ve anlam</label>
    <label><input type="checkbox" data-c="mealAc" ${st.mealAc ? 'checked' : ''}> Meal göster</label>
    <div class="ok-ml">${KK.MEALLER.concat(DIGER_MEAL).map(m => `<label><input type="checkbox" data-ml="${m[0]}" ${st.mealler.includes(m[0]) ? 'checked' : ''}> ${m[1]}</label>`).join('')}</div>
    ${seg('Kelimeye dokununca', 'tik', [['kart', 'Ayrıntı kartı'], ['ses', 'Sesini çal']])}
    ${seg('Arapça yazı boyu', 'boyAr', [[1, 'XS'], [2, 'S'], [3, 'M'], [4, 'L'], [5, 'XL']])}
    ${seg('Kelime altı yazı boyu', 'boyKel', [[1, 'S'], [2, 'M'], [3, 'L'], [4, 'XL']])}
    ${seg('Meal yazı boyu', 'boyMeal', [[1, 'S'], [2, 'M'], [3, 'L'], [4, 'XL']])}
    <label>Kâri: <select data-s="kari">${KARI.map(k => `<option value="${k[0]}" ${+st.kari === k[0] ? 'selected' : ''}>${k[1]}</option>`).join('')}</select></label>
    ${seg('Okuma hızı', 'hiz', [[0.75, '0,75×'], [1, '1×'], [1.25, '1,25×'], [1.5, '1,5×']])}
    <label><input type="checkbox" data-c="kaydir" ${st.kaydir ? 'checked' : ''}> Dinlerken okunan kelimeyi takip et (otomatik kaydır)</label>
    <label><input type="checkbox" data-c="uyanik" ${st.uyanik ? 'checked' : ''}> Okurken ekran kapanmasın</label>
   </div>
   <p class="knote"><b>Kolay okunuş</b> Diyanet usûlüdür. <b>İlmî</b> okunuşta kalın harfler noktalı yazılır: ḥ (ح), ṣ (ص), ḍ (ض), ṭ (ط), ż (ظ), ḳ (ق), ḫ (خ), ẕ (ذ), ŝ (ث), ʿ (ع), ʾ (ء).</p>
   <p style="text-align:center"><button class="btn pri" id="oa-ok">Uygula</button></p>`);
  const sh = $('#sh .shb'), yeni = Object.assign({}, st, { mealler: st.mealler.slice() });
  sh.querySelectorAll('[data-k]').forEach(b => b.onclick = () => { const k = b.dataset.k, v = b.dataset.v; yeni[k] = /^[\d.]+$/.test(v) ? +v : v; sh.querySelectorAll(`[data-k="${k}"]`).forEach(x => x.setAttribute('aria-pressed', x === b)) });
  sh.querySelectorAll('[data-c]').forEach(c => c.onchange = () => yeni[c.dataset.c] = c.checked ? 1 : 0);
  sh.querySelectorAll('[data-ml]').forEach(c => c.onchange = () => { const id = c.dataset.ml; yeni.mealler = yeni.mealler.filter(x => x !== id); if(c.checked) yeni.mealler.push(id) });
  sh.querySelector('[data-s=kari]').onchange = e => yeni.kari = +e.target.value;
  $('#oa-ok').onclick = () => { const kariDegisti = +yeni.kari !== +st.kari; Object.assign(st, yeni); if(!st.mealler.length) st.mealAc = 0; st.meal = st.mealler[0] || st.meal; save(); if(kariDegisti) OKU.dur(); if(A.el) A.el.playbackRate = st.hiz || 1; kapat(); uyanik(); yeniden() };
}
async function gezinti(){
  try{ MSD = await mushaf() }catch(e){}
  sheet(`<h3 class="kk-h3">Git</h3>
   <div class="ok-git3">
    <label>Sûre <select id="og-s">${S_TR.map((n, i) => `<option value="${i + 1}" ${i + 1 === S ? 'selected' : ''}>${i + 1}. ${n}</option>`).join('')}</select></label>
    <label>Âyet <input id="og-a" type="number" min="1" value="1"></label>
    <button class="btn pri" id="og-1">Git</button>
   </div>
   <div class="ok-git3">
    <label>Sayfa (1–604) <input id="og-p" type="number" min="1" max="604" placeholder="ör. 293"></label>
    <button class="btn" id="og-2">Sayfaya git</button>
   </div>
   <div class="ok-cuz">${Array.from({ length: 30 }, (_, i) => `<button class="pill" data-c="${i + 1}">${i + 1}. cüz</button>`).join('')}</div>
   <p style="text-align:center;margin-top:10px"><a class="btn" href="#/kk/yer">Yer imleri ve notlarım ›</a></p>`);
  const git = (s, a) => { kapat(); if(s === S) { const e = document.getElementById('oka' + a); if(e){ e.scrollIntoView({ block: 'start' }); return } } go(`/kk/s/${s}/${a}`) };
  $('#og-1').onclick = () => { const s = +$('#og-s').value, a = Math.min(S_CNT[s - 1], Math.max(1, +$('#og-a').value || 1)); git(s, a) };
  $('#og-2').onclick = () => { if(!MSD) return toast('Sayfa bilgisi yüklenemedi.'); const p = Math.min(604, Math.max(1, +$('#og-p').value || 1)); const [s, a] = MSD.sayfa[p - 1]; git(s, a) };
  $('#sh .shb').querySelectorAll('[data-c]').forEach(b => b.onclick = () => { if(!MSD) return; const [s, a] = MSD.cuz[+b.dataset.c - 1]; git(s, a) });
}
async function ayetMenu(a){
  const s = S, k = s + ':' + a, A_ = D.a[a - 1], kn = konum(s, a), not = NOT()[k] || '';
  const metin = { ar: A_.w.map(w => w[0]).join(' '), ok: ST().ok === 'i' ? A_.b[1] : A_.b[0] };
  sheet(`<h3 class="kk-h3">${S_TR[s - 1]} ${s}:${a}</h3><p class="knote">${kn ? `Sayfa ${kn.sayfa} · Cüz ${kn.cuz} · Hizb ${kn.hizb}` : ''}${secde(s, a) ? ' · secde âyeti' : ''}</p>
   <div class="ok-mn">
    <button data-x="dinle">▶ Bu âyeti dinle</button>
    <button data-x="buradan">▶ Buradan itibaren dinle</button>
    <button data-x="tekrar">↻ Bu âyeti 3 kez dinle (ezber)</button>
    <button data-x="cal">${KK.calisildi(s, a) ? '✓ Çalışıldı (geri al)' : 'Çalıştım olarak işaretle'}</button>
    <button data-x="yer">${yerVar(k) ? '🔖 Yer iminden çıkar' : '🔖 Yer imi ekle'}</button>
    <button data-x="not">✎ ${not ? 'Notu düzenle' : 'Not ekle'}</button>
    <a href="#/kk/irab/${s}/${a}">İ‘râb çizelgesi ›</a>
    <button data-x="sarf">Kelime kelime sarf ve nahiv ›</button>
    <button data-x="karsi">Mealleri karşılaştır</button>
    <button data-x="tefsir">Tefsir (Celâleyn, Müyesser)</button>
    <button data-x="kopyala">⧉ Kopyala</button>
    <button data-x="bag">🔗 Bağlantıyı kopyala</button>
   </div>
   <div id="om-x"></div>`);
  const sh = $('#sh .shb'), x = $('#om-x');
  const kop = t => { try{ navigator.clipboard.writeText(t).then(() => toast('Kopyalandı.'), () => toast('Kopyalanamadı.')) }catch(e){ toast('Kopyalanamadı.') } };
  sh.querySelectorAll('[data-x]').forEach(b => b.onclick = async () => {
    const c = b.dataset.x;
    if(c === 'dinle'){ kapat(); dinle(s, a, true) }
    if(c === 'buradan'){ kapat(); dinle(s, a, false) }
    if(c === 'tekrar'){ kapat(); dinle(s, a, true, 3) }
    if(c === 'cal'){ KK.isaretle(s, a, !KK.calisildi(s, a)); kapat(); yeniden() }
    if(c === 'yer'){ const on = yerDegis(k); toast(on ? 'Yer imi eklendi.' : 'Yer imi kaldırıldı.'); kapat(); yeniden() }
    if(c === 'not'){ x.innerHTML = `<textarea id="om-n" rows="4" class="ok-not" placeholder="Bu âyetle ilgili notunuz…">${E(not)}</textarea><p style="text-align:center"><button class="btn pri" id="om-k">Kaydet</button>${not ? ' <button class="btn" id="om-s">Sil</button>' : ''}</p>`;
      $('#om-k').onclick = () => { const n = NOT(), v = $('#om-n').value.trim(); if(v) n[k] = v; else delete n[k]; LS.set('medrese.kkNot', n); toast('Not kaydedildi.'); kapat(); yeniden() };
      const sil = $('#om-s'); if(sil) sil.onclick = () => { const n = NOT(); delete n[k]; LS.set('medrese.kkNot', n); kapat(); yeniden() } }
    if(c === 'karsi' || c === 'tefsir'){
      const ids = c === 'karsi' ? KK.MEALLER.map(m => m[0]).concat(['en.sahih']) : ['ar.jalalayn', 'ar.muyassar'];
      x.innerHTML = '<p class="lead">Yükleniyor…</p>';
      const out = await Promise.all(ids.map(id => KK.meal(id, s).then(d => [id, d.a[a - 1] ? d.a[a - 1].t : '']).catch(() => [id, ''])));
      x.innerHTML = out.filter(o => o[1]).map(([id, t]) => `<div class="ok-kr"><b>${E(MEAL_AD(id))}</b><p ${id.startsWith('ar.') ? 'lang="ar" dir="rtl" class="ar"' : ''}>${E(t)}</p></div>`).join('') || '<p class="knote">Yüklenemedi.</p>' }
    if(c === 'kopyala'){ const ml = M[ST().mealler[0]]; const mt = ml && ml.a[a - 1] ? ml.a[a - 1].t : ''; kop(`${metin.ar}\n${metin.ok}\n${mt}\n(${S_TR[s - 1]} ${s}:${a})`) }
    if(c === 'sarf'){ kapat(); if(window.Kelime) Kelime.open(s, a, 0); else go(`/kuran/${s}/${a}`) }
    if(c === 'bag') kop(location.href.split('#')[0] + `#/kk/s/${s}/${a}`);
  });
}
OKU.yerler = async () => {
  const y = YI(), n = NOT(), keys = [...new Set(y.concat(Object.keys(n)))];
  V.innerHTML = bar('Yer imleri ve notlar', '/kk') + '<div class="wrap"><p class="lead">Yükleniyor…</p></div>';
  const sat = [];
  for(const k of keys){ const [s, a] = k.split(':').map(Number); let ar = ''; try{ const d = await KK.sure(s); ar = d.a[a - 1].w.slice(0, 10).map(w => w[0]).join(' ') }catch(e){}
    sat.push(`<a class="kl-sat" href="#/kk/s/${s}/${a}"><span class="kl-ref">${y.includes(k) ? '🔖 ' : ''}${S_TR[s - 1]} ${s}:${a}</span><span class="kl-ar" lang="ar">${E(ar)} …</span>${n[k] ? `<span class="kl-tr">✎ ${E(n[k])}</span>` : ''}</a>`) }
  V.innerHTML = bar('Yer imleri ve notlar', '/kk') + `<div class="wrap">${sat.length ? sat.join('') : '<div class="empty"><p><b>Henüz yer imi ya da not yok.</b></p><p class="lead">Okurken âyetin ⋯ menüsünden yer imi ve not ekleyebilirsiniz.</p></div>'}</div>`;
};
})();
