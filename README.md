# el-Mihrâb — Kur'ân-ı Kerîm ve Tefsîri

Kur'an metni, meâller, tefsir, i'râb, belâgat, kıraat, nüzûl ve garîb kitapları tek sayfada.

Adres: https://muhibbimnz-ctrl.github.io/el-mihrab/

لَا تَنْسَوْنِي مِنْ صَالِحِ دُعَائِكُمْ — Beni hayır dualarınızda unutmayın.

## Sesli Kitaplık (15 Aralık 2026)
- Ana ekrandaki **Sesli Kitaplık** kutucuğu `sesli.html` + `sesli.js` açar: kapaklı katalog, raflar (Sesli Kitaplar, Akaid, Hadis, Fıkıh, Usûl, Nahiv, Tecvid, Tefsir, Diğer Mütûn), arama, "Dinlemeye devam et", Kitaplığım (♡ kaydedilenler + dinlenenler), İşaretlerim (zamanlı işaret + not).
- Oynatıcı: kaldığın yerden devam (kitap ve bölüm bazında), hız 0,75–2×, ±15/30 sn, uyku zamanlayıcısı (dakika ya da bölüm sonu), bölüm tekrarı, bölüm listesi, kilit ekranı denetimleri (Media Session).
- **Metinle dinle:** kitabın PDF'i varsa (📖) `Kitaplik.acUrl` ile bir kez indirilip İhtisas okuyucusunda açılır (cihazda saklanır, "Bütün kitaplarım"da "Sesli Kitaplık" olarak görünür); ses altta çalmaya devam eder.
- **Katalog:** IslamHouse'un herkese açık API'sinden (api3.islamhouse.com, 9 kategori: متون وكتب صوتية ve mütûn alt kategorileri) ilk açılışta telefonda kurulur (~20 istek) ve Cache Storage'da (`mihrab-sesli`) saklanır; 3 günden eskiyse arkada yenilenir. Ses/PDF dosyaları kopyalanmaz, IslamHouse sunucusundan çalınır; kaynak her kitapta yazılıdır. Ayrı yüklenmiş meclisler (ör. عطر المجالس [ 1..61 ]) tek kitapta toplanır. `data/sesli/pdf.json`: kendi PDF'i olmayan (şerh olmayan) sesli kitaplara eşlenen aynı adlı IslamHouse kitabının PDF yolu (`id: [ih_books altındaki yol ya da tam adres, KB]`); 15 Aralık 2026'da IslamHouse kitap listesinden ad eşleştirmesiyle çıkarıldı. (GitHub Actions'tan IslamHouse'a erişim engellendiği için katalog sunucuda üretilmiyor.)
- Telefonda saklananlar (hesaba gönderilmez): `sesli.v1`.

## Namaz ve Kur'an menüsü (25 Kasım 2026)
- Menü `index.html` içindeki `#namaz` ekranıdır: arama, vakit satırı, kaldığın yer ve gruplu simge ızgarası. Öğeler `NMG` (grup, simge, ad, arama kelimeleri), simgeler `NI`, tıklama davranışı `NA` içinde.
- Yeni sayfalar ortak `arac.css` ve `arac.js` kullanır: `kible.html`, `kaza.html`, `ozel.html`, `hatim.html`, `haber.html`, `soru.html`, `cami.html`. `./#namaz` menüyü, `./#okuma` mushafı açar.
- Telefonda saklananlar: `mihrab.kaza`, `mihrab.hatim`, `mihrab.ozel` (hesaba gönderilmez), `mihrab.soru`.
- **Haber eklemek:** `data/haber.json` içindeki `haberler` listesine en üste bir kayıt ekleyin (`tarih`, `etiket`, `baslik`, `ozet`, `kaynak`, `link`) ve `guncelleme` tarihini değiştirin. Sayfa her açılışta önce internetten okur; sürüm artırmak gerekmez. Özet kendi cümlelerimizle yazılır.
- Soru-Cevap, `data/fikih/meseleler.json` ve `adim.json` üzerinde telefonda arama yapar; `fikih.html`'deki `HV` değişirse `soru.html`'deki `?v=` de aynı yapılmalı.
- **Haberler kendiliğinden güncellenir:** `.github/workflows/haber.yml` her sabah 07:00'de (Türkiye) `tools/haber_guncelle.py`'yi çalıştırır. Betik Google Haberler aramalarından (Diyanet, cami/hutbe, kandil/hac, Gazze/Kudüs/Aksa, Müslümanlar/İslamofobi, Doğu Türkistan/Arakan/Keşmir, İİT) son 2 günün haberlerini alır; en çok 8 yenisini başlık + kaynak + bağlantı olarak ekler (`"oto": true`), listeyi 60 haberde tutar. Elle eklenen haberler korunur. Aramaları değiştirmek için betikteki `ARAMALAR` listesi düzenlenir. Elle çalıştırmak: GitHub > Actions > "Haberleri güncelle" > Run workflow.
- **Fetva asistanı (`soru.html`):** Soru önce telefonda meselelerde aranır; en yakın meseleler `functions/api/fetva.js`'ye (Cloudflare Pages Function) gönderilir ve Cloudflare Workers AI modeli yalnız bu meselelere dayanarak cevap yazar. Çalışması için Cloudflare panelinde Pages projesi > Settings > Bindings > Add > **Workers AI**, değişken adı **AI** eklenmelidir (ücretsiz günlük kota yeter). Bağlantı yoksa asistan cevabı meselelerden kendisi kurar.
- **İlmihal:** Namaz ve Kur'an menüsündeki İlmihal, `fikih.html?ilmihal` açar: yalnız adım adım uygulamalar ve ibadet babları (Tahâret, Namaz, Oruç, Zekât, Hac, Kurban). `&bab=Hac` gibi tek bab da açılabilir.
- **Üç Aylar (`ucaylar.html`):** Recep-Şaban-Ramazan günlük ibadet takibi (tikli liste, sayaçlar, Kur'an sayfa/hatim hedefi, takvim ısı haritası, Ramazan oruç/teravih/30 cüz çizelgesi, Şevval 6 oruç), kandil geceleri (âyet, delil, gece listesi, tesbih namazı), dualar ve bilgi. İçerik `data/ucaylar.json` (üreten betik oturum dışında; elle düzenlenebilir). Tarihler `sezonlar` listesinden (Diyanet); listede olmayan yıl için Ümmü'l-Kurâ hesabı kullanılır — yeni yılın Diyanet tarihleri `sezonlar`a eklenmeli. Kayıt: `mihrab.ucaylar` (hesaba yedeklenir); 'tutamadım' denen Ramazan günü `mihrab.kaza` oruç sayısına eklenir.
- **Hac ve Umre (`hac.html`):** Umre, hac, ihram, Medine ve dualar; fotoğraflar Wikimedia Commons'tan `Special:FilePath` ile gelir (yüklenmezse gizlenir).
- **Mushaf:** Alt çubuk (Hız = otomatik kaydırma, Tefsir, sayfa, Git, Ayarlar), âyete dokununca Dinle/Tefsir/Meâl/Kopyala, Allah lafzı renkli. Ayarlar: `okSz`, `okLh`, `okZemin`, `okMedine`.

## ALES Sözel (8 Aralık 2026)
- `ales.html`, Diller sayfasındaki "ALES Sözel" başlığından açılır: konu kartları, soru bankası (konu/zorluk/durum süzgeci), mini testler (günlük 10 ve tek konudan 5-10 soru), 50 soruluk deneme (75 dk sayaç, soru haritası, "sonra bakacağım" işareti, net = D − Y ÷ 4, konu bazlı analiz), tekrar listesi ve ilerleme ekranı. Karanlık mod (cihaza uyar, elle de değişir) ve üç yazı boyu var.
- **Veri tek havuzdan gelir:** `data/ales/sorular.json` (alanlar: `id, konu, zorluk, metin, soru, siklar[5], dogru (0-4), aciklama`). `konu`: `paragraf | mantik | sozcuk | cumle`; `zorluk`: `kolay | orta | zor`. Metinde `__altı çizili__`, `----` boşluk, `(I)…(V)` cümle numarası ve satır sonu kullanılabilir.
- **Deneme eklemek:** Soruları `sorular.json`'a ekleyin, `data/ales/denemeler.json` içindeki `denemeler` listesine `{"no": 2, "ad": "Deneme 2", "sure": 75, "sorular": [50 id]}` yazın. Bir denemenin soruları, kullanıcı o denemeyi bitirene kadar bankada ve günlük testlerde gizlenir.
- **Konu kartları:** `data/ales/konular.json`.
- **Deneme yazma aracı:** Taslaklar `tools/ales/taslak/dN.txt` biçiminde yazılır (ilk satır `NO: N`; her soru `## konu zorluk`, `M:` metin, `S:` soru kökü, `+` doğru şık, `-` dört yanlış şık, `A:` açıklama; sıra 8 sözcük, 12 cümle, 20 paragraf, 10 mantık). `python3 tools/ales/ekle.py . tools/ales/taslak/dN.txt` denetler, sonuna `--yaz` eklenirse `sorular.json` ve `denemeler.json`'a yazar. Doğru şıklar A-E'ye otomatik ve eşit (10'ar) dağıtılır; Romen rakamlı şıklar sıralı kalır. Açıklamalarda şık harfine değil, şıkkın içeriğine değinin.
- Sorular özgündür; ÖSYM soruları yalnızca tip ve zorluk için örnek alınır. Yeni soru yazarken doğru şıkların A-E arasında dengeli dağılmasına dikkat edin.
- Telefonda saklananlar (hesaba gönderilmez): `ales.coz`, `ales.tekrar` (iki kez üst üste doğru yapılan soru listeden çıkar), `ales.gunler` (seri), `ales.gunluk`, `ales.denemeler`, `ales.yarim` (yarıda kalan deneme), `ales.banka`, `ales.mini`, `ales.sfil`, `ales.gor`, `ales.yazi`.
