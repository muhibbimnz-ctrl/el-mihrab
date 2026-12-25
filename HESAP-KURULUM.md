# Google (Gmail) ile giriş: kurulum

Kod hazır (`hesap.js`, `hesap-ayar.js`, `firestore.rules`). Bütün sayfalara eklendi. `hesap-ayar.js` içindeki `HESAP_AYAR` boş (`null`) kaldıkça giriş düğmesi görünmez, site eskisi gibi çalışır.

## Nasıl çalışır
- Ana sayfada üst çubukta (Ayarlar düğmesinin solunda) ve Kadem'in üst çubuğunda kişi simgesi çıkar. Dokununca "Google ile giriş yap / kayıt ol" penceresi açılır.
- İlk giriş kayıttır: Firestore'da `kullanicilar/{uid}` belgesi açılır (ad, e-posta, kayıt tarihi, son giriş).
- Tarayıcıdaki ilerleme (Kadem, Medrese, sözlük, zikir, okuma yeri, ayarlar) anahtar anahtar hesaba yazılır. Sayfadan çıkarken ve açıkken 2 dakikada bir eşitlenir.
- Kural: son değişen kazanır. Bir cihazın bu hesapla ilk eşitlemesinde ise iki tarafta da olan kayıtta dolu olan kazanır, üzerine yazılan sürüm cihazda `hesap.yedek` içinde saklanır. Böylece yeni telefonun boş kaydı eski ilerlemeyi silmez.
- Hesaba gitmeyenler: `kadem.anahtar` (Kadem şifre anahtarı; yeni cihazda şifre bir kez daha girilir), hata kayıtları, Firebase'in kendi kayıtları.
- Aynı kod el-mihrab.com (Cloudflare Pages), muhibbimnz-ctrl.github.io/el-mihrab ve Android uygulamasında (TWA) çalışır; hepsi aynı hesabı kullanır.

## Firebase'de yapılacaklar (bir kez)
1. https://console.firebase.google.com → **Proje ekle** → ad: `el-mihrab` (Google Analytics gerekmez).
2. **Authentication** → Başlayın → **Sign-in method** → **Google** → Etkinleştir → destek e-postasını seç → Kaydet.
3. Authentication → **Settings** → **Yetkili alan adları** → şunları ekle:
   `el-mihrab.com`, `www.el-mihrab.com`, `el-mihrab.pages.dev`, `muhibbimnz-ctrl.github.io`
4. **Firestore Database** → Veritabanı oluştur → konum `eur3 (Europe)` → **üretim modu**. Sonra **Kurallar** sekmesine `firestore.rules` dosyasının içeriğini yapıştır → Yayınla.
5. **Proje ayarları** (dişli) → Genel → Uygulamalarınız → **Web (</>)** → takma ad `el-mihrab-web` → Kaydet. Çıkan `firebaseConfig` içindeki `apiKey`, `authDomain`, `projectId`, `appId` değerlerini `hesap-ayar.js` dosyasına yaz.
6. `hesap-ayar.js?v=1` ve `hesap.js?v=1` sürümlerini bütün sayfalarda ve `sw.js` içinde bir artır, `sw.js` sürümünü artır, `python3 tools/kontrol.py`, commit, push.

Not: Bu değerler gizli değildir; erişimi `firestore.rules` sınırlar (herkes yalnız kendi belgesini görür).

## Yayından sonra
- Google Play'de uygulamanın **Veri güvenliği** formu güncellenmeli: ad, e-posta (hesap yönetimi için, isteğe bağlı), uygulama etkinliği (ilerleme). Silme isteği: gizlilik sayfasındaki iletişim.
- `gizlilik.html` hesap bölümüyle güncellendi (25 Kasım 2026).

---

# Kadem üyeliği (ücretli erişim, iyzico)

Kod hazır: `kadem.html` (giriş ekranı), `yonetim.html` (üye paneli), `firestore.rules`, `hesap-ayar.js` içindeki `KADEM_SATIS`.
Firebase ayarı (yukarıdaki 1-6) yapılmadan hiçbiri görünmez; Kadem eskisi gibi şifreyle açılır.

## Nasıl çalışır
- Kişi Kadem’de **Google ile giriş yapar**, sonra **Kartla satın al** düğmesiyle iyzico ödeme sayfasına gider. Ödeme formunda e-posta olarak Gmail adresini yazar.
- Ödeme sana iyzico’dan bildirilir. **yonetim.html** sayfasına girip o Gmail’i yazarsın (1 yıl) → üyelik açılır.
- Kişi Kadem’i açtığında (ya da “Üyeliğimi kontrol et”e bastığında) anahtar Firestore’dan gelir, bütün içerik açılır. Süre dolunca cihazdaki anahtar silinir.
- Eski şifreyle girenler etkilenmez (“Şifrem var” bölümü duruyor).
- **Google Play uygulamasında satın alma düğmesi gösterilmez.** Play, uygulama içinde satılan dijital içerik için kendi ödeme sistemini zorunlu tutar. Uygulamada yalnız Google ile giriş vardır; web’den satın alan kişi uygulamada da aynı hesapla girer.

## Bir kez yapılacaklar
1. Firebase kurulumu (yukarıdaki 1-6).
2. Firestore → **Kurallar**: güncel `firestore.rules` içeriğini yapıştır → Yayınla.
3. (Yapıldı, 26 Kasım 2026: proje el-mihrab, eur3, Google girişi, 4 alan adı, kurallar, yönetici tanımlı) Firestore → **Veri** → koleksiyon başlat: `yoneticiler` → belge kimliği: kendi Gmail adresin (küçük harfle) → bir alan ekle (ör. `ad`: adın) → Kaydet.
4. Siteden `yonetim.html` sayfasını aç → Google ile gir → **Kadem anahtarı** bölümüne Kadem şifresini bir kez yaz → Anahtarı kaydet.
5. iyzico → **Linkle Ödeme Al** (bireysel) başvurusu → onaydan sonra 250 TL’lik bir ürün linki oluştur (ürün adı: “el-Mihrâb Kadem – 1 yıllık erişim”; açıklamaya “Ödeme formuna Google ile giriş yaptığınız Gmail adresinizi yazın” notunu ekle).
6. `hesap-ayar.js` → `KADEM_SATIS.odemeLinki` alanına linki, `iletisim` alanına (isteğe bağlı) bir iletişim adresi yaz; sürümleri artır, kontrol, commit, push.

## Satış ve iade metinleri
Satış sayfasına (gizlilik.html’e bölüm olarak) kısa “Satış ve iade koşulları” ile “KVKK aydınlatma” metni eklenmeli: dijital içerik ödeme onayıyla hemen açıldığı için cayma hakkının nasıl işleyeceği, toplanan veri (Gmail adresi, üyelik süresi) ve silme talebi.

---

# Namaz vakti bildirimleri (uygulama kapalıyken de gelsin)

Kod hazır: `vakit.js` (telefonda plan), `sw.js` (bildirimi gösterir), `functions/api/bildirim.js` (abonelik ve plan), `tools/bildirim/worker.js` (her dakika gönderen Worker).
**Durum (1 Aralık 2026): KURULDU.** D1 `el-mihrab-vakit` (ec41340a-96b8-4d54-8cc8-f4a1f3ca015b), Pages üretim bağlantısı `VAKIT_DB`, Worker `el-mihrab-bildirim` GitHub’dan (Workers Builds, kök `/tools/bildirim`, dal main) kuruluyor; cron ve D1 bağlantısı `tools/bildirim/wrangler.toml`’dan gelir.
Bu kurulum yapılmadan da bildirimler çalışır, ama yalnız uygulama açıkken ya da arka plandayken gelir. Kurulunca uygulama tamamen kapalıyken de gelir.

## Cloudflare'de yapılacaklar (bir kez, ~10 dakika)
1. **D1 veritabanı:** Cloudflare paneli → Storage & Databases → **D1** → Create → ad: `el-mihrab-vakit`. (Tabloları kod kendisi kurar.)
2. **Pages bağlantısı:** Workers & Pages → `el-mihrab` (Pages projesi) → Settings → **Bindings** → Add → **D1 database** → Variable name: `VAKIT_DB`, Database: `el-mihrab-vakit` → Save. Sonra Deployments → son yayını **Retry deployment** (bağlantı yeni yayında devreye girer).
3. **Gönderici Worker:** Workers & Pages → Create → **Worker** → ad: `el-mihrab-bildirim` → Deploy → **Edit code** → `tools/bildirim/worker.js` içeriğini olduğu gibi yapıştır → Deploy.
4. Worker → Settings → **Bindings** → Add → D1 database → Variable name: `VAKIT_DB`, Database: `el-mihrab-vakit`.
5. Worker → Settings → **Triggers** → Cron Triggers → Add → `* * * * *` (her dakika) → Save.

## Denetim
- Tarayıcıda `https://el-mihrab.com/api/bildirim?anahtar=1` açılınca `{"anahtar":"B..."}` görünmeli (503 ise 2. adım eksik).
- Uygulamada Ezan Vakti → sağ üstteki ayar düğmesi → Bildirimler açık → durum satırı "Açık · uygulama kapalıyken de gelir" olmalı.
- VAPID anahtarı ilk istekte üretilip D1’deki `ayar` tablosunda saklanır; elle anahtar üretmeye gerek yok. Tabloyu silersen telefonlar bir sonraki açılışta yeniden abone olur.

## Nasıl çalışır
- Telefon önümüzdeki 14 günün bildirim zamanlarını (ör. öğleden 10 dk önce, öğle vakti) `/api/bildirim`’e yollar; içeriği değil yalnız dakikaları.
- Worker her dakika o dakikaya düşen aboneliklere içeriksiz bir Web Push gönderir; telefondaki `sw.js` bildirim metnini kendi planından bulur.
- Telefon her açılışta planı yeniler; 40 gün güncellenmeyen abonelikler ve geçersiz (404/410) abonelikler silinir.
- Android uygulamasında (TWA) ve Android Chrome’da çalışır; iPhone’da uygulamanın ana ekrana eklenmiş olması gerekir (iOS 16.4+).

## Vakit kaynağı (kurulum gerekmez)
- `functions/api/namaz/[[yol]].js` (/api/namaz/vakitler/<ilçe>): Diyanet’in ülke/il/ilçe listeleri ve ilçe vakitleri (ezanvakti.emushaf.net Diyanet aynası; olmazsa namazvakitleri.diyanet.gov.tr). 6 saat önbellek.
- `functions/api/sapma.js`: kıble pusulası için manyetik sapma (NOAA WMM-2025), 30 gün önbellek.

## Yarışma (AÇIK · 25 Aralık 2026)
Sayfa `yarisma.html` + `yarisma.js`; sıralama sunucuda: `functions/api/yarisma.js`, D1 `VAKIT_DB` (tablolar `yarisma`, `yarisma_bildirim`, `yarisma_engel`; ilk istekte kendiliğinden kurulur).
- **Puanı sunucu yazar.** Telefon alan toplamlarını Firebase kimlik jetonuyla bildirir; sunucu jetonun imzasını doğrular, önceki toplamla farkı alır, `SINIR` (alan başına günlük) ve `GENEL` (günde 500) ile kırpar. Kullanılmayan hak en çok 3 gün birikir.
- **Kalan risk:** ilerleme telefonda tutulduğu için uydurma ilerleme gönderen biri yine günde en çok 500 puan alabilir; bir anda tepeye çıkamaz. Yönetici “⋯ → Kaldır ve bir daha alma” ile çıkarır.
- Yönetici: Firestore `yoneticiler/{eposta}` belgesi olan hesap; bildirilen adlar ona ⚑ ile görünür. Kişi başı IP sınırı: günde 20 yeni kayıt.
- Eski Firestore `siralama` koleksiyonu artık okunmaz; kuralı yazmaya KAPALI kalır, açılmasına gerek yoktur.
- Test: `node tools/guvenlik/api-test.mjs`.

## Güvenlik (24 Aralık 2026)
- **Kurallar:** `firestore.rules` değişince önce `cd tools/guvenlik && npm install && npm run kural`; bütün testler geçince Firebase → Firestore → Kurallar'a yapıştırılıp yayınlanır.
- **/api/\*:** her istek `functions/api/_middleware.js` → `functions/_ortak/guvenlik.js` içinden geçer (kaynak, yöntem, IP başına dakikalık sınır; `KURAL` tablosu). Yeni işlev eklenince adı `KURAL`'a yazılmalıdır, yoksa 404 döner. Test: `node tools/guvenlik/api-test.mjs`.
- **Günlük sınırlar:** D1 `sayac` tablosu (fetva: kişi 30, toplam 500; bildirim kaydı: IP başına 200). Fetva için `VAKIT_DB` bağlantısı da gerekir; yoksa model çağrılmaz, cevap telefonda kurulur.
- **Bildirim adresleri:** yalnız FCM, Mozilla, Apple ve Windows; liste `functions/api/bildirim.js` ve `tools/bildirim/worker.js` içinde aynı olmalıdır (test denetler).
- **Bozuk adresler:** `node tools/guvenlik/adres-test.cjs` (`--csp` ile CSP ihlallerini de yazar).
- **Öbür testler:** `esit-test.cjs` (iki telefonun ilerlemesi birleşir), `kayit-test.cjs` (bozuk ve zararlı localStorage), `ag-test.cjs` (takılan ağ ve eşitleme), `gezinti-test.cjs` (dokunma, geri tuşu, donma), `donma-olc.cjs` (yavaş işlemcide açılış).
- **CSP (26 Aralık 2026'dan beri ZORUNLU):** `_headers` listesinde olmayan dış servis tarayıcıda engellenir. Yeni bir `fetch` adresi, betik ya da çerçeve eklenince listeye de yazılır, sonra `node tools/guvenlik/adres-test.cjs --csp` çalıştırılır. Bir şey bozulursa geçici çözüm: başlığın adını `Content-Security-Policy-Report-Only` yapmak. `script-src-attr 'none'`: HTML içine yazılan `onclick="…"`, `onerror="…"` gibi kodlar HİÇ çalışmaz; düğmeler `data-olay` ile bağlanır (`olay.js` başındaki açıklama; test: `node tools/guvenlik/olay-test.cjs`). `<script>` blokları için `'unsafe-inline'` durur.
- **HSTS:** 1 yıl. `includeSubDomains` ve `preload` bilerek yok: bütün alt alan adlarının https olduğu doğrulanmadan eklenmez, preload'dan çıkmak aylar sürer.
- **Bildirim aboneliği:** girişsiz çalışır; sahibi `keys.auth` ile tanınır (silme ve değiştirme onsuz olmaz).
- **Kitaplık yedeği:** `.mihrab` dosyası `temizKitap` / `temizNot` (`kitaplik.js`) ile süzülür; kitaba ya da nota yeni alan eklenince oraya da yazılmalıdır, yoksa yedekten geri gelmez. Test: `node tools/guvenlik/yedek-test.cjs`.
- **Yayına girmeyen dosyalar (26 Aralık 2026'da kuruldu):** Pages derleme komutu `bash tools/yayin.sh`, çıktı klasörü `dist`. Notlar, `firestore.rules`, `tools/`, `android/`, `.github/` siteye hiç yüklenmez; `functions/_ortak/gizli.js` aynı yollara 404 verir (ikinci kat). Betik yalnız git'e eklenmiş dosyaları alır. Depo herkese açık kaldıkça bu dosyalar GitHub'dan yine görülür.
- **Firestore kuralları:** 26 Aralık 2026 01.31'de yayınlandı; depodaki `firestore.rules` ile birebir aynı.
