/* el-Mihrâb namaz vakitleri (ortak modül: window.MV)
   - Vakitler Diyanet İşleri Başkanlığı'nın ilçe ilçe yayımladığı tablodan gelir (/api/namaz → Diyanet). Köy ve mahalleler
     bağlı oldukları ilçenin vaktini kullanır; Diyanet listesinde ilçe yoksa il merkezinin vakti kullanılır (Diyanet de böyle yapar).
   - Kayıtlar (localStorage):
       mihrab.loc        {k:'d9541', ilce, sehir, ulke, name, lat?, lng?}
       mihrab.yerler     {L:[yer, yer], s:0}   kullanıcının iki yeri (yerSec ile geçilir); etkin olan her zaman mihrab.loc'tur
       mihrab.vk.yedek   {ilçe: ham}   etkin olmayan yerin vakitleri (geçişte internet beklenmesin)
       mihrab.vk.ham     {id, t, g:{'2026-12-01':[imsak,gunes,ogle,ikindi,aksam,yatsi,hicri]}}   (Diyanet'in ham vakitleri)
       mihrab.vk.bil     {acik, Fajr:{v:1,o:[30,20,10]}, ...}  bildirim: v = vakit girince, o = kaç dakika önce (dizi)
       mihrab.pt2        {'<loc.k>|2026-12': [ {Fajr,Sunrise,Dhuhr,Asr,Maghrib,Isha,hicri,kible}, ... ]}  Diyanet vakitleri
                         (ana sayfa üst alanı ve diğer sayfalar bunu okur)
   - Bildirim planı Cache Storage'a ('mihrab-plan' / '/__vakit-plan') yazılır; sw.js oradan okur. Sunucu kuruluysa
     (/api/bildirim) uygulama kapalıyken de bildirim gelir. */
(function () {
  if (window.MV) return;
  var VK = ['Fajr', 'Sunrise', 'Dhuhr', 'Asr', 'Maghrib', 'Isha'];
  var AD = { Fajr: 'İmsak', Sunrise: 'Güneş', Dhuhr: 'Öğle', Asr: 'İkindi', Maghrib: 'Akşam', Isha: 'Yatsı' };
  var LS = {
    get: function (k, d) { try { var v = localStorage.getItem(k); return v == null ? d:(function(v,d){return d&&typeof d==='object'&&(!v||typeof v!=='object')?d:v})(JSON.parse(v),d) } catch (e) { return d } },
    set: function (k, v) { try { if (v == null) localStorage.removeItem(k); else localStorage.setItem(k, JSON.stringify(v)) } catch (e) { } }
  };
  function p2(n) { return String(n).padStart(2, '0') }
  function gunKey(d) { return d.getFullYear() + '-' + p2(d.getMonth() + 1) + '-' + p2(d.getDate()) }
  function dk(s) { var a = String(s || '').split(':'); return a.length < 2 ? NaN : +a[0] * 60 + (+a[1]) }
  function saat(m) { m = ((m % 1440) + 1440) % 1440; return p2(Math.floor(m / 60)) + ':' + p2(m % 60) }
  /* Türkçe büyük harf + aksan katlama: "Kadıköy" → "KADIKOY" */
  function nz(s) {
    return String(s || '').toLocaleUpperCase('tr').replace(/[ÇĞİÖŞÜÂÎÛ]/g, function (c) { return { 'Ç': 'C', 'Ğ': 'G', 'İ': 'I', 'Ö': 'O', 'Ş': 'S', 'Ü': 'U', 'Â': 'A', 'Î': 'I', 'Û': 'U' }[c] })
      .normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/\b(ILCESI|ILI|MERKEZ|PROVINCE|DISTRICT)\b/g, '').replace(/[^A-Z0-9]/g, '')
  }
  function tc(s) { return String(s || '').toLocaleLowerCase('tr').replace(/(^|[\s\-(\/])(\S)/g, function (a, b, c) { return b + c.toLocaleUpperCase('tr') }) }
  function adOf(o) { for (var k in o) if (/Adi$/.test(k)) return o[k]; return '' }
  function idOf(o) { for (var k in o) if (/ID$/.test(k)) return String(o[k]); return '' }

  /* ---------- Ağ ---------- */
  var KAYNAKLAR = [
    function (t, id) { return '/api/namaz/' + t + (id ? '/' + id : '') },
    function (t, id) { return 'https://ezanvakti.emushaf.net/' + t + (id ? '/' + id : '') }
  ];
  async function getir(t, id) {
    var son;
    for (var i = 0; i < KAYNAKLAR.length; i++) {
      try {
        var ac = new AbortController(), zt = setTimeout(function () { ac.abort() }, 12000);
        var r = await fetch(KAYNAKLAR[i](t, id), { cache: 'no-cache', signal: ac.signal }); clearTimeout(zt);
        if (!r.ok) throw new Error('http ' + r.status);
        var j = await r.json(); if (Array.isArray(j) && j.length) return j; throw new Error('bos');
      } catch (e) { son = e }
    }
    throw son || new Error('ag');
  }
  /* Ülke / il / ilçe listeleri (30 gün telefonda saklanır) */
  async function liste(t, id) {
    var k = 'mihrab.vk.l.' + t + (id ? '.' + id : ''), c = LS.get(k, null);
    if (c && c.L && Date.now() - c.t < 30 * 864e5) return c.L;
    try {
      var L = (await getir(t, id)).map(function (o) { return { id: idOf(o), ad: adOf(o) } }).filter(function (o) { return o.id && o.ad });
      LS.set(k, { t: Date.now(), L: L }); return L;
    } catch (e) { if (c && c.L) return c.L; throw e }
  }
  function bul(L, adaylar) {
    adaylar = adaylar.filter(Boolean).map(nz).filter(Boolean);
    for (var i = 0; i < adaylar.length; i++) { for (var j = 0; j < L.length; j++) if (nz(L[j].ad) === adaylar[i]) return L[j] }
    for (i = 0; i < adaylar.length; i++) { for (j = 0; j < L.length; j++) { var a = nz(L[j].ad); if (a.length > 3 && (adaylar[i].indexOf(a) === 0 || a.indexOf(adaylar[i]) === 0)) return L[j] } }
    return null;
  }

  /* ---------- Konum ---------- */
  /* İlk açılışta konum sorulmaz: İstanbul (Diyanet ilçe kodu 9541) ile başlar, kullanıcı isterse değiştirir. vars:1 = kullanıcının
     seçmediği varsayılan; hesapla eşitlenmez, kıble sayfası bunu konum saymaz. Seçim yapılınca (konumKaydet) kayıt yenilenir. */
  if (!LS.get('mihrab.loc', null)) LS.set('mihrab.loc', { k: 'd9541', ilce: '9541', sehir: '539', ulke: '2', name: 'İstanbul', il: 'İstanbul', ilceAd: 'İstanbul', ulkeAd: 'Türkiye', vars: 1 });
  function konum() { return LS.get('mihrab.loc', null) }
  function diyanetMi(l) { return !!(l && l.ilce) }
  /* Koordinattan yer adı: önce OpenStreetMap (Nominatim), cevap gelmezse BigDataCloud */
  async function zamanli(url, ms) { var ac = new AbortController(), zt = setTimeout(function () { ac.abort() }, ms || 9000); try { var r = await fetch(url, { signal: ac.signal }); if (!r.ok) throw new Error('http ' + r.status); return await r.json() } finally { clearTimeout(zt) } }
  async function adres(lat, lng) {
    try {
      var j = await zamanli('https://nominatim.openstreetmap.org/reverse?format=json&zoom=14&addressdetails=1&accept-language=tr&lat=' + lat + '&lon=' + lng);
      if (j && j.address && (j.address.province || j.address.state || j.address.city)) return j.address;
    } catch (e) { }
    var b = await zamanli('https://api.bigdatacloud.net/data/reverse-geocode-client?latitude=' + lat + '&longitude=' + lng + '&localityLanguage=tr');
    var ad = (b.localityInfo && b.localityInfo.administrative) || [], sev = function (n) { var x = ad.filter(function (y) { return y.adminLevel === n }).pop(); return x && x.name };
    return { country_code: (b.countryCode || '').toLowerCase(), country: b.countryName, province: sev(4) || b.principalSubdivision, state: b.principalSubdivision, county: sev(6) || b.city, town: b.city, village: sev(8) || b.locality, city: b.city };
  }
  /* Koordinattan Diyanet ilçesini bulur: yer adı → Diyanet listesinde il ve ilçe eşleme */
  async function koordinattan(lat, lng) {
    var a = await adres(lat, lng), cc = (a.country_code || '').toLowerCase();
    var ulke = { id: '2', ad: 'TÜRKİYE' };
    if (cc && cc !== 'tr') { var U = await liste('ulkeler'); ulke = bul(U, [a.country]) || null; if (!ulke) throw new Error('ulke') }
    var S = await liste('sehirler', ulke.id);
    var il = bul(S, [a.province, a.state, a.city, a.region, a.county]) || (S.length === 1 ? S[0] : null);
    if (!il) throw new Error('il');
    var I = await liste('ilceler', il.id);
    var ilce = bul(I, [a.county, a.town, a.district, a.city_district, a.municipality, a.city, a.village, a.suburb]) || bul(I, [il.ad]) || I[0];
    var yer = a.village || a.hamlet || a.suburb || a.neighbourhood || a.quarter || '';
    var osm = a.county || a.town || a.district || a.city_district || '';
    var osmIlce = osm && nz(osm) !== nz(ilce.ad) && nz(osm) !== nz(il.ad) ? tc(osm) : '';
    if (yer && (nz(yer) === nz(osm) || nz(yer) === nz(ilce.ad) || nz(yer) === nz(il.ad))) yer = '';
    return {
      osmIlce: osmIlce,
      k: 'd' + ilce.id, ilce: ilce.id, sehir: il.id, ulke: ulke.id, lat: +(+lat).toFixed(4), lng: +(+lng).toFixed(4),
      name: osmIlce ? osmIlce + ', ' + tc(il.ad) : tc(ilce.ad) === tc(il.ad) ? tc(il.ad) : tc(ilce.ad) + ', ' + tc(il.ad), il: tc(il.ad), ilceAd: tc(ilce.ad), yer: yer ? tc(yer) : '', ulkeAd: tc(ulke.ad)
    };
  }
  /* Önce hassas konum (GPS, 12 sn), olmazsa ağ konumu (son 30 dk içindeki de olur) */
  function gpsAl() {
    function dene(o) { return new Promise(function (ok, no) { navigator.geolocation.getCurrentPosition(function (p) { ok(p.coords) }, no, o) }) }
    if (!navigator.geolocation) return Promise.reject({ code: 9 });
    return dene({ enableHighAccuracy: true, timeout: 12000, maximumAge: 120000 }).catch(function (e) {
      if (e && e.code === 1) throw e;
      return dene({ enableHighAccuracy: false, timeout: 12000, maximumAge: 1800000 });
    });
  }
  function konumHata(e) {
    var c = e && e.code;
    if (c === 1) return 'Konum izni kapalı. Telefonun Ayarlar › Uygulamalar › el-Mihrâb (ya da Chrome) › İzinler › Konum bölümünden izin verin; sonra tekrar deneyin.';
    if (c === 2 || c === 3) return 'Konum bulunamadı. Telefonda Konum (GPS) açık mı? Açık alanda tekrar deneyin ya da il ve ilçenizi seçin.';
    if (c === 9) return 'Bu cihaz konum bilgisi vermiyor; il ve ilçenizi seçin.';
    return 'Konumunuz bulundu ama yer adı alınamadı (internet?). Tekrar deneyin ya da il ve ilçenizi seçin.';
  }
  async function gpsBul() { var c = await gpsAl(); return koordinattan(c.latitude, c.longitude) }
  async function gpsIle() { var l = await gpsBul(); konumKaydet(l); return l }
  /* Yerin vakitleri değişmeden önce etkin yerin vakitleri yedeğe alınır, yeni yerin yedeği varsa hemen kullanılır */
  function konumKaydet(l) {
    var eski = konum();
    if (!eski || eski.k !== l.k) {
      var H = LS.get('mihrab.vk.ham', null), Y = LS.get('mihrab.vk.yedek', {}); if (H && H.id) Y[H.id] = H;
      LS.set('mihrab.loc', l); LS.set('mihrab.vk.ham', Y[l.ilce] || null); LS.set('mihrab.pt2', {});
      yerYaz(yerler()); yedekYaz(Y); yaz();
    } else { LS.set('mihrab.loc', l); yerYaz(yerler()) }
    try { dispatchEvent(new CustomEvent('mihrab-konum', { detail: l })) } catch (e) { }
  }

  /* ---------- İki yer (ör. Tekirdağ ve İstanbul) ---------- */
  function yerler() {
    var Y = LS.get('mihrab.yerler', {}), L = (Array.isArray(Y.L) ? Y.L : []).filter(function (x) { return x && x.k }).slice(0, 2), l = konum(), s = Y.s === 1 && L.length > 1 ? 1 : 0;
    if (l) { var i = L.findIndex(function (x) { return x.k === l.k }); if (i >= 0) s = i; L[s] = l }
    return { L: L, s: s };
  }
  function yerYaz(Y) { if (Y.L.length > 1) LS.set('mihrab.yerler', Y); else LS.set('mihrab.yerler', null) }
  function yedekYaz(Y) { var l = konum(), o = {}; yerler().L.forEach(function (x) { if (x.ilce && x.k !== l.k && Y[x.ilce]) o[x.ilce] = Y[x.ilce] }); LS.set('mihrab.vk.yedek', o) }
  function tazele() { return hazirla().catch(function () { }).then(function () { return planla() }).then(digerYer).catch(function () { }) }
  function yerSec(i) { var Y = yerler(), l = Y.L[i]; if (!l || i === Y.s) return false; l = Object.assign({}, l); delete l.vars; konumKaydet(l); tazele(); return true }
  function yerVar(l, i) { return yerler().L.some(function (x, j) { return j !== i && x.k === l.k }) }
  function yerEkle(l) { var Y = yerler(); if (Y.L.length > 1 || yerVar(l, -1)) return false; Y.L.push(l); yerYaz(Y); digerYer(); return true }
  function yerDegis(i, l) { var Y = yerler(); if (yerVar(l, i)) return false; if (i === Y.s) { konumKaydet(l); tazele() } else { Y.L[i] = l; yerYaz(Y); digerYer() } return true }
  function yerSil(i) { var Y = yerler(); if (Y.L.length < 2) return; if (i === Y.s) { yerSec(1 - i); Y = yerler() } Y.L.splice(i, 1); Y.s = 0; yerYaz(Y); yedekYaz(LS.get('mihrab.vk.yedek', {})) }
  /* Etkin olmayan yerin vakitlerini de telefonda hazır tutar */
  async function digerYer() {
    var Y = yerler(), l = Y.L[1 - Y.s]; if (Y.L.length < 2 || !diyanetMi(l)) return;
    var h = hamOf(l.ilce); if (h && hamGun(h) >= 10 && Date.now() - h.t < 2 * 864e5) return;
    try { await indirYer(l); dispatchEvent(new CustomEvent('mihrab-vakit')) } catch (e) { }
  }
  /* Bir yerin sıradaki vakti: ['Öğle','12:30'] (vakitleri inmemişse null) */
  function siradaki(l) {
    var h = l && hamOf(l.ilce), n = simdi(l), m = n.getHours() * 60 + n.getMinutes(), r = h && h.g[gunKey(n)]; if (!r) return null;
    for (var i = 0; i < 6; i++) if (dk(r[i]) > m) return [AD[VK[i]], r[i]];
    var y = h.g[gunKey(new Date(n.getFullYear(), n.getMonth(), n.getDate() + 1))]; return y ? [AD.Fajr, y[0]] : null;
  }
  /* Seçili yer başka ülkedeyse geri sayım o ülkenin saatine göre yapılır. fark: telefonun saatine eklenecek dakika.
     Yalnız tek saat dilimli ülkeler; telefon zaten aynı dilimdeyse ya da saati aynıysa 0 (elle ayarlanmış saatlere dokunulmaz). */
  var DILIM = { 1: 'Asia/Nicosia', 2: 'Europe/Istanbul', 4: 'Europe/Amsterdam', 5: 'Asia/Baku', 8: 'Europe/Rome', 9: 'Europe/Sarajevo', 11: 'Europe/Brussels', 12: 'Europe/Stockholm', 13: 'Europe/Berlin', 15: 'Europe/London', 18: 'Europe/Belgrade', 21: 'Europe/Paris', 22: 'Europe/Athens', 25: 'Europe/Tirane', 26: 'Europe/Copenhagen', 28: 'Europe/Skopje', 35: 'Europe/Vienna', 36: 'Europe/Oslo', 37: 'Europe/Bucharest', 44: 'Europe/Sofia', 49: 'Europe/Zurich', 64: 'Asia/Riyadh', 93: 'Asia/Dubai', 94: 'Asia/Qatar' };
  function fark(l) {
    l = l || konum(); var z = l && DILIM[l.ulke]; if (!z) return 0;
    try {
      var T = /^(Europe\/Istanbul|Asia\/Istanbul|Turkey)$/, b = Intl.DateTimeFormat().resolvedOptions().timeZone || ''; if (b === z || (T.test(b) && T.test(z))) return 0;
      var n = new Date(), o = {}; n.setSeconds(0, 0);
      new Intl.DateTimeFormat('en-US', { timeZone: z, hourCycle: 'h23', year: 'numeric', month: 'numeric', day: 'numeric', hour: 'numeric', minute: 'numeric' }).formatToParts(n).forEach(function (p) { o[p.type] = +p.value });
      return Math.round((Date.UTC(o.year, o.month - 1, o.day, o.hour, o.minute) - Date.UTC(n.getFullYear(), n.getMonth(), n.getDate(), n.getHours(), n.getMinutes())) / 6e4);
    } catch (e) { return 0 }
  }
  function simdi(l) { return new Date(Date.now() + fark(l) * 6e4) }

  /* ---------- Vakitler ---------- */
  function hamOf(id) { var h = LS.get('mihrab.vk.ham', null); if (h && String(h.id) === String(id)) return h; return LS.get('mihrab.vk.yedek', {})[id] || null }
  function hamOku() { var h = LS.get('mihrab.vk.ham', null), l = konum(); return h && l && String(h.id) === String(l.ilce) ? h : null }
  /* Vakitler Diyanet'in yayımladığıyla birebir aynı kalır; kullanıcı düzeltmesi yoktur (eski kayıtlar yok sayılır). */
  function ayar() { var a = {}; VK.forEach(function (k) { a[k] = 0 }); return a }
  function tarihCoz(s) { var m = String(s || '').match(/(\d{1,2})\.(\d{1,2})\.(\d{4})/); return m ? m[3] + '-' + p2(m[2]) + '-' + p2(m[1]) : null }
  /* İndirme sürerken yer değiştirilirse gelen vakitler yalnız kendi ilçesine yazılır; iki yerin vakti karışmaz */
  async function indir() { var l = konum(); if (!diyanetMi(l)) throw new Error('konum'); await indirYer(l); return hamOku() }
  async function indirYer(l) {
    var J = await getir('vakitler', l.ilce), g = {}, eski = hamOf(l.ilce), bugun = gunKey(new Date());
    if (eski) for (var k in eski.g) if (k >= bugun) g[k] = eski.g[k];
    J.forEach(function (o) {
      var t = tarihCoz(o.MiladiTarihKisa || o.MiladiTarihKisaIso8601); if (!t) return;
      g[t] = [o.Imsak, o.Gunes, o.Ogle, o.Ikindi, o.Aksam, o.Yatsi, o.HicriTarihUzun || '', o.KibleSaati || ''].map(function (x) { return String(x || '').trim() });
    });
    if (!Object.keys(g).length) throw new Error('bos');
    var h = { id: String(l.ilce), t: Date.now(), g: g }, s = konum();
    if (s && String(s.ilce) === h.id) { LS.set('mihrab.vk.ham', h); yaz() } else { var Y = LS.get('mihrab.vk.yedek', {}); Y[h.id] = h; yedekYaz(Y) }
    return h;
  }
  /* Ham vakit + düzeltme → mihrab.pt2 (diğer sayfaların okuduğu biçim) */
  function yaz() {
    var h = hamOku(), l = konum(); if (!h || !l) return;
    var A = ayar(), st = {};
    Object.keys(h.g).sort().forEach(function (k) {
      var r = h.g[k], y = +k.slice(0, 4), m = +k.slice(5, 7), d = +k.slice(8, 10), key = l.k + '|' + y + '-' + m, o = {};
      VK.forEach(function (v, i) { var x = dk(r[i]); o[v] = isNaN(x) ? '' : saat(x + A[v]) });
      o.Imsak = o.Fajr; o.hicri = r[6] || ''; o.kible = r[7] || '';
      (st[key] = st[key] || [])[d - 1] = o;
    });
    LS.set('mihrab.pt2', st);
    try { dispatchEvent(new CustomEvent('mihrab-vakit')) } catch (e) { }
  }
  function gun(d) {
    d = d || simdi(); var l = konum(), st = LS.get('mihrab.pt2', {}); if (!l) return null;
    var A = st[l.k + '|' + d.getFullYear() + '-' + (d.getMonth() + 1)], t = A && A[d.getDate() - 1];
    return t && t.Fajr ? t : null;
  }
  function kalanGun() { var h = hamOku(); return h ? hamGun(h) : 0 }
  function hamGun(h) { var b = gunKey(new Date()); return Object.keys(h.g).filter(function (k) { return k >= b }).length }
  /* Gerekirse yeniler: bugün yoksa, 10 günden az kaldıysa veya 2 günden eski indirildiyse */
  async function hazirla(zorla) {
    var l = konum(); if (!l) return null;
    if (!diyanetMi(l)) {
      if (l.lat != null) { try { l = await koordinattan(l.lat, l.lng); konumKaydet(l) } catch (e) { return null } } else return null;
    }
    var h = hamOku();
    if (zorla || !h || !gun() || kalanGun() < 10 || Date.now() - h.t > 2 * 864e5) {
      try { await indir() } catch (e) { if (!gun()) throw e }
    }
    return gun();
  }

  /* ---------- Bildirim planı ---------- */
  /* o: vakitten kaç dakika önce hatırlatılacağı (birden çok olabilir); varsayılan 30, 20 ve 10 dakika önce + vakit girince */
  var BIL0 = { acik: 0, Fajr: { v: 1, o: [30, 20, 10] }, Sunrise: { v: 0, o: [] }, Dhuhr: { v: 1, o: [30, 20, 10] }, Asr: { v: 1, o: [30, 20, 10] }, Maghrib: { v: 1, o: [30, 20, 10] }, Isha: { v: 1, o: [30, 20, 10] } };
  function onceler(o) { return (Array.isArray(o) ? o : o > 0 ? [o] : []).map(Number).filter(function (x, i, A) { return x > 0 && A.indexOf(x) === i }).sort(function (a, b) { return b - a }) }
  function bil() { var b = LS.get('mihrab.vk.bil', null); if (!b || typeof b !== 'object') b = JSON.parse(JSON.stringify(BIL0)); VK.forEach(function (k) { if (!b[k] || typeof b[k] !== 'object') b[k] = { v: 0, o: [] }; b[k].o = onceler(b[k].o) }); return b }
  function bilKaydet(b) { LS.set('mihrab.vk.bil', b); planla() }
  function ramazanMi(d) { try { return +new Intl.DateTimeFormat('en-u-ca-islamic-umalqura', { month: 'numeric' }).format(d) === 9 } catch (e) { return false } }
  function plan(gunSay) {
    var b = bil(), l = konum(), P = [], fk = fark(l) * 6e4, now = Date.now() + fk; if (!b.acik || !l) return P;
    for (var i = 0; i < (gunSay || 14); i++) {
      var d = new Date(now); d.setHours(0, 0, 0, 0); d.setDate(d.getDate() + i);
      var t = gun(d); if (!t) continue; var ram = ramazanMi(d);
      VK.forEach(function (v) {
        var ay = b[v] || {}, m = dk(t[v]); if (isNaN(m)) return;
        var z = new Date(d); z.setHours(Math.floor(m / 60), m % 60, 0, 0); var ad = AD[v];
        onceler(ay.o).forEach(function (o) {
          var zo = z.getTime() - o * 6e4;
          if (zo > now) P.push({ z: zo - fk, tag: gunKey(d) + '-' + v + '-o' + o, b: (ram && v === 'Fajr' ? 'Sahur bitimine ' : ram && v === 'Maghrib' ? 'İftara ' : ad + ' vaktine ') + o + ' dakika kaldı', g: t[v] + ' · ' + (l.name || '') });
        });
        if (ay.v && z.getTime() > now) P.push({ z: z.getTime() - fk, tag: gunKey(d) + '-' + v, b: ram && v === 'Maghrib' ? 'İftar vakti' : ram && v === 'Fajr' ? 'İmsak vakti · sahur sona erdi' : v === 'Sunrise' ? 'Güneş doğdu' : ad + ' vakti girdi', g: (v === 'Sunrise' ? 'Kerahat vakti başladı (yaklaşık 45 dk) · ' : '') + t[v] + ' · ' + (l.name || '') });
      });
    }
    return P.sort(function (a, b) { return a.z - b.z });
  }
  var zamanlayicilar = [];
  async function gosterildi(tag) {
    try { var c = await caches.open('mihrab-plan'), r = await c.match('/__vakit-gosterilen'), L = r ? await r.json() : []; if (L.indexOf(tag) >= 0) return true; L.push(tag); await c.put('/__vakit-gosterilen', new Response(JSON.stringify(L.slice(-60)))); } catch (e) { }
    return false;
  }
  async function goster(p) {
    if (p.tag && await gosterildi(p.tag)) return;
    try {
      var reg = navigator.serviceWorker && await navigator.serviceWorker.getRegistration();
      var se = { body: p.g, tag: p.tag, icon: 'icon-192.png', badge: 'icon-192.png', vibrate: [200, 100, 200], data: { url: './?vakit' }, renotify: true };
      if (reg && reg.showNotification) await reg.showNotification(p.b, se); else new Notification(p.b, se);
    } catch (e) { }
    try { dispatchEvent(new CustomEvent('mihrab-vakit-bildirim', { detail: p })) } catch (e) { }
  }
  async function planla() {
    zamanlayicilar.forEach(clearTimeout); zamanlayicilar = [];
    var P = plan(10);
    try { var c = await caches.open('mihrab-plan'); await c.put('/__vakit-plan', new Response(JSON.stringify({ t: Date.now(), P: P }), { headers: { 'Content-Type': 'application/json' } })) } catch (e) { }
    try { var reg = navigator.serviceWorker && await navigator.serviceWorker.getRegistration(); if (reg && reg.active) reg.active.postMessage({ tip: 'vakit-plan' }) } catch (e) { }
    if (!bil().acik || !('Notification' in window) || Notification.permission !== 'granted') { sunucu(P); return P }
    var now = Date.now();
    P.forEach(function (p) { var k = p.z - now; if (k > 0 && k < 26 * 3600e3) zamanlayicilar.push(setTimeout(function () { goster(p) }, k)) });
    sunucu(P); return P;
  }
  /* Sunucu (Web Push): kuruluysa uygulama kapalıyken de bildirim gelir */
  function b64u(s) { s = s.replace(/-/g, '+').replace(/_/g, '/'); var r = atob(s + '==='.slice((s.length + 3) % 4)), o = new Uint8Array(r.length); for (var i = 0; i < r.length; i++) o[i] = r.charCodeAt(i); return o }
  var sunucuDurum = LS.get('mihrab.vk.sunucu', null);
  async function sunucu(P) {
    try {
      if (!('serviceWorker' in navigator) || !('PushManager' in window)) return durum('yok');
      var reg = await navigator.serviceWorker.getRegistration(); if (!reg) return durum('yok');
      var sub = await reg.pushManager.getSubscription();
      if (!bil().acik || Notification.permission !== 'granted') {
        if (sub) { try { await fetch('/api/bildirim', { method: 'DELETE', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ endpoint: sub.endpoint, auth: (sub.toJSON().keys || {}).auth }) }) } catch (e) { } try { await sub.unsubscribe() } catch (e) { } }
        return durum('kapali');
      }
      /* Android uygulaması ezan bildirimini kendisi verir: aynı telefona sunucudan ikinci bildirim gelmesin */
      if (/Android/i.test(navigator.userAgent) && localStorage.getItem('mihrab.twa') === '1') { if (sub) { try { await fetch('/api/bildirim', { method: 'DELETE', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ endpoint: sub.endpoint, auth: (sub.toJSON().keys || {}).auth }) }) } catch (e) { } await sub.unsubscribe() } return durum('kurulmadi') }
      var a = await fetch('/api/bildirim?anahtar=1', { cache: 'no-cache' }); if (!a.ok) return durum('kurulmadi');
      var key = (await a.json()).anahtar; if (!key) return durum('kurulmadi');
      if (sub && sub.options && sub.options.applicationServerKey) {
        var eski = new Uint8Array(sub.options.applicationServerKey), yeni = b64u(key);
        if (eski.length !== yeni.length || eski.some(function (x, i) { return x !== yeni[i] })) { await sub.unsubscribe(); sub = null }
      }
      if (!sub) sub = await reg.pushManager.subscribe({ userVisibleOnly: true, applicationServerKey: b64u(key) });
      var z = (P || plan(14)).map(function (p) { return Math.round(p.z / 1000) });
      var r = await fetch('/api/bildirim', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ abonelik: sub.toJSON(), zamanlar: z }) });
      return durum(r.ok ? 'acik' : 'hata');
    } catch (e) { return durum('hata') }
  }
  function durum(s) { sunucuDurum = { s: s, t: Date.now() }; LS.set('mihrab.vk.sunucu', sunucuDurum); try { dispatchEvent(new CustomEvent('mihrab-bildirim-durum', { detail: s })) } catch (e) { } return s }
  async function izinIste() {
    if (!('Notification' in window)) return 'yok';
    if (Notification.permission === 'granted') return 'granted';
    try { return await Notification.requestPermission() } catch (e) { return Notification.permission }
  }

  /* ---------- Konum seçici (Ülke › İl › İlçe) ---------- */
  var CSS = '.mvs{position:fixed;inset:0;z-index:2000;background:rgba(10,20,16,.5);display:flex;align-items:flex-end;justify-content:center}' +
    '.mvs-k{background:var(--bg,#fbf7ee);color:var(--ink,#1f2a24);width:min(560px,100%);height:min(86vh,720px);border-radius:22px 22px 0 0;display:flex;flex-direction:column;box-shadow:0 -10px 40px rgba(0,0,0,.25);font:inherit}' +
    '@media(min-width:700px){.mvs{align-items:center}.mvs-k{border-radius:22px}}' +
    '.mvs-h{display:flex;align-items:center;gap:8px;padding:14px 16px 8px}.mvs-h b{flex:1;font-size:18px}.mvs-h button{border:0;background:none;font:inherit;color:var(--accent,#1f5f4f);font-weight:600;padding:6px 8px;cursor:pointer}' +
    '.mvs-y{display:flex;gap:6px;flex-wrap:wrap;padding:0 16px 8px;font-size:13px;color:var(--muted,#6d6250)}.mvs-y a{color:var(--accent,#1f5f4f);text-decoration:none;font-weight:600}' +
    '.mvs-g{margin:0 16px 8px;display:flex;align-items:center;gap:8px;border:1px solid var(--line,#e6dcc5);border-radius:12px;padding:9px 12px;background:var(--card,#fff)}.mvs-g input{flex:1;border:0;background:none;font:inherit;font-size:16px;color:inherit;outline:0;min-width:0}' +
    '.mvs-gps{margin:0 16px 8px;display:flex;align-items:center;justify-content:center;gap:8px;border:0;border-radius:12px;padding:12px;background:var(--accent,#1f5f4f);color:#fff;font:inherit;font-weight:700;font-size:15px;cursor:pointer}' +
    '.mvs-l{flex:1;overflow-y:auto;padding:0 8px calc(14px + env(safe-area-inset-bottom))}.mvs-l button{display:flex;width:100%;align-items:center;border:0;border-bottom:1px solid var(--line,#e6dcc5);background:none;font:inherit;font-size:16px;color:inherit;padding:13px 10px;text-align:left;cursor:pointer}.mvs-l button i{margin-left:auto;font-style:normal;color:var(--muted,#999)}' +
    '.mvs-l .mvs-n{padding:24px;text-align:center;color:var(--muted,#6d6250);font-size:14.5px}';
  /* sec: yalnız seçilen yeri verir, etkin konumu değiştirmez */
  function secici(bitti, sec) {
    if (!document.getElementById('mvs-css')) { var s = document.createElement('style'); s.id = 'mvs-css'; s.textContent = CSS; document.head.appendChild(s) }
    var o = document.createElement('div'); o.className = 'mvs';
    o.innerHTML = '<div class="mvs-k" role="dialog" aria-label="Konum seç"><div class="mvs-h"><b>Konum seç</b><button type="button" data-x>Kapat</button></div><div class="mvs-y"></div>' +
      '<button type="button" class="mvs-gps">📍 Bulunduğum yeri bul</button><label class="mvs-g">🔎<input type="search" placeholder="Ara" autocomplete="off"></label><div class="mvs-l"></div></div>';
    document.body.appendChild(o);
    var Y = o.querySelector('.mvs-y'), Lst = o.querySelector('.mvs-l'), inp = o.querySelector('input'), gps = o.querySelector('.mvs-gps');
    var yol = [{ t: 'ulkeler', id: '', ad: 'Ülke' }, { t: 'sehirler', id: '2', ad: 'Türkiye' }], secim = { ulke: { id: '2', ad: 'TÜRKİYE' } }, L = [];
    function kapat(l) { o.remove(); if (bitti) bitti(l || null) }
    o.addEventListener('click', function (e) { if (e.target === o || e.target.closest('[data-x]')) kapat() });
    gps.onclick = async function () {
      gps.textContent = 'Konum alınıyor…';
      try { var l = await (sec ? gpsBul() : gpsIle()); kapat(l) } catch (e) { gps.textContent = '📍 Bulunduğum yeri bul'; Lst.innerHTML = '<div class="mvs-n">' + konumHata(e) + '</div>'; setTimeout(ciz, 6000) }
    };
    function basliklar() {
      Y.innerHTML = yol.map(function (y, i) { return i < yol.length - 1 ? '<a href="#" data-i="' + i + '">' + (i === 0 ? 'Ülkeler' : tc(y.ad)) + '</a> ›' : '<span>' + (y.t === 'ulkeler' ? 'Ülke seçin' : y.t === 'sehirler' ? 'İl / şehir seçin' : 'İlçe seçin') + '</span>' }).join(' ');
      Y.querySelectorAll('a').forEach(function (a) { a.onclick = function (e) { e.preventDefault(); yol = yol.slice(0, +a.dataset.i + 1); ciz() } });
    }
    function listele() {
      var q = nz(inp.value), M = q ? L.filter(function (x) { return nz(x.ad).indexOf(q) >= 0 }) : L;
      Lst.innerHTML = M.length ? M.map(function (x) { return '<button type="button" data-id="' + x.id + '">' + tc(x.ad) + '<i>›</i></button>' }).join('') : '<div class="mvs-n">Sonuç yok</div>';
    }
    async function ciz() {
      basliklar(); inp.value = ''; var y = yol[yol.length - 1]; Lst.innerHTML = '<div class="mvs-n">Yükleniyor…</div>';
      try { L = await liste(y.t, y.id) } catch (e) { Lst.innerHTML = '<div class="mvs-n">Liste alınamadı. İnternet bağlantınızı kontrol edin.</div>'; return }
      if (y.t === 'ulkeler') L = L.slice().sort(function (a, b) { return nz(a.ad) === 'TURKIYE' ? -1 : nz(b.ad) === 'TURKIYE' ? 1 : a.ad.localeCompare(b.ad, 'tr') });
      listele();
    }
    inp.oninput = listele;
    Lst.onclick = async function (e) {
      var b = e.target.closest('button[data-id]'); if (!b) return; var y = yol[yol.length - 1], x = L.find(function (z) { return z.id === b.dataset.id }); if (!x) return;
      if (y.t === 'ulkeler') { secim.ulke = x; yol.push({ t: 'sehirler', id: x.id, ad: x.ad }); return ciz() }
      if (y.t === 'sehirler') {
        secim.il = x; var I; try { I = await liste('ilceler', x.id) } catch (er) { I = null }
        if (I && I.length === 1) return son(I[0]);
        yol.push({ t: 'ilceler', id: x.id, ad: x.ad }); return ciz();
      }
      son(x);
    };
    function son(ilce) {
      var il = secim.il || {}, eski = konum() || {};
      var l = { k: 'd' + ilce.id, ilce: ilce.id, sehir: il.id, ulke: secim.ulke.id, name: tc(ilce.ad) === tc(il.ad) ? tc(il.ad) : tc(ilce.ad) + ', ' + tc(il.ad), il: tc(il.ad), ilceAd: tc(ilce.ad), ulkeAd: tc(secim.ulke.ad), elle: 1 };
      if (!sec && eski.lat != null && eski.sehir === il.id) { l.lat = eski.lat; l.lng = eski.lng }
      if (!sec) konumKaydet(l); kapat(l);
    }
    ciz();
    return o;
  }

  window.MV = {
    VK: VK, AD: AD, nz: nz, tc: tc, dk: dk, saat: saat, gunKey: gunKey,
    konum: konum, konumKaydet: konumKaydet, koordinattan: koordinattan, gpsIle: gpsIle, diyanetMi: diyanetMi, liste: liste,
    hazirla: hazirla, konumHata: konumHata, indir: indir, yaz: yaz, gun: gun, ham: hamOku, kalanGun: kalanGun,
    ayar: ayar, yerler: yerler, yerSec: yerSec, yerEkle: yerEkle, yerDegis: yerDegis, yerSil: yerSil, siradaki: siradaki, simdi: simdi, fark: fark, hamOf: hamOf,
    bil: bil, bilKaydet: bilKaydet, onceler: onceler, plan: plan, planla: planla, izinIste: izinIste, sunucu: sunucu, goster: goster,
    sunucuDurum: function () { return sunucuDurum && sunucuDurum.s }, secici: secici, ramazanMi: ramazanMi
  };
  /* Açılışta: vakitleri tazele, bildirimleri kur */
  function basla() { tazele() }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', basla); else setTimeout(basla, 0);
  document.addEventListener('visibilitychange', function () { if (!document.hidden) { var s = LS.get('mihrab.vk.son', 0); if (Date.now() - s > 3600e3) { LS.set('mihrab.vk.son', Date.now()); basla() } } });
})();
