/* el-Mihrâb · Medrese › Kur'an Külliyatı
   Quranic Arabic Corpus'un bölümlerinin Türkçe karşılığı:
   - Kur'an Sözlüğü (kök → kelime → bütün geçtiği âyetler)       #/kk/sozluk
   - Biçim araması (fiil kalıbı, zaman, çatı, şahıs, i'râb…)      #/kk/ara
   - İ'râb çizelgesi (âyetin kelimelerini bağlayan grafik)        #/kk/irab/{s}/{a}
   - Kavramlar ve tarih (peygamberler, kavimler, yerler, olaylar)  #/kk/kavram
   Veri: data/morph (QAC v0.4, GNU GPL), data/kk/lemma.json, data/kk/dizin.json, data/kk/kavram.json.
   İ'râb çizelgesi kurallarla OTOMATİK kurulur (taslak); QAC sitesindeki elle yapılmış çizelgenin kopyası değildir. */
(function(){
'use strict';
const KL = window.KL = {};
const E = s => esc(s);
const getJ = u => fetch(u).then(r => { if(!r.ok) throw new Error(r.status); return r.json() });
let DZ = null, DZP = null, PRE = null, KV = null, KVP = null, AG = null;
const agac = () => AG || (AG = getJ('data/kk/agac.json').catch(e => { AG = null; return {} }));
const dizin = () => DZP || (DZP = getJ('data/kk/dizin.json').then(d => { DZ = d; PRE = []; let n = 0; d.wc.forEach((s, i) => { PRE.push(s.map(c => { const x = n; n += c; return x })) }); return d }).catch(e => { DZP = null; throw e }));
const kavramlar = () => KVP || (KVP = getJ('data/kk/kavram.json').then(d => (KV = d)).catch(e => { KVP = null; throw e }));
const morphC = {};
const morph = s => morphC[s] || (morphC[s] = getJ(`data/morph/${s}.json`).catch(e => { delete morphC[s]; throw e }));
function ref(n){ /* doğrusal kelime no → [s, a, w] (1 tabanlı) */
  let lo = 0, hi = 113;
  while(lo < hi){ const m = (lo + hi + 1) >> 1; if(PRE[m][0] <= n) lo = m; else hi = m - 1 }
  const P = PRE[lo]; let a = 0; while(a + 1 < P.length && P[a + 1] <= n) a++;
  return [lo + 1, a + 1, n - P[a] + 1];
}
const LEMS = () => KK.lemmas();
const toAr = n => String(n).replace(/\d/g, c => '٠١٢٣٤٥٦٧٨٩'[c]);

const coz = x => (window.mihrabCoz || decodeURIComponent)(x);
KL.route = (p1, p2, p3, p4) => {
  if(p1 === 'sozluk') return p2 === 'k' ? kok(coz(p3 || '')) : p2 === 'l' ? lemmaSayfa(+p3, +p4 || 1) : sozluk(p2 ? coz(p2) : '');
  if(p1 === 'ara') return ara(+p2 || 1);
  if(p1 === 'kavram') return p2 ? kavram(p2) : kavramListe();
  if(p1 === 'irab') return cizelge(+p2 || 1, +p3 || 1);
};

/* ---------------- konkordans satırı ---------------- */
async function satirlar(nler){
  const out = [];
  for(const n of nler){
    const [s, a, w] = ref(n), d = await KK.sure(s), A = d.a[a - 1]; if(!A) continue;
    const i = w - 1, bas = Math.max(0, i - 4), son = Math.min(A.w.length, i + 5);
    const ar = A.w.slice(bas, son).map((x, j) => bas + j === i ? `<mark>${E(x[0])}</mark>` : E(x[0])).join(' ');
    out.push(`<a class="kl-sat" href="#/kk/s/${s}/${a}"><span class="kl-ref">${S_TR[s - 1]} ${s}:${a}</span><span class="kl-ar" lang="ar">${bas ? '… ' : ''}${ar}${son < A.w.length ? ' …' : ''}</span><span class="kl-tr"><b>${E(A.w[i][1])}</b> — ${E(A.w[i][3])}</span></a>`);
  }
  return out.join('');
}

/* ---------------- Kur'an Sözlüğü ---------------- */
const HARF = 'ا ب ت ث ج ح خ د ذ ر ز س ش ص ض ط ظ ع غ ف ق ك ل م ن ه و ي'.split(' ');
const nh = c => 'أإآء'.includes(c) ? 'ا' : c;
const yalin = s => String(s || '').replace(/[ً-ٰٟۖ-ۭـ]/g, '').replace(/[أإآٱ]/g, 'ا').replace(/ى/g, 'ي').replace(/ة/g, 'ه');
const trk = s => String(s || '').toLocaleLowerCase('tr').replace(/[âà]/g, 'a').replace(/[îì]/g, 'i').replace(/[ûù]/g, 'u');
async function sozluk(q){
  V.innerHTML = bar('Kur’an Sözlüğü', '/kk') + '<div class="wrap"><p class="lead">Yükleniyor…</p></div>';
  let L; try{ L = await LEMS() }catch(e){ V.querySelector('.lead').textContent = 'Sözlük yüklenemedi; internet bağlantınızı kontrol edin.'; return }
  const kokler = {}; L.forEach((x, i) => { const k = x[2] || ''; if(!k) return; (kokler[k] = kokler[k] || { n: 0, l: [] }); kokler[k].n += x[3]; kokler[k].l.push(i) });
  const harf = q && q.length === 1 && HARF.includes(q) ? q : '';
  V.innerHTML = bar('Kur’an Sözlüğü', '/kk') + `<div class="wrap kl">
   <p class="lead">Kur’an’daki ${Object.keys(kokler).length.toLocaleString('tr')} kök ve ${L.length.toLocaleString('tr')} kelime (sözlük şekli). Bir köke ya da kelimeye dokunun; bütün geçtiği âyetler, şekilleri ve anlamları açılır.</p>
   <input class="srch" id="kl-q" placeholder="Arapça kök/kelime ya da Türkçe anlam yazın (ör. رحم, kalp, sabır)" value="${harf ? '' : E(q)}">
   <div class="kl-harf">${HARF.map(h => `<a href="#/kk/sozluk/${encodeURIComponent(h)}" class="${h === harf ? 'on' : ''}" lang="ar">${h}</a>`).join('')}<a href="#/kk/sozluk/${encodeURIComponent('#')}" class="${q === '#' ? 'on' : ''}">Köksüz</a></div>
   <div id="kl-s"></div></div>`;
  const kutu = $('#kl-s');
  const goster = v => {
    v = v.trim();
    if(v === '#'){ const ks = L.map((x, i) => [x, i]).filter(([x]) => !x[2]).sort((a, b) => b[0][3] - a[0][3]);
      kutu.innerHTML = `<p class="knote">Kökü olmayan kelimeler: harfler, zamirler, işaret ve ilgi isimleri, yabancı özel isimler.</p>` + lemListe(ks); return }
    if(!v){ const h = harf || 'ا'; const ks = Object.keys(kokler).filter(k => nh(k[0]) === h).sort((a, b) => kokler[b].n - kokler[a].n);
      kutu.innerHTML = `<h2 class="md-h">${h} harfiyle başlayan kökler (${ks.length})</h2><div class="kl-kl">${ks.map(k => kokKart(k, kokler[k], L)).join('')}</div>`; return }
    const ar = /[؀-ۿ]/.test(v), y = yalin(v), t = trk(v);
    let ks = [], ls = [];
    if(ar){ ks = Object.keys(kokler).filter(k => yalin(k).startsWith(y.replace(/\s/g, ''))).slice(0, 40); ls = L.map((x, i) => [x, i]).filter(([x]) => yalin(x[0]).includes(y)).slice(0, 60) }
    else ls = L.map((x, i) => [x, i]).filter(([x]) => trk(x[1]).split(/[,;()\s]+/).some(p => p.startsWith(t)) || trk(x[1]).includes(t) && t.length > 3).sort((a, b) => b[0][3] - a[0][3]).slice(0, 80);
    kutu.innerHTML = (ks.length ? `<h2 class="md-h">Kökler</h2><div class="kl-kl">${ks.map(k => kokKart(k, kokler[k], L)).join('')}</div>` : '') +
      (ls.length ? `<h2 class="md-h">Kelimeler</h2>${lemListe(ls)}` : '') + (!ks.length && !ls.length ? '<p class="lead">Sonuç bulunamadı.</p>' : '');
  };
  let tm; $('#kl-q').oninput = e => { clearTimeout(tm); tm = setTimeout(() => goster(e.target.value), 200) };
  goster(harf ? '' : q);
}
function kokKart(k, o, L){ return `<a class="kl-k" href="#/kk/sozluk/k/${encodeURIComponent(k)}"><b lang="ar">${[...k].join(' ')}</b><small>${E(L[o.l[0]][1].split(/[,;]/)[0])}${o.l.length > 1 ? ` +${o.l.length - 1}` : ''}</small><i>${o.n}</i></a>` }
const TUR = { V: 'fiil', N: 'isim', PN: 'özel isim', P: 'harf', PRON: 'zamir / ism-i mevsûl / işaret' };
function lemListe(ls){ return `<div class="kk-lm">${ls.map(([x, i]) => `<a class="kk-li" href="#/kk/sozluk/l/${i}"><span class="kk-lar" lang="ar">${E(x[0])}</span><span class="kk-lt"><b>${E(x[1]) || '—'}</b><small>${TUR[x[4]] || ''}${x[2] ? ` · kök <span lang="ar">${E([...x[2]].join(' '))}</span>` : ''} · ${x[3]} kez</small></span></a>`).join('')}</div>` }
async function kok(k){
  V.innerHTML = bar('Kök', '/kk/sozluk') + '<div class="wrap"><p class="lead">Yükleniyor…</p></div>';
  const L = await LEMS(); const ls = L.map((x, i) => [x, i]).filter(([x]) => x[2] === k).sort((a, b) => b[0][3] - a[0][3]);
  const top = ls.reduce((t, [x]) => t + x[3], 0);
  const fiil = ls.filter(([x]) => x[4] === 'V'), isim = ls.filter(([x]) => x[4] !== 'V');
  V.innerHTML = bar('Kök: ' + [...k].join(' '), '/kk/sozluk/' + encodeURIComponent(nh(k[0]))) + `<div class="wrap kl">
   <div class="kl-bas"><div class="hero-ar" lang="ar">${[...k].join(' ')}</div><p>Bu kökten ${ls.length} kelime, Kur’an’da toplam ${top} kez.</p></div>
   ${fiil.length ? `<h2 class="md-h">Fiiller (${fiil.length})</h2>${lemListe(fiil)}` : ''}
   ${isim.length ? `<h2 class="md-h">İsimler (${isim.length})</h2>${lemListe(isim)}` : ''}
   <p style="text-align:center;margin-top:16px"><a class="btn" href="#/kk/ara?k=${encodeURIComponent(k)}" onclick="KL.kokAra('${E(k)}');return false">Bu kökü biçim aramasında aç ›</a></p></div>`;
}
KL.kokAra = k => { const q = LS.get('medrese.klAra', {}); LS.set('medrese.klAra', { kok: k }); go('/kk/ara'); };
async function lemmaSayfa(id, sayfa){
  V.innerHTML = bar('Kelime', '/kk/sozluk') + '<div class="wrap"><p class="lead">Yükleniyor…</p></div>';
  let L; try{ L = await LEMS(); await dizin() }catch(e){ V.querySelector('.lead').textContent = 'Yüklenemedi; internet bağlantınızı kontrol edin.'; return }
  const x = L[id]; if(!x) return sozluk('');
  const occ = DZ.lem[id] || [], PER = 25, son = Math.ceil(occ.length / PER) || 1; sayfa = Math.min(Math.max(1, sayfa), son);
  /* şekiller: ilk 300 geçişten (hız için) */
  const sek = {};
  for(const n of occ.slice(0, 400)){ const [s, a, w] = ref(n), d = await KK.sure(s), W = d.a[a - 1].w[w - 1]; const k = yalin(W[0]); (sek[k] = sek[k] || { ar: W[0], ok: W[1], an: W[3], n: 0 }).n++ }
  const sekL = Object.values(sek).sort((a, b) => b.n - a.n).slice(0, 24);
  const sureDag = {}; occ.forEach(n => { const s = ref(n)[0]; sureDag[s] = (sureDag[s] || 0) + 1 });
  const enCok = Object.entries(sureDag).sort((a, b) => b[1] - a[1]).slice(0, 6);
  V.innerHTML = bar(x[0], x[2] ? '/kk/sozluk/k/' + encodeURIComponent(x[2]) : '/kk/sozluk') + `<div class="wrap kl">
   <div class="kl-bas"><div class="hero-ar" lang="ar">${E(x[0])}</div><p><b>${E(x[1]) || '—'}</b></p>
    <p class="knote">${TUR[x[4]] || ''}${x[2] ? ` · kök <a href="#/kk/sozluk/k/${encodeURIComponent(x[2])}" lang="ar" class="kar">${E([...x[2]].join(' '))}</a>` : ''} · Kur’an’da <b>${occ.length}</b> kez · ${Object.keys(sureDag).length} sûrede</p>
    <div class="kk-bb" style="justify-content:center"><button class="btn sm ${KK.defterde(id) ? 'on' : ''}" id="kl-def">${KK.defterde(id) ? '✓ Defterimde' : '+ Deftere ekle'}</button></div></div>
   ${sekL.length > 1 ? `<h2 class="md-h">Kur’an’daki şekilleri</h2><div class="kl-sek">${sekL.map(o => `<span><b lang="ar">${E(o.ar)}</b><small>${E(o.ok)} · ${E(o.an)} · ${o.n}</small></span>`).join('')}</div>` : ''}
   ${enCok.length > 1 ? `<p class="knote">En çok geçtiği sûreler: ${enCok.map(([s, n]) => `<a href="#/kk/s/${s}">${S_TR[s - 1]}</a> (${n})`).join(', ')}</p>` : ''}
   <h2 class="md-h">Geçtiği âyetler (${occ.length})</h2>
   <div id="kl-kon"><p class="lead">Yükleniyor…</p></div>
   ${son > 1 ? `<div class="qnav">${sayfa > 1 ? `<a class="btn" href="#/kk/sozluk/l/${id}/${sayfa - 1}">‹ Önceki</a>` : '<span></span>'}<span class="knote">${sayfa} / ${son}</span>${sayfa < son ? `<a class="btn" href="#/kk/sozluk/l/${id}/${sayfa + 1}">Sonraki ›</a>` : '<span></span>'}</div>` : ''}
  </div>`;
  $('#kl-def').onclick = e => { KK.defterAc(id); lemmaSayfa(id, sayfa) };
  $('#kl-kon').innerHTML = await satirlar(occ.slice((sayfa - 1) * PER, sayfa * PER));
}

/* ---------------- Biçim araması ---------------- */
const SEC = {
  pos: ['Tür', [['', 'Hepsi'], ['V', 'Fiil'], ['N', 'İsim'], ['A', 'Sıfat'], ['Q', 'Özel isim'], ['R', 'Zamir / mevsûl / işaret'], ['P', 'Harf']]],
  vf: ['Fiil kalıbı (bâb)', [['', 'Hepsi'], ['1', 'I · sülâsî mücerred (فَعَلَ)'], ['2', 'II · tef‘îl (فَعَّلَ)'], ['3', 'III · mufâale (فَاعَلَ)'], ['4', 'IV · if‘âl (أَفْعَلَ)'], ['5', 'V · tefa‘‘ul (تَفَعَّلَ)'], ['6', 'VI · tefâ‘ul (تَفَاعَلَ)'], ['7', 'VII · infi‘âl (اِنْفَعَلَ)'], ['8', 'VIII · ifti‘âl (اِفْتَعَلَ)'], ['9', 'IX · if‘ilâl (اِفْعَلَّ)'], ['a', 'X · istif‘âl (اِسْتَفْعَلَ)']]],
  t: ['Zaman / isim türü', [['', 'Hepsi'], ['p', 'Mâzî'], ['i', 'Muzâri‘'], ['m', 'Emir'], ['f', 'İsm-i fâil'], ['e', 'İsm-i mef‘ûl'], ['v', 'Masdar']]],
  voice: ['Çatı', [['', 'Hepsi'], ['a', 'Ma‘lûm'], ['s', 'Meçhûl']]],
  md: ['İ‘râb / kip', [['', 'Hepsi'], ['n', 'Muzâri‘ merfû‘'], ['s', 'Muzâri‘ mansûb'], ['j', 'Muzâri‘ meczûm'], ['N', 'İsim merfû‘'], ['A', 'İsim mansûb'], ['G', 'İsim mecrûr']]],
  per: ['Şahıs', [['', 'Hepsi'], ['3', '3. şahıs (gâib)'], ['2', '2. şahıs (muhâtab)'], ['1', '1. şahıs (mütekellim)']]],
  num: ['Sayı', [['', 'Hepsi'], ['S', 'Müfred'], ['D', 'Tesniye'], ['P', 'Cem‘']]],
  gen: ['Cins', [['', 'Hepsi'], ['M', 'Müzekker'], ['F', 'Müennes']]],
  st: ['Belirlilik', [['', 'Hepsi'], ['d', 'Mârife (el- takılı)'], ['n', 'Nekre (tenvinli)']]]
};
async function ara(sayfa){
  const Q = Object.assign({ pos: '', vf: '', t: '', voice: '', md: '', per: '', num: '', gen: '', st: '', kok: '', s1: 1, s2: 114 }, LS.get('medrese.klAra', {}));
  V.innerHTML = bar('Biçim araması', '/kk') + `<div class="wrap kl">
   <p class="lead">Kur’an’daki kelimeleri dil bilgisi özelliklerine göre bulun: meselâ “meçhûl mâzî fiiller”, “X. bâbdan muzâri‘ler”, “mecrûr ism-i fâiller”.</p>
   <div class="kl-form">${Object.entries(SEC).map(([k, [ad, op]]) => `<label><span>${ad}</span><select data-k="${k}">${op.map(o => `<option value="${o[0]}" ${Q[k] === o[0] ? 'selected' : ''}>${o[1]}</option>`).join('')}</select></label>`).join('')}
    <label><span>Kök (isteğe bağlı)</span><input data-k="kok" lang="ar" dir="rtl" placeholder="ör. كتب" value="${E(Q.kok)}"></label>
    <label><span>Sûreler</span><span class="kl-iki"><input data-k="s1" type="number" min="1" max="114" value="${Q.s1}"> – <input data-k="s2" type="number" min="1" max="114" value="${Q.s2}"></span></label></div>
   <div class="kk-bb" style="margin:10px 0"><button class="btn pri" id="kl-ara">Ara</button><button class="btn" id="kl-sil">Temizle</button></div>
   <div id="kl-son"></div></div>`;
  const oku = () => { const o = {}; V.querySelectorAll('[data-k]').forEach(x => o[x.dataset.k] = x.type === 'number' ? +x.value || 1 : x.value.trim()); return o };
  $('#kl-ara').onclick = () => { LS.set('medrese.klAra', oku()); ara(1) };
  $('#kl-sil').onclick = () => { LS.set('medrese.klAra', {}); ara(1) };
  if(!Object.keys(LS.get('medrese.klAra', {})).length){ $('#kl-son').innerHTML = '<p class="knote">Özellikleri seçip “Ara”ya basın.</p>'; return }
  $('#kl-son').innerHTML = '<p class="lead">Aranıyor…</p>';
  let L; try{ L = await LEMS(); await dizin() }catch(e){ $('#kl-son').innerHTML = '<p class="lead">Arama verisi yüklenemedi.</p>'; return }
  let izin = null;
  if(Q.kok){ const k = yalin(Q.kok).replace(/\s/g, ''); izin = new Set(); L.forEach((x, i) => { if(x[2] && yalin(x[2]) === k) (DZ.lem[i] || []).forEach(n => izin.add(n)) }) }
  const F = DZ.f, PNG = DZ.png, bas = PRE[Math.max(1, Q.s1) - 1][0], sonS = Math.min(114, Q.s2), bit = sonS >= 114 ? F.length / 7 : PRE[sonS][0];
  const out = [];
  for(let n = bas; n < bit; n++){
    const c = F.substr(n * 7, 7);
    if(Q.pos && c[0] !== Q.pos) continue;
    if(Q.vf && c[1] !== Q.vf) continue;
    if(Q.t && c[2] !== Q.t) continue;
    if(Q.voice && c[3] !== Q.voice) continue;
    if(Q.md && c[4] !== Q.md) continue;
    if(Q.st && c[6] !== Q.st) continue;
    if(Q.per || Q.num || Q.gen){ const p = c[5] === '-' ? '' : PNG[c.charCodeAt(5) - 97];
      if(Q.per && p[0] !== Q.per) continue;
      if(Q.num && !(p.endsWith(Q.num) || (Q.num === 'S' && /^[123]?[MF]?S$/.test(p)))) continue;
      if(Q.gen && !p.includes(Q.gen)) continue }
    if(izin && !izin.has(n)) continue;
    out.push(n);
  }
  const PER = 30, son = Math.ceil(out.length / PER) || 1; sayfa = Math.min(sayfa, son);
  const sure = {}; out.forEach(n => { const s = ref(n)[0]; sure[s] = (sure[s] || 0) + 1 });
  $('#kl-son').innerHTML = `<h2 class="md-h">${out.length.toLocaleString('tr')} sonuç · ${Object.keys(sure).length} sûrede</h2>
   ${out.length ? '<div id="kl-sr"><p class="lead">Yükleniyor…</p></div>' : '<p class="lead">Bu özelliklerde kelime bulunamadı.</p>'}
   ${son > 1 ? `<div class="qnav">${sayfa > 1 ? `<a class="btn" href="#/kk/ara/${sayfa - 1}">‹ Önceki</a>` : '<span></span>'}<span class="knote">${sayfa} / ${son}</span>${sayfa < son ? `<a class="btn" href="#/kk/ara/${sayfa + 1}">Sonraki ›</a>` : '<span></span>'}</div>` : ''}`;
  if(out.length) $('#kl-sr').innerHTML = await satirlar(out.slice((sayfa - 1) * PER, sayfa * PER));
  if(sayfa > 1) $('#kl-son').scrollIntoView({ block: 'start' });
}

/* ---------------- İ'râb çizelgesi ---------------- */
const REL = {
  mecrur: ['mecrûr', 'مجرور', '#2f6f8f'], taalluk: ['müteallik', 'متعلّق', '#7a5c2e'], fail: ['fâil', 'فاعل', '#1e7a4c'], naib: ['nâib-i fâil', 'نائب فاعل', '#1e7a4c'],
  mefbih: ['mef‘ûlün bih', 'مفعول به', '#a3261e'], mutlak: ['mef‘ûl-i mutlak', 'مفعول مطلق', '#a3261e'], hal: ['hâl', 'حال', '#8a4b8f'], muzaf: ['muzâfun ileyh', 'مضاف إليه', '#5a6b2e'],
  sifat: ['sıfat', 'صفة', '#b0852f'], atf: ['ma‘tûf', 'معطوف', '#6b6b6b'], ismInne: ['ism-i inne', 'اسم إنّ', '#0e5a43'], haberInne: ['haber-i inne', 'خبر إنّ', '#0e5a43'],
  ismKane: ['ism-i kâne', 'اسم كان', '#0e5a43'], haberKane: ['haber-i kâne', 'خبر كان', '#0e5a43'], haber: ['haber', 'خبر', '#0e5a43'], nefy: ['nefy', 'نفي', '#555'],
  sart: ['şart edatı', 'شرط', '#555'], munada: ['münâdâ', 'منادى', '#8a4b2a'], sila: ['sıla', 'صلة', '#3b4a7a'], istikbal: ['istikbâl', 'استقبال', '#555'], nasb: ['nâsıb', 'ناصب', '#555'],
  bedel: ['bedel', 'بدل', '#b0852f'], ismLa: ['ism-i lâ', 'اسم لا النافية للجنس', '#0e5a43'], mustesna: ['müstesnâ', 'مستثنى', '#8a4b2a'], tekid: ['tekîd', 'توكيد', '#555'], cevap: ['şartın cevabı', 'جواب شرط', '#555']
};
const ROL = { mubteda: ['mübtedâ', 'مبتدأ'], atf: ['harf-i atf', 'حرف عطف'], istinaf: ['isti’nâfiyye', 'استئنافية'], hal: ['hâliyye', 'حالية'], istifham: ['istifhâm', 'استفهام'], tekid: ['lâm-ı tekîd', 'لام التوكيد'], talil: ['lâm-ı ta‘lîl', 'لام التعليل'], emr: ['lâm-ı emr', 'لام الأمر'], sebep: ['fâ-i sebebiyye', 'فاء السببية'], cevap: ['fâ-i cevâbiyye', 'رابطة لجواب الشرط'], det: ['', ''], kasem: ['harf-i kasem', 'حرف قسم'], hasr: ['hasr edatı', 'أداة حصر'], tenbih: ['tenbîh', 'تنبيه'], gizli: ['gizli zamir', 'ضمير مستتر'] };
function sf(seg){ const f = {}; seg[2].split('|').forEach(p => { if(!p) return; const i = p.indexOf(':'); if(i > 0) f[p.slice(0, i)] = p.slice(i + 1); else f[p] = true }); return f }
const PERS = /^[123][MF]?[SDP]$/;
const per = f => Object.keys(f).find(k => PERS.test(k)) || '';
function grafik(ayah){
  const nodes = [], edges = [], words = [];
  ayah.forEach((w, wi) => {
    const W = { i: wi, pre: [], stem: null, suf: [] };
    w.forEach((seg, si) => {
      const f = sf(seg), node = { id: nodes.length, w: wi, s: si, t: seg[0], pos: seg[1], f, rol: null };
      if(f.DET){ node.hide = true }
      nodes.push(node);
      if(f.PREF) W.pre.push(node); else if(!W.stem && !f.SUFF) W.stem = node; else W.suf.push(node);
    });
    if(!W.stem) W.stem = W.pre.pop() || W.suf[0];
    words.push(W);
  });
  const E2 = (a, b, r) => { if(a && b && a !== b) edges.push({ a: a.id, b: b.id, r }) };
  let hasr = null, laNoun = null, lastVerb = null, lastNoun = null, pendPrep = [], openPrep = null, inne = null, inneIsm = false, neg = null, sart = null, nasib = null, expSubj = null, mubteda = null, rel = null, vocP = null, lastDem = null, kane = false;
  const ekle = (p) => { if(lastVerb) E2(p, lastVerb, 'taalluk'); else pendPrep.push(p) };
  words.forEach((W, wi) => {
    const st = W.stem, f = st.f, isV = st.pos === 'V', isN = st.pos === 'N';
    let conj = false;
    W.pre.forEach(p => {
      const L = p.f.LEM;
      if(p.f.DET) return;
      if((L === 'و' || L === 'ف') && p.f.CONJ){ conj = true; p.rol = 'atf' }
      else if((L === 'و' || L === 'ف') && (p.f.REM || p.f.SUP)){ p.rol = 'istinaf'; expSubj = null; mubteda = null; inne = null; kane = false }
      else if(L === 'و' && p.f.CIRC){ p.rol = 'hal' }
      else if(L === 'ف' && p.f.CAUS){ p.rol = 'sebep' }
      else if(L === 'ف' && p.f.RSLT){ p.rol = 'cevap'; if(sart) sart.cev = true }
      else if(p.f.P){ if(L === 'و' || L === 'ت'){ p.rol = 'kasem' } E2(st, p, 'mecrur'); ekle(p) }
      else if(p.f.EMPH){ p.rol = 'tekid' }
      else if(p.f.PRP){ p.rol = 'talil' }
      else if(p.f.IMPV){ p.rol = 'emr' }
      else if(p.f.FUT){ E2(p, st, 'istikbal') }
      else if(p.f.INTG || p.f.EQ){ p.rol = 'istifham' }
      else if(p.f.VOC){ vocP = p }
      else if(p.f.ATT){ p.rol = 'tenbih' }
    });
    if(st.pos === 'P'){
      if(st.f.P){ const pr = W.suf.find(x => x.f.PRON); if(pr) E2(pr, st, 'mecrur'); else openPrep = st; ekle(st) }
      else if(st.f.ACC){ inne = st; inneIsm = false; const pr = W.suf.find(x => x.f.PRON); if(pr){ E2(pr, st, 'ismInne'); inneIsm = true } }
      else if(st.f.NEG || st.f.PRO){ neg = st; laNoun = st.f.LEM === 'لا' ? st : null }
      else if(st.f.COND){ sart = st }
      else if(st.f.SUB){ nasib = st }
      else if(st.f.CONJ){ st.rol = 'atf'; W.nextConj = true }
      else if(st.f.RES || st.f.EXP){ st.rol = 'hasr'; hasr = st }
      else if(st.f.CERT){ st.rol = 'tekid' }
      if(st.f.CONJ) words[wi].conjFlag = true;
      return;
    }
    if(wi > 0 && words[wi - 1].conjFlag) conj = true;
    if(isV){
      if(neg){ E2(neg, st, 'nefy'); neg = null }
      if(sart){ if(!sart.v){ E2(sart, st, 'sart'); sart.v = st } else if(!sart.cv){ sart.cv = st } }
      if(nasib){ E2(nasib, st, 'nasb'); nasib = null }
      if(rel){ E2(st, rel, 'sila'); rel = null }
      const p = per(f), pas = !!f.PASS;
      const subj = W.suf.find(x => x.f.PRON && per(x.f) === p);
      W.suf.forEach(x => { if(!x.f.PRON) return; if(x === subj) E2(x, st, pas ? 'naib' : (f.FAM ? 'ismKane' : 'fail')); else E2(x, st, 'mefbih') });
      if(conj && lastVerb) E2(st, lastVerb, 'atf');
      pendPrep.forEach(pp => E2(pp, st, 'taalluk')); pendPrep = [];
      lastVerb = st; kane = !!f.FAM; mubteda = null; hasr = null; laNoun = null;
      expSubj = !subj && p.startsWith('3') ? { v: st, pas, kane } : null;
      if(!subj && !p.startsWith('3')) st.gizli = true;
      lastNoun = null; return;
    }
    /* isim */
    const c = f.NOM ? 'N' : f.ACC ? 'A' : f.GEN ? 'G' : '';
    const det = W.pre.some(x => x.f.DET), indef = !!f.INDEF;
    let baglandi = false;
    if(vocP){ E2(st, vocP, 'munada'); vocP = null; baglandi = true }
    else if(laNoun && c === 'A' && !W.pre.length){ E2(st, laNoun, 'ismLa'); neg = null; laNoun = null; baglandi = true }
    else if(hasr && !W.pre.some(x => x.f.P)){ E2(st, hasr, 'mustesna'); hasr = null; baglandi = true }
    else if(W.pre.some(x => x.f.P)) baglandi = true;
    else if(openPrep){ E2(st, openPrep, 'mecrur'); openPrep = null; baglandi = true }
    else if(lastDem && det && wi > 0 && words[wi - 1].stem === lastDem){ E2(st, lastDem, 'bedel'); baglandi = true }
    else if(f.ADJ && lastNoun){ E2(st, lastNoun, 'sifat'); baglandi = true }
    else if(f.REL && lastNoun && lastNoun.det){ E2(st, lastNoun, 'sifat'); baglandi = true }
    else if(c === 'G' && lastNoun && lastNoun.head && !conj){ E2(st, lastNoun, 'muzaf'); baglandi = true }
    else if(conj && lastNoun && (lastNoun.c === c || !c)){ E2(st, lastNoun, 'atf'); baglandi = true }
    else if(inne && !inneIsm && (c === 'A' || f.PRON || f.DEM || f.REL)){ E2(st, inne, 'ismInne'); inneIsm = true; baglandi = true }
    else if(inne && inneIsm && (c === 'N' || !c)){ E2(st, inne, 'haberInne'); inne = null; baglandi = true }
    else if(expSubj && (c === 'N' || f.PRON && !c)){ E2(st, expSubj.v, expSubj.pas ? 'naib' : expSubj.kane ? 'ismKane' : 'fail'); expSubj = null; baglandi = true }
    else if(c === 'A' && lastVerb){
      const vr = lastVerb.f.ROOT && lastVerb.f.ROOT === f.ROOT && f.VN;
      E2(st, lastVerb, kane ? 'haberKane' : vr ? 'mutlak' : (indef && f.ACT_PCPL ? 'hal' : 'mefbih')); baglandi = true }
    else if(c === 'N' || (!c && (f.PRON || f.DEM))){
      if(!mubteda){ mubteda = st; st.rol = 'mubteda' } else { E2(st, mubteda, 'haber'); mubteda = null }
      baglandi = true }
    if(f.REL) rel = st;
    lastDem = f.DEM ? st : null;
    W.suf.forEach(x => { if(x.f.PRON) E2(x, st, 'muzaf') });
    if(f.PRON || f.DEM) { }
    st.c = c; st.det = det; st.head = !det && !indef && !W.suf.some(x => x.f.PRON) && !f.ADJ && !f.PN;
    laNoun = null; if(!isN || st.pos !== 'N') {}
    if(!(f.ADJ && lastNoun)) lastNoun = st;
  });
  pendPrep.forEach(p => p.rol = p.rol || 'mahzuf');
  if(sart && sart.v && sart.cv) E2(sart.cv, sart.v, 'cevap');
  return { nodes, edges, words };
}
const ROL2 = Object.assign({}, ROL, { mahzuf: ['müteallik mahzûf', 'متعلّق بمحذوف'] });
function svgCiz(ayah, G, kel){
  /* kelime genişliği: harf sayısına göre */
  const ws = ayah.map(w => Math.max(64, w.map(s => s[0]).join('').replace(/[ً-ٰٟۖ-ۭ]/g, '').length * 15 + 22));
  const top = ws.reduce((a, b) => a + b, 0) + 90;
  const X = []; let x = top - 45; ws.forEach(w => { X.push(x - w); x -= w });
  const nodeX = {};
  G.words.forEach((W, i) => { const vis = [...W.pre, W.stem, ...W.suf].filter(n => n && !n.hide); const w = ws[i];
    vis.slice().forEach((n, j) => { nodeX[n.id] = X[i] + w - (j + 0.5) * (w / vis.length) }) });
  const yN = 86;
  let maxH = 0;
  const arcs = G.edges.map((e, ei) => { const xa = nodeX[e.a], xb = nodeX[e.b]; if(xa == null || xb == null) return ''; const d = Math.abs(xa - xb), h = Math.min(300, 40 + d * 0.38 + (ei % 3) * 14); maxH = Math.max(maxH, h);
    const R = REL[e.r] || ['', '', '#555'], mx = (xa + xb) / 2, y = yN + 8;
    return `<path d="M${xa} ${y} C ${xa} ${y + h}, ${xb} ${y + h}, ${xb} ${y + 6}" fill="none" stroke="${R[2]}" stroke-width="1.6"/><path d="M${xb - 4} ${y + 12} L${xb} ${y + 4} L${xb + 4} ${y + 12}" fill="${R[2]}"/>
     <text x="${mx}" y="${y + h * 0.75 + 4}" text-anchor="middle" class="kl-gl" fill="${R[2]}">${R[0]}</text><text x="${mx}" y="${y + h * 0.75 + 18}" text-anchor="middle" class="kl-gla" fill="${R[2]}">${R[1]}</text>` }).join('');
  const H = yN + 34 + maxH;
  const kelimeler = ayah.map((w, i) => { const cx = X[i] + ws[i] / 2; const k = kel && kel[i];
    return `<text x="${cx}" y="34" text-anchor="middle" class="kl-gw">${E(w.map(s => s[0]).join(''))}</text>${k ? `<text x="${cx}" y="54" text-anchor="middle" class="kl-gt">${E(k[1])}</text>` : ''}` }).join('');
  const noktalar = G.nodes.filter(n => !n.hide && nodeX[n.id] != null).map(n => { const rol = n.rol && ROL2[n.rol];
    return `<circle cx="${nodeX[n.id]}" cy="${yN}" r="5" class="kl-gn ${n.pos}"/><text x="${nodeX[n.id]}" y="${yN - 10}" text-anchor="middle" class="kl-gs">${E(n.t)}</text>${rol && rol[0] ? `<text x="${nodeX[n.id]}" y="${yN + 24}" text-anchor="middle" class="kl-gr">${rol[0]}</text>` : ''}${n.gizli ? `<text x="${nodeX[n.id]}" y="${yN + 24}" text-anchor="middle" class="kl-gr">+ gizli fâil</text>` : ''}` }).join('');
  return `<svg class="kl-svg" width="${top}" height="${H}" viewBox="0 0 ${top} ${H}" role="img" aria-label="İ‘râb çizelgesi">${kelimeler}${noktalar}${arcs}</svg>`;
}
async function cizelge(s, a){
  s = Math.min(114, Math.max(1, s)); a = Math.min(S_CNT[s - 1], Math.max(1, a));
  V.innerHTML = bar(`İ‘râb çizelgesi · ${s}:${a}`, '/kk/s/' + s + '/' + a) + '<div class="wrap"><p class="lead">Yükleniyor…</p></div>';
  let m, d; try{ [m, d] = await Promise.all([morph(s), KK.sure(s)]) }catch(e){ V.querySelector('.lead').textContent = 'Yüklenemedi; internet bağlantınızı kontrol edin.'; return }
  const ay = m.a[a - 1], G = grafik(ay), kel = d.a[a - 1].w;
  const nd = G.nodes, ad = n => `<span lang="ar" class="kar">${E(n.t)}</span>`;
  const sat = G.edges.map(e => { const R = REL[e.r]; return `<tr><td>${ad(nd[e.a])}</td><td><b style="color:${R[2]}">${R[0]}</b> <span lang="ar" class="kar">${R[1]}</span></td><td>${ad(nd[e.b])}</td></tr>` }).join('');
  const roller = nd.filter(n => !n.hide && (n.rol && ROL2[n.rol] && ROL2[n.rol][0] || n.gizli)).map(n => `<li>${ad(n)}: ${n.gizli ? 'fâili gizli zamir (müstetir)' : ROL2[n.rol][0] + ' <span lang="ar" class="kar">' + ROL2[n.rol][1] + '</span>'}</li>`).join('');
  const prev = a > 1 ? [s, a - 1] : s > 1 ? [s - 1, S_CNT[s - 2]] : null, next = a < S_CNT[s - 1] ? [s, a + 1] : s < 114 ? [s + 1, 1] : null;
  const ag = (await agac())[s + ':' + a];
  const qac = ag ? Array.from({ length: ag[1] }, (_, i) => `<div class="kl-qac"><img loading="lazy" src="https://corpus.quran.com/graphimage?id=${ag[0] + i}" alt="${S_TR[s - 1]} ${s}:${a} i‘râb çizelgesi${ag[1] > 1 ? ' — bölüm ' + (i + 1) : ''}" onerror="this.closest('.kl-qac').innerHTML='<p class=knote style=padding:10px>Çizelge resmi açılamadı (internet gerekli).</p>'"></div>`).join('') : '';
  const otomatik = `<div class="kl-gk"><div class="kl-gsc">${svgCiz(ay, G, kel)}</div></div>
   <p class="knote" style="text-align:center">Çizelge sağdan sola okunur; ok, kelimeden bağlı olduğu kelimeye gider. Yana kaydırabilirsiniz.</p>
   <h2 class="md-h">İlişkiler</h2>
   <table class="kwt kl-tab"><thead><tr><th>Kelime</th><th>Görevi</th><th>Bağlı olduğu</th></tr></thead><tbody>${sat || '<tr><td colspan="3">Bu âyette bağ kurulamadı.</td></tr>'}</tbody></table>
   ${roller ? `<h2 class="md-h">Ayrıca</h2><ul class="kl-rol">${roller}</ul>` : ''}`;
  V.innerHTML = bar(`İ‘râb çizelgesi · ${s}:${a}`, '/kk/s/' + s + '/' + a) + `<div class="wrap kl">
   <div class="qsh"><div lang="ar">سُورَةُ ${S_AR[s - 1]} · ${toAr(a)}</div><small class="knote">${S_TR[s - 1]} ${s}:${a}</small></div>
   <p class="kl-ayet" lang="ar">${kel.map(w => E(w[0])).join(' ')}</p>
   ${ag ? `<p class="knote" style="text-align:center"><b>Quranic Arabic Corpus</b> çizelgesi: dil bilimcilerin elle hazırlayıp kontrol ettiği i‘râb ağacı${ag[1] > 1 ? ` (${ag[1]} bölüm)` : ''}. Sağdan sola okunur; yana kaydırabilirsiniz.</p>${qac}
     <details class="ck"><summary>Çizelgedeki kısaltmalar ve terimler (Türkçe)</summary><div class="dn kl-lej">${LEJ.map(x => `<p><b>${x[0]}</b> <span lang="ar">${x[1]}</span> — ${x[2]}</p>`).join('')}</div></details>
     <details class="ck"><summary>Kelimelerin Türkçe görev tablosu (otomatik)</summary><div class="dn">${otomatik}</div></details>`
   : `<p class="knote" style="text-align:center">Corpus’un elle hazırlanmış çizelgeleri yalnızca 1–8. ve 59–114. sûreleri kapsar. Bu âyet için kurallarla kurulmuş <b>otomatik (taslak)</b> çizelge gösteriliyor.</p>${otomatik}`}
   <div class="qnav">${prev ? `<a class="btn" href="#/kk/irab/${prev[0]}/${prev[1]}">‹ ${prev[0]}:${prev[1]}</a>` : '<span></span>'}<a class="btn" href="#/kuran/${s}/${a}">Kelime kelime i‘râb ›</a>${next ? `<a class="btn" href="#/kk/irab/${next[0]}/${next[1]}">${next[0]}:${next[1]} ›</a>` : ''}</div>
   ${ag ? '' : `<details class="ck"><summary>Çizelgedeki terimler</summary><div class="dn">${Object.values(REL).map(r => `<p><b style="color:${r[2]}">${r[0]}</b> <span lang="ar" class="kar">${r[1]}</span></p>`).join('')}</div></details>`}
   <p class="taslak">${ag ? 'Çizelge resmi: Quranic Arabic Corpus (corpus.quran.com), Kais Dukes ve Leeds Üniversitesi; GNU GPL lisansıyla. Resim internetten yüklenir.' : 'Bu çizelge Quranic Arabic Corpus morfoloji verisinden <b>kurallarla otomatik</b> kurulmuştur (taslak).'} Hata görürseniz <a target="_blank" rel="noopener" href="${typeof bugLink === 'function' ? bugLink('irab cizelgesi ' + s + ':' + a, '') : '#'}">bildirin</a>.</p></div>`;
  const sc = V.querySelector('.kl-gsc'); if(sc) sc.scrollLeft = sc.scrollWidth;
}
KL.grafik = grafik;
const LEJ = [['N','اسم','isim'],['PN','علم','özel isim'],['ADJ','صفة','sıfat'],['V','فعل','fiil'],['P','حرف جر','harf-i cer'],['PRON','ضمير','zamir'],['DEM','اسم إشارة','ism-i işaret'],['REL','اسم موصول','ism-i mevsûl'],['T','ظرف زمان','zarf-ı zaman'],['LOC','ظرف مكان','zarf-ı mekân'],['CONJ','حرف عطف','atıf harfi'],['REM','حرف استئنافية','isti’nâf harfi'],['CIRC','حرف حال','hâl vâvı'],['SUB','حرف مصدري','masdariyye harfi'],['ACC','حرف نصب','nasb harfi (inne ve kardeşleri)'],['NEG','حرف نفي','olumsuzluk harfi'],['PRO','حرف نهي','nehiy harfi'],['COND','حرف شرط','şart edatı'],['INTG','حرف استفهام','soru edatı'],['EXP','أداة استثناء','istisnâ edatı'],['RES','أداة حصر','hasr edatı'],['VOC','حرف نداء','nidâ harfi'],['EMPH','لام التوكيد','tekîd lâmı'],['FUT','حرف استقبال','gelecek zaman harfi'],['INL','حروف مقطعة','hurûf-ı mukattaa'],['NS','جملة اسمية','isim cümlesi'],['VS','جملة فعلية','fiil cümlesi'],['PP','شبه جملة','câr-mecrûr (şibh-i cümle)'],['(*)','محذوف / مستتر','hazfedilmiş ya da gizli öğe'],['','فاعل','fâil'],['','نائب فاعل','nâib-i fâil'],['','مفعول به','mef‘ûlün bih'],['','مفعول مطلق','mef‘ûl-i mutlak'],['','مفعول لأجله','mef‘ûlün leh'],['','مضاف إليه','muzâfun ileyh'],['','مجرور','mecrûr'],['','متعلق','müteallik'],['','مبتدأ','mübtedâ'],['','خبر','haber'],['','اسم «إن» / خبر «إن»','inne’nin ismi / haberi'],['','اسم «كان» / خبر «كان»','kâne’nin ismi / haberi'],['','حال','hâl'],['','تمييز','temyîz'],['','بدل','bedel'],['','معطوف','ma‘tûf'],['','صلة','sıla'],['','منادى','münâdâ'],['','مستثنى','müstesnâ'],['','جواب شرط','şartın cevabı'],['','توكيد','tekîd']];

/* ---------------- Kavramlar ve tarih ---------------- */
async function kavramListe(){
  V.innerHTML = bar('Kavramlar ve tarih', '/kk') + '<div class="wrap"><p class="lead">Yükleniyor…</p></div>';
  let K; try{ K = await kavramlar() }catch(e){ V.querySelector('.lead').textContent = 'Yüklenemedi; internet bağlantınızı kontrol edin.'; return }
  V.innerHTML = bar('Kavramlar ve tarih', '/kk') + `<div class="wrap kl">
   <p class="lead">Kur’an’da adı geçen peygamberler, kavimler, yerler, olaylar, melekler ve âhiret kavramları: kısa tarihçeleri ve geçtikleri âyetler.</p>
   <input class="srch" id="kv-q" placeholder="Ara: Mûsâ, Semûd, Bedir, cennet…">
   ${K.kat.map(k => `<section class="kv-kat" data-kat><h2 class="md-h">${E(k.ad)}</h2><div class="kv-l">${K.k.filter(x => x.kat === k.id).map(x => `<a class="kv-c" href="#/kk/kavram/${x.id}" data-n="${E(trk(x.ad + ' ' + (x.diger || '')))}"><b>${E(x.ad)}</b><span lang="ar">${E(x.ar)}</span><small>${E(x.kisa)}</small></a>`).join('')}</div></section>`).join('')}</div>`;
  $('#kv-q').oninput = e => { const v = trk(e.target.value.trim()); V.querySelectorAll('.kv-c').forEach(a => a.classList.toggle('hide', !!v && !a.dataset.n.includes(v))); V.querySelectorAll('[data-kat]').forEach(s => s.classList.toggle('hide', !s.querySelector('.kv-c:not(.hide)'))) };
}
async function kavram(id){
  V.innerHTML = bar('Kavram', '/kk/kavram') + '<div class="wrap"><p class="lead">Yükleniyor…</p></div>';
  let K, L; try{ [K, L] = await Promise.all([kavramlar(), LEMS(), dizin()]) }catch(e){ V.querySelector('.lead').textContent = 'Yüklenemedi.'; return }
  const x = K.k.find(y => y.id === id); if(!x) return kavramListe();
  const kat = K.kat.find(k => k.id === x.kat);
  /* geçtiği yerler: lemma geçişleri + elle verilen âyetler */
  const occ = new Set(); (x.lem || []).forEach(li => (DZ.lem[li] || []).forEach(n => occ.add(n)));
  const ayetler = new Map(); [...occ].sort((a, b) => a - b).forEach(n => { const [s, a] = ref(n); const k = s + ':' + a; if(!ayetler.has(k)) ayetler.set(k, n) });
  (x.ayet || []).forEach(r => { if(!ayetler.has(r)) ayetler.set(r, null) });
  const lst = [...ayetler.keys()].sort((p, q) => { const [a1, b1] = p.split(':').map(Number), [a2, b2] = q.split(':').map(Number); return a1 - a2 || b1 - b2 });
  const ilgili = (x.ilgili || []).map(r => K.k.find(y => y.id === r)).filter(Boolean);
  V.innerHTML = bar(x.ad, '/kk/kavram') + `<div class="wrap kl">
   <div class="kl-bas"><div class="hero-ar" lang="ar">${E(x.ar)}</div><h1 style="margin:0">${E(x.ad)}</h1><p class="knote">${E(kat ? kat.ad : '')}${occ.size ? ` · adı Kur’an’da ${occ.size} kez geçer` : ''}</p></div>
   <div class="kv-tar">${x.tarih.map(p => `<p>${E(p)}</p>`).join('')}</div>
   ${x.ana && x.ana.length ? `<h2 class="md-h">Anlatıldığı başlıca yerler</h2><div class="kv-ana">${x.ana.map(r => `<a class="pill" href="#/kk/s/${r.split(':')[0]}/${(r.split(':')[1] || '1').split('-')[0]}">${S_TR[+r.split(':')[0] - 1]} ${r}</a>`).join('')}</div>` : ''}
   ${ilgili.length ? `<h2 class="md-h">İlgili kavramlar</h2><div class="kv-ana">${ilgili.map(y => `<a class="pill" href="#/kk/kavram/${y.id}">${E(y.ad)}</a>`).join('')}</div>` : ''}
   ${(x.lem || []).length ? `<p class="knote">Sözlükte: ${(x.lem || []).map(li => L[li] ? `<a href="#/kk/sozluk/l/${li}" lang="ar" class="kar">${E(L[li][0])}</a>` : '').join(' · ')}</p>` : ''}
   ${lst.length ? `<h2 class="md-h">Geçtiği âyetler (${lst.length})</h2><div id="kv-ay"><p class="lead">Yükleniyor…</p></div>${lst.length > 40 ? '<p style="text-align:center"><button class="btn" id="kv-daha">Hepsini göster</button></p>' : ''}` : ''}
   ${x.kaynak && x.kaynak.length ? `<h2 class="md-h">Kaynaklar</h2><ul class="kl-rol kv-kay">${x.kaynak.map(r => `<li>${E(r)}</li>`).join('')}</ul>` : ''}
   <p class="taslak">Yukarıdaki tarihçe, bu kaynaklara dayanılarak el-Mihrâb için Claude (yapay zekâ) tarafından kısaca özetlenmiştir; kaynaklardan birebir alıntı değildir. TDV İslâm Ansiklopedisi maddelerine <a href="https://islamansiklopedisi.org.tr" target="_blank" rel="noopener">islamansiklopedisi.org.tr</a> adresinden ulaşabilirsiniz. Hata görürseniz <a target="_blank" rel="noopener" href="${typeof bugLink === 'function' ? bugLink('kavram ' + x.id, x.ad) : '#'}">bildirin</a>.</p></div>`;
  const ciz = async lim => {
    const kutu = $('#kv-ay'); if(!kutu) return;
    const parca = [];
    for(const r of lst.slice(0, lim)){
      const [s, a] = r.split(':').map(Number), d = await KK.sure(s), A = d.a[a - 1]; if(!A) continue; const n = ayetler.get(r);
      const wi = n != null ? ref(n)[2] - 1 : -1;
      parca.push(`<a class="kl-sat" href="#/kk/s/${s}/${a}"><span class="kl-ref">${S_TR[s - 1]} ${s}:${a}</span><span class="kl-ar" lang="ar">${A.w.slice(0, 14).map((w, i) => i === wi ? `<mark>${E(w[0])}</mark>` : E(w[0])).join(' ')}${A.w.length > 14 ? ' …' : ''}</span></a>`);
    }
    kutu.innerHTML = parca.join('');
  };
  await ciz(40);
  const db = $('#kv-daha'); if(db) db.onclick = () => { db.remove(); ciz(lst.length) };
}
})();
