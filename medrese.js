/* el-Mihrâb · MEDRESE — klasik Arapça (sarf · nahiv · Kur'an i'râbı)
   Bütün içerik "taslak → onaylı" kuralına tâbidir: ehil onayı olmayan her şey "taslak" damgalıdır. */
'use strict';
const $ = (s, r) => (r || document).querySelector(s), $$ = (s, r) => [...(r || document).querySelectorAll(s)];
const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const LS = { get(k, d){ try{ const v = localStorage.getItem(k); return v == null ? d:(function(v,d){return d&&typeof d==='object'&&(!v||typeof v!=='object')?d:v})(JSON.parse(v),d) }catch(e){ return d } }, set(k, v){ try{ localStorage.setItem(k, JSON.stringify(v)) }catch(e){ try{ localStorage.removeItem('medrese.ydsD'); localStorage.setItem(k, JSON.stringify(v)) }catch(x){} } }, del(k){ try{ localStorage.removeItem(k) }catch(e){} } };
/* Sağlam veri yükleme: zaman aşımı, yeniden deneme, biçim denetimi */
function getJSON(url, ok, opt){ const bir = n => { const c = typeof AbortController === 'function' ? new AbortController() : null, t = setTimeout(() => c && c.abort(), 15000); return fetch(url, Object.assign({ signal: c ? c.signal : undefined }, opt || {})).then(r => { if(!r.ok) throw new Error('HTTP ' + r.status); return r.json() }).then(j => { clearTimeout(t); if(!j || typeof j !== 'object' || (ok && !ok(j))) throw new Error('Bozuk veri: ' + url); return j }).catch(e => { clearTimeout(t); if(n > 0) return new Promise(r => setTimeout(r, 600)).then(() => bir(n - 1)); throw e }) }; return bir(2) }
function toast(m){ const t = $('#toast'); t.textContent = m; t.classList.add('show'); clearTimeout(toast.t); toast.t = setTimeout(() => t.classList.remove('show'), 2600) }
function SN(){ return S_TR }
const shuffle = a => { a = a.slice(); for(let i = a.length - 1; i > 0; i--){ const j = Math.random() * (i + 1) | 0; [a[i], a[j]] = [a[j], a[i]] } return a };
const pick = a => a[Math.random() * a.length | 0];
const today = () => Math.floor((Date.now() - new Date().getTimezoneOffset() * 6e4) / 864e5);
const REPO = 'https://github.com/muhibbimnz-ctrl/el-mihrab/issues/new';
const bugLink = (id, txt) => `${REPO}?title=${encodeURIComponent('Medrese hata bildirimi: ' + id)}&body=${encodeURIComponent((txt || '') + '\n\nHata nedir, doğrusu ne olmalı?\n')}&labels=medrese`;

/* ======================================================================
   KİTAPLAR (müfredat) — tanıtım bilgileri de taslaktır
   ====================================================================== */
const BOOKS = [
  { id: 'emsile', ad: 'Emsile', ar: 'الأمثلة', yol: 'sarf', sira: 1, durum: 'hazir',
    tanitim: {
      muellif: 'Müellifi kesin olarak bilinmiyor. Osmanlı medreselerinde sarfa ilk adım olarak okutulan, kısa ve ezberlenmek üzere hazırlanmış bir metindir.',
      amac: 'Tek bir kökten (نصر) fiil ve fiilden türeyen isimlerin bütün kalıplarını göstermek: mâzî, muzâri, menfî, meçhûl, cahd, nehiy, emir, nûn-ı tekîd; ism-i fâil, ism-i mef‘ûl, zaman-mekân, âlet ve tafdîl isimleri. Öğrenci bu kalıpları bir kez ezberleyince her sâlim fiili kendisi çekebilir.',
      yontem: 'Önce “Emsile-i muhtelife” sesli ve ritmik tekrarla ezberlenir. Sonra “Emsile-i muttaride” bölüm bölüm, her sîga Türkçesiyle okunur. Her bölümden sonra kökü değiştirip (ضرب، فتح، علم…) aynı kalıbı kendiniz çekin; alıştırmalar ve aralıklı tekrar unutmayı önler.'
    } },
  { id: 'bina', ad: 'Binâ', ar: 'البناء', yol: 'sarf', sira: 2, durum: 'hazir',
    tanitim: { muellif: 'Müellifi kesin olarak bilinmiyor; Emsile’den sonra okutulur.', amac: 'Otuz beş tasrîf bâbını (6 sülâsî mücerred, 12 sülâsî mezîd, rubâî ve mülhakları) alâmeti ve binâsıyla vermek; sonra fiilin sekiz ve yedi kısmını (sahih, misâl, ecvef, nâkıs, lefîf, muzâ‘af, mehmûz) tanıtmak.', yontem: 'Tam matn, Mecmûatü’s-sarf nüshasından. Her paragrafa dokununca Türkçesi açılır; her bâbın vezin ve misalini Emsile’de çekimleyin.' } },
  { id: 'maksud', ad: 'Maksûd', ar: 'المقصود', yol: 'sarf', sira: 3, durum: 'hazir',
    tanitim: { muellif: 'İmâm-ı Âzam Ebû Hanîfe’ye nisbet edilir; bu nisbet tartışmalıdır.', amac: 'Sarf kurallarını, özellikle mezîd bâbları ve i‘lâl kaidelerini sistemli biçimde vermek.', yontem: 'Tam matn, Mecmûatü’s-sarf nüshasından. Her paragrafa dokununca Türkçesi açılır; masdar–mâzî–muzâri–emir–fâil–mef‘ûl türetimini Emsile çekimleriyle karşılaştırın.' } },
  { id: 'izzi', ad: 'İzzî', ar: 'التصريف العزي', yol: 'sarf', sira: 4, durum: 'hazir',
    tanitim: { muellif: 'İzzeddîn Abdülvehhâb b. İbrâhîm ez-Zencânî (7./13. yy).', amac: 'Tasrîf ilmini (kelimenin kalıptan kalıba çevrilmesi) özlü ve ileri seviyede vermek.', yontem: 'Tam matn, Mecmûatü’s-sarf nüshasından. Her paragrafa dokununca Türkçesi açılır; i‘lâl kaidelerini Kur’an i‘râbı modülündeki kelimelerde uygulayın.' } },
  { id: 'avamil', ad: 'Avâmil-i Cürcânî', ar: 'العوامل المائة', yol: 'nahiv', sira: 1, durum: 'hazir',
    tanitim: { muellif: 'İmam Abdülkâhir el-Cürcânî (ö. 471/1078) — “el-Avâmilü’l-mie” (Avâmil-i atîk). Belâgatta “Delâilü’l-i‘câz” ve “Esrârü’l-belâga”nın da müellifidir.', amac: 'Kelimelerin sonunu değiştiren yüz âmili (91 semâî, 7 kıyâsî, 2 ma‘nevî) on üç çeşit hâlinde, her birini örnekle tanıtmak. Nahvin “bunu ne ref‘ etti, ne nasbetti?” sorusuna buradan başlanır.', yontem: 'Her âmili örneğiyle birlikte ezberleyin. Cümleye dokununca Türkçesi açılır. Bâb sonundaki sorularla pekiştirin; i‘râbı Kur’an i‘râbı modülünde ve İ‘râb oyununda uygulayın.' } },
  { id: 'birgivi', ad: 'Avâmil (Birgivî)', ar: 'العوامل للبركوي', yol: 'nahiv', sira: 2, durum: 'hazir',
    tanitim: { muellif: 'İmam Birgivî Mehmed Efendi (ö. 981/1573), Balıkesir/Birgi. Osmanlı medreselerinde “Avâmil-i cedîd” diye okutulmuştur; şerhi aynı müellifin İzhâr’ıdır.', amac: 'İ‘râbı öğrenmek için gereken yüz şeyi —60 âmil, 30 ma‘mûl, 10 i‘râb— üç bâbta, her kuralı ahlâkî örnek cümlelerle vermek.', yontem: 'Harekeli Arapça metni okuyun, Türkçesi için paragrafa dokunun. Her bölümün sonunda o bâbtan sorular var; Emsile ve Binâ’dan sonra, İzhâr’dan önce okunur.' } },
  { id: 'izhar', ad: 'İzhâr', ar: 'إظهار الأسرار', yol: 'nahiv', sira: 2.5, durum: 'hazir',
    tanitim: { muellif: 'İmam Birgivî Mehmed Efendi (ö. 981/1573) — “İzhâru’l-esrâr fi’n-nahv”, kendi Avâmil’inin şerhi gibidir; Osmanlı medreselerinde Avâmil’den sonra okutulmuştur.', amac: 'Âmil, ma‘mûl ve i‘râbı Avâmil’den daha ayrıntılı, şartları ve istisnâlarıyla vermek: cer harfleri, nevâsih, kıyâsî âmiller, merfûât, mansûbât, tâbiler, takdîrî/mahallî i‘râb ve mebnîler.', yontem: '49 derse bölündü. Harekeli metni okuyun, Türkçe açıklama için paragrafa dokunun; her dersin sonunda o dersin sorusu var. Birgivî Avâmil’inden sonra okuyun.' } },
  { id: 'kavaid', ad: 'Kavâidü’l-i‘râb', ar: 'قواعد الإعراب', yol: 'nahiv', sira: 3.5, durum: 'hazir',
    tanitim: { muellif: 'İbn Hişâm el-Ensârî (ö. 761/1360) — “el-İ‘râb ‘an Kavâ‘idi’l-i‘râb”; Muğni’l-lebîb’in özü sayılan küçük bir risâle. Medreselerde İzhâr’dan sonra okutulmuştur.', amac: 'Cümlenin i‘râbını öğretmek: hangi cümlenin mahalli vardır, hangisinin yoktur; câr-mecrûrun müteallakı; i‘râb yaparken sık geçen edatlar ve dikkat edilecek ifadeler.', yontem: 'Metnin dört bâbı da tamamdır. Her paragrafın altındaki Şerh kutusunda konu izahı, kâide ve sebebi, adım adım misal, ihtilaflar, sık yapılan hata, “i‘râb yaparken nasıl söylenir?” kalıbı ve kelime kelime i‘râb vardır. Bir bölümü okuduktan sonra çalışma kitabında o bölümün ünitesini çözün.' } },
  { id: 'zuruf', ad: 'Zurûf', ar: 'الظروف', yol: 'nahiv', sira: 3, durum: 'hazir',
    tanitim: { muellif: 'Molla Yûnus el-Erkutînî’nin risâlesi; Arapçaya Muhammed Şîrîn el-Bitlîsî aktarmış ve faydalar ekleyerek şerh gibi genişletmiştir. Doğu medreselerinde Avâmil’den sonra okutulur.', amac: 'Zarfın kısımlarını (hakikî–mecâzî, zaman–mekân, mübhem–muayyen), taallukunu, lağv ve müstekarr zarfı; sonunda nahvin tarifini ve i‘râbın kısımlarını vermek.', yontem: 'Harekeli metni okuyun; her paragrafın altındaki Şerh kutusunda izah, kâideler, âyet ve hadislerden tam i‘râb vardır. Sonra çalışma kitabında o bölümün ünitesini çözün.' } },
  { id: 'ajurrumiyye', ad: 'Âcurrûmiyye', ar: 'الآجرومية', yol: 'nahiv', sira: 4, durum: 'hazir',
    tanitim: { muellif: 'İbn Âcurrûm es-Sanhâcî (ö. 723/1323), Fas. “Tuhfetü’s-seniyye” bu matnin şerhidir.', amac: 'Nahvin bütün temel bâblarını (i‘râb, alâmetler, merfûlar, mansûblar, mecrûrlar) en kısa yoldan vermek. Asırlardır nahve başlangıç metni olarak ezberlenir.', yontem: 'Her bâbı önce Arapça okuyun, sonra Türkçesine bakın; tanımları ezberleyin. Bâb sonundaki sorularla pekiştirin ve öğrendiğiniz i‘râbı Kur’an modülünde deneyin. Not: Tuhfetü’s-seniyye şerhi (M. Muhyiddîn Abdülhamîd, ö. 1972) telif kapsamında olduğu için uygulamaya matn ve bizim Türkçe açıklamamız konuldu.' } },
  { id: 'katr', ad: 'Katru’n-nedâ', ar: 'قطر الندى', yol: 'nahiv', sira: 4.2, durum: 'hazir',
    tanitim: { muellif: 'İbn Hişâm el-Ensârî (ö. 761/1360).', amac: 'Nahvin bütün bâblarını kısa ve yoğun bir matnle, şâhidleriyle vermek. Âcurrûmiyye’den sonra okunur.', yontem: 'Matni bâb bâb okuyun; her paragrafın altındaki Şerh kutusunda izah, kâideler, âyet ve hadislerden tam i‘râb vardır. Sonra çalışma kitabında o bâbın ünitesini çözün. Müellifin kendi açıklaması için Şerhu Katri’n-nedâ’ya bakın.' } },
  { id: 'serhkatr', ad: 'Şerhu Katri’n-nedâ', ar: 'شرح قطر الندى', yol: 'nahiv', sira: 4.5, durum: 'hazir',
    tanitim: { muellif: 'İbn Hişâm el-Ensârî (ö. 761/1360) — kendi matni Katru’n-nedâ’yı şerh etmiştir.', amac: 'Matnin her cümlesini (ص) açıp şâhidleriyle (âyet, hadis, şiir) şerh etmek (ش); orta-ileri seviyede nahvin temel şerhidir.', yontem: 'Altın çizgili kısımlar matndir, diğerleri şerh. Önce matn cümlesini, sonra müellifin açıklamasını okuyun; her bâbın sonunda Katru’n-nedâ alıştırmalarını çözün.' } },
  { id: 'kafiye', ad: 'el-Kâfiye', ar: 'الكافية', yol: 'nahiv', sira: 4.7, durum: 'hazir',
    tanitim: { muellif: 'İbnü’l-Hâcib (ö. 646/1249). Osmanlı ve Doğu medreselerinde nahvin temel metnidir; Molla Câmî bunu şerh etmiştir.', amac: 'Nahvin bütün bâblarını tarifleri, şartları ve sebepleriyle çok özlü bir dille vermek. Katru’n-nedâ’dan sonra okunur.', yontem: 'Metnin tamamı elli bölümdür. Paragrafı okuyun, tercümesi için dokunun, sonra altındaki Şerh kutusunda tarifin kayıtlarını, hükmün sebebini ve tam i‘râbları inceleyin. Ardından çalışma kitabının o ünitesini çözün; her kısmın ve kitabın sonunda deneme vardır.' } },
  { id: 'kuran', ad: 'Kur’an i‘râbı', ar: 'إعراب القرآن', yol: 'kuran', sira: 1, durum: 'hazir',
    tanitim: { muellif: 'Kelime verisi: Quranic Arabic Corpus (Leeds Üniversitesi, corpus.quran.com, GNU GPL).', amac: 'Kur’ân-ı Kerîm’in her kelimesine dokununca sarf (kök, bâb, sîga) ve nahiv (i‘râb) çözümlemesini görmek; Emsile ve Avâmil’de öğrenileni Kur’an üzerinde uygulamak.', yontem: 'Bir sûre açın, kelimeye dokunun. Üstteki anahtarla Sarf ve Nahiv arasında geçin.' } },
  { id: 'yds', ad: 'YDS Arapça', ar: 'اختبار اللغة', yol: 'yds', sira: 1, durum: 'hazir',
    tanitim: { muellif: '—', amac: 'Kelime, dilbilgisi, cümle tamamlama, çeviri ve paragraf soruları; deneme sınavı.', yontem: 'Günlük kısa setler ve aralıklı tekrar.' } },
  { id: 'modern', ad: 'Modern Arapça', ar: 'العربية المعاصرة', yol: 'modern', sira: 1, durum: 'hazir',
    tanitim: { muellif: '—', amac: 'Günlük kelime, temel diyalog ve okuma.', yontem: 'Sesli dinleme ve tekrar.' } }
];
const YOL = { sarf: ['Sarf yolu', 'الصرف'], nahiv: ['Nahiv yolu', 'النحو'], kuran: ['Kur’an', 'القرآن'], yds: ['YDS', 'YDS'], modern: ['Modern Arapça', 'المعاصرة'] };

/* ======================================================================
   EMSİLE MOTORU — sâlim sülâsî mücerred kökten bütün kalıplar
   ====================================================================== */
const F = 'َ', Ki = 'ِ', D = 'ُ', S = 'ْ', SH = 'ّ', AN = 'ً', UN = 'ٌ';
const VV = { a: F, i: Ki, u: D };
const SIGA = [null,
  ['Müfred müzekker gâib', 'هُوَ', 'O (bir erkek)', 3, 1], ['Tesniye müzekker gâib', 'هُمَا', 'O ikisi (iki erkek)', 3, 1], ['Cem‘-i müzekker gâib', 'هُمْ', 'Onlar (erkekler)', 3, 3],
  ['Müfred müennes gâibe', 'هِيَ', 'O (bir kadın)', 3, 1], ['Tesniye müennes gâibe', 'هُمَا', 'O ikisi (iki kadın)', 3, 1], ['Cem‘-i müennes gâibe', 'هُنَّ', 'Onlar (kadınlar)', 3, 3],
  ['Müfred müzekker muhâtab', 'أَنْتَ', 'Sen (bir erkek)', 2, 1], ['Tesniye müzekker muhâtab', 'أَنْتُمَا', 'Siz ikiniz (iki erkek)', 2, 3], ['Cem‘-i müzekker muhâtab', 'أَنْتُمْ', 'Siz (erkekler)', 2, 3],
  ['Müfred müennes muhâtaba', 'أَنْتِ', 'Sen (bir kadın)', 2, 1], ['Tesniye müennes muhâtaba', 'أَنْتُمَا', 'Siz ikiniz (iki kadın)', 2, 3], ['Cem‘-i müennes muhâtaba', 'أَنْتُنَّ', 'Siz (kadınlar)', 2, 3],
  ['Nefs-i mütekellim vahdehû', 'أَنَا', 'Ben', 1, 1], ['Nefs-i mütekellim ma‘a’l-gayr', 'نَحْنُ', 'Biz', 1, 3]];
const ALL = [1,2,3,4,5,6,7,8,9,10,11,12,13,14], HAZIR = [7,8,9,10,11,12];
const BAB = [null,
  { ad: 'Nasara', ar: 'نَصَرَ يَنْصُرُ', p: 'a', i: 'u' }, { ad: 'Daraba', ar: 'ضَرَبَ يَضْرِبُ', p: 'a', i: 'i' }, { ad: 'Fetaha', ar: 'فَتَحَ يَفْتَحُ', p: 'a', i: 'a' },
  { ad: 'Alime', ar: 'عَلِمَ يَعْلَمُ', p: 'i', i: 'a' }, { ad: 'Hasibe', ar: 'حَسِبَ يَحْسِبُ', p: 'i', i: 'i' }, { ad: 'Kerume', ar: 'كَرُمَ يَكْرُمُ', p: 'u', i: 'u' }];
/* model fiiller ve Türkçe karşılıkları (s: ma‘lûm kök, ps: meçhûl kök, aor: geniş zaman eki türü) */
const MODEL = {
  'نصر': { bab: 1, masdar: 'نَصْرًا', tr: { s: 'yardım et', ps: 'yardım edil', aor: 'A' }, mana: 'yardım etmek' },
  'ضرب': { bab: 2, masdar: 'ضَرْبًا', tr: { s: 'vur', ps: 'vurul', aor: 'I' }, mana: 'vurmak' },
  'فتح': { bab: 3, masdar: 'فَتْحًا', tr: { s: 'aç', ps: 'açıl', aor: 'A' }, mana: 'açmak' },
  'علم': { bab: 4, masdar: 'عِلْمًا', tr: { s: 'bil', ps: 'bilin', aor: 'I' }, mana: 'bilmek' },
  'حسب': { bab: 5, masdar: 'حِسْبَانًا', tr: { s: 'san', ps: 'sanıl', aor: 'I' }, mana: 'sanmak, zannetmek' },
  'كرم': { bab: 6, masdar: 'كَرَامَةً', tr: { s: 'kerîm ol', ps: null, aor: 'I' }, mana: 'kerîm (cömert, şerefli) olmak', lazim: true }
};
const MAZI = [null, F, F+'ا', D+'وا', F+'تْ', F+'تَا', S+'نَ', S+'تَ', S+'تُمَا', S+'تُمْ', S+'تِ', S+'تُمَا', S+'تُنَّ', S+'تُ', S+'نَا'];
const PRE = [null, 'ي','ي','ي','ت','ت','ي','ت','ت','ت','ت','ت','ت','أ','ن'];
const MERFU = [null, D, F+'انِ', D+'ونَ', D, F+'انِ', S+'نَ', D, F+'انِ', D+'ونَ', Ki+'ينَ', F+'انِ', S+'نَ', D, D];
const MANSUB = [null, F, F+'ا', D+'وا', F, F+'ا', S+'نَ', F, F+'ا', D+'وا', Ki+'ي', F+'ا', S+'نَ', F, F];
const MECZUM = [null, S, F+'ا', D+'وا', S, F+'ا', S+'نَ', S, F+'ا', D+'وا', Ki+'ي', F+'ا', S+'نَ', S, S];
const SAKILE = [null, F+'نَّ', F+'انِّ', D+'نَّ', F+'نَّ', F+'انِّ', S+'نَانِّ', F+'نَّ', F+'انِّ', D+'نَّ', Ki+'نَّ', F+'انِّ', S+'نَانِّ', F+'نَّ', F+'نَّ'];
const HAFIFE = { 1: F+'نْ', 3: D+'نْ', 4: F+'نْ', 7: F+'نْ', 9: D+'نْ', 10: Ki+'نْ', 13: F+'نْ', 14: F+'نْ' };
function join(stem, suf){ const last = stem.slice(-1); if(suf[0] === S && suf[1] === last && (last === 'ن' || last === 'ت')) return stem + SH + suf.slice(2); return stem + suf }

/* ---- Türkçe fiil çekimi (ünlü uyumu, ünsüz yumuşaması) ---- */
const TV = 'aeıioöuüâîû';
function lastV(s){ for(let i = s.length - 1; i >= 0; i--){ const c = s[i]; if(TV.includes(c)) return { 'â':'a', 'î':'i', 'û':'u' }[c] || c } return 'e' }
const I4 = v => ({ a:'ı', ı:'ı', e:'i', i:'i', o:'u', u:'u', ö:'ü', ü:'ü' }[v]);
const A2 = v => 'aıou'.includes(v) ? 'a' : 'e';
function tsuf(stem, tmpl){
  let cur = stem;
  for(const ch of tmpl){
    let add = ch;
    if(ch === 'I') add = I4(lastV(cur)); else if(ch === 'A') add = A2(lastV(cur));
    else if(ch === 'D') add = 'çfhkpsşt'.includes(cur.slice(-1)) ? 't' : 'd';
    if(TV.includes(add)){
      if(/(^|\s)et$/.test(cur)) cur = cur.slice(0, -1) + 'd';
      else if(/(cak|cek)$/.test(cur)) cur = cur.slice(0, -1) + 'ğ';
      if(TV.includes(cur.slice(-1)) && (ch === 'I' || ch === 'A')) cur += 'y';
    }
    cur += add;
  }
  return cur;
}
const PAST_P = { '1-1': 'm', '1-3': 'k', '2-1': 'n', '2-3': 'nIz', '3-1': '', '3-3': 'lAr' };
const PRES_P = { '1-1': 'Im', '1-3': 'Iz', '2-1': 'sIn', '2-3': 'sInIz', '3-1': '', '3-3': 'lAr' };
function aor(st, type){ return tsuf(st, (st.includes(' ') ? st.split(' ').pop() : st).length > 3 ? 'Ir' : type === 'I' ? 'Ir' : 'Ar') }
function trVerb(m, kind, si, pass){
  const st = pass ? m.ps : m.s; if(!st) return '';
  const [, , gl, per, num] = SIGA[si] || [], key = per + '-' + num;
  const neg = { '1-1': 'mAm', '1-3': 'mAyIz', '2-1': 'mAzsIn', '2-3': 'mAzsInIz', '3-1': 'mAz', '3-3': 'mAzlAr' };
  let v;
  switch(kind){
    case 'past': v = tsuf(st, 'DI' + PAST_P[key]); break;
    case 'pastNeg': v = tsuf(st, 'mAdI' + PAST_P[key]); break;
    case 'lammaNeg': v = 'henüz ' + tsuf(st, 'mAdI' + PAST_P[key]); break;
    case 'aor': v = tsuf(aor(pass ? m.ps : m.s, pass ? 'I' : m.aor), PRES_P[key].replace(/^I/, 'I')); break;
    case 'aorNeg': v = tsuf(st, neg[key]); break;
    case 'futNeg': v = 'asla ' + tsuf(st, 'mAyAcAk' + PRES_P[key]); break;
    case 'fut': v = 'mutlaka ' + tsuf(st, 'AcAk' + PRES_P[key]); break;
    case 'emrG': v = per === 1 ? tsuf(st, num === 1 ? 'AyIm' : 'AlIm') : per === 2 ? (num === 1 ? st : tsuf(st, 'In')) : tsuf(st, num === 1 ? 'sIn' : 'sInlAr'); break;
    case 'nehy': v = per === 1 ? tsuf(st, num === 1 ? 'mAyAyIm' : 'mAyAlIm') : per === 2 ? tsuf(st, num === 1 ? 'mA' : 'mAyIn') : tsuf(st, num === 1 ? 'mAsIn' : 'mAsInlAr'); break;
    case 'emr': v = num === 1 ? st : tsuf(st, 'In'); break;
    case 'emrT': v = 'mutlaka ' + (num === 1 ? st : tsuf(st, 'In')); break;
  }
  return `${gl} ${v}`;
}

/* ---- Emsile-i muttaride bölümleri ---- */
function emsile(root, bab, opt){
  opt = opt || {};
  const [a, b, c] = [...root], B = BAB[bab], pv = VV[B.p], iv = VV[B.i];
  const mz = a+F+b+pv+c, mzM = a+D+b+Ki+c, mu = a+S+b+iv+c, muM = a+S+b+F+c;
  const muz = (si, suf, pass, pre) => (pre || '') + PRE[si] + (pass ? D : F) + join(pass ? muM : mu, suf[si]);
  const hz = (B.i === 'u' ? 'اُ' : 'اِ') + a+S+b+iv+c;
  const EMR = [null, , , , , , , S, F+'ا', D+'وا', Ki+'ي', F+'ا', S+'نَ'];
  const EMR_SK = [null, , , , , , , F+'نَّ', F+'انِّ', D+'نَّ', Ki+'نَّ', F+'انِّ', S+'نَانِّ'];
  const zm = (B.i === 'i' ? 'مَ'+a+S+b+Ki+c : 'مَ'+a+S+b+F+c);
  const M = MODEL[root], lazim = M && M.lazim;
  const sec = [];
  const add = (key, tr, ar, kip, mood, sigas, fn, trk, pass) => { if(pass && lazim) return; sec.push({ key, tr, ar, kip, mood, rows: sigas.map(si => ({ si, f: fn(si), t: M ? trVerb(M.tr, trk, si, pass) : '' })) }) };
  /* Sıra: medrese tertibi (muhtelife ile uyumlu). Her form müsbet/meçhûl ikili verilir. */
  add('mazi', 'Fiil-i mâzî müsbet ma‘lûm', 'الفعل الماضي المثبت المعلوم', 'mâzî', 'mebnî', ALL, si => join(mz, MAZI[si]), 'past');
  add('maziM', 'Fiil-i mâzî müsbet meçhûl', 'الفعل الماضي المثبت المجهول', 'mâzî meçhûl', 'mebnî', ALL, si => join(mzM, MAZI[si]), 'past', true);
  add('maziN', 'Fiil-i mâzî menfî ma‘lûm', 'الفعل الماضي المنفي المعلوم', 'mâzî menfî', 'mebnî', ALL, si => 'مَا ' + join(mz, MAZI[si]), 'pastNeg');
  add('maziMN', 'Fiil-i mâzî menfî meçhûl', 'الفعل الماضي المنفي المجهول', 'mâzî menfî meçhûl', 'mebnî', ALL, si => 'مَا ' + join(mzM, MAZI[si]), 'pastNeg', true);
  add('muz', 'Fiil-i muzâri‘ müsbet ma‘lûm', 'الفعل المضارع المثبت المعلوم', 'muzâri‘', 'merfû', ALL, si => muz(si, MERFU), 'aor');
  add('muzM', 'Fiil-i muzâri‘ müsbet meçhûl', 'الفعل المضارع المثبت المجهول', 'muzâri‘ meçhûl', 'merfû', ALL, si => muz(si, MERFU, true), 'aor', true);
  add('muzN', 'Fiil-i muzâri‘ menfî ma‘lûm (nefy-i hâl)', 'الفعل المضارع المنفي المعلوم', 'muzâri‘ menfî', 'merfû', ALL, si => muz(si, MERFU, false, 'لَا '), 'aorNeg');
  add('muzMN', 'Fiil-i muzâri‘ menfî meçhûl', 'الفعل المضارع المنفي المجهول', 'muzâri‘ menfî meçhûl', 'merfû', ALL, si => muz(si, MERFU, true, 'لَا '), 'aorNeg', true);
  add('lam', 'Cahd (nefy-i mâzî bi-lem) ma‘lûm', 'الجحد المطلق بـ«لم» المعلوم', 'cahd', 'meczûm', ALL, si => muz(si, MECZUM, false, 'لَمْ '), 'pastNeg');
  add('lamM', 'Cahd meçhûl', 'الجحد المطلق بـ«لم» المجهول', 'cahd meçhûl', 'meczûm', ALL, si => muz(si, MECZUM, true, 'لَمْ '), 'pastNeg', true);
  add('lamma', 'Cahd-ı müstağrak (nefy-i mâzî bi-lemmâ) ma‘lûm', 'الجحد المستغرق بـ«لمّا» المعلوم', 'cahd-ı müstağrak', 'meczûm', ALL, si => muz(si, MECZUM, false, 'لَمَّا '), 'lammaNeg');
  add('lammaM', 'Cahd-ı müstağrak meçhûl', 'الجحد المستغرق بـ«لمّا» المجهول', 'cahd-ı müstağrak meçhûl', 'meczûm', ALL, si => muz(si, MECZUM, true, 'لَمَّا '), 'lammaNeg', true);
  add('lan', 'Nefy-i istikbâl bi-len (te’kîd-i nefy) ma‘lûm', 'نفي المستقبل بـ«لن» المعلوم', 'lenli muzâri‘', 'mansûb', ALL, si => muz(si, MANSUB, false, 'لَنْ '), 'futNeg');
  add('lanM', 'Nefy-i istikbâl bi-len meçhûl', 'نفي المستقبل بـ«لن» المجهول', 'lenli muzâri‘ meçhûl', 'mansûb', ALL, si => muz(si, MANSUB, true, 'لَنْ '), 'futNeg', true);
  add('emrG', 'Emr-i gâib ve mütekellim ma‘lûm', 'الأمر الغائب والمتكلم المعلوم', 'emr-i gâib', 'meczûm', [1,2,3,4,5,6,13,14], si => muz(si, MECZUM, false, 'لِ'), 'emrG');
  add('emrGM', 'Emr-i meçhûl', 'الأمر المجهول', 'emr-i meçhûl', 'meczûm', ALL, si => muz(si, MECZUM, true, 'لِ'), 'emrG', true);
  add('nehy', 'Nehy ma‘lûm (gâib ve hâzır)', 'النهي المعلوم', 'nehiy', 'meczûm', ALL, si => muz(si, MECZUM, false, 'لَا '), 'nehy');
  add('nehyM', 'Nehy meçhûl', 'النهي المجهول', 'nehiy meçhûl', 'meczûm', ALL, si => muz(si, MECZUM, true, 'لَا '), 'nehy', true);
  add('emr', 'Emr-i hâzır', 'الأمر الحاضر', 'emr-i hâzır', 'mebnî', HAZIR, si => join(hz, EMR[si]), 'emr');
  add('tekS', 'Muzâri‘ bi-nûni’t-te’kîdi’s-sakîle', 'المضارع المؤكد بالنون الثقيلة', 'nûn-ı tekîd-i sakîle', 'mebnî', ALL, si => 'لَ' + PRE[si] + F + mu + SAKILE[si], 'fut');
  add('tekH', 'Muzâri‘ bi-nûni’t-te’kîdi’l-hafîfe', 'المضارع المؤكد بالنون الخفيفة', 'nûn-ı tekîd-i hafîfe', 'mebnî', [1,3,4,7,9,10,13,14], si => 'لَ' + PRE[si] + F + mu + HAFIFE[si], 'fut');
  add('emrT', 'Emr-i hâzır bi-nûni’t-te’kîdi’s-sakîle', 'الأمر المؤكد بالنون الثقيلة', 'emr-i hâzır tekîdli', 'mebnî', HAZIR, si => hz + EMR_SK[si], 'emrT');
  // isimler
  const nf = M ? tsuf(M.tr.s, 'An') : '', nm = M && M.tr.ps ? tsuf(M.tr.ps, 'An') : '';
  const isim = (key, tr, ar, kip, forms, gl, note) => sec.push({ key, tr, ar, kip, isim: true, note, rows: forms.map((f, i) => ({ f, lbl: gl[i], t: '' })) });
  const G6 = ['Müfred müzekker', 'Tesniye müzekker', 'Cem‘-i müzekker sâlim', 'Müfred müennes', 'Tesniye müennes', 'Cem‘-i müennes sâlim'];
  const fa = a+F+'ا'+b+Ki+c, mf = 'مَ'+a+S+b+D+'و'+c;
  const six = st => [st+UN, st+F+'انِ', st+D+'ونَ', st+F+'ةٌ', st+F+'تَانِ', st+F+'اتٌ'];
  isim('fail', 'İsm-i fâil', 'اسم الفاعل', 'ism-i fâil', six(fa), G6, (bab === 4 || bab === 6 ? 'Bu bâbda vasıf çoğunlukla sıfat-ı müşebbehe ile gelir (كَرِيمٌ gibi). ' : '') + (nf ? `Mânâ: “${nf}”.` : ''));
  if(!lazim) isim('meful', 'İsm-i mef‘ûl', 'اسم المفعول', 'ism-i mef‘ûl', six(mf), G6, nm ? `Mânâ: “${nm}”.` : '');
  isim('zaman', 'İsm-i zaman ve mekân', 'اسم الزمان والمكان', 'ism-i zaman-mekân', [zm+UN, zm+F+'انِ', 'مَ'+a+F+'ا'+b+Ki+c+D], ['Müfred', 'Tesniye', 'Cem‘ (mekesser)'], `Kalıp: ${B.i === 'i' ? 'مَفْعِلٌ (muzâri‘de ayn’ül-fiil kesreli olduğu için)' : 'مَفْعَلٌ'}.` + (M ? ` Mânâ: “${tsuf(M.tr.s, 'mA')} yeri / zamanı”.` : ''));
  const al1 = 'مِ'+a+S+b+F+c, al3 = 'مِ'+a+S+b+F+'ا'+c;
  isim('alet', 'İsm-i âlet', 'اسم الآلة', 'ism-i âlet', [al1+UN, al1+F+'انِ', al1+F+'ةٌ', al1+F+'تَانِ', al3+UN, al3+F+'انِ', 'مَ'+a+F+'ا'+b+Ki+c+D, 'مَ'+a+F+'ا'+b+Ki+'ي'+c+D], ['مِفْعَلٌ — müfred', 'tesniye', 'مِفْعَلَةٌ — müfred', 'tesniye', 'مِفْعَالٌ — müfred', 'tesniye', 'Cem‘ (مَفَاعِلُ)', 'Cem‘ (مَفَاعِيلُ)'], M ? `Mânâ: “${tsuf(M.tr.s, 'mA')} âleti”.` : '');
  const tf = 'أَ'+a+S+b+F+c, tfF = a+D+b+S+c+F+'ى';
  isim('tafdil', 'İsm-i tafdîl', 'اسم التفضيل', 'ism-i tafdîl', [tf+D, tf+F+'انِ', tf+D+'ونَ', 'أَ'+a+F+'ا'+b+Ki+c+D, tfF, a+D+b+S+c+F+'يَانِ', a+D+b+S+c+F+'يَاتٌ', a+D+b+F+c+UN], ['Müfred müzekker', 'Tesniye müzekker', 'Cem‘-i müzekker sâlim', 'Cem‘-i mükesser', 'Müfred müennes', 'Tesniye müennes', 'Cem‘-i müennes sâlim', 'Cem‘-i mükesser'], M ? `Mânâ: “en çok ${nf}”.` : '');
  isim('teaccub', 'Fiil-i teaccüb', 'فعلا التعجب', 'fiil-i teaccüb', ['مَا أَ'+a+S+b+F+c+F+'هُ', 'أَ'+a+S+b+Ki+c+S+' بِهِ'], ['مَا أَفْعَلَهُ', 'أَفْعِلْ بِهِ'], M ? `Mânâ: “Ne kadar çok ${tsuf(M.tr.s, 'DI')}!” — hayret bildirir.` : '');
  return sec;
}
/* Emsile-i muhtelife: medrese tertibinde tek satır (her formun müsbet/meçhûlü eşli;
   nefy-i hâl = lâ ile muzâri‘, nehy gâib/hâzır ayrı, üç te’kîd de zincirde). */
function muhtelife(root, bab, sec){
  const find = k => sec.find(x => x.key === k);
  const g = k => { const s = find(k); return s ? s.rows[0].f : null };
  const gsi = (k, si) => { const s = find(k); if(!s) return null; const r = s.rows.find(x => x.si === si); return r ? r.f : null };
  const M = MODEL[root], masdar = M ? M.masdar : '', fa = g('fail'), mf = g('meful');
  const seq = [
    ['mazi', 'mâzî', g('mazi')], ['maziM', 'mâzî meçhûl', g('maziM')],
    ['muz', 'muzâri‘', g('muz')], ['muzM', 'muzâri‘ meçhûl', g('muzM')],
    ['_m', 'masdar', masdar || null],
    ['fail', 'ism-i fâil', fa && 'فَهُوَ ' + fa], ['meful', 'ism-i mef‘ûl', mf && 'وَذَاكَ ' + mf],
    ['maziN', 'mâzî menfî', g('maziN')], ['maziMN', 'mâzî menfî meçhûl', g('maziMN')],
    ['lam', 'cahd (lem)', g('lam')], ['lamM', 'cahd meçhûl', g('lamM')],
    ['lamma', 'cahd-ı müstağrak (lemmâ)', g('lamma')], ['lammaM', 'cahd-ı müstağrak meçhûl', g('lammaM')],
    ['muzN', 'nefy-i hâl (lâ)', g('muzN')], ['muzMN', 'nefy-i hâl meçhûl', g('muzMN')],
    ['lan', 'te’kîd-i nefy (len)', g('lan')], ['lanM', 'te’kîd-i nefy meçhûl', g('lanM')],
    ['emrG', 'emr-i gâib', g('emrG')], ['emrGM', 'emr-i gâib meçhûl', gsi('emrGM', 1)],
    ['nehy', 'nehy-i gâib', gsi('nehy', 1)], ['nehyM', 'nehy-i gâib meçhûl', gsi('nehyM', 1)],
    ['emr', 'emr-i hâzır', g('emr')],
    ['nehy', 'nehy-i hâzır', gsi('nehy', 7)], ['nehyM', 'nehy-i hâzır meçhûl', gsi('nehyM', 7)],
    ['tekS', 'te’kîd (nûn-ı sakîle)', g('tekS')], ['tekH', 'te’kîd (nûn-ı hafîfe)', g('tekH')], ['emrT', 'te’kîdli emir', g('emrT')],
    ['zaman', 'ism-i zaman-mekân', g('zaman')], ['alet', 'ism-i âlet', g('alet')],
    ['teaccub', 'fiil-i teaccüb', g('teaccub')], ['tafdil', 'ism-i tafdîl', g('tafdil')]
  ];
  return seq.map(([k, ad, f]) => f ? { k, ad, f } : null).filter(Boolean);
}

/* ======================================================================
   ARALIKLI TEKRAR (SM-2 benzeri) — LS 'medrese.srs'
   ====================================================================== */
const SRS = {
  all(){ return LS.get('medrese.srs', {}) },
  save(o){ LS.set('medrese.srs', o) },
  grade(id, ok, tag){
    const o = SRS.all(), r = o[id] || { n: 0, ef: 2.5, iv: 0, due: today(), ok: 0, bad: 0, tag };
    r.tag = tag; r.last = ok ? 1 : 0; r.seen = today();
    if(ok){ r.ok++; r.n++; r.iv = r.n === 1 ? 1 : r.n === 2 ? 3 : Math.round(r.iv * r.ef); r.ef = Math.min(2.8, r.ef + 0.1) }
    else { r.bad++; r.n = 0; r.iv = 0; r.ef = Math.max(1.3, r.ef - 0.2) }
    r.due = today() + r.iv; o[id] = r; SRS.save(o);
  },
  due(){ const o = SRS.all(), t = today(); return Object.keys(o).filter(k => o[k].due <= t) },
  wrong(){ const o = SRS.all(); return Object.keys(o).filter(k => o[k].last === 0) }
};

/* ======================================================================
   SORU ÜRETİMİ — kimlikten yeniden kurulur: tip|kök|bâb|bölüm|sîga
   ====================================================================== */
const HV = { a: 'fethalı', i: 'kesreli', u: 'dammeli' };
const TAGS = { siga: 'Sîga tespiti', kip: 'Kip ve zaman', cekim: 'Çekim (doğru kalıbı bulma)', bab: 'Bâb tespiti', turkce: 'Mânâ (Türkçesi)' };
const MODEL_ROOTS = Object.keys(MODEL);
function secOf(root, bab, key){ return emsile(root, bab).find(s => s.key === key) }
function makeQ(id){
  const [tip, root, bab0, key, si0] = id.split('|'), bab = +bab0, si = +si0;
  if(tip === 'kitap' || tip === 'yds' || tip === 'mo' || tip === 'mk') return extQ(id);
  if(tip === 'bab'){
    const sec = emsile(root, bab), f = sec[0].rows[0].f + '  ' + sec.find(s => s.key === 'muz').rows[0].f;
    return { id, tag: 'bab', soru: 'Bu fiil hangi bâbdandır?', kelime: f, secenek: [1,2,3,4,5,6].map(n => ({ v: n, t: `${BAB[n].ad} <span lang="ar">${BAB[n].ar}</span>` })), dogru: bab,
      aciklama: `Mâzîde ayn’ül-fiil ${HV[BAB[bab].p]}, muzâride ${HV[BAB[bab].i]}: ${BAB[bab].ad} bâbı (${BAB[bab].ar}).` };
  }
  const S = secOf(root, bab, key); if(!S) return null;
  const row = S.rows.find(r => r.si === si) || S.rows[0];
  if(tip === 'siga'){
    const opts = shuffle([si, ...shuffle(S.rows.map(r => r.si).filter(x => x !== si && S.rows.find(r => r.si === x).f !== row.f)).slice(0, 3)]);
    return { id, tag: 'siga', soru: 'Bu kelimenin sîgası hangisidir?', kelime: row.f, alt: S.tr, secenek: opts.map(x => ({ v: x, t: `${SIGA[x][0]} <span lang="ar">(${SIGA[x][1]})</span>` })), dogru: si,
      aciklama: `${row.f}: ${S.tr}, ${SIGA[si][0]} (${SIGA[si][1]}).` + (row.t ? ` Türkçesi: “${row.t}”.` : '') + (S.rows.filter(r => r.f === row.f).length > 1 ? ' Not: Bu kalıp başka bir sîgayla aynı yazılır; bağlamdan ayırt edilir.' : '') };
  }
  if(tip === 'kip'){
    const all = emsile(root, bab).filter(s => !s.isim), others = shuffle(all.filter(s => s.key !== key && !s.rows.some(r => r.f === row.f))).slice(0, 3);
    const opts = shuffle([S, ...others]);
    return { id, tag: 'kip', soru: 'Bu kelime hangi kiptir?', kelime: row.f, secenek: opts.map(s => ({ v: s.key, t: `${s.tr} <span lang="ar">${s.ar}</span>` })), dogru: key,
      aciklama: `${row.f}: ${S.tr} (${S.ar}), ${SIGA[si][0]}. İ‘râb/binâ: ${S.mood}.` };
  }
  if(tip === 'cekim'){
    const opts = shuffle([row, ...shuffle(S.rows.filter(r => r.f !== row.f)).slice(0, 3)]);
    return { id, tag: 'cekim', soru: `${secOf(root, bab, 'mazi').rows[0].f} fiilinin <b>${S.tr}</b> kipinde <b>${SIGA[si][0]}</b> (${SIGA[si][1]}) sîgası hangisidir?`, secenek: opts.map(r => ({ v: r.f, t: `<span lang="ar" class="ar2">${r.f}</span>` })), dogru: row.f,
      aciklama: `Doğrusu ${row.f}.` + (row.t ? ` “${row.t}”.` : '') };
  }
  if(tip === 'turkce' && row.t){
    const opts = shuffle([row, ...shuffle(S.rows.filter(r => r.t && r.t !== row.t)).slice(0, 3)]);
    return { id, tag: 'turkce', soru: 'Bu kelimenin Türkçesi hangisidir?', kelime: row.f, secenek: opts.map(r => ({ v: r.t, t: esc(r.t) })), dogru: row.t, aciklama: `${row.f}: “${row.t}” (${S.tr}).` };
  }
  return null;
}
function newIds(n, scope){
  const ids = [], keys = ['mazi','muz','maziM','muzM','lan','lam','lamma','emr','nehy','emrG','tekS','maziN','muzN'];
  for(let k = 0; k < n * 3 && ids.length < n; k++){
    const root = scope && scope.root || pick(MODEL_ROOTS), bab = scope && scope.bab || MODEL[root].bab;
    const key = scope && scope.key || pick(keys), S = secOf(root, bab, key); if(!S) continue;
    const si = pick(S.rows).si, tip = pick(['siga', 'siga', 'kip', 'cekim', 'turkce']);
    const id = [tip, root, bab, key, si].join('|');
    if(!ids.includes(id) && makeQ(id)) ids.push(id);
  }
  return ids;
}

/* ======================================================================
   ARAYÜZ
   ====================================================================== */
const V = $('#v');
const bar = (title, back) => `<div class="mh"><button class="gyv ib" ${olay('barGeri', back || '')} aria-label="Geri">‹</button><b>${title}</b><span class="sp"></span><a class="chip" href="#/tekrar" title="Bugünün tekrarı">Tekrar <i>${SRS.due().length}</i></a></div>`;
/* Düğme olayları (olay.js): HTML içine onclick yazılmaz */
Olay({ go(h){ go(h) }, barGeri(b){ if(b && !b.includes('.html')) geriGit(b); else location.href = b || 'index.html' },
  perde(e){ if(e.target === this) this.classList.add('hide') }, kaynakAc(){ $('#src').classList.remove('hide'); return false }, kaynakKapat(){ $('#src').classList.add('hide') },
  ayetAc(h){ $('#sh').classList.add('hide'); go(h) }, vezinYine(){ go('/oyun/vezin'); route() }, yeniSet(){ setTimeout(route) }, irabYine(){ irabOyunu() }, babYine(){ babOyunu(true); return false },
  kuranKok(r){ kuranKok(r) }, kuranKokGor(r){ go('/kuran'); setTimeout(() => kuranKokAc(r), 300) } });
function go(h){ location.hash = h }
/* Geri düğmesi: bir önceki ekran zaten orasıysa geçmişte ona dönülür (kaldığın yer durur); değilse o ekran açılır. */
const IZ = [], YERI = {}; let ESKI = null, GERI = false, SONY = 0;
const yalinH = h => String(h || '').replace(/^#?\/?/, '');
function geriGit(h){ const o = IZ.length > 1 ? yalinH(IZ[IZ.length - 2]) : null; if(o !== null && (o === yalinH(h) || o.startsWith('calismalar'))) history.back(); else go(h) }
function izle(){ const h = yalinH(location.hash); if(ESKI !== null && ESKI !== h) YERI[ESKI] = SONY; GERI = IZ.length > 1 && IZ[IZ.length - 2] === h; if(GERI) IZ.pop(); else if(IZ[IZ.length - 1] !== h) IZ.push(h); ESKI = h }
addEventListener('scroll', () => { SONY = scrollY }, { passive: true });
function yerineDon(){ const y = GERI ? YERI[ESKI] || 0 : 0; GERI = false; if(y) scrollTo(0, y); SONY = y }
function hataEkrani(e){ try{ console.warn(e) }catch(x){} try{ V.innerHTML = bar('Bir sorun oluştu', '/') + '<div class="wrap"><div class="empty"><p><b>Bu sayfa açılırken bir sorun oluştu.</b></p><p class="lead">İlerlemeniz kayıtlı, kaybolmadı. Sayfayı yenileyin ya da ana sayfaya dönün.</p><p><button class="btn pri" id="hyen">Yenile</button> <a class="btn" href="#/">Ana sayfa</a></p></div></div>'; const y = $('#hyen'); if(y) y.onclick = () => location.reload() }catch(x){} }
function guvenliRoute(){ try{ izle(); const h0 = ESKI, r = route(); if(r && typeof r.then === 'function') Promise.resolve(r).then(() => { if(ESKI === h0) yerineDon() }, hataEkrani); else yerineDon() }catch(e){ hataEkrani(e) } }
addEventListener('hashchange', guvenliRoute);
addEventListener('unhandledrejection', e => { try{ e.preventDefault(); console.warn(e.reason) }catch(x){} });
/* ---- ders videosu (mini oynatıcı) ---- */
const KLASIK = ['emsile', 'bina', 'maksud', 'izzi', 'avamil', 'birgivi', 'izhar', 'zuruf', 'kavaid', 'ajurrumiyye', 'katr', 'serhkatr', 'kafiye'];
let VDATA = null, VP = { key: null, open: false, big: false };
const VIDKEY = h => { if(h[0] === 'emsile') return 'emsile'; if((h[0] === 'kitap' || h[0] === 'oku') && KLASIK.includes(h[1])) return h[1]; return null };
const DERS_LISTE = { izhar: 'PLUFT_YZ2pHv71kszU0PdBBsNcE9HrTj7P', zuruf: 'PLUFT_YZ2pHv6OSE_5zcdx0q4iDIdrEExP', birgivi: 'PLUFT_YZ2pHv7tvTbDhX8Nzs4jf72z-XaB', emsile: 'PLUFT_YZ2pHv5pjh2ZMt7BJ-1beuXGKOth', bina: 'PLUFT_YZ2pHv51Rn2jzRzJ1iPMrRcyUl9C', maksud: 'PLUFT_YZ2pHv7TVNi9bD9yrYVqTpBLqkbw', izzi: 'PLUFT_YZ2pHv6MpTMupA0fxtPL0XY8Slgs', avamil: 'PLUFT_YZ2pHv5jiqfMYytJAcKkgSFx_CH5', katr: 'PLUFT_YZ2pHv7MZgzym0gi8qazfVeaEBHA', serhkatr: 'PLUFT_YZ2pHv7MZgzym0gi8qazfVeaEBHA' };
async function vidListe(k){ if(DERS_LISTE[k]) return { liste: DERS_LISTE[k] }; try{ VDATA = VDATA || await fetch('data/videolar.json', { cache: 'no-cache' }).then(r => r.json()) }catch(e){ VDATA = {} } const d = (VDATA.dersler || {})[k]; return d && (d.liste || d.video) ? d : null }
function vidKur(h){
  const k = VIDKEY(h); let btn = $('#vpBtn'), box = $('#vp');
  if(!btn){ document.body.insertAdjacentHTML('beforeend', `<button id="vpBtn" aria-label="Ders videosu"><span>▶</span> Ders</button><div id="vp" class="hide"><div class="vph"><b>Ders videosu</b><button data-a="buyut" aria-label="Büyüt/küçült">⤢</button><button data-a="kapat" aria-label="Kapat">✕</button></div><div class="vpb"></div></div>`); btn = $('#vpBtn'); box = $('#vp');
    btn.onclick = () => VP.open ? vidKapat() : vidAc();
    box.querySelector('[data-a=kapat]').onclick = vidKapat;
    box.querySelector('[data-a=buyut]').onclick = () => { VP.big = !VP.big; box.classList.toggle('big', VP.big) }; }
  if(!k) document.body.classList.remove('vpVar');
  if(!k){ btn.classList.add('hide'); vidKapat(); VP.key = null; return }
  if(VP.key !== k){ vidKapat(); VP.key = k; btn.classList.add('hide'); document.body.classList.remove('vpVar'); vidListe(k).then(d => { if(VP.key === k && d){ btn.classList.remove('hide'); document.body.classList.add('vpVar') } }) }
  else if(!btn.dataset.yok) { vidListe(k).then(d => { if(d){ btn.classList.remove('hide'); document.body.classList.add('vpVar') } }) }
}
async function vidAc(){
  const box = $('#vp'), b = box.querySelector('.vpb'), d = await vidListe(VP.key);
  VP.open = true; $('#vpBtn').classList.add('on'); $('#vpBtn').innerHTML = '<span>■</span> Kapat'; box.classList.remove('hide');
  const src = d ? (d.liste ? `https://www.youtube-nocookie.com/embed/videoseries?list=${encodeURIComponent(d.liste)}&rel=0&playsinline=1&origin=${encodeURIComponent(location.origin)}` : `https://www.youtube-nocookie.com/embed/${encodeURIComponent(d.video)}?rel=0&playsinline=1&origin=${encodeURIComponent(location.origin)}`) : '';
  b.innerHTML = src ? `<iframe src="${src}" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen referrerpolicy="strict-origin-when-cross-origin" title="Ders videosu"></iframe>` : '<p class="vpe">Bu dersin video listesi yakında eklenecek.</p>';
}
function vidKapat(){ const box = $('#vp'); if(!box) return; VP.open = false; box.classList.add('hide'); box.querySelector('.vpb').innerHTML = ''; const b = $('#vpBtn'); b.classList.remove('on'); b.innerHTML = '<span>▶</span> Ders' }

function route(){
  sesDur();
  if(window.Kelime) Kelime.close(); const sh = $('#sh'); if(sh) sh.classList.add('hide');
  const ham = (location.hash || '#/').slice(2).split('/');
  let h = ham.map(x => (window.mihrabCoz || decodeURIComponent)(x));
  if(h.some((x, i) => ham[i] && !x)) h = ['']; /* bozuk adres: Medrese ana ekranı */
  scrollTo(0, 0);
  const [p0, p1, p2, p3, p4] = h;
  if((['calisma', 'oku', 'kitap'].includes(p0) && CALISMA.includes(p1)) || (p0 === 'emsile' && p1 !== 'alistirma')) return void location.replace('medreseler.html#eski/' + h.join('/'));
  vidKur(h);
  if(!p0) return home();
  if(p0 === 'kitap') return kitap(p1);
  if(p0 === 'emsile') return p1 === 'alistirma' ? alistirma({ scope: 'emsile' }) : emsileOku();
  if(p0 === 'tekrar') return YUK.then(() => alistirma({ scope: 'tekrar' }));
  if(p0 === 'yanlislar') return YUK.then(yanlislar);
  if(p0 === 'rapor') return YUK.then(rapor);
  if(p0 === 'oyun' && p1 === 'vezin') return vezinOyunu();
  if(p0 === 'oyun') return babOyunu(p1 === 'hizli');
  if(p0 === 'yol') return yolSayfa(p1);
  if(p0 === 'oyunlar') return oyunlar();
  if(p0 === 'ilimler') return ilimler();
  if(p0 === 'calismalar') return calismalar(p1);
  if(p0 === 'calisma') return calisma(p1, p2);
  if(p0 === 'oku') return p2 === 'alistirma' ? kitapAlistirma(p1) : kitapOku(p1, p2);
  if(p0 === 'yds') return yds(p1, p2);
  if(p0 === 'modern') return modern(p1, p2);
  if(p0 === 'gunluk') return gunluk();
  if(p0 === 'irab') return irabOyunu();
  if(p0 === 'harita') return harita();
  if(p0 === 'kuran') return Number.isInteger(+p1) && +p1 >= 1 && +p1 <= 114 ? kuranSure(+p1, +p2 || 0, p3 ? +p3 : null) : kuranListe();
  if(p0 === 'kk') return window.KK ? KK.route(p1, p2, p3, p4) : void setTimeout(guvenliRoute, 60);
  home();
}

/* ---- ana ekran ---- */
/* ---- Ana sayfa ----
   Dünya Medreseleri'nin kaydı (localStorage "medreseler") burada yalnız OKUNUR, hiç yazılmaz. Kitap adları medrese-ana-veri.js'ten gelir. */
const MDVS = () => window.MDV || { M: 15, I: [], K: {} };
const guvenli = s => String(s == null ? '' : s).replace(/[&<>"']/g, c => '&#' + c.charCodeAt(0) + ';');
function dersKaydi(){
  let D = {}; try{ D = JSON.parse(localStorage.getItem('medreseler')) || {} }catch(e){}
  const n = (x, dizi) => dizi ? Array.isArray(x) ? x : [] : x && typeof x === 'object' ? x : {}, K = MDVS().K;
  D = { d: n(D.d), t: n(D.t), pl: n(D.pl, 1), hl: n(D.hl, 1), son: n(D.son, 1), sk: D.sk, ms: D.ms, mz: D.mz };
  const okunan = k => Object.keys(n(D.t[k])).length, yuzde = k => D.d[k] === 2 ? 100 : K[k] && K[k][3] ? Math.min(100, Math.round(okunan(k) / K[k][3] * 100)) : 0;
  const bas = k => K[k] && (D.d[k] || okunan(k)), acik = Object.keys(K).filter(k => bas(k) && D.d[k] !== 2), biten = Object.keys(K).filter(k => D.d[k] === 2);
  let su = D.sk || D.son[0]; if(!K[su] || D.d[su] === 2) su = null;
  return { D, K, okunan, yuzde, acik, biten, su, var: !!(acik.length || biten.length || su || D.ms) };
}
const MD_AR = { kuran: 'القرآن', sarf: 'الصرف', nahiv: 'النحو', dil: 'اللغة', belagat: 'البلاغة', mantik: 'المنطق', fikih: 'الفقه', usul: 'الأصول', akaid: 'العقيدة', hadis: 'الحديث', tefsir: 'التفسير', adab: 'الآداب' };
/* İlim dalları: [kemer rengi, kemerdeki yazı, tek cümlelik tanım] */
const MD_ILIM = {
  kuran: ['#0e5a43', 'عِلْمُ التَّجْوِيد', 'Kur’an’ı harflerinin hakkını vererek okuma ilmi'],
  sarf: ['#1d5b48', 'عِلْمُ الصَّرْف', 'Kelimenin yapısını ve çekimini öğreten ilim'],
  nahiv: ['#6b4a2a', 'عِلْمُ النَّحْو', 'Kelimenin cümledeki yerini ve sonunun hâlini öğreten ilim'],
  dil: ['#1f5b6e', 'اللُّغَةُ وَالْأَدَب', 'Okuma, kelime bilgisi ve Arap edebiyatı metinleri'],
  belagat: ['#6a2c56', 'عِلْمُ الْبَلَاغَة', 'Sözü yerinde ve güzel söyleme ilmi'],
  mantik: ['#4e2b66', 'عِلْمُ الْمَنْطِق', 'Doğru düşünmenin ve delil getirmenin kaideleri'],
  fikih: ['#7a2e26', 'عِلْمُ الْفِقْه', 'İbadet ve muamelât hükümleri, mezhep mezhep'],
  usul: ['#5b4a7a', 'أُصُولُ الْفِقْه', 'Hükümlerin delillerden nasıl çıkarıldığını öğreten ilim'],
  akaid: ['#24406a', 'عِلْمُ الْعَقِيدَة', 'İman esasları ve delilleri'],
  hadis: ['#8a6a2c', 'عِلْمُ الْحَدِيث', 'Hadis metinleri ve hadis usûlü'],
  tefsir: ['#1f5b6e', 'عِلْمُ التَّفْسِير', 'Kur’an’ın mânâsını açıklama ilmi ve usûlü'],
  adab: ['#8a3b12', 'الْأَخْلَاقُ وَالْآدَاب', 'Güzel ahlâk, ilim âdâbı ve nefis terbiyesi']
};
/* kemerli kart */
const mdKart = (h, renk, ar, ad, alt, mt) => `<a class="md-k" style="--r:${renk}" href="${h}"><span class="rk mx-kemerli" lang="ar">${ar}<i class="mx-rim"></i></span><span class="ic"><b>${ad}</b><small>${alt}</small>${mt ? `<span class="md-mt">${mt}</span>` : ''}</span><span class="ok">›</span></a>`;
function home(){
  const k = mdKart, X = dersKaydi(), V0 = MDVS(), due = SRS.due().length, wr = SRS.wrong().length, kk = window.KK && KK.due() || 0, su = X.su, b = su && X.K[su];
  const s = (h, ad, alt) => `<a class="md-dv" href="${h}"><span><b>${ad}</b><small>${alt}</small></span><i aria-hidden="true">›</i></a>`;
  V.innerHTML = `<div class="mh"><button class="gyv ib" ${olay('barGeri', '')} aria-label="Geri">‹</button><b>Medrese</b></div><div class="wrap md-ana">
   <div class="md-bas"><div class="hero-ar" lang="ar">المَدْرَسَة</div><p>Asırlardır okunan kitaplar, usûlüyle ve sırasıyla</p></div>
   <div class="md-l bir">${k('medreseler.html', '#13553d', 'المَدَارِس', 'Dünya Medreseleri', 'Deobend’den Ezher’e, Karaviyyîn’den Doğu medreselerine: sınıf sınıf kitaplar', `${V0.M} medrese · ${Object.keys(V0.K).length} kitap`)}</div>
   ${b ? s('medreseler.html#devam', 'Kaldığın yerden devam et', b[0] + (b[3] && X.okunan(su) ? ` · ${X.okunan(su)} / ${b[3]} ünite okundu` : '')) : X.var ? '' : s('medreseler.html#rehber', 'Nereden başlayayım?', 'Üç soruya cevap ver, ilk kitabını gösterelim')}
   <div class="md-l bir">${k('#/ilimler', '#24406a', 'العُلُوم', 'İlim Dalları', 'Fıkıh, hadis, tefsir, akaid, nahiv… her ilmin kitapları baştan sona sırayla', V0.I.length + ' ilim' + (X.biten.length ? ` · ${X.biten.length} kitap bitti` : ''))}</div>
   <h2 class="md-h">Hazırladığımız kitaplar</h2><a class="cl-a" href="#/calismalar"><span class="cl-yg" aria-hidden="true"><img src="img/kapak/a-yesil.webp" alt=""><img src="img/kapak/b-bordo.webp" alt=""><img src="img/kapak/c-lacivert.webp" alt=""></span><span class="cl-b"><b>Yaptığımız Çalışmalar</b><small>Şerhli ve temrinli ${CALISMALAR.reduce((n, c) => n + c[4].length, 0)} kitap</small></span><em aria-hidden="true">›</em></a>
   <h2 class="md-h">Kur’an ve Arapça</h2><div class="md-l">
    ${k('#/kk', '#0e5a43', 'كَلِمَةً كَلِمَةً', 'Kelime Kelime Kur’an', 'Kelime anlamları, i‘râb çizelgeleri ve Kur’an sözlüğü', kk ? `Bugün ${kk} kelime tekrarı` : '114 sûre · 77.429 kelime')}
    ${k('safvet.html', '#7a2e26', 'صَفْوَةُ التَّفَاسِير', 'Safvetü’t-Tefâsîr Dirâsesi', 'Sâbûnî’nin tefsiri; meal, sarf, i‘râb ve kıraat ile', '114 sûre')}
    ${k('sesli.html?bolum=medrese', '#6b4a2a', 'مُتُونٌ مَسْمُوعَة', 'Sesli Mütûn', 'İlmî metinleri dinle, takip et, ezberle', 'Sesli Kitaplık')}
    ${k('diller.html#arapca', '#8a4b2a', 'المُعَاصِرَة', 'Modern Arapça', 'Ders kitabı, YDS denemeleri ve sözlük', 'YDS Arapça · el-Lügat')}
   </div>
   <h2 class="md-h">Pekiştir</h2><div class="md-l">
    ${X.var || Object.keys(SRS.all()).length ? k('#/harita', '#13553d', 'التَّقَدُّم', 'Durumum', 'İlerlemen, yanlışların ve zayıf konuların', due ? `Bugün ${due} soru tekrarı` : wr ? wr + ' yanlış' : X.biten.length ? X.biten.length + ' kitap bitti' : '') : ''}
    ${k('#/oyunlar', '#5a6b2e', 'تَمَارِين', 'Alıştırmalar', 'Günün sorusu, i‘râb, bâb ve vezin', '')}
    ${k('yarisma.html?pano=med', '#8a6a2c', 'المُسَابَقَة', 'İlim Yarışması', 'Puanın, ünvanın ve Medrese sıralaması', '')}
   </div>
   <p class="foot">Hata görürseniz her ekrandaki <i>Hata bildir</i> bağlantısını kullanın.<br><a href="#" data-olay="kaynakAc">Kaynaklar ve lisans</a></p></div>`;
}
/* İlim Dalları (#/ilimler): on iki ilim, İhtisas'taki gibi yatay kartlar */
function ilimler(){
  const X = dersKaydi(), V0 = MDVS();
  V.innerHTML = bar('İlim Dalları', '/') + `<div class="wrap"><p class="cl-g">Bir ilim seç; kitapları kolaydan zora sırayla çıksın.</p><div class="md-l">${V0.I.map(([i, ad], n) => { const L = Object.keys(V0.K).filter(k => V0.K[k][2] === n), bt = L.filter(k => X.D.d[k] === 2).length, m = MD_ILIM[i] || ['#13553d', MD_AR[i] || '', '']; return mdKart('medreseler.html#i-' + i, m[0], m[1], ad, m[2], L.length + ' kitap' + (bt ? ` · ${bt} bitti` : '')) }).join('')}</div></div>`;
}
/* geri tuşuyla dönülünce kaldığın yer tazelensin */
addEventListener('pageshow', e => { if(!e.persisted) return; if(document.querySelector('.md-ana')) home(); else if(location.hash === '#/ilimler') ilimler() });
/* Çalışma kitapları tek kitap hâline getirildi (medreseler.html): eski adresler yeni kitabın aynı ünitesine gider */
function TEKK(id){ return { ajurrumiyye: 'acur', kavaid: 'kavirab' }[id] || id }
/* ---- Yaptığımız çalışmalar: yalnız Medrese bölümünde hazırladığımız kitaplar (çalışma kitapları ve geniş şerhliler), raf raf ----
   Yeni kitap hazırlanınca ilgili rafa bir satır eklenir: [adres, ad, Arapça ad, ünite sayısı] */
const cKitap = (id, n) => { const b = BOOKS.find(x => x.id === id); return ['medreseler.html#k-' + TEKK(id), b.ad, b.ar, n] };
const cSerh = (id, ad, ar, n) => ['medreseler.html#k-' + id, ad, ar, n];
const CALISMALAR = [
  ['sarf', 'Sarf', 'الصرف', '#1d5b48', [cKitap('emsile', 30), cKitap('bina', 44), cKitap('maksud', 29), cKitap('izzi', 26), cSerh('mizan', 'Mîzânü’s-Sarf', 'ميزان الصرف', 20), cSerh('munsaib', 'Münşaib', 'المنشعب', 14), cSerh('safve', 'Safvetü’l-Mesâdir', 'صفوة المصادر', 16), cSerh('penc', 'Penc Genc', 'پنج گنج', 43), cSerh('siga', 'İlmü’s-Sîga', 'علم الصيغة', 47), cSerh('sarfmir', 'Sarf-ı Mîr', 'صرف مير', 49), cSerh('lamiye', 'Lâmiyyetü’l-ef‘âl', 'لامية الأفعال', 35), cSerh('fusulekb', 'Fusûl-i Ekberî', 'فصول اکبری', 51)], 'yesil'],
  ['nahiv', 'Nahiv', 'النحو', '#6b4a2b', [cKitap('avamil', 22), cKitap('birgivi', 21), cKitap('izhar', 25), cKitap('zuruf', 13), cKitap('kavaid', 40), cKitap('ajurrumiyye', 20), cKitap('katr', 31), cKitap('kafiye', 74), cSerh('nmir', 'Nahv-i Mîr', 'نحو مير', 28), cSerh('serhmie', 'Şerhu Mieti Âmil', 'شرح مائة عامل', 28), cSerh('hnahv', 'Hidâyetü’n-nahv', 'هداية النحو', 87), cSerh('nacur', 'Nazmü’l-Âcurrûmiyye', 'نظم الآجرومية', 33), cSerh('ezheriyye', 'Şerhu’l-Ezheriyye', 'شرح الأزهرية', 72), cSerh('samediyye', 'es-Samediyye', 'الفوائد الصمدية', 55), cSerh('mutem', 'Mütemmimetü’l-Âcurrûmiyye', 'متممة الآجرومية', 72)], 'kahve'],
  ['belagat', 'Belâgat', 'البلاغة', '#6a2c56', [cSerh('dbelaga', 'Dürûsü’l-belâga', 'دروس البلاغة', 60), cSerh('meani', 'Muhtasaru’l-Meânî', 'مختصر المعاني', 229)], 'mor'],
  ['mantik', 'Mantık', 'المنطق', '#4e2b66', [cSerh('tmantik', 'Teysîrü’l-Mantık', 'تيسير المنطق', 28), cSerh('mirkat', 'el-Mirkāt', 'المرقاة', 47)], 'siyah'],
  ['tecvid', 'Tecvid', 'التجويد', '#1f5b6e', [cSerh('tuhfe', 'Tuhfetü’l-Etfâl', 'تحفة الأطفال', 10), cSerh('cezeriyye', 'el-Cezeriyye', 'الجزرية', 24), cSerh('cemal', 'Cemâlü’l-Kur’ân', 'جمال القرآن', 21)], 'petrol'],
  ['akaid', 'Akaid', 'العقيدة', '#24406a', [cSerh('tahavi', 'el-Akîdetü’t-Tahâviyye', 'العقيدة الطحاوية', 18), cSerh('nehc', 'Nehcü’l-Enâm', 'نهج الأنام', 28), cSerh('berahin', 'Ümmü’l-Berâhîn', 'أم البراهين', 19)], 'lacivert'],
  ['fikih', 'Fıkıh', 'الفقه', '#6b1f2d', [cSerh('sefine', 'Sefînetü’n-Necât', 'سفينة النجاة', 22), cSerh('gaye', 'Metnü’l-Gāye', 'متن الغاية والتقريب', 65), cSerh('nurizah', 'Nûru’l-îzâh', 'نور الإيضاح', 68), cSerh('ahdari', 'Muhtasarü’l-Ahdarî', 'مختصر الأخضري', 36), cSerh('asmavi', 'el-Aşmâviyye', 'العشماوية', 28), cSerh('mursid', 'el-Mürşidü’l-muîn', 'المرشد المعين', 46), cSerh('safsalat', 'Sefînetü’s-salât', 'سفينة الصلاة', 24), cSerh('fethbab', 'Fethu bâbi’l-inâye', 'فتح باب العناية', 783), cSerh('kuduri', 'Muhtasarü’l-Kudûrî', 'مختصر القدوري', 500), cSerh('ihtiyar', 'el-Muhtâr ve el-İhtiyâr', 'الاختيار لتعليل المختار', 527), cSerh('minhactalib', 'Minhâcü’t-tâlibîn', 'منهاج الطالبين', 593)], 'bordo'],
  ['usul', 'Fıkıh usulü', 'أصول الفقه', '#1f5b6e', [cSerh('sasi', 'Usûlü’ş-Şâşî', 'أصول الشاشي', 70), cSerh('cem', 'Cem‘u’l-cevâmi‘', 'جمع الجوامع', 311)], 'petrol'],
  ['lugat', 'Lügat', 'اللغة', '#1f5b6e', [cSerh('nubihar', 'Nûbihar', 'نوبهار', 18)], 'petrol'],
  ['tefsir', 'Tefsir', 'التفسير', '#1d5b48', [cSerh('celaleyn', 'Tefsîrü’l-Celâleyn', 'تفسير الجلالين', 161), cSerh('nesefi', 'Tefsîrü’n-Nesefî', 'تفسير النسفي', 502)], 'yesil'],
  ['hadis', 'Hadis usûlü', 'مصطلح الحديث', '#7d5e1e', [cSerh('beykuni', 'el-Beykūniyye', 'البيقونية', 12), cSerh('nuhbe', 'Nüzhetü’n-nazar (Şerhu’n-Nuhbe)', 'نزهة النظر شرح نخبة الفكر', 60)], 'siyah'],
  ['hadiskitap', 'Hadis', 'الحديث', '#5a3a1a', [cSerh('bulug', 'Bulûğu’l-merâm', 'بلوغ المرام', 165), cSerh('erbain', 'Kırk Hadis (el-Erbaûn)', 'الأربعون النووية', 44)], 'kahve'],
  ['adab', 'Ahlâk ve âdâb', 'الآداب', '#6b1f2d', [cSerh('bhidaye', 'Bidâyetü’l-hidâye', 'بداية الهداية', 62)], 'bordo'],
];
function calismalar(k){
  const say = CALISMALAR.reduce((n, c) => n + c[4].length, 0);
  V.innerHTML = bar('Yaptığımız Çalışmalar', '/') + `<div class="wrap cls"><p class="cl-g">Medrese’de hazırladığımız ${say} kitap. Kitabı seç, ünite ünite şerhi, temrini ve cevaplarıyla çalış.</p>
   ${CALISMALAR.map(c => `<section id="c-${c[0]}" style="--r:${c[3]}"><h2><span>${c[1]}</span><span lang="ar">${c[2]}</span></h2><div class="cl-raf">${c[4].map((x, i) => `<a class="cl-kt" href="${x[0]}"><span class="cl-kp" lang="ar">${Cilt(x[2], '', c[2], x[0], c[5], { sus: 'acbd'[i % 4] })}</span><b>${x[1]}</b><small>${x[3]} ünite</small></a>`).join('')}</div></section>`).join('')}</div>`;
  const s = !GERI && CALISMALAR.some(c => c[0] === k) && $('#c-' + k); if(s) s.scrollIntoView();
}
function yolSayfa(y){
  if(!Object.prototype.hasOwnProperty.call(YOL, y)) return home();
  const rozet = LS.get('medrese.rozet', {}), B = BOOKS.filter(b => b.yol === y).sort((a, b) => a.sira - b.sira);
  V.innerHTML = bar(YOL[y] ? YOL[y][0] : 'Medrese', '/') + `<div class="wrap"><div class="hero"><div class="hero-ar" lang="ar">${YOL[y][1]}</div><p>Kitaplar medresedeki okunuş sırasıyla.</p></div>
   <div class="ylist">${B.map((b, i) => `<div class="ykw"><a class="yk" href="${CALISMA.includes(b.id) ? 'medreseler.html#k-' + TEKK(b.id) : '#/kitap/' + b.id}"><i>${i + 1}</i><span lang="ar">${b.ar}</span><b>${b.ad}</b><small>${rozet[b.id] ? '✦ bitirildi' : b.durum === 'hazir' ? 'açık' : 'yakında'}</small></a></div>`).join('')}</div></div>`;
}
function oyunlar(){
  V.innerHTML = bar('Alıştırmalar', '/') + `<div class="wrap"><div class="games">
   <button data-olay="go" data-oa='["/gunluk"]'><b>Günün sorusu</b><span lang="ar">سُؤَالُ الْيَوْم</span><small>Herkes aynı soruyu çözer</small></button>
   <button data-olay="go" data-oa='["/irab"]'><b>İ‘râb</b><span lang="ar">رفع؟ نصب؟</span><small>Kur’an âyetleriyle</small></button>
   <button data-olay="go" data-oa='["/oyun"]'><b>Bâb bul</b><span lang="ar">نَصَرَ؟ ضَرَبَ؟</span><small>Kur’an fiillerinden</small></button>
   <button data-olay="go" data-oa='["/oyun/vezin"]'><b>Vezin bul</b><span lang="ar">فَاعِل؟ مَفْعُول؟</span><small>En iyi: ${LS.get('medrese.vezinBest', 0)}/10</small></button>
   <button data-olay="go" data-oa='["/oyun/hizli"]'><b>Hızlı tur</b><span>60 saniye</span><small>En iyi: ${LS.get('medrese.babBest', 0)}</small></button></div></div>`;
}
/* ---- Vezin bul oyunu ---- */
const VEZIN = 'كاتِب فاعِل|شاكِر فاعِل|مَكْتُوب مَفْعُول|مَنْصُور مَفْعُول|رَحِيم فَعِيل|عَلِيم فَعِيل|غَفّار فَعّال|صَبّار فَعّال|مِفْتاح مِفْعال|مِحْراب مِفْعال|مَسْجِد مَفْعِل|مَنْزِل مَفْعِل|مَذْهَب مَفْعَل|مَكْتَب مَفْعَل|مِنْبَر مِفْعَل|أَكْبَر أَفْعَل|أَعْلَم أَفْعَل|كُبْرَى فُعْلَى|حُسْنَى فُعْلَى|رَحْمان فَعْلان|عَطْشان فَعْلان|إِسْلام إِفْعال|إِكْرام إِفْعال|تَعْلِيم تَفْعِيل|تَسْبِيح تَفْعِيل|مُجاهَدَة مُفاعَلَة|مُشاوَرَة مُفاعَلَة|اِنْقِلاب اِنْفِعال|اِنْكِسار اِنْفِعال|اِجْتِماع اِفْتِعال|اِخْتِلاف اِفْتِعال|تَكَبُّر تَفَعُّل|تَعَلُّم تَفَعُّل|تَعاوُن تَفاعُل|تَباعُد تَفاعُل|اِسْتِغْفار اِسْتِفْعال|اِسْتِخْراج اِسْتِفْعال|مُؤْمِن مُفْعِل|مُرْسِل مُفْعِل|مُعَلِّم مُفَعِّل|مُسَبِّح مُفَعِّل|مُسْتَغْفِر مُسْتَفْعِل|مُسْتَخْرِج مُسْتَفْعِل|مُجْتَهِد مُفْتَعِل|مُخْتَلِف مُفْتَعِل|كِتابَة فِعالَة|تِجارَة فِعالَة|مَساجِد مَفاعِل|مَنازِل مَفاعِل|عُلَماء فُعَلاء|شُعَراء فُعَلاء|مُكْرَم مُفْعَل|مُنْزَل مُفْعَل|مُكَرَّم مُفَعَّل|مُعَلَّم مُفَعَّل|مُقاتِل مُفاعِل|مُجاهِد مُفاعِل|مُتَكَلِّم مُتَفَعِّل|مُتَعَلِّم مُتَفَعِّل'.split('|').map(s => s.split(' '));
function vezinOyunu(){
  const tum = [...new Set(VEZIN.map(x => x[1]))];
  const sorular = shuffle(VEZIN).slice(0, 10); let i = 0, dogru = 0;
  const ciz = () => {
    if(i >= sorular.length){ const best = Math.max(LS.get('medrese.vezinBest', 0), dogru); LS.set('medrese.vezinBest', best);
      V.innerHTML = bar('Vezin bul', '/oyunlar') + `<div class="wrap" style="text-align:center"><h1>${dogru} / ${sorular.length}</h1><p class="lead">En iyi skorun: ${best}/10</p><p><button class="btn pri big" data-olay="vezinYine">Yeniden oyna</button> <a class="btn big" href="#/oyunlar">Oyunlar</a></p></div>`; return }
    const [k, v] = sorular[i]; const sec = shuffle([v, ...shuffle(tum.filter(x => x !== v)).slice(0, 3)]);
    V.innerHTML = bar('Vezin bul', '/oyunlar') + `<div class="wrap" style="text-align:center"><p class="lead">${i + 1} / ${sorular.length} · Doğru: ${dogru}</p><p class="lead">Bu kelime hangi vezindedir?</p><div lang="ar" style="font-size:52px;margin:18px 0">${k}</div><div class="vzs" style="display:grid;grid-template-columns:1fr 1fr;gap:10px">${sec.map(s => `<button class="btn big" lang="ar" style="font-size:26px" data-s="${s}">${s}</button>`).join('')}</div><p id="vzm" class="lead" style="min-height:2em"></p></div>`;
    V.querySelectorAll('[data-s]').forEach(b => b.onclick = () => { const ok = b.dataset.s === v; if(ok) dogru++;
      V.querySelectorAll('[data-s]').forEach(x => { x.disabled = true; if(x.dataset.s === v) x.classList.add('pri') });
      V.querySelector('#vzm').innerHTML = ok ? '✓ Doğru' : `✗ Doğrusu: <span lang="ar">${v}</span>`;
      setTimeout(() => { i++; ciz() }, ok ? 700 : 1500) });
  };
  ciz();
}
/* ---- kitap tanıtım ekranı ---- */
function kitap(id){
  const b = BOOKS.find(x => x.id === id); if(!b) return home();
  const T = b.tanitim, hedef = b.durum !== 'hazir' ? null : id === 'emsile' ? '/emsile' : id === 'kuran' ? '/kuran' : id === 'yds' ? 'diller.html#yds-ar' : id === 'modern' ? '/modern' : '/oku/' + id;
  const seen = LS.get('medrese.tanitim', {});
  V.innerHTML = bar(b.ad, '/') + `<div class="wrap"><div class="intro"><div class="intro-ar" lang="ar">${b.ar}</div><h1>${b.ad}</h1><div class="yolt">${YOL[b.yol][0]}</div>
    <dl><dt>Müellif ve dönem</dt><dd>${T.muellif}</dd><dt>Bu kitaptan maksat</dt><dd>${T.amac}</dd><dt>Nasıl çalışılır</dt><dd>${T.yontem}</dd></dl>
    ${hedef ? `<a class="btn pri big" href="#${hedef}">${seen[id] ? 'Devam et' : 'Başla'} ›</a>${id === 'emsile' ? ' <a class="btn big" href="#/emsile/alistirma">Alıştırma</a>' : KITAPLAR.includes(id) ? ` <a class="btn big" href="#/oku/${id}/alistirma">Alıştırma</a>` : ''}${CALISMA.includes(id) ? ` <a class="btn big" href="#/calisma/${id}">Çalışma kitabı</a>` : ''}` : '<p class="soon">Bu kitap hazırlanıyor. Matn, Türkçe açıklama ve alıştırmalar Emsile ile aynı kalıpta eklenecek.</p>'}</div></div>`;
  seen[id] = 1; LS.set('medrese.tanitim', seen);
  if(KITAPLAR.includes(id)) kitapYukle(id).catch(() => {}); if(CALISMA.includes(id)) serhYukle(id); /* “Başla”ya basınca beklenmesin */
}

/* ======================================================================
   ÇALIŞMA KİTABI — data/kitap/calisma/<id>.json
   etkinlik tipleri: bilgi · tablo · bosluk · sec · dy · eslestir · cekim · acik
   tabloda ve boşlukta cevap "?cevap|başka doğru" biçiminde
   ====================================================================== */
const CALISMA = ['emsile', 'bina', 'maksud', 'izzi', 'avamil', 'birgivi', 'izhar', 'zuruf', 'kavaid', 'ajurrumiyye', 'katr', 'kafiye'];
const CP = {};
const calYukle = id => CP[id] || (CP[id] = getJSON(`data/kitap/calisma/${id}.json`, j => Array.isArray(j.uniteler)).catch(e => { delete CP[id]; throw e }));
const HAR = /[ً-ْٰـ]/g;
const calNorm = s => { s = String(s || '').trim(); if(/[؀-ۿ]/.test(s)) return s.replace(HAR, '').replace(/[ٱأإآ]/g, 'ا').replace(/ى/g, 'ي').replace(/ة/g, 'ه').replace(/\s+/g, ' ').replace(/[.,،؛]/g, '').trim();
  return s.toLocaleLowerCase('tr').replace(/[âà]/g, 'a').replace(/[îì]/g, 'i').replace(/[ûù]/g, 'u').replace(/[’'‘`ʿʾ]/g, '').replace(/[.,;:!?()]/g, '').replace(/\s+/g, ' ').trim() };
const calDogru = (girdi, cevap) => { const g = calNorm(girdi); return !!g && String(cevap).split('|').some(c => calNorm(c) === g) };
const calIlk = c => String(c).split('|')[0];
const arS = s => /[\u0600-\u06FF]/.test(s || '') && !/[A-Za-zÇĞİÖŞÜçğıöşüâîû]/.test(s) ? `<span lang="ar" class="cal-ar">${esc(s)}</span>` : esc(s);
const calMetin = s => esc(s).replace(/«([^»]+)»/g, (_, x) => x.split(/\s*(→|–)\s*/).map(p => p === '→' || p === '–' ? ` ${p} ` : /[A-Za-zÇĞİÖŞÜçğıöşüâîû]/.test(p) ? p : `<span lang="ar" class="cal-ar">${p}</span>`).join('')).replace(/\*\*([^*]+)\*\*/g, '<b>$1</b>');
const calSkor = () => LS.get('medrese.calisma', {});
/* 2026-12-10: Emsile ve Binâ çalışma kitapları medrese tertibine göre yeniden numaralandı; eski puanlar yeni ünite numaralarına taşınır. */
(function(){ try{ if(LS.get('medrese.calgoc', 0) >= 1) return; const G = { emsile: {"2": 3, "3": 2, "6": 7, "7": 6, "9": 13, "10": 14, "11": 9, "12": 10, "13": 15, "14": 16, "15": 17, "16": 18, "17": 19, "18": 20, "19": 21, "20": 22, "21": 23, "22": 24, "23": 25, "24": 26, "25": 27, "26": 28, "27": 29}, bina: {"6": 7, "7": 8, "8": 9, "9": 10, "10": 11, "11": 12, "12": 13, "13": 14, "14": 15, "15": 16, "16": 17, "17": 18, "18": 6, "19": 22, "20": 23, "21": 24, "22": 25, "23": 26, "24": 27, "25": 19, "26": 20, "27": 21} };
  const S = LS.get('medrese.calisma', {}), Y = {};
  for(const k in S){ const [id, u, ...r] = k.split('|'); const m = G[id] && G[id][u]; Y[m != null ? [id, m, ...r].join('|') : k] = S[k] }
  LS.set('medrese.calisma', Y); LS.set('medrese.calgoc', 1) }catch(e){} })();
/* Şerh (açıklama) — data/kitap/serh/<id>.json. Kitaplarda {"b":[[S,…],…]} (bölüm → paragraf), Emsile’de {"<bölüm anahtarı>":S}.
   S: k konu izahı · kd kâideler · is istisna ve şâzlar · th kelime tahlilleri [kelime, aslî, zâid, bâb, kısım, not] · tb tablolar [{b,t}] · kt kontrol bekleyen notlar */
const SRH = {}, SRV = {};
const serhYukle = id => SRH[id] || (SRH[id] = getJSON(`data/kitap/serh/${id}.json`).then(j => (SRV[id] = j)).catch(e => { delete SRH[id]; return null }));
/* nahiv şerhinde S.ir: [{c: cümle, q: "s:a", qa: "Bakara 2/195", k: [[kelime, görev, i‘râb, alâmet, âmil, not]]}] */
const irabHtml = C => `<div class="srh-ir"><p class="srh-irc"><span lang="ar" class="cal-ar">${esc(C.c)}</span>${C.qa ? ` <small>(${esc(C.qa)})</small>` : ''}${C.m ? `<small class="srh-me">${esc(C.m)}</small>` : ''}</p><ol class="irb">${C.k.map(([k, g, i, a, m, n]) => `<li><span lang="ar" class="cal-ar">${esc(k)}</span><div><b>${calMetin(g)}</b> · ${calMetin(i)}${a && a !== '—' ? ` · <i>${calMetin(a)}</i>` : ''}${m && m !== '—' ? `<small>Âmili: ${calMetin(m)}</small>` : ''}${n ? `<small>${calMetin(n)}</small>` : ''}</div></li>`).join('')}</ol></div>`;
function serhHtml(S, bas, tur){
  if(!S) return '';
  const h = t => `<h4>${t}</h4>`, nh = tur === 'nahiv', tbl = (S.tb || []).map(T => h(esc(T.b || 'Karşılaştırma tablosu')) + calTablo(T.t, false)).join('');
  return `<details class="serh"><summary>${bas || (nh ? 'Şerh · Konu izahı, nahiv kâideleri ve i‘râb' : 'Şerh · Konu izahı ve sarf kâideleri')}</summary><div class="serh-i">
   ${S.k && S.k.length ? h('Konu izahı ve müellifin maksadı') + S.k.map(p => `<p>${calMetin(p)}</p>`).join('') : ''}
   ${S.kd && S.kd.length ? h(nh ? 'Nahiv kâideleri' : 'Sarf kâideleri') + `<ol class="srh-kd">${S.kd.map(k => `<li>${calMetin(k)}</li>`).join('')}</ol>` : ''}
   ${S.sb ? h('Sebebi') + S.sb.map(p => `<p>${calMetin(p)}</p>`).join('') : ''}
   ${S.ns ? tbl : ''}
   ${S.mi ? h('Adım adım misal') + `<ol class="srh-kd">${S.mi.map(k => `<li>${calMetin(k)}</li>`).join('')}</ol>` : ''}
   ${S.is && S.is.length ? h(nh ? 'İstisnalar, ihtilaflar ve şâzlar' : 'İstisnalar ve şâzlar') + S.is.map(k => `<div class="cal-kd ist">${calMetin(k)}</div>`).join('') : ''}
   ${S.ht ? h('Sık yapılan hata') + S.ht.map(k => `<div class="cal-kd ist">${calMetin(k)}</div>`).join('') : ''}
   ${S.ns ? h('İ‘râb yaparken nasıl söylenir?') + S.ns.map(k => `<div class="cal-kd">${calMetin(k)}</div>`).join('') : ''}
   ${S.ir && S.ir.length ? (S.ir.some(C => C.h || C.m) ? [['Âyetlerden tam i‘râb', C => C.q], ['Hadislerden tam i‘râb', C => C.h], ['Şâhid beyti ve örnek cümle', C => !C.q && !C.h]].map(([t, f]) => { const L = S.ir.filter(f); return L.length ? h(t) + L.map(irabHtml).join('') : '' }).join('') : h('Tam i‘râb') + S.ir.map(irabHtml).join('')) : ''}
   ${S.th && S.th.length ? h('Kelime tahlilleri') + `<div class="srh-th">${S.th.map(([k, as, z, b, q, n]) => `<div><span lang="ar" class="cal-ar">${esc(k)}</span><dl><dt>Aslî harfler</dt><dd>${arS(as || '—')}</dd><dt>Zâid harfler</dt><dd>${calMetin(z || 'yok')}</dd><dt>Bâb</dt><dd>${calMetin(b || '—')}</dd><dt>Kısım</dt><dd>${calMetin(q || '—')}</dd></dl>${n ? `<p>${calMetin(n)}</p>` : ''}</div>`).join('')}</div>` : ''}
   ${S.ns ? '' : tbl}
   ${(S.kt || []).map(k => `<div class="srh-kt">⚑ <b>Kontrol bekliyor:</b> ${calMetin(k)}</div>`).join('')}
  </div></details>`;
}
function calUnitYuzde(id, u, U){ const S = calSkor(), es = U.etkinlik.map((e, i) => [e, i]).filter(([e]) => calSorulu(e)); if(!es.length) return 0; return Math.round(es.reduce((n, [, i]) => n + (S[`${id}|${u}|${i}`] || 0), 0) / es.length) }

async function calisma(id, u){
  const b = BOOKS.find(x => x.id === id); if(!b || !CALISMA.includes(id)) return home();
  V.innerHTML = bar('Çalışma kitabı', '/kitap/' + id) + '<div class="wrap"><p class="lead">Yükleniyor…</p></div>';
  let C; try{ C = await calYukle(id) }catch(e){ V.querySelector('.lead').textContent = 'Çalışma kitabı yüklenemedi; internet bağlantınızı kontrol edin.'; return }
  if(u === undefined || u === '') return calListe(id, b, C);
  return calUnite(id, b, C, +u);
}
/* mukaddime: çalışma kitaplarının ilk sayfasında (metni medreseler.js MUKADDIME ile aynı) */
const CAL_MUK = `<details class="cal-kd" open><summary><b>Mukaddime</b></summary><p>Bismillâhirrahmânirrahîm. Hamd âlemlerin Rabbi Allah’a, salât ve selâm Efendimiz Muhammed Mustafâ’ya, âline ve ashâbına olsun.</p><p>Bu çalışma <b>el-Mihrâb</b> tarafından hazırlanmıştır. Asıl metin müellifinindir; hareke, tercüme, şerh, tablo, temrin ve sorular el-Mihrâb’ın emeğidir.</p><p><b>Okunması caizdir.</b> Bu kitabı okuyabilir, çalışabilir, ezberleyebilir, ders halkasında okutabilir ve kendin için çıktısını alabilirsin; bunun için izin almana gerek yoktur.</p><p><b>Hakları mahfuzdur.</b> el-Mihrâb’ın yazılı izni olmadan satılamaz, çoğaltılıp yayımlanamaz, değiştirilemez, başka bir ad altında sunulamaz. Metin, tercüme ve şerh başka yapay zekâ araçlarına verilerek kopyalanamaz, yeniden yazdırılamaz ve bunlardan benzer bir kitap yaptırılamaz. Kısa bir yer alınırsa el-Mihrâb kaynak gösterilir.</p><p>Kusur bize, doğru olan Allah’ın lutfuna aittir. Yanlış görürsen bize bildir. Rabbimiz okuyana, okutana ve emeği geçenlere faydalı ilim nasip eylesin.</p></details>`;
function calListe(id, b, C){
  const top = C.uniteler.reduce((n, U) => n + U.etkinlik.filter(calSorulu).length, 0);
  V.innerHTML = bar(b.ad + ' · Çalışma kitabı', '/kitap/' + id) + `<div class="wrap cal">
   <div class="intro"><div class="intro-ar" lang="ar">${b.ar}</div><h1>${esc(C.baslik)}</h1><p class="lead">${esc(C.giris)}</p><small class="lnk">${C.uniteler.length} ünite · ${top} etkinlik</small></div>
   ${CAL_MUK}
   <div class="ylist" style="margin-top:16px">${C.uniteler.map((U, i) => { const p = calUnitYuzde(id, i, U); return `${U.grup && (!i || C.uniteler[i - 1].grup !== U.grup) ? `<h3 class="cal-grup">${esc(U.grup)}</h3>` : ''}<a class="yk cal-u" href="#/calisma/${id}/${i}"><i>${i + 1}</i><span lang="ar">${esc(U.ar || '')}</span><b>${esc(U.ad)}</b><small>${p ? '%' + p : U.etkinlik.filter(calSorulu).length + ' etkinlik'}</small><em class="cal-bar"><u style="width:${p}%"></u></em></a>` }).join('')}</div>
   ${calProgramHtml(id, C)}
   <div class="end"><a class="btn" href="#${id === 'emsile' ? '/emsile' : '/oku/' + id}">Kitabı oku</a> <button class="btn" data-olay="yazdir">Yazdır</button></div></div>`;
  $$('[data-pg]').forEach(x => x.onchange = () => { const P = LS.get('medrese.program', {}), o = P[id] || (P[id] = {}); if(x.checked) o[x.dataset.pg] = today(); else delete o[x.dataset.pg]; LS.set('medrese.program', P); calListe(id, b, C) });
}
function calProgram(id, C){
  if(C.program) return C.program;
  const P = [], oku = '#/oku/' + id;
  C.uniteler.forEach((U, i) => {
    P.push({ ad: U.ad, is: [['Kitapta bu bölümü Türkçesiyle okuyun', oku], [`Ünite ${i + 1}: kâideler, örnekler ve ilk alıştırmalar`, `#/calisma/${id}/${i}`]] });
    P.push({ ad: U.ad + ' (pekiştirme)', is: [[`Ünite ${i + 1}’i bitirin; metinden boşluk doldurmayı yapın`, `#/calisma/${id}/${i}`], ['Bölümü Arapça metinden bir kez daha okuyun', oku]] });
    if(i % 2 === 1) P.push({ ad: 'Ara tekrar', is: [['Bugünün tekrarı', '#/tekrar'], ['Yanlışlarım', '#/yanlislar']] });
  });
  P.push({ ad: 'Bitiriş', is: [['Kitabın karışık alıştırması: %80 üstü hedef', oku + '/alistirma'], ['Zayıf konularım', '#/rapor']] });
  return P;
}
function calProgramHtml(id, C){
  const P = calProgram(id, C), D = (LS.get('medrese.program', {})[id]) || {}, bug = P.findIndex((_, i) => !D[i]);
  const bitti = Object.keys(D).length;
  return `<h2>Çalışma programı <span>${P.length} gün</span></h2><p class="lnk">Her gün bir satır. Bitirdiğiniz günü işaretleyin; sıradaki gün öne çıkar.${bitti ? ` · ${bitti}/${P.length} gün tamam` : ''}</p>
   <ol class="cal-pg">${P.map((g, i) => `<li class="${D[i] ? 'ok' : i === bug ? 'bug' : ''}"><label><input type="checkbox" data-pg="${i}" ${D[i] ? 'checked' : ''}><b>${i + 1}. gün</b> · ${esc(g.ad)}${i === bug ? ' <em>bugün</em>' : ''}</label><ul>${g.is.map(([t, h]) => `<li><a href="${h}">${esc(t)}</a></li>`).join('')}</ul></li>`).join('')}</ol>`;
}
function calUnite(id, b, C, u){
  const U = C.uniteler[u]; if(!U) return go('/calisma/' + id);
  let n = 0;
  const html = U.etkinlik.map((E, ei) => { if(E.tip === 'ara') return `<div class="cal-ara"><h2>${esc(E.baslik)}</h2>${(E.p || []).map(p => `<p>${calMetin(p)}</p>`).join('')}</div>`; const no = !calSorulu(E) ? '' : `${++n}. `; return `<section class="cal-e" data-e="${ei}"><h3>${no}${calMetin(E.baslik || CAL_AD[E.tip] || '')}</h3>${E.yon ? `<p class="cal-yon">${calMetin(E.yon)}</p>` : ''}${calCiz(E, ei)}${!calSorulu(E) ? '' : `<div class="cal-k"><button class="btn pri sm" data-k="${ei}">Kontrol et</button> <button class="btn sm" data-g="${ei}">Cevapları göster</button> <span class="cal-s" id="cs${ei}"></span></div>`}</section>` }).join('');
  V.innerHTML = bar(b.ad + ' · Ünite ' + (u + 1), '/calisma/' + id) + `<div class="wrap cal">
   <div class="cal-bas"><small>Ünite ${u + 1} / ${C.uniteler.length}</small><h1>${esc(U.ad)}</h1>${U.ar ? `<div lang="ar" class="cal-bar-ar">${esc(U.ar)}</div>` : ''}${U.hedef ? `<ul class="cal-h">${U.hedef.map(h => `<li>${calMetin(h)}</li>`).join('')}</ul>` : ''}${U.bolum != null && id !== 'emsile' ? `<a class="lnk" href="#/oku/${id}">Kitapta bu bölümü oku ›</a>` : ''}</div>
   ${html}
   <div class="end">${u > 0 ? `<a class="btn" href="#/calisma/${id}/${u - 1}">‹ Önceki ünite</a> ` : ''}${u < C.uniteler.length - 1 ? `<a class="btn pri" href="#/calisma/${id}/${u + 1}">Sonraki ünite ›</a>` : `<a class="btn pri" href="#/calisma/${id}">Üniteler</a>`}</div></div>`;
  $$('[data-k]').forEach(x => x.onclick = () => calKontrol(id, u, U.etkinlik[+x.dataset.k], +x.dataset.k, false));
  $$('[data-g]').forEach(x => x.onclick = () => calKontrol(id, u, U.etkinlik[+x.dataset.g], +x.dataset.g, true));
  $$('.cal-sec button').forEach(x => x.onclick = () => { const g = x.closest('.cal-sec'); if(g.dataset.bitti) return; g.querySelectorAll('button').forEach(y => y.classList.remove('on')); x.classList.add('on') });
  $$('.cal-in').forEach(x => x.addEventListener('keydown', e => { if(e.key === 'Enter'){ const ins = [...x.closest('.cal-e').querySelectorAll('.cal-in')], i = ins.indexOf(x); if(ins[i + 1]) ins[i + 1].focus(); else x.closest('.cal-e').querySelector('[data-k]').click() } }));
}
const calSorulu = e => !['bilgi', 'ornek', 'ara'].includes(e.tip) && !(e.tip === 'ilal' && !e.adimlar.some(x => String(x[2])[0] === '?'));
const CAL_AD = { ornek: 'Örnek fiiller', ilal: 'Adım adım i‘lâl', tahlil: 'Fiili tahlil edin', tablo: 'Tabloyu doldurun', bosluk: 'Boşlukları doldurun', sec: 'Doğru şıkkı seçin', dy: 'Doğru mu, yanlış mı?', eslestir: 'Eşleştirin', cekim: 'Çekimi tamamlayın', acik: 'Kendiniz yapın' };
const calInput = (c, ar) => `<input class="cal-in${ar ? ' ar' : ''}" ${ar ? 'dir="rtl" lang="ar"' : ''} data-c="${esc(c)}" autocomplete="off" autocapitalize="off" spellcheck="false">`;
const arCevap = c => /[؀-ۿ]/.test(calIlk(c));
function calCiz(E, ei){
  switch(E.tip){
    case 'bilgi': return (E.p || []).map(p => `<p>${calMetin(p)}</p>`).join('') + (E.tablo ? calTablo(E.tablo, false) : '') + (E.kaide || []).map(k => `<div class="cal-kd"><b>Kâide.</b> ${calMetin(k)}</div>`).join('') + (E.istisna || []).map(k => `<div class="cal-kd ist"><b>İstisna.</b> ${calMetin(k)}</div>`).join('');
    case 'ornek': return `<div class="cal-or">${E.fiiller.map(f => `<div><span lang="ar">${esc(f[0])}</span><small>${calMetin(f[1])}</small>${f[2] ? `<em class="${/lâzım/.test(f[2]) ? 'lz' : ''}">${esc(f[2])}</em>` : ''}</div>`).join('')}</div>`;
    case 'ilal': return `<div class="cal-il">${E.adimlar.map(([a, i, h]) => `<div><span lang="ar" class="cal-ar">${esc(a)}</span><i>${calMetin(i)}</i><span lang="ar" class="cal-ar">${String(h)[0] === '?' ? calInput(h.slice(1), true) : esc(h)}</span></div>`).join('')}</div>`;
    case 'tahlil': return `<div class="cal-th">${E.maddeler.map(m => `<div class="cal-tr"><span lang="ar" class="cal-ar cal-tk">${esc(m.k)}</span>${m.alan.map(([ad, ops, d]) => `<label><small>${esc(ad)}</small><select data-c="${esc(ops[d])}"><option value="">—</option>${ops.map(o => `<option>${esc(o)}</option>`).join('')}</select></label>`).join('')}${m.a ? `<p class="cal-a hide">${calMetin(m.a)}</p>` : ''}</div>`).join('')}</div>`;
    case 'tablo': return calTablo(E.satirlar, true, E.rtl);
    case 'bosluk': if(E.ar) return `<ol class="cal-l cal-arl" dir="rtl" lang="ar">${E.maddeler.map(m => `<li>${esc(m.s).replace('___', calInput(m.c, true))}</li>`).join('')}</ol>${E.kay ? `<p class="lnk">Metin: ${esc(E.kay)}</p>` : ''}`;
      return `<ol class="cal-l">${E.maddeler.map(m => `<li>${calMetin(m.s).replace('___', calInput(m.c, arCevap(m.c)))}${m.ipucu ? ` <small class="lnk">(${calMetin(m.ipucu)})</small>` : ''}</li>`).join('')}</ol>`;
    case 'sec': return `<ol class="cal-l">${E.maddeler.map((m, mi) => `<li><div>${calMetin(m.s)}</div><div class="cal-sec" data-d="${m.d}">${m.k.map((k, ki) => `<button data-i="${ki}">${arS(k)}</button>`).join('')}</div>${m.a ? `<p class="cal-a hide">${calMetin(m.a)}</p>` : ''}</li>`).join('')}</ol>`;
    case 'dy': return `<ol class="cal-l">${E.maddeler.map(m => `<li><div>${calMetin(m.s)}</div><div class="cal-sec cal-dy" data-d="${m.d ? 0 : 1}"><button data-i="0">Doğru</button><button data-i="1">Yanlış</button></div>${m.a ? `<p class="cal-a hide">${calMetin(m.a)}</p>` : ''}</li>`).join('')}</ol>`;
    case 'eslestir': { const sag = shuffle([...new Set(E.ciftler.map(c => c[1]))]); return `<div class="cal-es">${E.ciftler.map(([l, r]) => `<label><span>${arS(l)}</span><select data-c="${esc(r)}"><option value="">—</option>${sag.map(s => `<option>${esc(s)}</option>`).join('')}</select></label>`).join('')}</div>` }
    case 'cekim': { const sec = emsile(E.kok, E.bab).find(s => s.key === E.bolum); if(!sec) return '<p>—</p>'; const bos = E.bos === 'hepsi' ? sec.rows.map(r => r.si || r.lbl) : E.bos;
      return `<p class="cal-yon">Kök: <span lang="ar" class="cal-ar">${E.kok.split('').join(' ')}</span> · Bâb: <span lang="ar" class="cal-ar">${BAB[E.bab].ar}</span> · <b>${esc(sec.tr)}</b></p><table class="cal-t"><tbody>${sec.rows.map(r => { const k = r.si || r.lbl, b = bos.includes(k); return `<tr><td class="cal-sg">${r.si ? esc(SIGA[r.si][0]) + ` <span lang="ar">${SIGA[r.si][1]}</span>` : esc(r.lbl)}</td><td>${b ? calInput(r.f, true) : `<span lang="ar" class="cal-ar">${r.f}</span>`}</td></tr>` }).join('')}</tbody></table>` }
    case 'acik': return `<ol class="cal-l">${E.maddeler.map(m => `<li><div>${calMetin(m.s)}</div><textarea class="cal-ta" rows="2" ${m.ar ? 'dir="rtl" lang="ar"' : ''}></textarea><p class="cal-a hide"><b>Örnek cevap:</b> ${calMetin(m.c)}</p></li>`).join('')}</ol>`;
  }
  return '';
}
const calHucre = c => { const a = arS(c); return a.startsWith('<span') ? a : calMetin(c) };
function calTablo(T, girdi, rtl){
  const [h, ...rows] = T;
  return `<div class="cal-tw"><table class="cal-t${rtl ? ' rtl' : ''}"><thead><tr>${h.map(c => `<th>${arS(c)}</th>`).join('')}</tr></thead><tbody>${rows.map(r => `<tr>${r.map(c => { c = String(c); return `<td>${girdi && c[0] === '?' ? calInput(c.slice(1), arCevap(c.slice(1))) : calHucre(c)}</td>` }).join('')}</tr>`).join('')}</tbody></table></div>`;
}
function calKontrol(id, u, E, ei, goster){
  const box = V.querySelector(`.cal-e[data-e="${ei}"]`); let top = 0, ok = 0;
  box.querySelectorAll('.cal-in').forEach(x => { top++; const d = calDogru(x.value, x.dataset.c); x.classList.toggle('ok', d && !goster); x.classList.toggle('bad', !d && !goster && !!x.value.trim());
    if(d) ok++; else if(goster){ x.value = calIlk(x.dataset.c); x.classList.add('gst') } else if(x.value.trim()){ x.title = 'Doğrusu: ' + calIlk(x.dataset.c) }
    const n = x.nextElementSibling; if(n && n.classList.contains('cal-dz')) n.remove();
    if(!d && !goster && x.value.trim()) x.insertAdjacentHTML('afterend', `<small class="cal-dz">${arS(calIlk(x.dataset.c))}</small>`);
    else if(d && !goster && /[؀-ۿ]/.test(x.dataset.c) && calNorm(x.value) === calNorm(calIlk(x.dataset.c)) && x.value.trim() !== calIlk(x.dataset.c).trim()) x.insertAdjacentHTML('afterend', `<small class="cal-dz okt">${arS(calIlk(x.dataset.c))}</small>`) });
  box.querySelectorAll('select').forEach(x => { top++; const d = x.value === x.dataset.c; if(d) ok++; if(goster){ x.value = x.dataset.c; x.classList.add('gst') } else { x.classList.toggle('ok', d); x.classList.toggle('bad', !d && !!x.value) } });
  box.querySelectorAll('.cal-sec').forEach(g => { top++; const dog = +g.dataset.d, sec = g.querySelector('button.on'), d = sec && +sec.dataset.i === dog; if(d) ok++;
    if(goster || sec){ g.dataset.bitti = 1; g.querySelectorAll('button').forEach(y => { y.classList.toggle('ok', +y.dataset.i === dog); if(y === sec && !d) y.classList.add('bad') }); const a = g.parentElement.querySelector('.cal-a'); if(a) a.classList.remove('hide') } });
  if(E.tip === 'tahlil') box.querySelectorAll('.cal-tr').forEach(r => { const a = r.querySelector('.cal-a'); if(a) a.classList.remove('hide') });
  box.querySelectorAll('.cal-ta').forEach(t => { const a = t.parentElement.querySelector('.cal-a'); if(a) a.classList.remove('hide') });
  if(E.tip === 'acik'){ $('#cs' + ei).textContent = 'Örnek cevaplarla karşılaştırın.'; const S = calSkor(); S[`${id}|${u}|${ei}`] = 100; LS.set('medrese.calisma', S); return }
  if(goster){ $('#cs' + ei).textContent = 'Cevaplar gösterildi.'; return }
  const p = top ? Math.round(ok / top * 100) : 0, S = calSkor(), k = `${id}|${u}|${ei}`; S[k] = Math.max(S[k] || 0, p); LS.set('medrese.calisma', S);
  $('#cs' + ei).innerHTML = `<b class="${p === 100 ? 'okt' : p >= 60 ? '' : 'badt'}">${ok} / ${top}</b>${p === 100 ? ' · Tamam.' : ' · Yanlışların altında doğrusu yazıyor.'}`;
}

/* ---- Emsile okuma ---- */
let EM = LS.get('medrese.emsile', { root: 'نصر', bab: 1, tr: true, gizle: '' });
function emsileOku(){
  if(!SRH.emsile) serhYukle('emsile').then(j => { if(j && /^#\/emsile\/?$/.test(location.hash)) emsileOku() });
  const ES = SRV.emsile || {};
  const { root, bab } = EM, sec = emsile(root, bab), mh = muhtelife(root, bab, sec), M = MODEL[root];
  const okundu = LS.get('medrese.okundu', {});
  const opts = MODEL_ROOTS.map(r => `<button class="${r === root ? 'on' : ''}" data-root="${r}"><span lang="ar">${emsile(r, MODEL[r].bab)[0].rows[0].f}</span><small>${BAB[MODEL[r].bab].ad}</small></button>`).join('');
  const row = (s, r, i) => `<div class="er" data-s="${s.key}" data-i="${i}"><div class="ef" lang="ar">${r.f}</div><div class="el">${r.lbl || SIGA[r.si][0] + ' <span lang="ar">' + SIGA[r.si][1] + '</span>'}</div>${EM.tr && r.t ? `<div class="et">${esc(r.t)}</div>` : ''}</div>`;
  V.innerHTML = bar('Emsile', '/kitap/emsile') + `<div class="wrap">
   <div class="roots">${opts}<button data-root="_" class="${M ? '' : 'on'}"><span>+</span><small>Başka kök</small></button></div>
   ${M ? `<p class="mana">${BAB[bab].ad} bâbı · <span lang="ar">${BAB[bab].ar}</span> · Mânâ: <b>${M.mana}</b></p>` : `<p class="mana">Kök <b lang="ar">${[...root].join(' ')}</b> · ${BAB[bab].ad} bâbı. Türkçe satırlar yalnızca model fiillerde gösterilir.</p>`}
   <div class="tools"><label><input type="checkbox" id="trT" ${EM.tr ? 'checked' : ''}> Türkçesi (satır altı)</label>
     <span class="seg"><button data-g="" class="${!EM.gizle ? 'on' : ''}">Oku</button><button data-g="ar" class="${EM.gizle === 'ar' ? 'on' : ''}">Arapçayı gizle</button><button data-g="tr" class="${EM.gizle === 'tr' ? 'on' : ''}">Türkçeyi gizle</button></span>
     ${'speechSynthesis' in window ? '<button class="btn sm" id="sesli">▶ Sesli oku (muhtelife)</button>' : ''}</div>
   <section class="emh"><h2>Emsile-i muhtelife <span lang="ar">الأمثلة المختلفة</span></h2>
    <div class="mtl ${EM.gizle ? 'gz-' + EM.gizle : ''}">${mh.map((x, i) => `<span class="mw" data-mi="${i}"><b lang="ar">${x.f}</b><i>${x.ad}</i></span>`).join('')}</div>${serhHtml(ES.muhtelife)}
    </section>
   <h2>Emsile-i muttaride <span lang="ar">الأمثلة المطّردة</span></h2>
   <div class="toc">${sec.map(s => `<a href="#" data-to="${s.key}" class="${okundu[root + s.key] ? 'done' : ''}">${s.tr}</a>`).join('')}</div>
   ${sec.map(s => `<details class="sec secd ${EM.gizle ? 'gz-' + EM.gizle : ''} ${okundu[root + s.key] ? 'done' : ''}" id="s-${s.key}"><summary><b class="sct">${s.tr}</b><span lang="ar">${s.ar}</span></summary>
     ${s.note ? `<p class="snote">${s.note}</p>` : ''}<div class="rows">${s.rows.map((r, i) => row(s, r, i)).join('')}</div>${serhHtml(ES[s.key])}
     <div class="sf"><button class="btn sm ${okundu[root + s.key] ? 'on' : ''}" data-oku="${s.key}">${okundu[root + s.key] ? '✓ Okundu' : 'Okudum'}</button> <a class="btn sm" href="#" data-ex="${s.key}">Bu bölümden alıştırma</a> <a class="lnk" target="_blank" rel="noopener" href="${bugLink('emsile ' + root + ' ' + s.key, s.tr)}">Hata bildir</a></div></details>`).join('')}
   <div class="end"><a class="btn pri big" href="#/emsile/alistirma">Karışık alıştırma ›</a></div></div>`;
  $$('[data-root]').forEach(b => b.onclick = () => { if(b.dataset.root === '_') return kokSor(); EM.root = b.dataset.root; EM.bab = MODEL[EM.root].bab; LS.set('medrese.emsile', EM); emsileOku() });
  $('#trT').onchange = e => { EM.tr = e.target.checked; LS.set('medrese.emsile', EM); emsileOku() };
  $$('[data-g]').forEach(b => b.onclick = () => { EM.gizle = b.dataset.g; LS.set('medrese.emsile', EM); emsileOku() });
  $$('[data-to]').forEach(a => a.onclick = e => { e.preventDefault(); const d = $('#s-' + a.dataset.to); if(d){ if(d.tagName === 'DETAILS') d.open = true; d.scrollIntoView({ behavior: 'smooth' }) } });
  $$('[data-oku]').forEach(b => b.onclick = () => { const o = LS.get('medrese.okundu', {}), k = root + b.dataset.oku; if(o[k]) delete o[k]; else o[k] = 1; LS.set('medrese.okundu', o); b.classList.toggle('on'); b.textContent = o[k] ? '✓ Okundu' : 'Okudum'; const d = b.closest('.sec'); if(d) d.classList.toggle('done', !!o[k]); rozetKontrol() });
  $$('[data-ex]').forEach(a => a.onclick = e => { e.preventDefault(); alistirma({ scope: 'emsile', root, bab, key: a.dataset.ex }) });
  $$('.er').forEach(el => el.onclick = () => { if(EM.gizle){ el.classList.toggle('show'); return } const s = sec.find(x => x.key === el.dataset.s); formKart(root, bab, s, s.rows[+el.dataset.i]) });
  $$('.mw').forEach(el => el.onclick = () => { if(EM.gizle){ el.classList.toggle('show'); return } const x = mh[+el.dataset.mi], s = sec.find(y => y.key === x.k); if(s) formKart(root, bab, s, s.rows.find(r => r.f === x.f.replace(/^(فَهُوَ|وَذَاكَ) /, '')) || s.rows[0]) });
  const sb = $('#sesli'); if(sb) sb.onclick = () => seslendir(mh.map(x => x.f).join('، '), sb);
}
const SES = { btn: null, lbl: '' };
function sesDur(){ try{ speechSynthesis.cancel() }catch(e){} if(SES.btn){ SES.btn.innerHTML = SES.lbl; SES.btn.classList.remove('caliyor') } SES.btn = null }
function seslendir(t, btn){
  if(!('speechSynthesis' in window)){ toast('Sesli okuma desteklenmiyor'); return }
  if(btn && SES.btn === btn){ sesDur(); return }
  sesDur();
  const v = speechSynthesis.getVoices().find(v => v.lang && v.lang.startsWith('ar')); if(!v) toast('Cihazınızda Arapça ses bulunamadı');
  const parca = []; String(t).split(/(?<=[.؟!،؛:])\s+|\n+/).forEach(s => { s = s.trim(); if(!s) return; while(s.length > 220){ let k = s.lastIndexOf(' ', 220); if(k < 80) k = 220; parca.push(s.slice(0, k)); s = s.slice(k).trim() } if(s) parca.push(s) });
  if(btn){ SES.btn = btn; SES.lbl = btn.innerHTML; btn.innerHTML = '■ Durdur'; btn.classList.add('caliyor') }
  parca.forEach((s, i) => { const u = new SpeechSynthesisUtterance(s); u.lang = 'ar-SA'; u.rate = 0.85; if(v) u.voice = v; if(i === parca.length - 1) u.onend = () => { if(SES.btn === btn) sesDur() }; speechSynthesis.speak(u) });
}
function kokSor(){
  const r = prompt('Sâlim (harf-i illet, hemze ve tekrarlı harf içermeyen) üç harfli bir kök yazın, örn: كتب', 'كتب'); if(!r) return;
  const k = r.replace(/[^ء-ي]/g, ''); if(k.length !== 3 || /[وياأإآءؤئى]/.test(k) || k[1] === k[2]) return toast('Şimdilik yalnızca sâlim üç harfli kökler çekilebiliyor');
  const b = +prompt('Bâb numarası (1 Nasara · 2 Daraba · 3 Fetaha · 4 Alime · 5 Hasibe · 6 Kerume)', String(BABS[k] ? BABS[k][0] : 1)); if(!(b >= 1 && b <= 6)) return;
  EM.root = k; EM.bab = b; LS.set('medrese.emsile', EM); emsileOku();
  if(BABS[k] && BABS[k][0] !== b) toast(`Not: Kur’an’da bu kök ${BAB[BABS[k][0]].ad} bâbından geçiyor`);
}

/* ---- Emsile kelime kartı ---- */
function formKart(root, bab, s, r){
  const M = MODEL[root], mood = s.isim ? '' : (s.mood === 'merfû' && (r.si === 6 || r.si === 12)) ? 'mebnî ale’s-sükûn (nûn-ı nisve)' : s.mood === 'merfû' && [2,3,5,8,9,10,11].includes(r.si) ? 'merfû — alâmeti nûnun sübûtu (ef‘âl-i hamse)' : (s.mood === 'mansûb' || s.mood === 'meczûm') && [2,3,5,8,9,10,11].includes(r.si) ? `${s.mood} — alâmeti nûnun hazfı (ef‘âl-i hamse)` : s.key.startsWith('tek') || s.key === 'emrT' ? 'mebnî ale’l-feth (nûn-ı tekîd)' : s.mood === 'mebnî' && s.key.startsWith('mazi') ? 'mebnî' : s.mood;
  const kur = ROOTS ? kokSay(root) : null;
  if(kur === null) kokYukle().then(() => { const el = document.getElementById('kokYer'); if(el) el.outerHTML = kokBtn(root, kokSay(root)) }).catch(() => {});
  sheet(`<div class="fk"><div class="fkw" lang="ar">${r.f}</div>
   <table class="kwt"><tr><th>Kip</th><td>${s.tr} <span class="kar" lang="ar">${s.ar}</span></td></tr>
   ${r.si ? `<tr><th>Sîga</th><td>${SIGA[r.si][0]} <span class="kar" lang="ar">(${SIGA[r.si][1]})</span></td></tr>` : `<tr><th>Şekil</th><td>${r.lbl}</td></tr>`}
   <tr><th>Kök</th><td><b class="kar" lang="ar">${[...root].join(' ')}</b> · Sahîh (sâlim)</td></tr>
   <tr><th>Bâb</th><td>Sülâsî mücerred · <b>${BAB[bab].ad}</b> <span class="kar" lang="ar">${BAB[bab].ar}</span></td></tr>
   ${mood ? `<tr><th>İ‘râb / binâ</th><td>${mood}</td></tr>` : ''}
   ${r.t ? `<tr><th>Türkçesi</th><td>${esc(r.t)}</td></tr>` : ''}</table>
   ${s.note ? `<p class="knote">${s.note}</p>` : ''}
   <div class="kwf">${kur === null ? '<span id="kokYer"></span>' : kokBtn(root, kur)}<a class="pill" target="_blank" rel="noopener" href="${bugLink('emsile ' + root + ' ' + s.key + ' ' + (r.si || r.lbl), r.f)}">Hata bildir</a></div>
   </div>`);
}
function sheet(html){
  let o = $('#sh'); if(!o){ o = document.createElement('div'); o.id = 'sh'; o.className = 'kwov'; o.innerHTML = '<div class="kws"><div class="kwh"><span class="kwref"></span><button class="kwx kwc" aria-label="Kapat">✕</button></div><div class="shb"></div></div>'; document.body.appendChild(o);
    o.addEventListener('click', e => { if(e.target === o || e.target.closest('.kwc')) o.classList.add('hide') }) }
  $('.shb', o).innerHTML = html; o.classList.remove('hide');
}
function kuranKok(root){
  const R = ROOTS[root]; if(!R) return;
  const refs = Object.entries(R).sort((a, b) => b[1].length - a[1].length);
  $('#sh .shb').innerHTML = `<p class="knote"><b class="kar" lang="ar">${[...root].join(' ')}</b> kökü Kur’an’da:</p>` + refs.map(([l, rs]) => `<details class="kkd"><summary><span lang="ar">${esc(l)}</span> <small>${rs.length}</small></summary><div class="kref">${rs.map(x => { const [s, a, w] = x.split(':'); return `<button ${olay('ayetAc', `/kuran/${s}/${a}/${w - 1}`)}>${s}:${a}</button>` }).join('')}</div></details>`).join('');
}
function rozetKontrol(){
  const o = LS.get('medrese.okundu', {}), keys = emsile('نصر', 1).map(s => s.key), hepsi = keys.every(k => o['نصر' + k]);
  const s = SRS.all(), em = Object.keys(s).filter(k => !k.startsWith('bab|')), ok = em.reduce((n, k) => n + s[k].ok, 0), bad = em.reduce((n, k) => n + s[k].bad, 0);
  const rz = LS.get('medrese.rozet', {});
  if(hepsi && ok >= 40 && ok / (ok + bad) >= 0.8 && !rz.emsile){ rz.emsile = Date.now(); LS.set('medrese.rozet', rz); sheet(`<div class="rozet"><div class="rz-i">✦</div><h2>Emsile’yi bitirdin</h2><p>Bütün bölümleri okudun ve alıştırmalarda %${Math.round(ok / (ok + bad) * 100)} başarıya ulaştın. Sıradaki kitap: <b>Binâ</b>.</p></div>`) }
}

/* ---- alıştırma ---- */
function alistirma(opt){
  let ids;
  if(opt.scope === 'tekrar'){ ids = shuffle(SRS.due()).slice(0, 15); if(!ids.length){ V.innerHTML = bar('Bugünün tekrarı', '/') + `<div class="wrap"><div class="empty"><b>Bugün tekrar edilecek soru yok.</b><p>Yeni sorular çözdükçe, unutmaya başlayacağınız gün tekrar buraya gelirler.</p><a class="btn pri" href="#/emsile/alistirma">Yeni alıştırma</a></div></div>`; return } }
  else if(opt.ids) ids = opt.ids;
  else if(opt.scope === 'yanlis') ids = shuffle(SRS.wrong()).slice(0, 15);
  else ids = newIds(10, opt.key ? { root: opt.root, bab: opt.bab, key: opt.key } : null);
  let i = 0, dogru = 0;
  const title = opt.title || (opt.scope === 'tekrar' ? 'Bugünün tekrarı' : opt.scope === 'yanlis' ? 'Yanlışlarım' : 'Emsile alıştırması');
  const next = () => {
    if(i >= ids.length){ V.innerHTML = bar(title, opt.geri || '/') + `<div class="wrap"><div class="empty"><div class="score">${dogru} / ${ids.length}</div><p>${dogru === ids.length ? 'Mükemmel.' : 'Yanlışlar “Yanlışlarım” listesine ve tekrar takvimine eklendi.'}</p><a class="btn pri" href="#/emsile/alistirma" data-olay="yeniSet">Yeni set</a> <a class="btn" href="#/">Medrese</a></div></div>`; rozetKontrol(); return }
    const q = makeQ(ids[i]); if(!q){ i++; return next() }
    V.innerHTML = bar(title, opt.geri || '/') + `<div class="wrap"><div class="prog"><i style="width:${i / ids.length * 100}%"></i></div><div class="q"><div class="qn">${i + 1} / ${ids.length} · ${TAGS[q.tag] || (String(q.tag).startsWith('kitap:') ? ((BOOKS.find(b => b.id === q.tag.slice(6)) || {}).ad || '') : '')}</div>
      ${q.kelime ? `<div class="qw" lang="ar">${q.kelime}</div>` : ''}<div class="qs">${q.soru}</div>
      <div class="opts">${q.secenek.map((o, k) => `<button data-k="${k}">${o.t}</button>`).join('')}</div><div class="qa"></div></div></div>`;
    $$('.opts button').forEach(b => b.onclick = () => {
      if($('.opts').classList.contains('done')) return; $('.opts').classList.add('done');
      const o = q.secenek[+b.dataset.k], ok = o.v === q.dogru; if(ok) dogru++;
      b.classList.add(ok ? 'ok' : 'bad'); if(!ok) $$('.opts button').forEach((x, k) => { if(q.secenek[k].v === q.dogru) x.classList.add('ok') });
      SRS.grade(q.id, ok, q.tag);
      $('.qa').innerHTML = `<p class="${ok ? 'okt' : 'badt'}">${ok ? 'Doğru.' : 'Yanlış.'} ${q.aciklama}</p><div class="qf"><button class="btn pri" id="nx">Devam ›</button><a class="lnk" target="_blank" rel="noopener" href="${bugLink(q.id, q.soru.replace(/<[^>]+>/g, '') + ' ' + (q.kelime || ''))}">Hata bildir</a></div>`;
      $('#nx').onclick = () => { i++; next() }; $('#nx').focus();
    });
  };
  next();
}
function yanlislar(){
  const w = SRS.wrong();
  V.innerHTML = bar('Yanlışlarım', '/') + `<div class="wrap">${w.length ? `<p class="lead">${w.length} soruyu en son yanlış cevapladınız. Doğru cevapladıkça listeden çıkar.</p><a class="btn pri" href="#" id="yb">Yanlışlarımı çöz ›</a>
    <ul class="wl">${w.map(id => { const q = makeQ(id); return q ? `<li><b lang="ar">${q.kelime || ''}</b> ${q.soru.replace(/<[^>]+>/g, '')} <small>${TAGS[q.tag] || (String(q.tag).startsWith('kitap:') ? ((BOOKS.find(b => b.id === q.tag.slice(6)) || {}).ad || '') : '')}</small></li>` : '' }).join('')}</ul>` : '<div class="empty"><b>Yanlışınız yok.</b><p>Alıştırma çözdükçe yanlış cevapladıklarınız burada toplanır.</p></div>'}</div>`;
  const yb = $('#yb'); if(yb) yb.onclick = e => { e.preventDefault(); alistirma({ scope: 'yanlis' }) };
}
function rapor(){
  const o = SRS.all(), by = {}, bySiga = {}, byKip = {};
  for(const [id, r] of Object.entries(o)){
    const [tip, , , key, si] = id.split('|');
    const acc = (m, k) => { m[k] = m[k] || { ok: 0, bad: 0 }; m[k].ok += r.ok; m[k].bad += r.bad };
    acc(by, r.tag || tip); if(['siga','kip','cekim','turkce'].includes(tip)){ acc(bySiga, si); acc(byKip, key) }
  }
  const S0 = emsile('نصر', 1);
  const tagAd = k => TAGS[k] || (k.startsWith('kitap:') ? (BOOKS.find(b => b.id === k.slice(6)) || { ad: k }).ad : k.startsWith('yds:') ? 'YDS · ' + (YDS_TIP[k.slice(4)] || [k])[0] : k === 'mo' ? 'Modern Arapça okuma' : k === 'mk' ? 'Kelime kartları' : k);
  const line = (ad, x) => { const n = x.ok + x.bad, p = n ? Math.round(x.bad / n * 100) : 0; return `<div class="rr"><span>${ad}</span><span class="rb"><i style="width:${p}%" class="${p >= 40 ? 'hi' : p >= 20 ? 'md' : ''}"></i></span><b>%${p}</b><small>${n} cevap</small></div>` };
  const zayif = Object.entries(bySiga).concat(Object.entries(byKip).map(([k, v]) => ['k' + k, v])).filter(([, x]) => x.ok + x.bad >= 3).map(([k, x]) => [k, x.bad / (x.ok + x.bad), x]).filter(x => x[1] >= 0.3).sort((a, b) => b[1] - a[1]).slice(0, 3);
  const ad = k => k[0] === 'k' ? (S0.find(s => s.key === k.slice(1)) || { tr: k }).tr : SIGA[+k] ? SIGA[+k][0] + ' sîgası' : k;
  V.innerHTML = bar('Zayıf konularım', '/') + `<div class="wrap">${Object.keys(o).length ? `
   ${zayif.length ? `<div class="warn"><b>Öncelikli çalışılacaklar:</b><ul>${zayif.map(([k, p]) => `<li>${ad(k)} — %${Math.round(p * 100)} hata</li>`).join('')}</ul></div>` : '<div class="okbox">Belirgin bir zayıf konu yok. Böyle devam.</div>'}
   <h2>Soru türüne göre hata oranı</h2>${Object.entries(by).map(([k, x]) => line(tagAd(k), x)).join('')}
   <h2>Sîgaya göre</h2>${Object.entries(bySiga).sort((a, b) => a[0] - b[0]).map(([k, x]) => line(SIGA[+k] ? SIGA[+k][0] : k, x)).join('')}
   <h2>Kipe göre</h2>${Object.entries(byKip).map(([k, x]) => line((S0.find(s => s.key === k) || { tr: k }).tr, x)).join('')}`
   : '<div class="empty"><b>Henüz veri yok.</b><p>Birkaç alıştırma çözünce hangi sîga ve kiplerde zorlandığınız burada görünür.</p></div>'}</div>`;
}

/* ---- Bâb bul oyunu (Kur'an'dan sâlim fiiller) ---- */
let BABS = {}, BABS_READY = false, ROOTS = null, ROOTS_P = null;
fetch('data/morph/babs.json').then(r => r.json()).then(j => { BABS = j; BABS_READY = true }).catch(() => {});
/* Kök sözlüğü (≈600 KB) açılışta değil, ilk gerektiğinde indirilir */
function kokYukle(){ return ROOTS ? Promise.resolve(ROOTS) : (ROOTS_P || (ROOTS_P = fetch('data/morph/roots.json').then(r => { if(!r.ok) throw new Error(r.status); return r.json() }).then(j => (ROOTS = j)).catch(e => { ROOTS_P = null; throw e }))) }
function kokSay(root){ return ROOTS && ROOTS[root] ? Object.values(ROOTS[root]).reduce((n, v) => n + v.length, 0) : 0 }
function kokBtn(root, n){ return n ? `<button class="pill" ${olay('kuranKok', root)}>Kur’an’da bu kök (${n} yer) ›</button>` : '' }
function babHavuz(){ return Object.keys(BABS).filter(k => BABS[k][1] && k.length === 3 && !/[ويأإآءؤئى]/.test(k) && k[1] !== k[2]) }
function babOyunu(hizli){
  kokYukle().catch(() => {});
  if(!BABS_READY){ V.innerHTML = bar('Bâb bul', '/') + '<div class="wrap"><p class="lead">Yükleniyor…</p></div>'; setTimeout(() => babOyunu(hizli), 400); return }
  const havuz = babHavuz(); let puan = 0, seri = 0, sayi = 0, bitis = hizli ? Date.now() + 60000 : 0, tm;
  const tur = () => {
    if(hizli && Date.now() >= bitis) return son();
    const root = pick(havuz), bab = BABS[root][0], id = ['bab', root, bab, 'mazi', 1].join('|'), q = makeQ(id);
    const refs = ROOTS && ROOTS[root] ? Object.values(ROOTS[root]).reduce((n, v) => n + v.length, 0) : 0;
    V.innerHTML = bar(hizli ? 'Hızlı tur' : 'Bâb bul', '/') + `<div class="wrap"><div class="gbar"><span>Puan <b>${puan}</b></span><span>Seri <b>${seri}</b></span>${hizli ? '<span>Süre <b id="sure">60</b></span>' : `<span>${sayi} soru</span>`}</div>
      <div class="q"><div class="qw big" lang="ar">${q.kelime}</div><p class="qs">${q.soru} <small>(Kur’an’da ${refs} yerde geçen kök)</small></p><div class="opts g6">${q.secenek.map((o, k) => `<button data-k="${k}">${o.t}</button>`).join('')}</div><div class="qa"></div></div></div>`;
    $$('.opts button').forEach(b => b.onclick = () => {
      if($('.opts').classList.contains('done')) return; $('.opts').classList.add('done'); sayi++;
      const ok = q.secenek[+b.dataset.k].v === q.dogru; b.classList.add(ok ? 'ok' : 'bad');
      if(ok){ seri++; puan += 10 + Math.min(seri, 10) } else { seri = 0; $$('.opts button').forEach((x, k) => { if(q.secenek[k].v === q.dogru) x.classList.add('ok') }) }
      SRS.grade(id, ok, 'bab');
      if(hizli && ok) return setTimeout(tur, 250);
      $('.qa').innerHTML = `<p class="${ok ? 'okt' : 'badt'}">${q.aciklama}</p><div class="qf"><button class="btn pri" id="nx">Sonraki ›</button> <button class="btn" ${olay('kuranKokGor', root)}>Kur’an’da gör</button></div>`;
      $('#nx').onclick = tur; $('#nx').focus();
    });
  };
  const son = () => { clearInterval(tm); const best = LS.get('medrese.babBest', 0); if(puan > best) LS.set('medrese.babBest', puan);
    V.innerHTML = bar('Hızlı tur', '/') + `<div class="wrap"><div class="empty"><div class="score">${puan}</div><p>${sayi} fiil · ${puan > best ? 'Yeni rekor!' : 'En iyi: ' + best}</p><a class="btn pri" href="#" data-olay="babYine">Tekrar oyna</a> <a class="btn" href="#/">Medrese</a></div></div>` };
  if(hizli) tm = setInterval(() => { const s = $('#sure'); if(!s) return clearInterval(tm); const k = Math.max(0, Math.ceil((bitis - Date.now()) / 1000)); if(s) s.textContent = k; if(k <= 0){ clearInterval(tm); son() } }, 250);
  tur();
}
function kuranKokAc(root){ kokYukle().then(() => { if(!ROOTS[root]) return; sheet('<div></div>'); kuranKok(root) }).catch(() => {}) }

/* ---- Kur'an i'râb modülü ---- */
const QCACHE = {};
const qText = s => QCACHE[s] || (QCACHE[s] = fetch(`data/q/quran-uthmani/${s}.json`).then(r => { if(!r.ok) throw 0; return r.json() }));
function kuranListe(){
  const last = LS.get('medrese.kuranSon', null);
  V.innerHTML = bar('Kur’an i‘râbı', '/kitap/kuran') + `<div class="wrap">${last ? `<a class="btn pri" href="#/kuran/${last.s}/${last.a}">Devam et · ${S_TR[last.s - 1]} ${last.s}:${last.a} ›</a>` : ''}
   <input class="srch" id="sq" placeholder="Sûre ara (ad veya numara)"><div class="slist">${S_TR.map((n, i) => `<a href="#/kuran/${i + 1}" data-n="${(i + 1) + ' ' + n.toLocaleLowerCase('tr')}"><i>${i + 1}</i><b>${n}</b><span lang="ar">${S_AR[i]}</span><small>${S_CNT[i]} âyet</small></a>`).join('')}</div></div>`;
  $('#sq').oninput = e => { const q = e.target.value.toLocaleLowerCase('tr').trim(); $$('.slist a').forEach(a => a.style.display = !q || a.dataset.n.includes(q) ? '' : 'none') };
}
async function kuranSure(s, focus, w){
  const mode = () => LS.get('mihrab.kwMode', 'sarf');
  V.innerHTML = bar(`${s}. ${S_TR[s - 1]}`, '/kuran') + `<div class="wrap"><p class="lead">Yükleniyor…</p></div>`;
  let d; try{ d = await qText(s) }catch(e){ V.querySelector('.lead').textContent = 'Sûre yüklenemedi; internet bağlantınızı kontrol edin.'; return }
  const strip = (n, t) => { if(n !== 1 || s === 1 || s === 9) return t; const x = t.split(' '); return x.slice(4).join(' ') };
  const toAr = n => String(n).replace(/\d/g, c => '٠١٢٣٤٥٦٧٨٩'[c]);
  V.innerHTML = bar(`${s}. ${S_TR[s - 1]}`, '/kuran') + `<div class="wrap">
   <div class="qmode"><span>Kelimeye dokununca:</span><span class="seg"><button data-m="sarf">Sarf <i lang="ar">صرف</i></button><button data-m="nahiv">Nahiv <i lang="ar">نحو</i></button></span></div>
   <div class="qsh"><div lang="ar">سُورَةُ ${S_AR[s - 1]}</div>${s !== 1 && s !== 9 ? '<div class="qb" lang="ar">بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ</div>' : ''}</div>
   ${d.a.map(a => `<div class="ay" id="a${a.n}" data-a="${a.n}"><div class="ar-t" lang="ar">${Kelime.wrap(strip(a.n, a.t))} <span class="num">${toAr(a.n)}</span></div></div>`).join('')}
   <div class="qnav">${s > 1 ? `<a class="btn" href="#/kuran/${s - 1}">‹ ${S_TR[s - 2]}</a>` : '<span></span>'}${s < 114 ? `<a class="btn" href="#/kuran/${s + 1}">${S_TR[s]} ›</a>` : ''}</div>
   <p class="taslak">Veri: Quranic Arabic Corpus (GNU GPL).</p></div>`;
  const setM = () => $$('.qmode [data-m]').forEach(b => b.setAttribute('aria-pressed', b.dataset.m === mode()));
  setM(); $$('.qmode [data-m]').forEach(b => b.onclick = () => { LS.set('mihrab.kwMode', b.dataset.m); setM() });
  if(focus){ const e = $('#a' + focus); if(e) e.scrollIntoView({ block: 'center' }) }
  if(w != null && focus) setTimeout(() => Kelime.open(s, focus, w), 300);
  LS.set('medrese.kuranSon', { s, a: focus || 1 });
  kuranSure.s = s;
}
const serhte = e => !!(e.target.closest && e.target.closest('.serh')); /* şerhin içindeki dokunuş dışarıya sayılmaz */
V.addEventListener('click', e => serhte(e) || kuranTap(e));
function kuranTap(e){ if(!location.hash.startsWith('#/kuran/')) return; const ay = e.target.closest('.ay'); if(!ay) return; LS.set('medrese.kuranSon', { s: kuranSure.s, a: +ay.dataset.a }); Kelime.onTap(e, kuranSure.s) }
if(window.Kelime){ Kelime.cfg.jump = (s, a, w) => go(`/kuran/${s}/${a}/${w}`); Kelime.cfg.irab = null }


/* ======================================================================
   KİTAPLAR (Binâ, Maksûd, İzzî, Avâmil, Âcurrûmiyye, Katru'n-nedâ)
   ====================================================================== */
const KITAPLAR = ['bina', 'maksud', 'izzi', 'avamil', 'birgivi', 'izhar', 'zuruf', 'kavaid', 'ajurrumiyye', 'katr', 'serhkatr', 'kafiye'];
const KC = {}, KP = {};
const kitapYukle = id => KP[id] || (KP[id] = getJSON(`data/kitap/${id}.json`, j => Array.isArray(j.bolumler)).then(j => (KC[id] = j)).catch(e => { delete KP[id]; throw e }));
let YDSB = null, MOD = null;
/* YDS Arapça: tam banka şifreli (banka.enc, Pro YDS ya da Max anahtarıyla açılır — kilit.js); anahtar yoksa açık örnek (1. deneme) yüklenir */
const ydsOrnek = () => getJSON('data/yds/ornek.json', j => Array.isArray(j.sorular) && j.pasajlar);
/* ŞİMDİLİK ÜCRETSİZ: tam banka düz banka.json olarak yayında (kadem.html UCRETSIZ ile aynı karar) */
const YDS_UCRETSIZ = true;
const ydsYukle = () => YDSB ? Promise.resolve(YDSB) : YDS_UCRETSIZ ? getJSON('data/yds/banka.json', j => Array.isArray(j.sorular) && j.pasajlar).catch(() => ydsOrnek()).then(j => (YDSB = j)) : (window.Kilit && Kilit.var('yds')
  ? fetch('data/yds/banka.enc', { cache: 'no-cache' }).then(r => { if(!r.ok) throw 0; return r.text() }).then(x => Kilit.coz(x)).then(j => { if(!Array.isArray(j.sorular)) throw 0; return j }).catch(() => ydsOrnek())
  : ydsOrnek()).then(j => (YDSB = j));
const UYG = () => { try{ return sessionStorage.getItem('mihrab.uyg') === '1' || matchMedia('(display-mode: standalone)').matches || document.referrer.indexOf('android-app://') === 0 }catch(e){ return false } };
const ydsAcikMetin = () => { const a = MOD && (MOD.alanlar || [])[0], m = a && MOD.metinler.find(x => x.alan === a[0]); return m && m.id };
function ydsKilit(ne){
  V.innerHTML = bar(ne || 'YDS Arapça', '/yds') + `<div class="wrap"><div class="ydsh ydskilit"><div class="hero-ar" lang="ar">🔒</div><h2>Bu bölüm üyelikle açılır</h2>
   <p class="lead">YDS Arapça’nın 1. denemesi ve bir okuma metni herkese açık. Öteki denemeler, konu konu sorular, kelime kartları ve okuma metinleri <b>Pro · YDS Arapça</b> ya da <b>Max</b> üyelikle açılır.</p>
   <div class="hero-b"><a class="btn pri" href="kadem.html#giris=1">Giriş yap · üyeliğimi kontrol et</a>${UYG() ? '' : '<a class="btn" href="kadem-uyelik.html">Paketler</a>'}<a class="btn" href="#/yds">YDS ana sayfası</a></div></div></div>`;
}
const modYukle = () => MOD ? Promise.resolve(MOD) : getJSON('data/modern/modern.json', j => Array.isArray(j.metinler)).then(j => (MOD = j));
/* Bütün kitaplar + YDS + modern metinler (≈1 MB) açılışta değil, ilk gerektiğinde (tekrar, rapor, harita, günlük soru) indirilir */
let YUK_P = null;
const YUK = { then: (a, b) => (YUK_P || (YUK_P = Promise.all([...KITAPLAR.map(id => kitapYukle(id).catch(() => null)), ydsYukle().catch(() => null), modYukle().catch(() => null)]))).then(a, b) };
const YDS_TIP = {
  kelime: ['Kelime bilgisi', 'Cümlede boş bırakılan yere uygun sözcüğü bulunuz.'],
  gramer: ['Dilbilgisi', 'Cümlede boş bırakılan yere uygun sözcük veya ifadeyi bulunuz.'],
  cloze: ['Paragrafta boşluk doldurma (cloze)', 'Parçada numaralanmış yerlere uygun sözcük veya ifadeyi bulunuz.'],
  tamamlama: ['Cümle tamamlama', 'Verilen cümleyi uygun şekilde tamamlayan ifadeyi bulunuz.'],
  ceviri: ['Çeviri (Arapça ↔ Türkçe)', 'Verilen cümleye anlamca en yakın çeviriyi bulunuz.'],
  paragraf: ['Okuduğunu anlama (paragraf)', 'Parçaya göre soruları cevaplayınız.'],
  diyalog: ['Diyalog tamamlama', 'Diyalogda boş bırakılan yere uygun düşen ifadeyi bulunuz.'],
  yakin: ['Anlamca en yakın cümle', 'Verilen cümleye anlamca en yakın cümleyi bulunuz.'],
  bosluk: ['Parçada boşluğa uygun cümle', 'Parçada boş bırakılan yere, anlam bütünlüğünü sağlayacak cümleyi bulunuz.'],
  bozan: ['Anlam bütünlüğünü bozan cümle', 'Cümleler sırasıyla okunduğunda anlam bütünlüğünü bozan cümleyi bulunuz.']
};
const HARF5 = ['A', 'B', 'C', 'D', 'E'];
const arMi = s => /[؀-ۿ]/.test(s || '') && !/[a-zçğıöşü]{3}/i.test((s || '').replace(/[؀-ۿ]/g, ''));

function extQ(id){
  const [tip, a, b] = id.split('|');
  if(tip === 'kitap'){
    const K = KC[a], s = K && K.sorular && K.sorular[+b]; if(!s) return null;
    const sira = shuffle(s.k.map((x, i) => i));
    return { id, tag: 'kitap:' + a, soru: esc(s.s), kelime: s.w || '', secenek: sira.map(i => ({ v: i, t: arMi(s.k[i]) ? `<span lang="ar" class="ar2s">${esc(s.k[i])}</span>` : esc(s.k[i]) })), dogru: s.d, aciklama: esc(s.a || '') };
  }
  if(tip === 'yds'){
    const q = YDSB && YDSB.sorular.find(x => x.id === a); if(!q) return null;
    return { id, tag: 'yds:' + q.tip, soru: ydsSoruHTML(q), secenek: q.k.map((x, i) => ({ v: i, t: `<b class="sk">${HARF5[i]})</b> ` + (arMi(x) ? `<span lang="ar" class="ar2s">${esc(x)}</span>` : esc(x)) })), dogru: q.d, aciklama: esc(q.a || ''), ham: true };
  }
  if(tip === 'mo'){
    const m = MOD && MOD.metinler.find(x => x.id === a), s = m && m.sorular[+b]; if(!s) return null;
    return { id, tag: 'mo', soru: `<span class="qsrc">${esc(m.baslik)}</span> ` + (arMi(s.s) ? `<span lang="ar" class="ar2s">${esc(s.s)}</span>` : esc(s.s)), secenek: shuffle(s.k.map((x, i) => ({ v: i, t: arMi(x) ? `<span lang="ar" class="ar2s">${esc(x)}</span>` : esc(x) }))), dogru: s.d, aciklama: esc(s.a || '') };
  }
  if(tip === 'mk'){
    const all = kelimeHavuz(), w = all.find(x => x[0] === a); if(!w) return null;
    const yanlis = shuffle(all.filter(x => x[1] !== w[1])).slice(0, 3);
    const op = shuffle([w, ...yanlis]);
    return { id, tag: 'mk', soru: 'Bu kelimenin anlamı nedir?', kelime: w[0], secenek: op.map(x => ({ v: x[1], t: esc(x[1]) })), dogru: w[1], aciklama: `${w[0]}: ${w[1]}${w[2] ? ' — ' + w[2] : ''}` };
  }
  return null;
}
function kelimeHavuz(){ const out = []; if(MOD) MOD.kelime.forEach(t => t.liste.forEach(x => out.push(x))); if(YDSB && YDSB.kelime) YDSB.kelime.forEach(x => out.push(x)); return out }

function pasaj(p, serh){
  if(!serh || p.length < 380) return [p];
  const r = p.split(/\s(?=(?:ولما |فإن قلت|قلت |وأما |فأما |ثم ذكرت|ثم بينت|وقد تبين|والحاصل|ومثال |والدليل|ومن ذلك|وتقرير|الحالة |وذلك كقوله|قال الشاعر|وقال آخر|وقال الله|قال الله))/);
  const o = []; r.forEach(x => { if(o.length && o[o.length - 1].length < 160) o[o.length - 1] += ' ' + x; else o.push(x) }); return o;
}
/* Uzun kitapta (İzhâr 46 bin öğe) bütün bölümleri birden çizmek telefonu saniyelerce donduruyordu: ilk bölüm hemen,
   ötekiler ekrana yaklaşınca çizilir. Çizilmemiş bölüm, yazı uzunluğuna göre tahmini yükseklikte boş durur. */
let BC = null, TB_G = null;
function tembelBolum(K, sec, bagla){
  const ciz = i => { const d = $('#b-' + i); if(!d || !d.classList.contains('tmb')) return; const t = document.createElement('template'); t.innerHTML = sec(K.bolumler[i], i); const y = t.content.firstElementChild; d.replaceWith(y); bagla(y) };
  if(TB_G) TB_G.disconnect();
  TB_G = 'IntersectionObserver' in window ? new IntersectionObserver(L => L.forEach(x => { if(x.isIntersecting){ TB_G.unobserve(x.target); ciz(+x.target.dataset.tb) } }), { rootMargin: '900px 0px' }) : null;
  $$('.tmb').forEach(d => TB_G ? TB_G.observe(d) : ciz(+d.dataset.tb));
  return ciz;
}
const tbYer = (s, i) => { const n = (s.p || []).reduce((a, p) => a + p.length, 0) + (s.n || []).join('').length, g = Math.max(280, Math.min(innerWidth, 820) - 60); return `<section class="sec tmb" id="b-${i}" data-tb="${i}" style="min-height:${Math.round(190 + (s.p || []).length * 90 + (s.ornek || []).length * 44 + n * 330 / g)}px"><h3><span class="kt">${esc(s.tr_b || '')}</span><span lang="ar">${esc(s.b || '')}</span></h3></section>` };
/* bölüme git: hedef ve komşuları önce çizilir; üstteki bölümler çizildikçe yer kaymasın diye kısa süre yeniden hizalanır */
function bolumeGit(ciz, n){
  ciz(n); ciz(n - 1); ciz(n + 1); const d = $('#b-' + n); if(!d) return; d.scrollIntoView();
  let k = 0, dokundu = false; ['touchstart', 'wheel', 'keydown'].forEach(o => addEventListener(o, () => { dokundu = true }, { once: true, passive: true }));
  const hz = () => { if(!d.isConnected || dokundu || k++ > 8) return; if(Math.abs(d.getBoundingClientRect().top - (parseFloat(getComputedStyle(d).scrollMarginTop) || 0)) > 4) d.scrollIntoView(); setTimeout(hz, 60) }; setTimeout(hz, 60);
}
async function kitapOku(id, bi){
  const b = BOOKS.find(x => x.id === id); if(!b) return home();
  if(!KC[id]) V.innerHTML = bar(b ? b.ad : 'Kitap', '/kitap/' + id) + '<div class="wrap"><p class="lead">Yükleniyor…</p></div>';
  const h0 = location.hash; let K; try{ K = await kitapYukle(id) }catch(e){ V.querySelector('.lead').textContent = 'Kitap yüklenemedi; internet bağlantınızı kontrol edin.'; return }
  const [SR, CV] = await Promise.all([CALISMA.includes(id) ? serhYukle(id) : null, id === 'bina' ? BC || getJSON('data/kitap/bina_cetvel.json').then(x => (BC = x)).catch(() => null) : null]), SB = SR && SR.b || [];
  if(location.hash !== h0) return; /* beklerken başka ekrana geçildiyse üstüne yazma */
  const cetvel = CV ? `<section class="cetvel"><h2>${esc(CV.baslik)}</h2><p class="lnk">Her bâba dokunun: vezin, misal, aslı, ziyade harfleri ve kısa muhtelife. Matn sırası aşağıdaki bölümlerdedir.</p>${CV.gruplar.map(g => `<div class="cvg${g.mulhak ? ' mlh' : ''}"><h3>${esc(g.ad)} <span lang="ar">${esc(g.ar)}</span></h3>${g.not ? `<p class="snote">${esc(g.not)}</p>` : ''}${g.babs.map(x => `<details class="cvb"><summary><b>${esc(x.ad)}</b><span lang="ar">${esc(x.vezin)}</span></summary>
    <table class="kwt"><tr><th>Misal</th><td lang="ar">${esc(x.misal)}</td></tr><tr><th>Aslı</th><td>${esc(x.asl)}</td></tr>${x.ilhak ? `<tr><th>İlhâk</th><td><span lang="ar">${esc(x.ilhak)}</span> bâbına mülhak</td></tr>` : ''}<tr><th>Ziyade</th><td>${esc(x.ziyade)}</td></tr><tr><th>Binâsı</th><td>${x.lazim ? 'Lâzım' : 'Müteaddî (çoğunlukla)'}</td></tr></table>
    <div class="mtl cvm">${x.mh.map(m => `<span class="mw"><b lang="ar">${esc(m[1])}</b><i>${esc(m[0])}</i></span>`).join('')}</div>
    <p class="cvo" lang="ar">${esc(x.mh.map(m => m[1]).join(' '))}</p><a class="lnk" href="#" data-to="${x.ref.split('.')[0]}">Matnda oku ›</a></details>`).join('')}</div>`).join('')}</section>` : '';
  const ok = LS.get('medrese.okundu', {}), trA = LS.get('medrese.ktr', false);
  const sec = (s, i) => `<section class="sec" id="b-${i}"><h3><span class="kt">${esc(s.tr_b || '')}</span><span lang="ar">${esc(s.b || '')}</span></h3>
    ${s.n ? `<div class="dn">${s.n.map(x => `<p>${x}</p>`).join('')}</div>` : ''}
    ${s.ornek && s.ornek.length ? `<table class="orn">${s.ornek.map(o => `<tr><td lang="ar">${esc(o[0])}</td><td>${esc(o[1] || '')}</td></tr>`).join('')}</table>` : ''}
    ${(s.p || []).map((p, j) => `<div class="mp ${s.tr && s.tr[j] ? 'tk' : ''} ${trA ? 'ac' : ''} ${s.pt ? (s.pt[j] === 'm' ? 'mtn' : 'srh') : ''}">${s.pt && s.pt[j] === 'm' ? `<span class="etk">Matn · متن</span>` : ''}${!s.pt || s.pt[j] === 'm' ? `<button class="sesb" data-ses="${i}.${j}" aria-label="Sesli oku">🔊</button>` : ''}${pasaj(p, !!s.pt).map(x => `<p class="mt" lang="ar">${esc(x)}</p>`).join('')}${s.tr && s.tr[j] ? `<p class="mtr">${esc(s.tr[j])}</p>` : ''}</div>${SB[i] && SB[i][j] ? serhHtml(SB[i][j], '', SR.tur) : ''}`).join('')}
    <div class="sf">${'speechSynthesis' in window ? `<button class="btn sm" data-sesb="${i}">🔊 Bölümü dinle</button> ` : ''}<button class="btn sm ${ok[id + '#' + i] ? 'on' : ''}" data-ok="${i}">${ok[id + '#' + i] ? '✓ Okundu' : 'Okudum'}</button>${K.sorular && K.sorular.some(q => q.b === i) ? ` <a class="btn sm" href="#" data-bq="${i}">Bu bâbtan sorular</a>` : ''} <a class="lnk" target="_blank" rel="noopener" href="${bugLink(id + ' bâb ' + (i + 1), s.tr_b || s.b)}">Hata bildir</a></div></section>`;
  V.innerHTML = bar(b ? b.ad : K.baslik, '/kitap/' + id) + `<div class="wrap">
    <div class="kbaslik"><div lang="ar">${esc(K.baslik)}</div><details class="kkay"><summary>Kaynak hakkında</summary><small>${esc(K.tur === 'serh' ? K.kaynak + ' · Altın çerçeveli kısımlar matn, altındakiler şerhtir' : K.tur === 'ders' ? 'Ders notu' : 'Matn: ' + K.kaynak)}${K.tr_kaynak ? ' · ' + esc(K.tr_kaynak) : ''}</small></details></div>
    ${K.tur !== 'ders' ? `<div class="tools"><span class="lnk">Türkçesi için cümleye dokunun</span> <label><input type="checkbox" id="ktr" ${trA ? 'checked' : ''}> Hepsini göster</label></div>` : ''}
    ${K.bolumler.length > 0 ? `<details class="tocd"><summary>📑 İçindekiler (${K.bolumler.length} bölüm)</summary><ol class="tocl">${K.bolumler.map((s, i) => `<li><a href="#" data-to="${i}" class="${ok[id + '#' + i] ? 'done' : ''}">${esc(s.tr_b || s.b)}</a></li>`).join('')}</ol></details>` : `<div class="toc">${K.bolumler.map((s, i) => `<a href="#" data-to="${i}" class="${ok[id + '#' + i] ? 'done' : ''}">${esc(s.tr_b || s.b)}</a>`).join('')}</div>`}
    ${cetvel}
    ${K.bolumler.map((s, i) => i < 1 ? sec(s, i) : tbYer(s, i)).join('')}
    <div class="end">${K.sorular ? `<a class="btn pri big" href="#/oku/${id}/alistirma">Bu kitaptan alıştırma (${K.sorular.length} soru) ›</a>` : ''}</div>
    </div>`;
  const bagla = kok => {
    $$('.mp.tk', kok).forEach(m => m.onclick = () => m.classList.toggle('ac'));
    $$('[data-ses]', kok).forEach(x => x.onclick = e => { e.stopPropagation(); const [a, c] = x.dataset.ses.split('.'); seslendir(K.bolumler[a].p[c], x) });
    $$('[data-sesb]', kok).forEach(x => x.onclick = () => seslendir(K.bolumler[x.dataset.sesb].p.join('\n'), x));
    $$('[data-ok]', kok).forEach(x => x.onclick = () => { const o = LS.get('medrese.okundu', {}), k = id + '#' + x.dataset.ok; if(o[k]) delete o[k]; else o[k] = 1; LS.set('medrese.okundu', o); x.classList.toggle('on'); x.textContent = o[k] ? '✓ Okundu' : 'Okudum'; kitapRozet(id) });
    $$('[data-bq]', kok).forEach(a => a.onclick = e => { e.preventDefault(); const n = +a.dataset.bq; alistirma({ ids: K.sorular.map((q, i) => [q, i]).filter(([q]) => q.b === n).map(([, i]) => `kitap|${id}|${i}`), title: b.ad }) });
  };
  bagla(V);
  const ciz = tembelBolum(K, sec, bagla);
  $$('[data-to]').forEach(a => a.onclick = e => { e.preventDefault(); bolumeGit(ciz, +a.dataset.to) });
  const kt = $('#ktr'); if(kt) kt.onchange = e => { LS.set('medrese.ktr', e.target.checked); kitapOku(id) };
  if(bi != null && bi !== '' && $('#b-' + bi)) bolumeGit(ciz, +bi);
}
async function kitapAlistirma(id){ if(!BOOKS.some(b => b.id === id)) return home(); const K = await kitapYukle(id).catch(() => null); if(!K || !K.sorular) return go('/kitap/' + id); alistirma({ ids: shuffle(K.sorular.map((q, i) => `kitap|${id}|${i}`)).slice(0, 12), title: (BOOKS.find(b => b.id === id) || {}).ad + ' alıştırması' }) }
function kitapRozet(id){
  const K = KC[id]; if(!K) return; const o = LS.get('medrese.okundu', {}), hepsi = K.bolumler.every((s, i) => o[id + '#' + i]);
  const S = SRS.all(), ks = Object.keys(S).filter(k => k.startsWith('kitap|' + id + '|')), dog = ks.reduce((n, k) => n + S[k].ok, 0), yan = ks.reduce((n, k) => n + S[k].bad, 0);
  const rz = LS.get('medrese.rozet', {}), b = BOOKS.find(x => x.id === id);
  if(hepsi && (!K.sorular || (dog >= Math.min(10, K.sorular.length) && dog / Math.max(1, dog + yan) >= 0.8)) && !rz[id]){ rz[id] = Date.now(); LS.set('medrese.rozet', rz); sheet(`<div class="rozet"><div class="rz-i">✦</div><h2>${b.ad}’i bitirdin</h2><p>Bütün bâbları okudun${K.sorular ? ' ve alıştırmalarda başarılı oldun' : ''}. Tebrikler.</p></div>`) }
}

/* ======================================================================
   OKUMA METİNLERİ: kelimeye dokununca anlam · harekeleme
   Anlam sırası: metnin kendi sözlüğü → YDS ve modern metin sözlükleri → genel Arapça sözlük (data/roman/sozluk_ar.json).
   Hareke: yalnız elle harekelenmiş metinlerde düğme çıkar; kapalıyken harekeler gizlenir, açıkken metin olduğu gibi gösterilir.
   ====================================================================== */
const HRK_RE = /[\u064B-\u0652\u0670]/g;
const harSil = s => String(s == null ? '' : s).replace(HRK_RE, '');
const harVar = s => (String(s).match(HRK_RE) || []).length * 2 > harSil(s).replace(/[^\u0621-\u064A]/g, '').length;
const arNorm = w => harSil(w).replace(/[^\u0621-\u064A]/g, '').replace(/[إأآٱ]/g, 'ا').replace(/ى/g, 'ي');
const hareOn = () => !!LS.get('medrese.hareke', false);
let SZ = null, SZP = null;
/* Arapça metni kelime kelime sarar (dokunulabilir); elle harekeli metinde hareke ayarına uyar */
function arMetin(t){
  t = String(t == null ? '' : t); const sil = harVar(t) && !hareOn();
  const par = tok => { const m = tok.match(/^([^\u0621-\u064A]*)([\u0621-\u064A][\u0621-\u0652\u0670\u0640]*)(.*)$/); if(!m) return esc(tok);
    return esc(m[1]) + `<span class="w">${esc(sil ? harSil(m[2]) : m[2])}</span>` + (m[3] ? par(m[3]) : '') };
  return t.split(/(\s+)/).map(tok => !tok || /^\s+$/.test(tok) ? tok : par(tok)).join('');
}
const hrkDugme = t => t && harVar(t) ? `<button class="btn sm hrk${hareOn() ? ' on' : ''}" id="hrk" aria-pressed="${hareOn()}">${hareOn() ? 'Harekeyi kaldır' : 'Harekele'}</button>` : '';
function hrkBagla(yenile){ const b = $('#hrk'); if(b) b.onclick = () => { LS.set('medrese.hareke', !hareOn()); yenile() } }
const szYukle = () => SZ ? Promise.resolve(SZ) : SZP || (SZP = getJSON('data/roman/sozluk_ar.json').then(g => {
  const o = new Map(), ekle = (k, v) => { const n = arNorm(k); if(n && v && !o.has(n)) o.set(n, [k, v]) };
  if(YDSB){ Object.values(YDSB.sozluk || {}).forEach(L => L.forEach(x => ekle(x[0], x[1]))); (YDSB.kelime || []).forEach(x => ekle(x[0], x[1])) }
  if(MOD){ MOD.metinler.forEach(m => (m.sozluk || []).forEach(x => ekle(x[0], x[1]))); (MOD.kelime || []).forEach(t => t.liste.forEach(x => ekle(x[0], x[1]))) }
  for(const k in g) ekle(k, g[k]); return (SZ = o);
}).catch(e => { SZP = null; throw e }));
function kelAra(w, yerel){
  const n = arNorm(w); if(!n) return null;
  const aday = [n].concat(window.arAday ? arAday(n) : []).map(arNorm);
  const L = new Map(); (yerel || []).forEach(x => { const k = arNorm(x[0]); if(k && !L.has(k)) L.set(k, x) });
  for(const c of aday) if(L.has(c)) return L.get(c);
  if(SZ) for(const c of aday) if(SZ.has(c)) return SZ.get(c);
  return null;
}
function kelPop(el){
  $$('.w.wsel').forEach(x => x.classList.remove('wsel')); el.classList.add('wsel');
  const w = el.textContent, pas = el.closest('[data-p]'), mt = el.closest('[data-m]');
  const yerel = pas && YDSB && YDSB.sozluk ? YDSB.sozluk[pas.dataset.p] : mt && MOD ? ((MOD.metinler.find(x => x.id === mt.dataset.m) || {}).sozluk) : null;
  let p = $('#kpop'); if(!p){ p = document.createElement('div'); p.id = 'kpop'; p.className = 'kpop'; p.setAttribute('role', 'dialog'); document.body.appendChild(p) }
  const yaz = h => { const z = kelAra(w, yerel), b = harSil(w);
    p.innerHTML = `<div class="kp-ust"><span class="kp-ar" lang="ar">${esc(z && harSil(z[0]) === b ? z[0] : w)}</span><button class="kp-x" aria-label="Kapat">✕</button></div>
      ${z ? `<div class="kp-m">${esc(z[1])}</div>${arNorm(z[0]) !== arNorm(w) ? `<div class="kp-k">Sözlükteki biçim: <span lang="ar">${esc(z[0])}</span></div>` : ''}` : `<div class="kp-m kp-yok">${h ? 'Sözlük yükleniyor…' : 'Bu biçim sözlükte bulunamadı.'}</div>`}
      <div class="kp-alt"><a href="sozluk.html?dil=ar&q=${encodeURIComponent(arNorm(w))}">Sözlükte aç ›</a></div>`;
    p.querySelector('.kp-x').onclick = kelKapat; p.classList.add('show');
    return z };
  if(SZ || kelAra(w, yerel)) return yaz(false);
  yaz(true); szYukle().then(() => { if(el.classList.contains('wsel')) yaz(false) }).catch(() => { if(el.classList.contains('wsel')) yaz(false) });
}
function kelKapat(){ const p = $('#kpop'); if(p) p.classList.remove('show'); $$('.w.wsel').forEach(x => x.classList.remove('wsel')) }
document.addEventListener('click', e => {
  if(serhte(e)) return;
  const w = e.target.closest && e.target.closest('.w');
  if(w && w.closest('.pas, .mtext, .qar')) return kelPop(w);
  if(!(e.target.closest && e.target.closest('#kpop'))) kelKapat();
});
window.addEventListener('hashchange', kelKapat);

/* ======================================================================
   YDS ARAPÇA
   ====================================================================== */
function ydsSoruHTML(q){
  const P = q.p && YDSB.pasajlar[q.p], ar = P && arMi(P), qa = arMi(q.q);
  const pas = P ? `<div class="pas" lang="${ar ? 'ar' : 'tr'}"${ar ? ` data-p="${esc(q.p)}"` : ''}>${(ar ? arMetin(P) : esc(P)).replace(/\((\d+)\)/g, '<b class="pn">($1)</b>').replace(/\n/g, '<br>')}</div>` : '';
  return `<div class="ydst">${esc(YDS_TIP[q.tip][1])}</div>${pas}<div class="${qa ? 'qar' : 'qtr'}" ${qa ? 'lang="ar"' : ''}>${(qa ? esc(q.q).replace(/[\u0621-\u064A][\u0621-\u0652\u0670\u0640]*/g, '<span class="w">$&</span>') : esc(q.q)).replace(/----/g, '<span class="bos">-----</span>').replace(/\n/g, '<br>')}</div>`;
}
/* YDS Arapça’nın ana sayfası artık Diller › YDS’de; eski ana sayfa açılmaz, oraya yönlendirir. */
function ydsDillere(){ try{ localStorage.setItem('diller.yds', JSON.stringify('ar')) }catch(e){} location.replace('diller.html#yds-ar') }
async function yds(p1, p2){
  V.innerHTML = bar('YDS Arapça', 'diller.html#yds-ar') + '<div class="wrap"><p class="lead">Yükleniyor…</p></div>';
  try{ await ydsYukle() }catch(e){ V.querySelector('.lead').textContent = 'Soru bankası yüklenemedi.'; return }
  const Q = YDSB.sorular, S = SRS.all(), ORN = !!YDSB.ornek;
  if(ORN){ if(p1 === 'kilit' || p1 === 'tip' || p1 === 'kelime' || p1 === 'tema' || p1 === 'haber' || (p1 === 'deneme' && p2 && +p2 !== 1)) return ydsKilit();
    if(p1 === 'metin'){ await modYukle().catch(() => null); if(p2 !== ydsAcikMetin()) return ydsKilit('Okuma metni') } }
  if(p1 === 'tip') return alistirma({ ids: shuffle(Q.filter(q => q.tip === p2).map(q => 'yds|' + q.id)), title: 'YDS · ' + YDS_TIP[p2][0], geri: 'diller.html#yds-ar' });
  if(p1 === 'deneme') return p2 ? ydsDeneme(p2) : ydsDenemeler();
  if(p1 === 'kelime') return kartlar((YDSB.kelime || []), 'YDS kelime kartları', 'diller.html#yds-ar');
  if(p1 === 'rehber') return ydsRehber();
  if(p1 === 'metin'){ await modYukle(); const mm = MOD.metinler.find(x => x.id === p2); return modMetin(p2, 'diller.html#yds-ar') }
  if(p1 === 'alan'){ ydsDillere(); return }
  if(p1 === 'alan-eski'){ await modYukle(); const a = (MOD.alanlar || []).find(x => x[0] === p2); if(!a) return ydsDillere();
    const L = MOD.metinler.filter(m => m.alan === p2);
    V.innerHTML = bar(a[1], '/yds') + `<div class="wrap"><h1 lang="ar" class="mh1" style="text-align:center">${esc(a[2])}</h1><div class="mlist">${L.map(m => `<a href="#/yds/metin/${m.id}" class="${LS.get('medrese.modOk', {})[m.id] ? 'done' : ''}"><span class="sv">${ORN && m.id !== ydsAcikMetin() ? '🔒 ' : ''}${esc(m.seviye)}</span><b lang="ar">${esc(m.ar_baslik)}</b><span>${esc(m.baslik)}</span><small>${m.ar.join(' ').split(/\s+/).length} kelime · ${m.sorular.length} soru</small></a>`).join('')}</div></div>`; return }
  if(p1 === 'tema'){ await modYukle(); const tm = MOD.kelime[+p2]; return kartlar(tm.liste, tm.tema, 'diller.html#yds-ar') }
  if(p1 === 'haber'){ await modYukle(); return modHaber('diller.html#yds-ar') }
  if(!p1 || p1 === 'kilit'){ ydsDillere(); return }
  await modYukle().catch(() => null);
  const acc = t => { const ks = Q.filter(q => q.tip === t).map(q => 'yds|' + q.id).filter(k => S[k]); const o = ks.reduce((n, k) => n + S[k].ok, 0), b = ks.reduce((n, k) => n + S[k].bad, 0); return o + b ? `%${Math.round(o / (o + b) * 100)} doğru` : 'başlanmadı' };
  const son = LS.get('medrese.ydsSon', null), TP = YDSB.toplam || {}, kl = ORN ? ' · üyelikle' : '';
  V.innerHTML = bar('YDS Arapça', 'diller.html#yds-ar') + `<div class="wrap">
   <div class="ydsh md-bas"><div class="hero-ar" lang="ar">اِخْتِبَارُ اللُّغَةِ</div>${ORN ? `<a class="kilit-yds" href="#/yds/kilit"><span>1. deneme ve bir okuma metni açık. Bütün bölüm Pro · YDS Arapça ya da Max üyelikle açılır.</span><em>Üyelik ›</em></a>` : ''}<p>ÖSYM YDS Arapça sınavının biçiminde denemeler, açıklamalı sorular ve okuma metinleri.</p></div>
   <div class="yd-say"><div><b>${ORN ? TP.deneme : ydsDn().length}</b><span>deneme</span></div><div><b>${ORN ? TP.soru : Q.length}</b><span>soru</span></div><div><b>80</b><span>soru · 180 dk</span></div></div>
   <a class="yd-ana" href="#/yds/deneme"><span><b>Deneme sınavları</b><small>Süreli ya da süresiz çöz; sonunda açıklamalı cevap anahtarı</small></span><em>Başla ›</em></a>
   ${son ? `<p class="yd-son">Son deneme${son.n ? ' (' + (+son.n) + '.)' : ''}: <b>${esc(String(son.puan))}</b> puan · ${son.dogru}/${son.toplam} doğru · ${new Date(son.t).toLocaleDateString('tr-TR')}</p>` : ''}
   <div class="yd-iki"><a href="#/yds/kelime"><b>Kelime kartları</b><small>${ORN ? TP.kelime : (YDSB.kelime || []).length} sık kelime${kl}</small></a><a href="#/yds/rehber"><b>Sınav rehberi</b><small>Yapı, puan, strateji</small></a></div>
   <p class="yd-kural">Her doğru 1,25 puan · Yanlış doğruyu götürmez</p>
   ${MOD ? `<h2 class="md-h">Okuma metinleri</h2><div class="yd-ml">${(MOD.alanlar || []).map(a => { const n = MOD.metinler.filter(m => m.alan === a[0]).length; return n ? `<a href="#/yds/alan/${a[0]}"><span class="ic"><b>${esc(a[1])}</b><small>${n} metin${ORN ? (a[0] === MOD.alanlar[0][0] ? ' · 1 açık' : ' · üyelikle') : ''}</small></span><span class="ar" lang="ar">${esc(a[2])}</span></a>` : '' }).join('')}</div>
   <h2 class="md-h">Kelime temaları${kl}</h2><div class="tiplist">${MOD.kelime.map((k, i) => `<a href="#/yds/tema/${i}"><b>${esc(k.tema)}</b><small lang="ar">${esc(k.liste.slice(0, 3).map(x => x[0]).join('، '))} … (${k.liste.length})</small></a>`).join('')}<a href="#/yds/kelime"><b>YDS sık kelimeleri</b><small>${ORN ? TP.kelime : (YDSB.kelime || []).length} kelime</small></a><a href="#/yds/haber"><b>Haber Arapçası kalıpları</b><small>el-Cezîre okuma rehberi</small></a></div>` : ''}
   <h2 class="md-h">Konu konu çalış${kl}</h2><div class="tiplist">${Object.keys(YDS_TIP).map(t => { const n = Q.filter(q => q.tip === t).length; return n ? `<a href="#/yds/tip/${t}"><b>${YDS_TIP[t][0]}</b><small>${ORN ? 'Üyelikle açılır' : n + ' soru · ' + acc(t)}</small></a>` : '' }).join('')}</div>
   <p class="taslak">Sorular ÖSYM YDS Arapça sınavının yapısına göre hazırlanmıştır. Gerçek çıkmış sorular için ÖSYM’nin yayımladığı kitapçıklara bakınız.</p>${YDS_UCRETSIZ ? `<p class="ydsdes">Bu bölüm uzun bir emeğin ürünü ve şimdilik herkese açık. Bu çalışmanın reklamsız ve ücretsiz sürmesine katkıda bulunmak isterseniz <a href="https://x.com/Elmihr" target="_blank" rel="noopener">X’ten bize yazın ›</a></p>` : ''}</div>`;
}
function ydsRehber(){
  V.innerHTML = bar('YDS rehberi', 'diller.html#yds-ar') + `<div class="wrap"><div class="rehber">
  <h2>Sınavın yapısı (ÖSYM YDS Arapça)</h2>
  <table class="kwt"><tr><th>1–6</th><td>Cümlede boşluğa uygun sözcük (kelime bilgisi)</td></tr><tr><th>7–16</th><td>Cümlede boşluğa uygun sözcük/ifade (dilbilgisi: harf-i cerler, bağlaçlar, fiil kipleri, i‘râb)</td></tr>
  <tr><th>17–26</th><td>İki parçada numaralanmış boşluklar (cloze test)</td></tr><tr><th>27–36</th><td>Cümle tamamlama</td></tr><tr><th>37–42</th><td>Arapça → Türkçe ve Türkçe → Arapça en yakın çeviri</td></tr>
  <tr><th>43–62</th><td>Beş paragraf, her birinden 4 soru (okuduğunu anlama)</td></tr><tr><th>63–67</th><td>Diyalog tamamlama</td></tr><tr><th>68–71</th><td>Anlamca en yakın cümle</td></tr>
  <tr><th>72–75</th><td>Parçada boşluğa uygun cümle</td></tr><tr><th>76–80</th><td>Anlam bütünlüğünü bozan cümle</td></tr></table>
  <h2>Puan ve süre</h2><p>80 soru, 180 dakika; her doğru 1,25 puan, yanlış cevap doğruyu götürmez — boş bırakmayın. Soru başına ortalama 2 dakika 15 saniye düşer.</p>
  <h2>Strateji</h2><ul>
   <li><b>Önce kelime ve dilbilgisi (1–16):</b> hızlı geçin, 20 dakikayı aşmayın. Dilbilgisinde harf-i cerin fiille uyumu (رغب في / رغب عن), bağlaçlar (لكنّ، بل، حتى، إذ، كي) ve i‘râb (inne’nin ismi mansûb, kâne’nin haberi mansûb) sık çıkar.</li>
   <li><b>Cloze test:</b> boşluğun önünü ve arkasını birlikte okuyun; bağlaç sorularında iki cümlenin ilişkisine (sebep, zıtlık, sonuç) bakın.</li>
   <li><b>Çeviri:</b> önce zamanı (mâzî/muzâri), olumsuzluğu (لم، لن، ما، ليس) ve öznenin kim olduğunu kontrol edin; bunlardan birini bozan şıkları eleyin.</li>
   <li><b>Paragraf:</b> soruları önce okuyun, sonra metne dönün. Ana fikir soruları için ilk ve son cümleye; “metinde değinilmeyen” sorularında şıkları tek tek metinde arayın.</li>
   <li><b>Anlam bütünlüğünü bozan cümle:</b> konudan sapan, zamir veya bağlaçla önceki cümleye bağlanmayan cümleyi arayın.</li>
   <li><b>Okuma alışkanlığı:</b> her gün bir Arapça haber okuyun (Medrese › Modern Arapça). YDS paragrafları bilim, tarih, sağlık, coğrafya, şehirler ve kültür konularındandır.</li></ul>
  <h2>Resmî kaynak</h2><p>Geçmiş yılların soru kitapçıkları ve cevap anahtarları ÖSYM’nin sitesinde yayımlanır: <a href="https://www.osym.gov.tr" target="_blank" rel="noopener">osym.gov.tr</a> › Sınavlar › YDS › Soru kitapçıkları.</p>
  </div></div>`;
}
const YDS_SIRA = ['kelime', 'gramer', 'cloze', 'tamamlama', 'ceviri', 'paragraf', 'diyalog', 'yakin', 'bosluk', 'bozan'];
const ydsDn = () => [...new Set(YDSB.sorular.map(q => q.dn || 1))].sort((a, b) => a - b);
const ydsDQ = n => YDSB.sorular.filter(q => (q.dn || 1) === n).map((q, k) => [q, k]).sort((x, y) => (YDS_SIRA.indexOf(x[0].tip) - YDS_SIRA.indexOf(y[0].tip)) || (x[1] - y[1])).map(x => x[0]);
function ydsDenemeler(){
  const sn = LS.get('medrese.ydsSonlar', {}), yar = LS.get('medrese.ydsD', null);
  V.innerHTML = bar('Deneme sınavları', 'diller.html#yds-ar') + `<div class="wrap"><p class="lead">Her deneme gerçek sınav düzenindedir: 80 soru, yanlış doğruyu götürmez. Başlarken süreli (180 dakika) ya da süresiz çözmeyi seçersiniz. Sınav yarıda kalırsa kaldığınız yerden devam edersiniz.</p>
    ${yar && yar.n ? `<p><a class="btn pri" href="#/yds/deneme/${+yar.n}">Yarıda kalan ${+yar.n}. denemeye devam et</a></p>` : ''}
    <div class="dnl">${ydsDn().map(n => { const r = sn[n], k = ydsDQ(n).length; return `<a href="#/yds/deneme/${n}" class="${r ? 'done' : ''}"><b>${n}. Deneme</b><small>${k} soru</small><span>${r ? `${esc(String(r.puan))} puan · ${+r.dogru}/${+r.toplam}${r.sur === false ? ' · süresiz' : ''}` : 'Henüz çözülmedi'}</span></a>` }).join('')}${YDSB.ornek ? Array.from({ length: Math.max(0, ((YDSB.toplam || {}).deneme || 1) - 1) }, (_, i) => `<a href="#/yds/deneme/${i + 2}" class="kilitli"><b>${i + 2}. Deneme</b><small>80 soru</small><span>🔒 Üyelikle açılır</span></a>`).join('') : ''}</div></div>`;
}
function ydsDeneme(n, secim){
  n = +n; const Q = ydsDQ(n); if(!n || !Q.length) return ydsDenemeler();
  const SURE = 180 * 60e3, KEY = 'medrese.ydsD'; let cev = {}, bas = Date.now(), i = 0, tm, bitti = false, sur = secim !== 'suresiz';
  const esk = LS.get(KEY, null);
  if(esk && esk.n === n && esk.cev && typeof esk.cev === 'object' && esk.bas <= Date.now() && (esk.sur === false || Date.now() - esk.bas < SURE)){
    const ids = new Set(Q.map(q => q.id)); Object.keys(esk.cev).forEach(k => { const v = esk.cev[k]; if(ids.has(k) && Number.isInteger(v) && v >= 0 && v < 5) cev[k] = v });
    bas = esk.bas; i = Math.min(Math.max(0, esk.i | 0), Q.length - 1); sur = esk.sur !== false;
  } else if(!secim){
    const say = {}; Q.forEach(q => say[q.tip] = (say[q.tip] || 0) + 1);
    V.innerHTML = bar(n + '. deneme sınavı', '/yds/deneme') + `<div class="wrap"><div class="dbas"><h2>${n}. Deneme</h2><p>${Q.length} soru · yanlış doğruyu götürmez · her doğru 1,25 puan</p>
      <ul class="dbas-l">${YDS_SIRA.filter(t => say[t]).map(t => `<li><span>${YDS_TIP[t][0]}</span><b>${say[t]}</b></li>`).join('')}</ul>
      <div class="dbas-s"><button class="btn pri" id="dsS"><b>Süreli</b><small>180 dakika, süre bitince sınav kapanır</small></button><button class="btn" id="dsZ"><b>Süresiz</b><small>Geçen süre gösterilir, acele yok</small></button></div>
      <p class="dbas-n">Parçalardaki bir kelimeye dokunduğunuzda anlamı çıkar; harekeli parçalarda “Harekele” düğmesi harekeleri gösterir.</p></div></div>`;
    $('#dsS').onclick = () => ydsDeneme(n, 'sureli'); $('#dsZ').onclick = () => ydsDeneme(n, 'suresiz'); return;
  }
  const kaydet = () => { if(!bitti) LS.set(KEY, { n, cev, bas, i, sur }) };
  const sureYaz = k => `${Math.floor(k / 6e4)}:${String(Math.floor(k / 1e3) % 60).padStart(2, '0')}`;
  const sureMetin = () => sureYaz(sur ? Math.max(0, SURE - (Date.now() - bas)) : Date.now() - bas);
  const show = () => {
    const q = Q[i]; kaydet(); const govde = ydsSoruHTML(q), P = q.p && YDSB.pasajlar[q.p];
    V.innerHTML = bar(n + '. deneme sınavı', '/yds/deneme') + `<div class="wrap"><div class="gbar"><span>Soru <b>${i + 1}</b>/${Q.length}</span><span>Cevaplanan <b>${Object.keys(cev).length}</b></span><span>${sur ? 'Kalan' : 'Geçen'} <b id="dsure">${sureMetin()}</b></span></div>
      ${hrkDugme(P) ? `<div class="dtl">${hrkDugme(P)}</div>` : ''}
      <div class="q">${govde}<div class="opts">${q.k.map((x, k) => `<button data-k="${k}" class="${cev[q.id] === k ? 'sel' : ''}"><b class="sk">${HARF5[k]})</b> ${arMi(x) ? `<span lang="ar" class="ar2s">${esc(x)}</span>` : esc(x)}</button>`).join('')}</div>
      <div class="qf dnav"><button class="btn" id="dp" ${i ? '' : 'disabled'}>‹ Önceki</button><button class="btn" id="dn">${i < Q.length - 1 ? 'Sonraki ›' : 'Bitir'}</button><button class="btn pri" id="db">Sınavı bitir</button></div>
      <div class="dmap">${Q.map((x, k) => `<button data-g="${k}" class="${cev[x.id] != null ? 'c' : ''} ${k === i ? 'cur' : ''}">${k + 1}</button>`).join('')}</div></div></div>`;
    $$('.opts button').forEach(b => b.onclick = () => { const k = +b.dataset.k; if(cev[q.id] === k) delete cev[q.id]; else cev[q.id] = k; if(cev[q.id] != null && i < Q.length - 1) i++; show() });
    $('#dp').onclick = () => { if(i > 0) i--; show() }; $('#dn').onclick = () => { if(i < Q.length - 1){ i++; show() } else if(confirm('Sınavı bitirmek istiyor musunuz?')) bitir() };
    $('#db').onclick = () => { const bos = Q.length - Object.keys(cev).length; if(confirm((bos ? bos + ' soru boş. ' : '') + 'Sınavı bitirmek istiyor musunuz?')) bitir() };
    $$('[data-g]').forEach(b => b.onclick = () => { i = +b.dataset.g; show() });
    hrkBagla(show);
  };
  const bitir = () => {
    if(bitti) return; bitti = true; clearInterval(tm); LS.del(KEY); let d = 0; const by = {};
    Q.forEach(q => { const ok = cev[q.id] === q.d; if(ok) d++; by[q.tip] = by[q.tip] || [0, 0]; by[q.tip][ok ? 0 : 1]++; if(cev[q.id] != null) SRS.grade('yds|' + q.id, ok, 'yds:' + q.tip) });
    const puan = Math.round(d / Q.length * 100 * 100) / 100, kayit = { puan, dogru: d, toplam: Q.length, t: Date.now(), n, sur, dk: Math.round((Date.now() - bas) / 6e4) };
    LS.set('medrese.ydsSon', kayit); const sn = LS.get('medrese.ydsSonlar', {}); sn[n] = kayit; LS.set('medrese.ydsSonlar', sn);
    V.innerHTML = bar(n + '. deneme sonucu', '/yds/deneme') + `<div class="wrap"><div class="empty"><div class="score">${puan}</div><p>${d} doğru / ${Q.length} soru · 100 üzerinden</p><p class="dsonsure">${sur ? 'Süreli' : 'Süresiz'} · ${kayit.dk} dakika</p></div>
      <h2>Soru türüne göre</h2>${Object.entries(by).map(([t, [o, b]]) => `<div class="rr"><span>${YDS_TIP[t][0]}</span><span class="rb"><i style="width:${Math.round(b / (o + b) * 100)}%" class="${b / (o + b) >= .4 ? 'hi' : b / (o + b) >= .2 ? 'md' : ''}"></i></span><b>${o}/${o + b}</b><small><a href="#/yds/tip/${t}">çalış</a></small></div>`).join('')}
      <h2>Cevap anahtarı ve açıklamalar</h2>${Q.map((q, k) => `<details class="ck ${cev[q.id] === q.d ? 'ok' : 'bad'}"><summary>${k + 1}. ${YDS_TIP[q.tip][0]} — ${cev[q.id] == null ? 'boş' : cev[q.id] === q.d ? 'doğru' : 'yanlış (' + HARF5[cev[q.id]] + ')'} · doğru cevap ${HARF5[q.d]}</summary><div class="q">${ydsSoruHTML(q)}<ol type="A" class="ckk">${q.k.map((x, j) => `<li class="${j === q.d ? 'dc' : ''}" ${arMi(x) ? 'lang="ar"' : ''}>${esc(x)}</li>`).join('')}</ol><p>${esc(q.a || '')}</p></div></details>`).join('')}</div>`;
    scrollTo(0, 0);
  };
  tm = setInterval(() => { const e = $('#dsure'); if(!e) return clearInterval(tm); if(sur && SURE - (Date.now() - bas) <= 0) return bitir(); e.textContent = sureMetin() }, 1000);
  show();
}

/* kelime kartları (SRS) */
function kartlar(liste, title, back){
  if(!liste.length){ V.innerHTML = bar(title, back) + '<div class="wrap"><p class="lead">Kelime yok.</p></div>'; return }
  const S = SRS.all(), t = today();
  const sira = [...liste].sort((a, b) => { const x = S['mk|' + a[0]], y = S['mk|' + b[0]]; return (x ? x.due : t - 0.5) - (y ? y.due : t - 0.5) }).slice(0, 20);
  let i = 0, bil = 0;
  const show = () => {
    if(i >= sira.length){ V.innerHTML = bar(title, back) + `<div class="wrap"><div class="empty"><div class="score">${bil}/${sira.length}</div><p>Bilemediğiniz kelimeler tekrar takvimine eklendi.</p><a class="btn pri" href="#" id="yk">Yeni 20 kart</a> <a class="btn" href="#${back}">Geri</a></div></div>`; $('#yk').onclick = e => { e.preventDefault(); kartlar(liste, title, back) }; return }
    const w = sira[i];
    V.innerHTML = bar(title, back) + `<div class="wrap"><div class="prog"><i style="width:${i / sira.length * 100}%"></i></div><div class="kart" id="kart"><div class="kw1" lang="ar">${esc(w[0])}</div><div class="kw2 hide">${esc(w[1])}${w[2] ? `<small>${esc(w[2])}</small>` : ''}</div><p class="kh">Anlamını düşünün, sonra karta dokunun</p></div>
      <div class="qf kq hide"><button class="btn" id="kb">Bilemedim</button><button class="btn pri" id="kk">Bildim</button>${'speechSynthesis' in window ? '<button class="btn" id="ks">▶ Dinle</button>' : ''}</div></div>`;
    $('#kart').onclick = () => { $('.kw2').classList.remove('hide'); $('.kh').classList.add('hide'); $('.kq').classList.remove('hide') };
    $('#kb').onclick = () => { SRS.grade('mk|' + w[0], false, 'mk'); i++; show() };
    $('#kk').onclick = () => { SRS.grade('mk|' + w[0], true, 'mk'); bil++; i++; show() };
    const ks = $('#ks'); if(ks) ks.onclick = () => seslendir(w[0], ks);
  };
  show();
}

/* ======================================================================
   MODERN ARAPÇA
   ====================================================================== */
async function modern(p1, p2){
  V.innerHTML = bar('Modern Arapça', '/') + '<div class="wrap"><p class="lead">Yükleniyor…</p></div>';
  try{ await modYukle() }catch(e){ V.querySelector('.lead').textContent = 'İçerik yüklenemedi.'; return }
  if(p1 === 'metin') return modMetin(p2);
  if(p1 === 'kelime'){ const t = MOD.kelime[+p2]; return kartlar(t.liste, t.tema, '/modern') }
  if(p1 === 'diyalog') return modDiyalog(+p2);
  if(p1 === 'haber') return modHaber();
  if(p1 === 'ders') return modDers();
  if(p1 === 'diyaloglar') return modDiyaloglar();
  location.replace('diller.html#arapca');
}
function modDiyaloglar(){
  V.innerHTML = bar('Diyaloglar', '/modern') + `<div class="wrap"><div class="tiplist">${MOD.diyalog.map((d, i) => `<a href="#/modern/diyalog/${i}"><b>${esc(d.baslik)}</b><small lang="ar">${esc(d.ar_baslik || '')}</small></a>`).join('')}</div></div>`;
}
function modDers(){
  location.href = 'diller.html#arapca';
}
function modMetin(id, geri){
  geri = geri || '/modern';
  const m = MOD.metinler.find(x => x.id === id); if(!m) return go(geri);
  const trG = LS.get('medrese.modTr', false), gls = new Set(m.sozluk.map(x => arNorm(x[0])));
  const metin = m.ar.map((p, i) => p.startsWith('§ ') ? `<h3 class="mara" lang="ar">${esc(p.slice(2))}</h3>${trG && m.tr[i] ? `<p class="mtrh">${esc(String(m.tr[i]).replace(/^§ /, ''))}</p>` : ''}` : `<p lang="ar" class="mpa">${arMetin(p)}</p>${trG && m.tr[i] ? `<p class="mtr">${esc(m.tr[i])}</p>` : ''}`).join('');
  V.innerHTML = bar(m.baslik, geri) + `<div class="wrap"><div class="mbas"><span class="sv">${esc(m.seviye)}</span> <small>${esc(m.konu)}</small><h1 lang="ar" class="mh1">${esc(m.ar_baslik)}</h1></div>
   <div class="tools"><label><input type="checkbox" id="mtr" ${trG ? 'checked' : ''}> Türkçesini göster</label>${hrkDugme(m.ar.join(' '))}${'speechSynthesis' in window ? '<button class="btn sm" id="msesli">▶ Sesli oku</button>' : ''}<span class="lnk">Bir kelimeye dokunun: anlamı çıkar</span></div>
   <div class="mtext" data-m="${esc(id)}">${metin}</div>
   <h2>Sözlük</h2><table class="orn">${m.sozluk.map(x => `<tr><td lang="ar">${esc(x[0])}</td><td>${esc(x[1])}</td></tr>`).join('')}</table>
   <div class="end"><button class="btn pri big" id="msor">Sorular (${m.sorular.length}) ›</button></div></div>`;
  $$('.mtext .w').forEach(w => { const n = arNorm(w.textContent); if(gls.has(n) || gls.has(n.replace(/^(و|ف|ب|ل|ك)/, '')) || gls.has(n.replace(/^(و|ف)?(ب|ل|ك)?ال/, '')) || gls.has(n.replace(/^(وال|فال|بال|لل)/, ''))) w.classList.add('gl') });
  if(window.okumaAyar) okumaAyar($('.mtext'), 'yds-ar', {dil:'ar'});
  $('#mtr').onchange = e => { LS.set('medrese.modTr', e.target.checked); modMetin(id, geri) };
  hrkBagla(() => modMetin(id, geri));
  const sb = $('#msesli'); if(sb) sb.onclick = () => seslendir(m.ar.map(p => p.replace(/^§ /, '')).join(' '), sb);
  $('#msor').onclick = () => { const o = LS.get('medrese.modOk', {}); o[id] = 1; LS.set('medrese.modOk', o); alistirma({ ids: m.sorular.map((s, i) => `mo|${id}|${i}`), title: m.baslik }) };
}
function modDiyalog(i){
  const d = MOD.diyalog[i]; if(!d) return go('/modern');
  V.innerHTML = bar(d.baslik, '/modern/diyaloglar') + `<div class="wrap"><h1 lang="ar" class="mh1">${esc(d.ar_baslik || '')}</h1><div class="dyl">${d.satirlar.map(s => `<div class="dy ${s[0] === d.satirlar[0][0] ? 'a' : 'b'}"><b>${esc(s[0])}</b><p lang="ar">${esc(s[1])}</p><small>${esc(s[2])}</small>${'speechSynthesis' in window ? `<button class="btn sm" data-s="${esc(s[1])}">▶</button>` : ''}</div>`).join('')}</div>
   ${d.not ? `<p class="knote">${esc(d.not)}</p>` : ''}</div>`;
  $$('[data-s]').forEach(b => b.onclick = () => seslendir(b.dataset.s, b));
}
function modHaber(geri){
  V.innerHTML = bar('Haber Arapçası', geri || '/modern') + `<div class="wrap"><div class="rehber">
  <h2>Nereden okumalı?</h2><p>Gerçek haber metinlerini kaynağında okuyun (telif sebebiyle uygulamaya kopyalanmaz):</p>
  <ul><li><a href="https://www.aljazeera.net/news/" target="_blank" rel="noopener">el-Cezîre — Haberler</a> (أخبار)</li><li><a href="https://www.aljazeera.net/ebusiness/" target="_blank" rel="noopener">el-Cezîre — Ekonomi</a> (اقتصاد)</li><li><a href="https://www.aljazeera.net/science/" target="_blank" rel="noopener">el-Cezîre — Bilim ve teknoloji</a></li><li><a href="https://www.aljazeera.net/culture/" target="_blank" rel="noopener">el-Cezîre — Kültür</a></li><li><a href="https://www.aa.com.tr/ar" target="_blank" rel="noopener">Anadolu Ajansı Arapça</a> · <a href="https://www.trtarabi.com" target="_blank" rel="noopener">TRT Arabi</a> · <a href="https://www.bbc.com/arabic" target="_blank" rel="noopener">BBC Arabic</a></li></ul>
  <h2>Nasıl çalışmalı?</h2><ol><li>Günde bir haber seçin; önce yalnızca başlığı ve ilk paragrafı okuyun (haberin özü oradadır).</li><li>Bilmediğiniz en fazla 10 kelimeyi not alın ve buradaki kelime kartlarına benzer şekilde tekrar edin.</li><li>Haberin kim, ne, nerede, ne zaman sorularını Arapça cevaplayın.</li><li>Haftada bir aynı konudan (ör. ekonomi) üç haber okuyun: kalıp ifadeler kendiliğinden yerleşir.</li></ol>
  <h2>Haber dilinin kalıp ifadeleri</h2><table class="orn">${(MOD.kaliplar || []).map(x => `<tr><td lang="ar">${esc(x[0])}</td><td>${esc(x[1])}</td></tr>`).join('')}</table></div></div>`;
}

/* ======================================================================
   GÜNLÜK SORU · İ'RÂB OYUNU · ÖĞRENME HARİTASI
   ====================================================================== */
function gunHavuz(){ const ids = []; MODEL_ROOTS.forEach(r => ['mazi', 'muz', 'lan', 'lam', 'nehy', 'emr'].forEach(k => [1, 3, 5, 9, 13].forEach(si => { if(secOf(r, MODEL[r].bab, k) && secOf(r, MODEL[r].bab, k).rows.some(x => x.si === si)) ids.push(['siga', r, MODEL[r].bab, k, si].join('|')) }))); KITAPLAR.forEach(id => (KC[id] && KC[id].sorular || []).forEach((q, i) => ids.push(`kitap|${id}|${i}`))); (YDSB ? YDSB.sorular : []).filter(q => !q.p).forEach(q => ids.push('yds|' + q.id)); return ids }
async function gunluk(){
  await YUK; const H = gunHavuz(), d = today(), id = H[(d * 2654435761 >>> 0) % H.length], g = LS.get('medrese.gunluk', {});
  const q = makeQ(id); if(!q) return home();
  const seri = (() => { let n = 0; for(let k = d - (g[d] ? 0 : 1); g[k] && g[k].ok; k--) n++; return n })();
  V.innerHTML = bar('Günün sorusu', '/') + `<div class="wrap"><div class="gbar"><span>${new Date().toLocaleDateString('tr-TR', { day: 'numeric', month: 'long' })}</span><span>Seri <b>${seri}</b> gün</span></div>
   <div class="q"><div class="qn">Bugün herkes aynı soruyu çözüyor · ${esc(TAGS[q.tag] || q.tag)}</div>${q.kelime ? `<div class="qw" lang="ar">${q.kelime}</div>` : ''}<div class="qs">${q.soru}</div>
   <div class="opts">${q.secenek.map((o, k) => `<button data-k="${k}">${o.t}</button>`).join('')}</div><div class="qa"></div></div></div>`;
  if(g[d]){ $('.opts').classList.add('done'); $$('.opts button').forEach((b, k) => { if(q.secenek[k].v === q.dogru) b.classList.add('ok') }); $('.qa').innerHTML = `<p>${g[d].ok ? 'Bugünkü soruyu doğru çözdünüz.' : 'Bugünkü soruyu kaçırdınız; yarın yeni soru gelecek.'} ${q.aciklama}</p>`; return }
  $$('.opts button').forEach(b => b.onclick = () => { const ok = q.secenek[+b.dataset.k].v === q.dogru; g[d] = { ok }; LS.set('medrese.gunluk', g); SRS.grade(id, ok, q.tag); gunluk() });
}
async function irabOyunu(){
  V.innerHTML = bar('İ‘râb', '/') + '<div class="wrap"><p class="lead">Yükleniyor…</p></div>';
  const s = 78 + Math.floor(Math.random() * 37); let d; try{ d = await Kelime.data(s) }catch(e){ V.querySelector('.lead').textContent = 'Yüklenemedi.'; return }
  const ETI = { NOM: 'merfû', ACC: 'mansûb', GEN: 'mecrûr', IND: 'merfû', SUBJ: 'mansûb', JUS: 'meczûm' };
  const etiket = W => { const S = W.map(x => { const f = {}; x[2].split('|').forEach(p => { const k = p.split(':'); f[k[0]] = k[1] || true }); return { t: x[0], pos: x[1], f } }); const m = S.find(x => x.pos === 'V') || S.find(x => x.pos === 'N' && !x.f.SUFF) || S[S.length - 1];
    if(m.pos === 'V') return m.f.IMPF && m.f.MOOD ? ETI[m.f.MOOD] : 'mebnî'; if(m.pos === 'N'){ for(const k of ['NOM', 'ACC', 'GEN']) if(m.f[k]) return ETI[k]; return 'mebnî' } return 'mebnî' };
  const ay = d.a.map((A, i) => [i + 1, A]).filter(([, A]) => A.length >= 3 && A.length <= 7); const [an, A] = pick(ay);
  const q = await fetch(`data/q/quran-uthmani/${s}.json`).then(r => r.json()); let tx = q.a[an - 1].t; if(an === 1 && s !== 9) tx = tx.split(' ').slice(4).join(' ');
  const tok = tx.split(' ').filter(w => /[ء-يٱ]/.test(w)), dog = A.map(etiket), sec = {};
  const SEC = ['merfû', 'mansûb', 'mecrûr', 'meczûm', 'mebnî'];
  V.innerHTML = bar('İ‘râb', '/') + `<div class="wrap"><p class="lead">Her kelimenin i‘râb hâlini seçin. Harfler ve mâzî fiiller <b>mebnî</b>dir. <small>(${S_TR[s - 1]} ${s}:${an})</small></p>
   <div class="iro">${A.map((W, i) => `<div class="irw"><b lang="ar">${esc(tok[i] || W.map(x => x[0]).join(''))}</b><div class="irs">${SEC.map(x => `<button data-w="${i}" data-v="${x}">${x}</button>`).join('')}</div></div>`).join('')}</div>
   <div class="qf"><button class="btn pri" id="irk">Kontrol et</button><button class="btn" data-olay="irabYine">Yeni âyet</button></div><div class="qa"></div></div>`;
  $$('.irs button').forEach(b => b.onclick = () => { sec[b.dataset.w] = b.dataset.v; $$(`.irs button[data-w="${b.dataset.w}"]`).forEach(x => x.classList.toggle('on', x === b)) });
  $('#irk').onclick = () => { let n = 0; A.forEach((W, i) => { const ok = sec[i] === dog[i]; if(ok) n++; $$(`.irs button[data-w="${i}"]`).forEach(x => { x.classList.remove('ok', 'bad'); if(x.dataset.v === dog[i]) x.classList.add('ok'); else if(x.dataset.v === sec[i]) x.classList.add('bad') }) });
    const best = LS.get('medrese.irabSkor', { d: 0, t: 0 }); best.d += n; best.t += A.length; LS.set('medrese.irabSkor', best);
    $('.qa').innerHTML = `<p class="${n === A.length ? 'okt' : 'badt'}">${n} / ${A.length} doğru. Toplam: ${best.d}/${best.t}. Bir kelimenin gerekçesini görmek için <a href="#/kuran/${s}/${an}">âyeti Kur’an i‘râbı modülünde açın</a>.</p>` };
}
/* Durumum: ilerleme Dünya Medreseleri kaydından; eski çalışma kitaplarının okunanları da sayılır (hangisi ilerideyse) */
async function harita(){
  await YUK; const o = LS.get('medrese.okundu', {}), rz = LS.get('medrese.rozet', {}), X = dersKaydi(), I = MDVS().I, due = SRS.due().length, wr = SRS.wrong().length;
  const eski = id => { if(id === 'emsile'){ const ks = emsile('نصر', 1).map(s => s.key); return Math.round(ks.filter(k => o['نصر' + k]).length / ks.length * 100) } const K = KC[id]; return K ? Math.round(K.bolumler.filter((s, i) => o[id + '#' + i]).length / K.bolumler.length * 100) : 0 };
  const E = {}; for(const b of BOOKS){ const k = b.id === 'serhkatr' ? 'skatr' : TEKK(b.id), p = rz[b.id] ? 100 : eski(b.id); if(p && X.K[k]) E[k] = p }
  const pay = k => Math.max(X.yuzde(k), E[k] || 0), L = Object.keys(X.K).filter(k => pay(k) || X.D.d[k]).sort((a, b) => X.K[a][2] - X.K[b][2]), bt = L.filter(k => pay(k) === 100).length, un = Object.keys(X.K).reduce((n, k) => n + X.okunan(k), 0);
  V.innerHTML = bar('Durumum', '/') + `<div class="wrap ma"><div class="ma-s"><div><b>${bt}</b>kitap bitti</div><div><b>${L.length - bt}</b>kitap okunuyor</div><div><b>${un}</b>ünite okundu</div></div>
   <div class="ma-l">${[['#/tekrar', 'Bugünün tekrarı', due], ['#/yanlislar', 'Yanlışlarım', wr], ['#/rapor', 'Zayıf konularım', '']].map(x => `<a class="ma-r" href="${x[0]}"><span><b>${x[1]}</b></span>${x[2] === '' ? '' : `<em>${x[2]} soru</em>`}<i aria-hidden="true">›</i></a>`).join('')}</div>
   ${L.length ? I.map(([i, ad], n) => { const A = L.filter(k => X.K[k][2] === n); return A.length ? `<div class="ma-h"><h2>${ad}</h2><span lang="ar">${MD_AR[i] || ''}</span></div><div class="ma-l">${A.map(k => `<a class="ma-r" href="medreseler.html#k-${k}"><span><b>${X.K[k][0]}</b><span class="ma-cz"><i style="width:${pay(k)}%"></i></span></span><em>${pay(k) === 100 ? '✓ Bitti' : pay(k) ? '%' + pay(k) : 'Başladın'}</em><i aria-hidden="true">›</i></a>`).join('')}</div>` : '' }).join('') : '<div class="empty"><b>Henüz okuduğun kitap yok.</b><p>Bir kitaba başlayınca ilerlemen burada görünür.</p><a class="btn pri" href="medreseler.html#rehber">Nereden başlayayım?</a></div>'}</div>`;
}

/* kaldırılan kitabın (et-Tatbîku’n-nahvî) tekrar kayıtları sayacı şişirmesin */
try{ const S = LS.get('medrese.srs', {}), k = Object.keys(S).filter(x => x.startsWith('kitap|tatbik|')); if(k.length){ k.forEach(x => delete S[x]); LS.set('medrese.srs', S) } }catch(e){}
/* tema: el-Mihrâb ayarlarından */
try{ const st = JSON.parse(localStorage.getItem('beyan2.set') || '{}'); if(st.theme && st.theme !== 'parsomen') document.documentElement.dataset.theme = st.theme }catch(e){}
guvenliRoute();
