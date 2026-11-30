/* el-Mihrâb · Medrese › Kelime Kelime Kur'an
   Her kelimenin Türkçe okunuşu (kolay / ilmî), kelime anlamı, sözlük anlamı ve kökü; günlük çalışma planı,
   sık kelimeler yolu, alıştırma ve aralıklı tekrar.
   Veri: data/kk/{sûre}.json  → a[âyet].w[kelime] = [Arapça, kolay okunuş, ilmî okunuş, kelime anlamı, lemma no]
                                 a[âyet].b = [bitişik kolay okunuş, bitişik ilmî okunuş]
         data/kk/lemma.json   → [sözlük şekli, Türkçe anlamı, kök, Kur'an'da geçiş sayısı, tür, ilk geçtiği yer]
   Okunuş: tr.transliteration (Tanzil) âyet okunuşu kelimelere hizalanıp kurallarla tek kelimeye çevrildi.
   Kelime anlamı: QAC morfolojisi + Türkçe sözlük + çekim kurallarıyla OTOMATİK üretildi (tools/kk/). */
(function(){
'use strict';
const KK = window.KK = {};
const ST_KEY = 'medrese.kk', PR_KEY = 'medrese.kkIlerleme', SRS_KEY = 'medrese.kkSrs';
const MEALLER = [['tr.yazir', 'Elmalılı Hamdi Yazır'], ['tr.ates', 'Süleyman Ateş'], ['tr.golpinarli', 'Abdülbaki Gölpınarlı'], ['tr.bulac', 'Ali Bulaç'], ['tr.yildirim', 'Suat Yıldırım']];
const SINA = [['', 'Kapalı'], ['an', 'Anlamı gizle'], ['ok', 'Okunuşu gizle'], ['ar', 'Arapçayı gizle']];
const toAr = n => String(n).replace(/\d/g, c => '٠١٢٣٤٥٦٧٨٩'[c]);
const pad = n => String(n).padStart(3, '0');
const E = s => esc(s);
let ST = Object.assign({ ok: 'k', an: 1, meal: 'tr.yazir', mealAc: 1, bitis: 1, boy: 2, sina: '', hedef: 5, son: null }, LS.get(ST_KEY, {}));
const save = () => LS.set(ST_KEY, ST);
const PR = () => Object.assign({ d: {}, g: {} }, LS.get(PR_KEY, {}));   /* d: "s:a" → gün, g: gün → sayı */

/* ---------------- veri ---------------- */
const cache = {}; let LEM = null, LEMP = null, TOPLAM = 0;
const getJ = u => fetch(u).then(r => { if(!r.ok) throw new Error(r.status); return r.json() });
const sure = s => cache[s] || (cache[s] = getJ(`data/kk/${s}.json`).catch(e => { delete cache[s]; throw e }));
const lemmas = () => LEMP || (LEMP = getJ('data/kk/lemma.json').then(d => { LEM = d; TOPLAM = d.reduce((t, x) => t + x[3], 0); return d }).catch(e => { LEMP = null; throw e }));
const mealC = {};
const meal = (id, s) => mealC[id + s] || (mealC[id + s] = getJ(`data/q/${id}/${s}.json`).catch(e => { delete mealC[id + s]; throw e }));

/* ---------------- ilerleme ---------------- */
function isaretle(s, a, on){
  const p = PR(), k = s + ':' + a, t = today();
  if(on && !p.d[k]){ p.d[k] = t; p.g[t] = (p.g[t] || 0) + 1 }
  else if(!on && p.d[k]){ const d = p.d[k]; delete p.d[k]; if(p.g[d]) p.g[d]--; }
  LS.set(PR_KEY, p);
}
function seri(){ const p = PR(), t = today(); let n = 0, d = p.g[t] ? t : t - 1; while(p.g[d] > 0){ n++; d-- } return n }
function sureSay(s){ const p = PR(); let n = 0; for(let a = 1; a <= S_CNT[s - 1]; a++) if(p.d[s + ':' + a]) n++; return n }

/* ---------------- aralıklı tekrar (kelime defteri) ---------------- */
const KS = {
  all(){ return LS.get(SRS_KEY, {}) }, save(o){ LS.set(SRS_KEY, o) },
  has(id){ return !!KS.all()[id] },
  add(id){ const o = KS.all(); if(!o[id]) o[id] = { n: 0, ef: 2.5, iv: 0, due: today(), ok: 0, bad: 0 }; KS.save(o) },
  del(id){ const o = KS.all(); delete o[id]; KS.save(o) },
  grade(id, ok){ const o = KS.all(), r = o[id] || { n: 0, ef: 2.5, iv: 0, due: today(), ok: 0, bad: 0 };
    if(ok){ r.ok++; r.n++; r.iv = r.n === 1 ? 1 : r.n === 2 ? 3 : Math.round(r.iv * r.ef); r.ef = Math.min(2.8, r.ef + 0.1) }
    else { r.bad++; r.n = 0; r.iv = 0; r.ef = Math.max(1.3, r.ef - 0.2) }
    r.due = today() + r.iv; o[id] = r; KS.save(o) },
  due(){ const o = KS.all(), t = today(); return Object.keys(o).filter(k => o[k].due <= t) },
  learned(){ const o = KS.all(); return Object.keys(o).filter(k => o[k].n >= 2) }
};
KK.due = () => KS.due().length;
KK.defterde = id => KS.has(id);
KK.defterAc = id => { KS.has(id) ? KS.del(id) : KS.add(id) };
KK.sure = s => sure(s);
KK.lemmas = () => lemmas();

/* ---------------- ses ---------------- */
let AU = null, SIRA = null;
function sesCal(url, bitti){ try{ if(!AU) AU = new Audio(); AU.onended = bitti || null; AU.onerror = () => { toast('Ses açılamadı; internet bağlantınızı kontrol edin.'); SIRA = null; isaretSes() }; AU.src = url; AU.play().catch(() => {}) }catch(e){} }
KK.dur = () => { SIRA = null; if(AU){ AU.pause(); AU.onended = null } isaretSes() };
const ayetSes = (s, a) => `https://everyayah.com/data/Alafasy_128kbps/${pad(s)}${pad(a)}.mp3`;
const kelimeSes = (s, a, w) => `https://audio.qurancdn.com/wbw/${pad(s)}_${pad(a)}_${pad(w)}.mp3`;
function isaretSes(){ document.querySelectorAll('.kk-ay.cal').forEach(x => x.classList.remove('cal')); if(SIRA){ const e = document.getElementById('kka' + SIRA.a); if(e) e.classList.add('cal') } }
function sureyiDinle(s, a){
  SIRA = { s, a }; isaretSes();
  const e = document.getElementById('kka' + a); if(e) e.scrollIntoView({ block: 'center', behavior: 'smooth' });
  sesCal(ayetSes(s, a), () => { if(!SIRA) return; if(a < S_CNT[s - 1] && location.hash.startsWith('#/kk/s/' + s)) sureyiDinle(s, a + 1); else KK.dur() });
}

/* ---------------- yönlendirme ---------------- */
KK.route = (p1, p2, p3, p4) => {
  KK.dur();
  if(['sozluk', 'ara', 'kavram', 'irab'].includes(p1)) return window.KL ? KL.route(p1, p2, p3, p4) : void setTimeout(() => KK.route(p1, p2, p3, p4), 80);
  if(p1 === 's') return oku(+p2 || 1, +p3 || 0);
  if(p1 === 'sik') return p2 ? sikDers(+p2) : sikListe();
  if(p1 === 'test') return test(p2, p3);
  if(p1 === 'tekrar') return tekrar();
  if(p1 === 'defter') return defter();
  if(p1 === 'liste') return liste();
  return ana();
};
const barK = (t, back) => bar(t, back);

/* ---------------- ana ekran ---------------- */
async function ana(){
  const p = PR(), t = today(), bugun = p.g[t] || 0, top = Object.keys(p.d).length, h = ST.hedef, sr = seri();
  const due = KS.due().length, ogr = KS.learned();
  let kap = '';
  try{ await lemmas(); const say = ogr.reduce((x, id) => x + (LEM[id] ? LEM[id][3] : 0), 0); kap = TOPLAM ? Math.round(say / TOPLAM * 1000) / 10 : 0 }catch(e){}
  const pct = Math.min(100, Math.round(bugun / h * 100));
  const devam = ST.son ? `#/kk/s/${ST.son.s}/${ST.son.a}` : '#/kk/s/1';
  V.innerHTML = barK('Kelime Kelime Kur’an', '/') + `<div class="wrap kk">
   <div class="kk-bas"><div class="hero-ar" lang="ar">كَلِمَةً كَلِمَةً</div><p>Kur’an’ın her kelimesi: Türkçe okunuşu, anlamı, kökü. Her gün biraz; az ama devamlı.</p></div>
   <section class="kk-bugun">
    <div class="kk-halka" style="--p:${pct}"><i><b>${bugun}</b><small>/ ${h} âyet</small></i></div>
    <div class="kk-bi">
     <b>Bugünkü hedef</b>
     <p>${bugun >= h ? 'Bugünün hedefi tamam. Bârekallâh!' : `${h - bugun} âyet kaldı.`}${sr ? ` · ${sr} gündür aralıksız` : ''}</p>
     <div class="kk-bb"><a class="btn pri" href="${devam}">${ST.son ? `Devam et · ${S_TR[ST.son.s - 1]} ${ST.son.s}:${ST.son.a}` : 'Fâtiha ile başla'} ›</a>
     <a class="btn" href="#/kk/tekrar">Kelime tekrarı <i>${due}</i></a></div>
     <div class="kk-hedef">Günlük hedef: ${[3, 5, 10, 20].map(n => `<button class="pill ${n === h ? 'on' : ''}" data-h="${n}">${n}</button>`).join('')}</div>
    </div>
   </section>
   <div class="kk-say"><div><b>${top}</b><span>çalışılan âyet<br>/ 6236</span></div><div><b>${ogr.length}</b><span>öğrenilen kelime<br>(defterden)</span></div><div><b>%${kap || 0}</b><span>bildiğin kelimelerin<br>Kur’an metnindeki payı</span></div></div>
   <h2 class="md-h">Çalışma yolları</h2>
   <div class="md-l">
    <a class="md-k" style="--r:#1f4e5f" href="#/kk/liste"><span class="rk" lang="ar">السُّوَر</span><span class="ic"><b>Sûre sûre oku</b><small>Kelimeye dokun: okunuş, anlam, kök, ses</small><span class="md-mt">114 sûre · 77.429 kelime</span></span><span class="ok">›</span></a>
    <a class="md-k" style="--r:#6b4a2b" href="#/kk/sik"><span class="rk" lang="ar">الأَكْثَر</span><span class="ic"><b>Sık kelimeler yolu</b><small>En sık 300 kelime Kur’an metninin üçte ikisi</small><span class="md-mt">20’şer kelimelik dersler</span></span><span class="ok">›</span></a>
    <a class="md-k" style="--r:#5a6b2e" href="#/kk/test/calisilan"><span class="rk" lang="ar">اِخْتِبَار</span><span class="ic"><b>Alıştırma</b><small>Çalıştığın âyetlerin kelimelerinden test</small></span><span class="ok">›</span></a>
    <a class="md-k" style="--r:#8a4b2a" href="#/kk/sozluk"><span class="rk" lang="ar">المُعْجَم</span><span class="ic"><b>Kur’an Sözlüğü</b><small>Kök ve kelimeler, bütün geçtiği âyetler</small></span><span class="ok">›</span></a>
    <a class="md-k" style="--r:#2f5d50" href="#/kk/kavram"><span class="rk" lang="ar">المَفَاهِيم</span><span class="ic"><b>Kavramlar ve tarih</b><small>Peygamberler, kavimler, yerler, olaylar</small></span><span class="ok">›</span></a>
    <a class="md-k" style="--r:#5d3b6b" href="#/kk/ara"><span class="rk" lang="ar">البَحْث</span><span class="ic"><b>Biçim araması</b><small>Bâb, zaman, çatı, şahıs, i‘râba göre arama</small></span><span class="ok">›</span></a>
    <a class="md-k" style="--r:#3b4a7a" href="#/kk/defter"><span class="rk" lang="ar">الدَّفْتَر</span><span class="ic"><b>Kelime defterim</b><small>Eklediğin kelimeler ve tekrar takvimi</small><span class="md-mt">${Object.keys(KS.all()).length} kelime</span></span><span class="ok">›</span></a>
   </div>
   <h2 class="md-h">Nasıl çalışılır</h2>
   <ol class="kk-yol">
    <li><b>Dinle.</b> Âyetin ▶ düğmesiyle hâfızdan bir kez dinleyin.</li>
    <li><b>Kelime kelime oku.</b> Her kelimenin altındaki okunuşu ve anlamı takip edin; anlamadığınız kelimeye dokunun.</li>
    <li><b>Kendini sına.</b> “Sına” ile anlamları ya da okunuşları kapatın, kendiniz söyleyin, dokunup kontrol edin.</li>
    <li><b>İşaretle.</b> Âyeti anladığınızda “Çalıştım”a basın; günlük hedefinize sayılır.</li>
    <li><b>Deftere ekle.</b> Zor kelimeyi deftere ekleyin; uygulama onu 1, 3, 7… gün sonra tekrar sorar.</li>
   </ol>
   <p class="taslak">Okunuşlar Türkçe imlâya göredir (kolay: Diyanet usûlü, ilmî: transkripsiyon). Kelime anlamları sözlük ve çekim kurallarıyla <b>otomatik</b> üretilmiştir; kesin mânâ için âyet mealine bakın. Hata görürseniz kelime kartındaki <i>Hata bildir</i>’i kullanın.</p>
  </div>`;
  V.querySelectorAll('[data-h]').forEach(b => b.onclick = () => { ST.hedef = +b.dataset.h; save(); ana() });
}

/* ---------------- sûre listesi ---------------- */
function liste(){
  V.innerHTML = barK('Sûreler', '/kk') + `<div class="wrap">
   <input class="srch" id="kq" placeholder="Sûre ara (ad veya numara)">
   <div class="slist kk-sl">${S_TR.map((n, i) => { const s = i + 1, c = sureSay(s), t = S_CNT[i];
     return `<a href="#/kk/s/${s}" data-n="${s + ' ' + n.toLocaleLowerCase('tr')}" class="${c === t ? 'tam' : ''}"><i>${s}</i><b>${n}</b><span lang="ar">${S_AR[i]}</span><small>${c ? `${c}/${t} âyet` : `${t} âyet`}</small><em style="--p:${Math.round(c / t * 100)}%"></em></a>` }).join('')}</div></div>`;
  const q = $('#kq'); q.oninput = () => { const v = q.value.trim().toLocaleLowerCase('tr'); V.querySelectorAll('.kk-sl a').forEach(a => a.classList.toggle('hide', !!v && !a.dataset.n.includes(v))) };
}

/* ---------------- okuma ---------------- */
function kelimeHtml(w, s, a, i){
  const ok = ST.ok === 'i' ? w[2] : w[1];
  return `<button class="kk-w" data-a="${a}" data-w="${i}"><span class="kk-ar" lang="ar">${E(w[0])}</span>${ST.ok !== '0' ? `<span class="kk-ok">${E(ok)}</span>` : ''}${ST.an ? `<span class="kk-an">${E(w[3]) || '—'}</span>` : ''}</button>`;
}
function ayetHtml(s, A, n, ml){
  const done = !!PR().d[s + ':' + n];
  return `<article class="kk-ay ${done ? 'done' : ''}" id="kka${n}" data-a="${n}">
   <header><span class="kk-no">${s}:${n}</span><span class="sp"></span>
    <a class="kk-ib kk-ir" href="#/kk/irab/${s}/${n}" aria-label="İ‘râb çizelgesi" title="İ‘râb çizelgesi">إ</a>
    <button class="kk-ib" data-ses="${n}" aria-label="Âyeti dinle">▶</button>
    <button class="kk-cal ${done ? 'on' : ''}" data-cal="${n}">${done ? '✓ Çalışıldı' : 'Çalıştım'}</button></header>
   <div class="kk-ws">${A.w.map((w, i) => kelimeHtml(w, s, n, i)).join('')}<span class="kk-num" lang="ar">${toAr(n)}</span></div>
   ${ST.bitis ? `<p class="kk-bit"><span>Okunuşu:</span> ${E(ST.ok === 'i' ? A.b[1] : A.b[0])}</p>` : ''}
   ${ST.mealAc && ml ? `<p class="kk-meal">${E(ml)}</p>` : ''}
  </article>`;
}
async function oku(s, focus){
  s = Math.min(114, Math.max(1, s));
  V.innerHTML = barK(`${s}. ${S_TR[s - 1]}`, '/kk/liste') + `<div class="wrap"><p class="lead">Yükleniyor…</p></div>`;
  let d, m = null;
  try{ d = await sure(s) }catch(e){ V.querySelector('.lead').textContent = 'Sûre yüklenemedi; internet bağlantınızı kontrol edin.'; return }
  if(ST.mealAc) try{ m = await meal(ST.meal, s) }catch(e){}
  lemmas().catch(() => {});
  const ml = n => m && m.a && m.a[n - 1] ? m.a[n - 1].t : '';
  const c = sureSay(s), t = S_CNT[s - 1];
  V.innerHTML = barK(`${s}. ${S_TR[s - 1]}`, '/kk/liste') + `<div class="wrap kk kk-boy${ST.boy} ${ST.sina ? 'kk-g' + ST.sina : ''}">
   <div class="kk-tb">
    <span class="seg" role="group" aria-label="Okunuş">${[['k', 'Kolay'], ['i', 'İlmî'], ['0', 'Okunuş yok']].map(x => `<button data-ok="${x[0]}" aria-pressed="${ST.ok === x[0]}">${x[1]}</button>`).join('')}</span>
    <button class="pill ${ST.an ? 'on' : ''}" data-t="an">Anlam</button>
    <button class="pill ${ST.sina ? 'on' : ''}" data-t="sina">Sına${ST.sina ? ': ' + SINA.find(x => x[0] === ST.sina)[1].split(' ')[0] : ''}</button>
    <button class="pill" data-t="ayar" aria-label="Ayarlar">⚙︎</button>
   </div>
   <div class="qsh"><div lang="ar">سُورَةُ ${S_AR[s - 1]}</div>${s !== 1 && s !== 9 ? '<div class="qb" lang="ar">بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ</div>' : ''}
    <div class="kk-sb"><span>${c}/${t} âyet çalışıldı</span><button class="btn sm" data-t="dinle">▶ Sûreyi dinle</button><a class="btn sm" href="#/kk/test/sure-${s}">Bu sûreden alıştırma</a></div></div>
   ${d.a.map((A, i) => ayetHtml(s, A, i + 1, ml(i + 1))).join('')}
   <div class="qnav">${s > 1 ? `<a class="btn" href="#/kk/s/${s - 1}">‹ ${S_TR[s - 2]}</a>` : '<span></span>'}${s < 114 ? `<a class="btn" href="#/kk/s/${s + 1}">${S_TR[s]} ›</a>` : ''}</div>
   <p class="taslak">Okunuş: Tanzil Türkçe transliterasyonundan kelimelere ayrıldı. Kelime anlamı otomatiktir; mânâ için meale bakın. Kelime verisi: Quranic Arabic Corpus (GNU GPL). Ses: Mişârî Râşid el-Afâsî (everyayah.com), kelime sesi: Quran.com.</p>
  </div>`;
  const W = V.querySelector('.kk');
  W.querySelectorAll('[data-ok]').forEach(b => b.onclick = () => { ST.ok = b.dataset.ok; save(); oku(s, ilkGorunen()) });
  W.querySelector('[data-t=an]').onclick = () => { ST.an = ST.an ? 0 : 1; save(); oku(s, ilkGorunen()) };
  W.querySelector('[data-t=sina]').onclick = () => { const i = SINA.findIndex(x => x[0] === ST.sina); ST.sina = SINA[(i + 1) % SINA.length][0]; save(); toast('Sına: ' + SINA.find(x => x[0] === ST.sina)[1] + (ST.sina ? ' — görmek için dokunun' : '')); oku(s, ilkGorunen()) };
  W.querySelector('[data-t=ayar]').onclick = () => ayarlar(s);
  W.querySelector('[data-t=dinle]').onclick = () => SIRA ? KK.dur() : sureyiDinle(s, ilkGorunen() || 1);
  W.addEventListener('click', e => {
    const w = e.target.closest('.kk-w');
    if(w){ const a = +w.dataset.a, i = +w.dataset.w;
      if(ST.sina && !w.classList.contains('acik')){ w.classList.add('acik'); return }
      ST.son = { s, a }; save(); kelimeKart(s, a, i, d); return }
    const sb = e.target.closest('[data-ses]'); if(sb){ const a = +sb.dataset.ses; SIRA = null; isaretSes(); sesCal(ayetSes(s, a)); ST.son = { s, a }; save(); return }
    const cb = e.target.closest('[data-cal]');
    if(cb){ const a = +cb.dataset.cal, on = !PR().d[s + ':' + a]; isaretle(s, a, on); ST.son = { s, a: on && a < t ? a + 1 : a }; save();
      cb.classList.toggle('on', on); cb.textContent = on ? '✓ Çalışıldı' : 'Çalıştım'; cb.closest('.kk-ay').classList.toggle('done', on);
      W.querySelector('.kk-sb span').textContent = `${sureSay(s)}/${t} âyet çalışıldı`;
      const g = PR().g[today()] || 0; if(on && g === ST.hedef) toast('Bugünün hedefi tamam! Bârekallâh.');
      if(on && a < t){ const nx = document.getElementById('kka' + (a + 1)); if(nx) nx.scrollIntoView({ block: 'start', behavior: 'smooth' }) } }
  });
  if(focus){ const e = document.getElementById('kka' + focus); if(e) setTimeout(() => e.scrollIntoView({ block: 'start' }), 30) }
  if(!ST.son || ST.son.s !== s){ ST.son = { s, a: focus || 1 }; save() }
}
function ilkGorunen(){ const xs = [...document.querySelectorAll('.kk-ay')]; const y = innerHeight * 0.25; for(const x of xs){ const r = x.getBoundingClientRect(); if(r.bottom > y) return +x.dataset.a } return 1 }
function ayarlar(s){
  sheet(`<h3 class="kk-h3">Okuma ayarları</h3>
   <div class="kk-ayr">
    <label><input type="checkbox" id="ky-m" ${ST.mealAc ? 'checked' : ''}> Âyet mealini göster</label>
    <label>Meal: <select id="ky-ml">${MEALLER.map(x => `<option value="${x[0]}" ${x[0] === ST.meal ? 'selected' : ''}>${x[1]}</option>`).join('')}</select></label>
    <label><input type="checkbox" id="ky-b" ${ST.bitis ? 'checked' : ''}> Âyetin bitişik okunuşunu göster</label>
    <label>Yazı boyu: <span class="seg">${[1, 2, 3].map(n => `<button data-boy="${n}" aria-pressed="${ST.boy === n}">${['Küçük', 'Orta', 'Büyük'][n - 1]}</button>`).join('')}</span></label>
   </div>
   <p class="knote"><b>Kolay okunuş</b> Diyanet usûlüdür (â, î, û uzatmaları; ’ ayn harfi). <b>İlmî</b> okunuşta kalın harfler noktalı yazılır: ḥ (ح), ṣ (ص), ḍ (ض), ṭ (ط), ż (ظ), ḳ (ق), ḫ (خ), ẕ (ذ), ŝ (ث), ʿ (ع), ʾ (ء).</p>
   <p style="text-align:center"><button class="btn pri" id="ky-ok">Uygula</button></p>`);
  let boy = ST.boy; document.querySelectorAll('[data-boy]').forEach(b => b.onclick = () => { boy = +b.dataset.boy; document.querySelectorAll('[data-boy]').forEach(x => x.setAttribute('aria-pressed', x === b)) });
  $('#ky-ok').onclick = () => { ST.mealAc = $('#ky-m').checked ? 1 : 0; ST.meal = $('#ky-ml').value; ST.bitis = $('#ky-b').checked ? 1 : 0; ST.boy = boy; save(); $('#sh').classList.add('hide'); oku(s, ilkGorunen()) };
}
async function kelimeKart(s, a, i, d){
  const A = d.a[a - 1], w = A.w[i]; if(!w) return;
  let L = null; try{ await lemmas(); L = w[4] >= 0 ? LEM[w[4]] : null }catch(e){}
  const id = w[4], var_ = id >= 0 && KS.has(id);
  sheet(`<div class="kk-kart">
    <div class="kk-kn"><button class="kwx" data-k="-1" ${i === 0 && a === 1 ? 'disabled' : ''} aria-label="Önceki kelime">‹</button><span>${S_TR[s - 1]} ${s}:${a} · ${i + 1}. kelime</span><button class="kwx" data-k="1" aria-label="Sonraki kelime">›</button></div>
    <div class="kww" lang="ar">${E(w[0])}</div>
    <table class="kwt">
     <tr><th>Okunuşu</th><td><b>${E(w[1])}</b></td></tr>
     <tr><th>İlmî okunuş</th><td>${E(w[2])}</td></tr>
     <tr><th>Bu âyetteki anlamı</th><td>${E(w[3]) || '—'} <span class="tah">otomatik</span></td></tr>
     ${L ? `<tr><th>Sözlük şekli</th><td><span class="kar" lang="ar">${E(L[0])}</span> — ${E(L[1])}</td></tr>
     ${L[2] ? `<tr><th>Kökü</th><td><span class="kar" lang="ar">${E([...L[2]].join(' '))}</span></td></tr>` : ''}
     <tr><th>Kur’an’da</th><td>${L[3]} kez geçer</td></tr>` : ''}
    </table>
    <div class="kwf">
     <button class="pill" data-k="ses">🔊 Kelimeyi dinle</button>
     ${id >= 0 ? `<button class="pill ${var_ ? 'on' : ''}" data-k="def">${var_ ? '✓ Defterimde' : '+ Deftere ekle'}</button>` : ''}
     <button class="pill" data-k="irab">Sarf ve nahvi ›</button>
     <a class="pill" href="#/kk/irab/${s}/${a}">İ‘râb çizelgesi ›</a>
     ${id >= 0 ? `<a class="pill" href="#/kk/sozluk/l/${id}">Sözlükte bütün geçtiği yerler ›</a>` : ''}
     ${L && L[5] && L[5] !== `${s}:${a}:${i + 1}` ? `<button class="pill" data-k="ilk">İlk geçtiği yer (${L[5].split(':').slice(0, 2).join(':')}) ›</button>` : ''}
     <a class="pill" target="_blank" rel="noopener" href="${typeof bugLink === 'function' ? bugLink('kelime kelime ' + s + ':' + a + ':' + (i + 1), w[0] + ' — ' + w[1] + ' — ' + w[3]) : '#'}">Hata bildir</a>
    </div></div>`);
  const sh = $('#sh .shb');
  sh.querySelectorAll('[data-k]').forEach(b => b.onclick = () => {
    const k = b.dataset.k;
    if(k === '-1' || k === '1'){ let ni = i + +k, na = a; if(ni < 0){ na = a - 1; if(na < 1) return; ni = d.a[na - 1].w.length - 1 } else if(ni >= A.w.length){ na = a + 1; if(na > d.a.length) return; ni = 0 } kelimeKart(s, na, ni, d); return }
    if(k === 'ses') sesCal(kelimeSes(s, a, i + 1));
    if(k === 'def'){ if(KS.has(id)){ KS.del(id); b.textContent = '+ Deftere ekle'; b.classList.remove('on') } else { KS.add(id); b.textContent = '✓ Defterimde'; b.classList.add('on'); toast('Deftere eklendi; tekrar takvimine girdi.') } }
    if(k === 'irab'){ $('#sh').classList.add('hide'); go(`/kuran/${s}/${a}/${i}`) }
    if(k === 'ilk'){ const [x, y] = L[5].split(':'); $('#sh').classList.add('hide'); go(`/kk/s/${x}/${y}`) }
  });
}

/* ---------------- sık kelimeler ---------------- */
const DERS = 20;
async function sikListe(){
  V.innerHTML = barK('Sık kelimeler', '/kk') + `<div class="wrap"><p class="lead">Yükleniyor…</p></div>`;
  try{ await lemmas() }catch(e){ V.querySelector('.lead').textContent = 'Kelime listesi yüklenemedi.'; return }
  const o = KS.all(); let kum = 0;
  const N = Math.ceil(LEM.length / DERS), rows = [];
  for(let n = 1; n <= N; n++){
    const L = LEM.slice((n - 1) * DERS, n * DERS); kum += L.reduce((t, x) => t + x[3], 0);
    const bil = L.filter((x, j) => o[(n - 1) * DERS + j]).length;
    rows.push(`<a href="#/kk/sik/${n}" class="${bil === L.length ? 'tam' : ''}"><i>${n}</i><b lang="ar">${L.slice(0, 4).map(x => E(x[0])).join(' · ')}</b><small>${n * DERS > LEM.length ? LEM.length : n * DERS}. kelimeye kadar · metnin %${(kum / TOPLAM * 100).toFixed(1)}’i${bil ? ` · ${bil}/${L.length} defterde` : ''}</small></a>`);
  }
  V.innerHTML = barK('Sık kelimeler', '/kk') + `<div class="wrap">
   <p class="lead">Kelimeler Kur’an’daki geçiş sayısına göre sıralandı. Her ders 20 kelime. Sağdaki yüzde, o derse kadar öğrendiğiniz kelimelerin Kur’an metninin ne kadarını oluşturduğunu gösterir.</p>
   <div class="kk-dl">${rows.join('')}</div></div>`;
}
async function sikDers(n){
  V.innerHTML = barK(`Ders ${n}`, '/kk/sik') + `<div class="wrap"><p class="lead">Yükleniyor…</p></div>`;
  try{ await lemmas() }catch(e){ V.querySelector('.lead').textContent = 'Kelime listesi yüklenemedi.'; return }
  const b = (n - 1) * DERS, L = LEM.slice(b, b + DERS);
  if(!L.length) return sikListe();
  const ciz = () => {
    const o = KS.all();
    V.innerHTML = barK(`Ders ${n}`, '/kk/sik') + `<div class="wrap">
     <div class="kk-bb" style="margin:6px 0 12px"><button class="btn pri" id="kd-hep">Hepsini deftere ekle</button><a class="btn" href="#/kk/test/sik-${n}">Bu dersin testi ›</a></div>
     <div class="kk-lm">${L.map((x, j) => { const id = b + j; return `<div class="kk-li ${o[id] ? 'on' : ''}">
       <span class="kk-lar" lang="ar">${E(x[0])}</span>
       <span class="kk-lt"><b>${E(x[1]) || '—'}</b><small>${x[2] ? `kök <span lang="ar">${E([...x[2]].join(' '))}</span> · ` : ''}${x[3]} kez${x[5] ? ` · <a href="#/kk/s/${x[5].split(':')[0]}/${x[5].split(':')[1]}">ilk: ${x[5].split(':').slice(0, 2).join(':')}</a>` : ''}</small></span>
       <button class="pill ${o[id] ? 'on' : ''}" data-id="${id}">${o[id] ? '✓' : '+'}</button></div>` }).join('')}</div>
     <div class="qnav">${n > 1 ? `<a class="btn" href="#/kk/sik/${n - 1}">‹ Ders ${n - 1}</a>` : '<span></span>'}${b + DERS < LEM.length ? `<a class="btn" href="#/kk/sik/${n + 1}">Ders ${n + 1} ›</a>` : ''}</div></div>`;
    V.querySelectorAll('[data-id]').forEach(x => x.onclick = () => { const id = +x.dataset.id; KS.has(id) ? KS.del(id) : KS.add(id); ciz() });
    $('#kd-hep').onclick = () => { L.forEach((x, j) => KS.add(b + j)); toast(L.length + ' kelime deftere eklendi.'); ciz() };
  };
  ciz();
}

/* ---------------- alıştırma ---------------- */
async function havuz(scope){
  await lemmas();
  if(scope && scope.startsWith('sik-')){ const n = +scope.slice(4), b = (n - 1) * DERS; return { ad: `Ders ${n}`, geri: '/kk/sik/' + n, q: LEM.slice(b, b + DERS).map((x, j) => ({ ar: x[0], ok: '', an: x[1], id: b + j })) } }
  if(scope === 'defter'){ return { ad: 'Kelime defteri', geri: '/kk/defter', q: Object.keys(KS.all()).map(id => LEM[id] && ({ ar: LEM[id][0], ok: '', an: LEM[id][1], id: +id })).filter(Boolean) } }
  let sures = [];
  if(scope && scope.startsWith('sure-')) sures = [+scope.slice(5)];
  else { const p = PR(); sures = [...new Set(Object.keys(p.d).map(k => +k.split(':')[0]))]; if(!sures.length) sures = [1] }
  const q = [], seen = new Set(), p = PR();
  for(const s of sures.slice(0, 12)){
    const d = await sure(s);
    d.a.forEach((A, i) => { if(scope === 'calisilan' && !p.d[s + ':' + (i + 1)] && sures.length > 1) return;
      A.w.forEach(w => { if(!w[3] || seen.has(w[3] + w[0])) return; seen.add(w[3] + w[0]); q.push({ ar: w[0], ok: w[1], an: w[3], id: w[4] }) }) });
  }
  const ad = scope && scope.startsWith('sure-') ? S_TR[sures[0] - 1] + ' sûresi' : 'Çalıştığım âyetler';
  return { ad, geri: scope && scope.startsWith('sure-') ? '/kk/s/' + sures[0] : '/kk', q };
}
async function test(scope){
  V.innerHTML = barK('Alıştırma', '/kk') + `<div class="wrap"><p class="lead">Hazırlanıyor…</p></div>`;
  let H; try{ H = await havuz(scope) }catch(e){ V.querySelector('.lead').textContent = 'Alıştırma hazırlanamadı; internet bağlantınızı kontrol edin.'; return }
  if(H.q.length < 4){ V.innerHTML = barK('Alıştırma', H.geri) + `<div class="wrap"><div class="empty"><p><b>Henüz yeterli kelime yok.</b></p><p class="lead">Önce birkaç âyet çalışın ya da deftere kelime ekleyin.</p><a class="btn pri" href="#/kk/liste">Sûrelere git</a></div></div>`; return }
  const sorular = shuffle(H.q).slice(0, 10); let i = 0, dogru = 0; const yanlis = [];
  const tum = [...new Set(H.q.map(x => x.an))];
  const yedek = LEM ? LEM.slice(0, 400).map(x => x[1]).filter(Boolean) : [];
  const ciz = () => {
    if(i >= sorular.length){
      V.innerHTML = barK('Alıştırma', H.geri) + `<div class="wrap" style="text-align:center"><div class="score">${dogru}/${sorular.length}</div><p class="lead">${H.ad}</p>
       ${yanlis.length ? `<div class="kk-yl"><p><b>Tekrar edilecekler</b> (deftere eklendi):</p>${yanlis.map(x => `<p><span lang="ar" class="kar">${E(x.ar)}</span> — ${E(x.an)}</p>`).join('')}</div>` : '<p class="okbox">Hepsi doğru. Bârekallâh!</p>'}
       <p><button class="btn pri big" id="kt-y">Yeniden</button> <a class="btn big" href="#${H.geri}">Geri dön</a></p></div>`;
      $('#kt-y').onclick = () => test(scope); return }
    const x = sorular[i], ters = i % 3 === 2;
    const yanlislar = shuffle([...tum, ...yedek].filter(a => a !== x.an)).filter((a, j, s) => s.indexOf(a) === j).slice(0, 3);
    let sec;
    if(ters){ const digerleri = shuffle(H.q.filter(y => y.an !== x.an)).slice(0, 3).map(y => y.ar); sec = shuffle([x.ar, ...digerleri]) }
    else sec = shuffle([x.an, ...yanlislar]);
    V.innerHTML = barK('Alıştırma', H.geri) + `<div class="wrap"><div class="prog"><i style="width:${i / sorular.length * 100}%"></i></div>
     <div class="q"><div class="qn">${i + 1} / ${sorular.length} · ${ters ? 'Bu anlamın Arapçası hangisi?' : 'Bu kelimenin anlamı nedir?'}</div>
     ${ters ? `<div class="qs" style="font-size:22px;margin:14px 0">${E(x.an)}</div>` : `<div class="qw" lang="ar">${E(x.ar)}</div>${x.ok ? `<div class="qs"><small>${E(x.ok)}</small></div>` : ''}`}
     <div class="opts ${ters ? 'g6' : ''}">${sec.map(o => `<button data-o="${E(o)}">${ters ? `<span class="ar2" lang="ar">${E(o)}</span>` : E(o)}</button>`).join('')}</div>
     <div class="qa"></div></div></div>`;
    V.querySelectorAll('[data-o]').forEach(b => b.onclick = () => {
      const dog = ters ? x.ar : x.an, ok = b.dataset.o === dog;
      V.querySelectorAll('[data-o]').forEach(y => { y.disabled = true; if(y.dataset.o === dog) y.classList.add('ok') });
      if(!ok){ b.classList.add('bad'); yanlis.push(x); if(x.id >= 0){ KS.add(x.id); KS.grade(x.id, false) } } else { dogru++; if(x.id >= 0 && KS.has(x.id)) KS.grade(x.id, true) }
      $('.qa').innerHTML = `<p class="${ok ? 'okt' : 'badt'}">${ok ? 'Doğru.' : 'Doğrusu: ' + (ters ? `<span lang="ar" class="kar">${E(x.ar)}</span>` : E(x.an))}</p><button class="btn pri" id="kt-n">Sonraki ›</button>`;
      $('#kt-n').onclick = () => { i++; ciz() };
    });
  };
  ciz();
}

/* ---------------- tekrar (kartlar) ---------------- */
async function tekrar(){
  V.innerHTML = barK('Kelime tekrarı', '/kk') + `<div class="wrap"><p class="lead">Yükleniyor…</p></div>`;
  try{ await lemmas() }catch(e){ V.querySelector('.lead').textContent = 'Kelime listesi yüklenemedi.'; return }
  const ids = shuffle(KS.due()).slice(0, 30); let i = 0, bil = 0;
  const ciz = () => {
    if(i >= ids.length){
      V.innerHTML = barK('Kelime tekrarı', '/kk') + `<div class="wrap"><div class="empty">${ids.length ? `<div class="score">${bil}/${ids.length}</div><p class="lead">Bugünün tekrarı bitti. Bilemediğiniz kelimeler yarın yeniden gelecek.</p>` : `<p><b>Bugün tekrar edilecek kelime yok.</b></p><p class="lead">Okurken zor kelimeleri “Deftere ekle” ile ekleyin ya da Sık kelimeler yolundan bir ders seçin.</p>`}
       <p><a class="btn pri" href="#/kk">Kelime Kelime ana sayfa</a> <a class="btn" href="#/kk/sik">Sık kelimeler</a></p></div></div>`; return }
    const x = LEM[ids[i]];
    V.innerHTML = barK('Kelime tekrarı', '/kk') + `<div class="wrap"><div class="prog"><i style="width:${i / ids.length * 100}%"></i></div>
     <div class="kart" id="kt-k"><div class="kw1" lang="ar">${E(x[0])}</div><div class="kh">Anlamını söyleyin, sonra dokunun</div></div>
     <div class="kk-bb kq hide" id="kt-b"><button class="btn" data-g="0">Bilemedim</button><button class="btn pri" data-g="1">Bildim</button></div></div>`;
    $('#kt-k').onclick = () => { $('#kt-k').innerHTML = `<div class="kw1" lang="ar">${E(x[0])}</div><div class="kw2">${E(x[1])}<small>${x[2] ? 'kök ' + [...x[2]].join(' ') + ' · ' : ''}Kur’an’da ${x[3]} kez</small></div>`; $('#kt-b').classList.remove('hide') };
    V.querySelectorAll('[data-g]').forEach(b => b.onclick = () => { const ok = b.dataset.g === '1'; if(ok) bil++; KS.grade(ids[i], ok); i++; ciz() });
  };
  ciz();
}
async function defter(){
  V.innerHTML = barK('Kelime defterim', '/kk') + `<div class="wrap"><p class="lead">Yükleniyor…</p></div>`;
  try{ await lemmas() }catch(e){ V.querySelector('.lead').textContent = 'Kelime listesi yüklenemedi.'; return }
  const o = KS.all(), t = today(), ids = Object.keys(o).sort((a, b) => o[a].due - o[b].due);
  V.innerHTML = barK('Kelime defterim', '/kk') + `<div class="wrap">
   <div class="kk-bb" style="margin:6px 0 12px"><a class="btn pri" href="#/kk/tekrar">Bugünün tekrarı (${KS.due().length})</a><a class="btn" href="#/kk/test/defter">Defterden test</a></div>
   ${ids.length ? `<div class="kk-lm">${ids.map(id => { const x = LEM[id], r = o[id]; if(!x) return ''; const g = r.due - t;
     return `<div class="kk-li"><span class="kk-lar" lang="ar">${E(x[0])}</span><span class="kk-lt"><b>${E(x[1])}</b><small>${g <= 0 ? 'bugün tekrar' : g + ' gün sonra'} · ${r.ok} doğru, ${r.bad} yanlış</small></span><button class="pill" data-del="${id}" aria-label="Defterden çıkar">✕</button></div>` }).join('')}</div>`
   : '<div class="empty"><p><b>Defteriniz boş.</b></p><p class="lead">Okurken bir kelimeye dokunup “Deftere ekle”yi seçin.</p></div>'}</div>`;
  V.querySelectorAll('[data-del]').forEach(b => b.onclick = () => { KS.del(b.dataset.del); defter() });
}
})();
