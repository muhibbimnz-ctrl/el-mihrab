Bidâyetü'l-müctehid ve nihâyetü'l-muktesid'i (İbn Rüşd, ö. 595/1198) baştan sona hazırla: Arapça metin, tam tercüme ve şerh. Kitapla birlikte sitenin Fıkıh bölümünü de (`fikih.html`) bu kitaptan yeniden yaz. Bir ünite yazılınca o ünitenin Fıkıh meseleleri de yazılır.

Anahtar `bidaye`, raf `fikih`, dal `claude/sira-bidaye`. Bu komutu olduğu gibi `tools/medreseler/serh/KOMUT-BIDAYE.md` olarak, ilerlemeyi `DEVAM-BIDAYE.md`'de tut.

## 1. ÖNCE ÖRNEK, SONRA DUR
Yalnız 1. üniteyi ve ondan çıkan Fıkıh meselelerini hazırla. Telefon görüntüsüyle bana göster: kitap sayfası, Fıkıh'ta bir bölüm sayfası ve bir mesele sayfası (beş sekmesi, sebebe geçiş, bir terim açıklaması ve not alma ile). Yanında ünite planını ve bölüm 6'daki listeyi ver. Ben “devam” demeden ilerleme, yayınlama, hiçbir şey silme.

## 2. ÖNCE OKU
- `CLAUDE.md`, `KOMUT-MESARIK.md`, `KOMUT-FIKIH.md`, `KOMUT-RUMUZLU.md`.
- `fikih.html`; `data/fikih/meseleler.json`, `adim.json`, `liste.json`, `bidaye.json`; `tools/fikih/` araçları.
- Fıkıh verisini kullanan öbür sayfalar: `soru.html`, `siyer.html`, `hac.html`, `kaza.html`, `hesaplar.html`, `ozel.html`, `index.html`, `functions/api/fetva.js`.

## 3. METİN VE KAYNAKLAR
- Asıl metin: Şâmile 21739 (harekeli). Depodaki `data/fikih/bidaye.json` harekesizdir (432 bölüm, yaklaşık 315 bin kelime); yalnız karşılaştırmada kullanılır.
- Metin en az bir basılı nüshanın taramasıyla karşılaştırılır (archive.org). Mânâyı değiştiren fark dipnotta gösterilir. Metin kısaltılmaz, atlanmaz.
- Şerh: Vâilî, Bugyetü'l-muktesid (Şâmile 1149).
- Hadisler: Gumârî, el-Hidâye fî tahrîci ehâdîsi'l-Bidâye (Şâmile 16738).
- İbn Rüşd'ün nakil kaynağı: İbn Abdilber, el-İstizkâr (Şâmile 1722).
- Mezheplerin kendi kitapları: Hanefî el-Hidâye (11820) ve Bedâi‘ (8183); Şâfiî el-Mecmû‘ (2186); Hanbelî el-Mugnî (6910); Mâlikî kitaplar `KOMUT-FIKIH.md`'deki listeden.
- Kaynağı açıp okumadan atıf yazma. Bulunamayan şey “bulunamadı” diye raporlanır, yerine başka şey konmaz.

## 4. ÜNİTELER
- Kitabın kendi tertibi korunur: kitâb, bâb, fasıl, mesele. Mesele ortasından bölünmez.
- Bir ünite yaklaşık 1000–1300 Arapça kelimedir; toplam 250–300 ünite çıkar. Kesin planı örnekle birlikte göster.
- İş dört kısımda yürür: (1) Tahâret ve Namaz, (2) Cenaze, Zekât, Oruç, Hac, Cihad, Yeminler, Kurban, Yiyecekler, (3) Nikâh, Talâk ve Alışveriş, (4) kalan muâmelât, Ferâiz, Cinâyât, Hadler, Kazâ. Her kısım bitince kısa rapor ver ve devam et.

## 5. HER MESELEDE (KİTAP)
1. **Metin (ص):** harekeli Arapça.
2. **Tercüme (ت):** tam, atlamasız, anlaşılır Türkçe.
3. **Şerh (ش):** yalnız gereken yerde ve kısa. Kapalı ibareyi, usûl terimini ve ihtilafın sebebini açıklar.
4. **Mezhep notu:** İbn Rüşd'ün bir mezhebe nispeti o mezhebin kendi kitabındaki mutemet görüşten farklıysa belirtilir, yeri verilir. Fark yoksa not konmaz.
5. **Dipnot (حا):** âyetin sûre ve numarası; hadisin kaynağı, numarası ve kaynakta yazılı hükmü; görüşün cilt ve sayfası.

Kolay görünen meselelerde küçük bir ihtilaf tablosu (dört mezhep, delil, sebep) olabilir; tablo yalnız metinden çıkar. Soru bölümü olmaz.

## 6. FIKIH BÖLÜMÜ
**Hedef:** Fıkıh bölümündeki bütün meseleler Bidâyetü'l-müctehid'in çalışması olur.

**Bugünkü durum:** 493 mesele var. 363'ü Bidâye'ye bağlı, 130'u bağlı değil. Bidâye'nin 432 bölümünden yalnız 200'üne bağ var.

- **363 mesele:** kitapla karşılaştırılıp yeniden yazılır. Mesele numarası (`id`) değişmez; eski bağlantılar ve kullanıcı kayıtları bozulmaz.
- **Eksik meseleler:** kitapta olup Fıkıh'ta olmayanlar eklenir. Bir mesele iki kere yazılmaz.
- **130 mesele:** önce her birine kitapta bak. Bidâye'de geçiyorsa oraya bağlanır ve kalır. Geçmiyorsa kaldırılacaklar listesine girer.
- Listeyi bana göster: başlık, kaldırma sebebi, ona bağlanan sayfalar. Onayımdan sonra ve yalnız kitap bitince kaldır. Kaldırmadan önce o meselelere giden bağlantıları öbür sayfalarda düzelt; boşa giden bağlantı kalmasın.
- İlmihal (`fikih.html?ilmihal`) ve kaza, hac, hesap sayfalarının kendi içeriği bu işin dışındadır; dokunulmaz.

**Çalışma alanı (tefsirdeki gibi, onaylanan örnek):** kutucuk listesi yerine kitap okunur. Sûrenin yerini bölüm, âyetin yerini mesele alır.

- **Bölüm sayfası:** İbn Rüşd'ün harekeli metni mesele mesele akar, tercümesi açılıp kapanır. Meseleye dokununca çalışma sayfası açılır.
- **Mesele sayfası:** metin üstte sabit durur; “Tercüme / Arapça” yazısıyla ikisi arasında geçilir. Altında beş sekme vardır:
  1. **Şerh:** metnin açıklaması; sonunda bir iki cümlelik “Aklında kalsın”
  2. **Mezhepler:** dört mezhep tek tabloda, Hanefî en üstte. İbn Rüşd'ün andığı öbür âlimler altta. İttifak varsa önce o yazılır
  3. **Sebep:** ihtilafın sebebi, iki taraf yan yana
  4. **Delil:** âyet ve hadis, kaynağıyla
  5. **Usûl:** meselenin dayandığı usûl kaidesi
- Meselede karşılığı olmayan sekme gösterilmez, boş yere doldurulmaz.
- Metinde dört imamın adı kendi mezhebinin rengiyle yazılır.
- Altta ince bir satırda üç düğme: Önceki, Çalıştım, Sonraki. Üstte solda bölüme dönüş, sağda Tercüme / Arapça. Bölüm sayfasında çalışılan meseleler işaretli görünür, “kaldığın yerden devam et” çıkar.
- **Metinden sebebe geçiş:** İbn Rüşd'ün ihtilafın sebebini söylediği ibare (“ve sebebü ihtilâfihim…” gibi) metinde ince alt çizgiyle belli olur; dokununca Sebep sekmesi açılır. Tercümede de aynıdır. Metinde böyle bir ibare yoksa çizgi konmaz.
- **Terim açıklaması:** nedb, mücmel, âhâd gibi fıkıh ve usûl terimlerine dokununca bir cümlelik mânâsı çıkar. Terim, sayfada ilk geçtiği yerde noktalı alt çizgiyle belli olur. Açıklamalar tek bir listede tutulur, kaynağı yazılır; aynı terim her yerde aynı açıklanır.
- **Not alma:** her meseleye kısa not yazılabilir. Not, kaydetme gibi kullanıcının kendi cihazında (girişliyse hesabında, sitenin şimdiki kayıt usulüyle) saklanır, başkasına görünmez. Bölüm sayfasının sonunda o bölümün notları bir arada görünür; düzeltilir ve silinir.
- Mesele sayfasından kitabın ilgili ünitesine, kitaptan da mesele sayfasına bağlantı verilir.

**Görünüş:** ağırlık metindedir. Türkçe 15 px, Arapça 21 px, başlık ve düğme yazıları 13–14 px. Düğmeler küçük, ince çerçeveli, beyaz zeminli gerçek düğmelerdir (görünen yükseklik 32 px, dokunma alanı 44 px); işaretlenince yeşil olur, gidecek yer yoksa soluklaşır. Çalışmayan ya da süs için duran düğme konmaz. Büyük renkli düğme, kutu içinde kutu, gölge ve simge olmaz; ayrım ince çizgiyle yapılır. Arama, kaydetme ve paylaşma çalışmaya devam eder. Örnek resmi bu komutla birlikte verilir; ona uy.

## 7. KESİN KURALLAR
- Yalnız yazılan yapılır. Açık olmayan yerde sor.
- Âyet, hadis, görüş ve kaynak uydurulmaz; kitapta olmayan âyet ve hadis eklenmez.
- Tercih yapılmaz, fetva verilmez. İbn Rüşd'ün kendi tercihi onun sözü olarak verilir.
- Türkçe sade ve ağırbaşlıdır; sayfa kalabalık olmaz.
- İnternetteki hazır Türkçe tercümelerden metin alınmaz.
- Alt çalışan kullanılmaz. Her ünitede derleme hatası 0, metin farkı 0 olmalı. İş sık sık dala kaydedilir; ara kayıtlar `[CF-Pages-Skip]` ile başlar.

## 8. BİTİNCE
- Kitap ve Fıkıh baştan sona ikinci kez okunur.
- PDF hazırlanır; 25 MB'ı aşarsa ciltlere bölünür. Her sayfasına bakılır.
- 390, 820 ve 1440 genişlikte denenir. Fıkıh'ta bütün meseleler, sekmeler, terimler, notlar, arama ve bağlantılar denenir; `soru.html` ve fetva araması da denenir.
- `kontrol.py` “sorun yok” demeli. Dosya sayısı sınırın altında kalmalı (şu an 18.143).
- Kitap ile Fıkıh birlikte yayınlanır, canlıda kontrol edilir.

## 9. RAPOR
Kısa yaz: ünite, mesele ve sayfa sayısı; Fıkıh'ta kaç mesele yenilendi, eklendi, kaldırıldı; metinde bulunan mühim farklar; bulunamayan kaynaklar; benim karar vermem gerekenler.
