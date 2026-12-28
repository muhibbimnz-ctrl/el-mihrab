/* el-Mihrâb — bölüm sayfalarındaki "Ana ekrana ekle" düğmesi.
   Sayfa şöyle yükler: <script src="kisayol.js?v=1" data-b="medrese" data-ana="^#?/?$" defer></script>
     data-b   : bölüm (medrese | diraset | kadem | diller | namaz | ihtisas | dinle | sesli …)
     data-ana : düğmenin görüneceği görünüm (location.hash için düzenli ifade); yoksa her yerde görünür.
     data-kosul : (isteğe bağlı) window'daki bir işlevin adı; true dönerse görünür (ör. index.html'de Dirâset ekranı). Saniyede bir bakılır.
     data-tarayici="0" : tarayıcı yükleme yolu kapalı (sayfanın manifesti bütün uygulamanınsa; ör. index.html).
   Üç yol:
     - Android uygulaması (TWA): intent://kisayol?b=…  → KisayolActivity, ShortcutManager.requestPinShortcut.
       Uygulama eskiyse (etkinlik yoksa) Chrome ?kisayol=eski adresine döner, "güncelleyin" uyarısı çıkar.
     - Tarayıcı (Chrome, Edge, Samsung): sayfanın kendi manifesti (ks-<bölüm>.webmanifest) ile tarayıcının yükleme akışı.
     - iPhone / iPad: "Paylaş → Ana Ekrana Ekle" adımlarını anlatan kısa not.
   Düğme gizlenir: bölüm ana ekrana eklenmişse (kısayol ?k=ana ile açılınca öğrenilir), cihaz desteklemiyorsa,
   kullanıcı ✕ ile kapatırsa (60 gün) ya da yüklü (standalone) uygulamanın içindeyse.
   Saklananlar: mihrab.ks.<bölüm> (eklendi), mihrab.ks.<bölüm>.gizle (zaman), mihrab.twa (Android uygulaması). */
(function () {
'use strict';
var S = document.currentScript, B = S && S.getAttribute('data-b');
if (!B) return;
var ANA = S.getAttribute('data-ana'), anaRe = ANA ? new RegExp(ANA) : null, KOSUL = S.getAttribute('data-kosul'), TARAYICI = S.getAttribute('data-tarayici') !== '0';
var AD = { medrese: 'Medrese', diraset: 'Dirâset', kadem: 'Kadem', diller: 'Diller', namaz: 'Namaz', ihtisas: 'İhtisas', sesli: 'Sesli Kitaplık', dinle: 'Kur’an Dinle', sozluk: 'Sözlük', zikir: 'Zikir ve Dua', cocuk: 'Çocuk Köşesi' };
/* Yüklü Android uygulaması yalnız bu bölümlere kısayol açabilir (KisayolActivity).
   UYGYENI: sonradan eklenenler; eski uygulama tanımadığı için ayrı adres (kisayol2) kullanılır, eski sürümde "güncelleyin" uyarısı çıkar. */
var UYGYENI = /^(dinle|sesli)$/, UYGDE = /^(medrese|diraset|kadem|diller|namaz|ihtisas|dinle|sesli)$/;
var ad = AD[B] || 'Bu bölüm';
var PAKET = 'app.elmihrab.quran';
function lg(k) { try { return localStorage.getItem(k) } catch (e) { return null } }
function ly(k, v) { try { localStorage.setItem(k, v) } catch (e) {} }
function sg(k) { try { return sessionStorage.getItem(k) } catch (e) { return null } }
function sy(k, v) { try { sessionStorage.setItem(k, v) } catch (e) {} }

/* Adresteki k= ve kisayol= parametrelerini oku, sonra adresten sil (sayfanın kendi parametrelerine dokunmadan) */
/* Aynı sayfada birden çok düğme olabilir (index.html: Namaz, Dirâset); adres bir kez okunur, ortak saklanır. ?b= kısayolun bölümü. */
/* Sayfa kendi adresini bizden önce sadeleştirebilir (ör. sozluk.html); açılıştaki adres tarayıcının gezinme kaydından okunur */
var ILK = location.search; try { ILK = new URL(performance.getEntriesByType('navigation')[0].name).search || ILK } catch (e) {}
var KQ = window.mihrabKsQ;
if (!KQ) { var q0 = new URLSearchParams(ILK); KQ = window.mihrabKsQ = { k: q0.get('k'), b: q0.get('b'), eski: q0.get('kisayol') === 'eski' } }
var q = new URLSearchParams(location.search), k = KQ.k, eski = KQ.eski && !KQ.uyarildi;
if (eski) KQ.uyarildi = 1;
if (k === 'ana' && (KQ.b || B) === B) ly('mihrab.ks.' + B, '1');
var EKLE = new URLSearchParams(ILK).has('ekle');                                 // indir.html'deki bölüm listesinden gelindi: düğme gizlenmişse yeniden açılır
if (EKLE) try { localStorage.removeItem('mihrab.ks.' + B + '.gizle'); sessionStorage.removeItem('mihrab.ks.' + B + '.basti') } catch (e) {}
if (q.has('k') || q.has('kisayol') || q.has('ekle')) {
  q.delete('ekle');
  q.delete('k'); q.delete('kisayol'); if (KQ.b) q.delete('b');
  var qs = q.toString().replace(/=(&|$)/g, '$1');
  try { history.replaceState(history.state, '', location.pathname + (qs ? '?' + qs : '') + location.hash) } catch (e) {}
}
var ua = navigator.userAgent || '';
if (document.referrer.indexOf('android-app://' + PAKET) === 0) { ly('mihrab.twa', '1'); sy('mihrab.uyg', '1') }
var twa = lg('mihrab.twa') === '1' && /Android/i.test(ua);
var standalone = false;
try { standalone = matchMedia('(display-mode: standalone)').matches || matchMedia('(display-mode: fullscreen)').matches || navigator.standalone === true } catch (e) {}
var ios = /iPhone|iPad|iPod/.test(ua) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
var androidSurum = (ua.match(/Android (\d+)/) || [])[1];

var css = document.createElement('style');
css.textContent =
 '.ks-d{position:fixed;right:12px;bottom:calc(14px + env(safe-area-inset-bottom,0px));z-index:60;display:flex;align-items:center;gap:2px;' +
 'background:#fffaf0;color:#0e5a43;border:1px solid #d6c391;border-radius:999px;box-shadow:0 4px 16px rgba(40,30,10,.16);' +
 'padding:3px 3px 3px 4px;font:600 13px "Source Sans 3",system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;opacity:0;transform:translateY(8px);transition:opacity .25s,transform .25s;pointer-events:none}' +
 '.ks-d.ks-on{opacity:1;transform:none;pointer-events:auto}' +
 '.ks-b{display:inline-flex;align-items:center;gap:7px;border:0;background:transparent;color:inherit;font:inherit;padding:4px 8px 4px 4px;border-radius:999px;cursor:pointer;line-height:1.1}' +
 '.ks-b img{width:24px;height:24px;border-radius:7px;display:block}' +
 '.ks-x{border:0;background:transparent;color:#857455;width:28px;height:28px;border-radius:50%;font:400 18px/1 system-ui,sans-serif;cursor:pointer;display:inline-flex;align-items:center;justify-content:center}' +
 '.ks-b:focus-visible,.ks-x:focus-visible{outline:2px solid #b0852f;outline-offset:1px}' +
 '[data-theme="gece"] .ks-d,html.gece .ks-d,html.dark .ks-d{background:#15201b;color:#4cc196;border-color:#34453c}' +
 '.ks-t{position:fixed;left:50%;bottom:calc(70px + env(safe-area-inset-bottom,0px));transform:translateX(-50%);z-index:100000;max-width:min(92vw,420px);' +
 'background:#1f2a25;color:#fff;border-radius:12px;padding:10px 14px;font:500 14px/1.4 "Source Sans 3",system-ui,sans-serif;box-shadow:0 6px 20px rgba(0,0,0,.25);text-align:center}' +
 '.ks-p{position:fixed;inset:0;z-index:100000;background:rgba(20,16,8,.45);display:flex;align-items:flex-end;justify-content:center}' +
 '.ks-pi{background:#fffaf0;color:#2a2216;width:min(100%,440px);border-radius:18px 18px 0 0;padding:18px 20px calc(18px + env(safe-area-inset-bottom,0px));font:15px/1.5 "Source Sans 3",system-ui,-apple-system,sans-serif}' +
 '.ks-pi h3{margin:0 0 8px;font-size:17px;color:#0e5a43;display:flex;align-items:center;gap:10px}.ks-pi h3 img{width:36px;height:36px;border-radius:9px}' +
 '.ks-pi ol{margin:6px 0 14px;padding-inline-start:22px}.ks-pi li{margin:5px 0}' +
 '.ks-pi svg{width:17px;height:17px;vertical-align:-3px;color:#1a73e8}' +
 '.ks-pi button{width:100%;border:0;border-radius:12px;background:#0e5a43;color:#fff;font:600 15px system-ui,sans-serif;padding:11px}';
document.head.appendChild(css);

function toast(m, ms) {
  var t = document.createElement('div'); t.className = 'ks-t'; t.setAttribute('role', 'status'); t.textContent = m;
  document.body.appendChild(t); setTimeout(function () { t.remove() }, ms || 4500);
}
if (eski) setTimeout(function () { toast('Bölümleri ana ekrana eklemek için el-Mihrâb’ı Play Store’dan güncelleyin.', 6000) }, 900);

function eklendi() { return lg('mihrab.ks.' + B) === '1' }
function gizli() { var z = +lg('mihrab.ks.' + B + '.gizle') || 0; return Date.now() - z < 60 * 864e5 || sg('mihrab.ks.' + B + '.basti') === '1' }

/* Hangi yol? null = düğme yok */
var yol = null, istem = null;
if (eklendi()) yol = null;
else if (twa) yol = (androidSurum && +androidSurum < 8) || !UYGDE.test(B) ? null : 'android';
else if (standalone) yol = null;
else if (ios) yol = TARAYICI ? 'ios' : null;
/* tarayıcı: yalnız tarayıcı "yüklenebilir" derse (beforeinstallprompt) */
addEventListener('beforeinstallprompt', function (e) {
  if (twa || ios || !TARAYICI || eklendi()) return;
  e.preventDefault(); istem = e; yol = 'tarayici'; guncelle();
});
addEventListener('appinstalled', function () { if (yol === 'tarayici') { ly('mihrab.ks.' + B, '1'); guncelle() } });

var ikon = 'img/ks/' + B + '-96.png';
var d = document.createElement('div'); d.className = 'ks-d'; d.setAttribute('role', 'group'); d.setAttribute('aria-label', 'Ana ekrana ekle');
d.innerHTML = '<button type="button" class="ks-b"><img alt="" src="' + ikon + '"><span>Ana ekrana ekle</span></button><button type="button" class="ks-x" aria-label="Bu düğmeyi gizle" title="Gizle">×</button>';
var hazir = false;
/* Altta sabit bir çubuk (sekme çubuğu, çalma çubuğu) varsa düğme onun üstüne çıkar */
function altBosluk() {
  var h = innerHeight, en = 0, gor = [];
  [[12, h - 4], [innerWidth / 2, h - 4], [innerWidth - 12, h - 4]].forEach(function (n) {
    (document.elementsFromPoint ? document.elementsFromPoint(n[0], n[1]) : []).forEach(function (e) {
      for (var x = e; x && x !== document.body && x !== document.documentElement; x = x.parentElement) {
        if (x === d || gor.indexOf(x) >= 0) break;
        var cs = getComputedStyle(x);
        if (cs.position === 'fixed' || cs.position === 'sticky') {
          gor.push(x); var r = x.getBoundingClientRect();
          if (r.height > 0 && r.height < h * 0.4 && r.bottom >= h - 6 && r.width > innerWidth * 0.5) en = Math.max(en, h - r.top);
          break;
        }
      }
    });
  });
  return en;
}
function kosul() { if (!KOSUL) return true; try { return !!window[KOSUL]() } catch (e) { return false } }
var sonG = null, sonB = null;
function guncelle() {
  if (!hazir || document.hidden) return;
  var goster = !!yol && !eklendi() && !gizli() && (!anaRe || anaRe.test(location.hash || '')) && kosul() && !document.querySelector('.nsl-k');
  var alt = '';
  if (goster) { var a = altBosluk(); alt = a ? 'calc(' + Math.round(a + 10) + 'px)' : '' }
  /* Hiçbir şey değişmediyse sayfaya dokunma (her saniye yeniden çizim olmasın) */
  if (goster === sonG && alt === sonB) return;
  sonG = goster; sonB = alt;
  if (goster) d.style.bottom = alt;
  d.classList.toggle('ks-on', goster);
  d.setAttribute('aria-hidden', goster ? 'false' : 'true');
  d.querySelectorAll('button').forEach(function (b) { b.tabIndex = goster ? 0 : -1 });
}
d.querySelector('.ks-x').onclick = function () { ly('mihrab.ks.' + B + '.gizle', String(Date.now())); guncelle() };
d.querySelector('.ks-b').onclick = function () {
  if (yol === 'android') {
    /* Kullanıcı vazgeçebilir; bu oturumda düğme gizlenir. Kısayol ana ekrandan açılınca (?k=ana) kalıcı olarak gizlenir. */
    sy('mihrab.ks.' + B + '.basti', '1'); guncelle();
    var geri = encodeURIComponent(location.origin + location.pathname + '?kisayol=eski');
    location.href = 'intent://' + (UYGYENI.test(B) ? 'kisayol2' : 'kisayol') + '?b=' + encodeURIComponent(B) + '#Intent;scheme=elmihrab;package=' + PAKET + ';S.browser_fallback_url=' + geri + ';end';
  } else if (yol === 'tarayici' && istem) {
    var e = istem; istem = null;
    e.prompt();
    (e.userChoice || Promise.resolve({})).then(function (c) {
      if (c && c.outcome === 'accepted') ly('mihrab.ks.' + B, '1'); else sy('mihrab.ks.' + B + '.basti', '1');
      yol = null; guncelle();
    });
  } else if (yol === 'ios') iosNot();
};
function iosNot() {
  var p = document.createElement('div'); p.className = 'ks-p'; p.setAttribute('role', 'dialog'); p.setAttribute('aria-label', ad + ' ana ekrana');
  var pay = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3v12M7 8l5-5 5 5"/><path d="M5 12v7a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2v-7"/></svg>';
  p.innerHTML = '<div class="ks-pi"><h3><img alt="" src="img/ks/' + B + '-192.png">' + ad + ' bölümünü ana ekrana ekleyin</h3>' +
    '<ol><li>Safari’de alttaki (iPad’de üstteki) <b>Paylaş</b> ' + pay + ' düğmesine dokunun.</li>' +
    '<li>Listeyi kaydırıp <b>Ana Ekrana Ekle</b>’yi seçin.</li>' +
    '<li>Sağ üstteki <b>Ekle</b>’ye dokunun.</li></ol>' +
    '<button type="button">Tamam</button></div>';
  p.onclick = function (e) { if (e.target === p || e.target.tagName === 'BUTTON') p.remove() };
  document.body.appendChild(p);
  p.querySelector('button').focus();
}
function bas() {
  if (EKLE) setTimeout(function () {
    if (eklendi()) toast(ad + ' zaten ana ekranda.');
    else if (yol === 'ios') iosNot();
    else if (!yol) toast(standalone && !twa ? 'Bölümü ayrı eklemek için el-mihrab.com’u tarayıcıda açın.' : twa ? 'Bu bölüm uygulamanın sonraki sürümünde ana ekrana eklenebilecek.' : 'Tarayıcı menüsünden (⋮) “Ana ekrana ekle”yi seçin.', 7000);
  }, 3500);
  document.body.appendChild(d); hazir = true;
  setTimeout(guncelle, 1200);
  addEventListener('hashchange', guncelle);
  setInterval(guncelle, KOSUL ? 1000 : 2500);
  /* "Nasıl çalışılır" tanıtımı kapanınca düğme görünsün */
  try { new MutationObserver(guncelle).observe(document.body, { childList: true }) } catch (e) {}
}
if (document.body) bas(); else addEventListener('DOMContentLoaded', bas);
})();
