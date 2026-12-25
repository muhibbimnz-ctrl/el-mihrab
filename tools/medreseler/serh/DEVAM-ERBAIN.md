# Kırk Hadis (el-Erbaûn): BAŞTAN ŞERH (dal: erbain)

## Durum (25 Aralık 2026)
İlk yazım 18 konulu üniteydi (`../kaynak/erbain-unite/00–17.txt`). **Kullanıcı reddetti, yayınlanmayacak.** Sebepleri:
1. 3–4 hadisin metni ve tercümesi üst üste konup şerhi sonda topluca verilmiş. “Her hadis ayrı bir konudur; her hadis ayrı şerh edilecek.” Konulu birleştirme yalnız Bulûğ için istenmişti.
2. Dili vaaz ve hikâye dili olmuş; şerh dili istiyor → **`SERH-DILI.md` (bağlayıcı, önce oku).**
3. Sayfa düzeni bozuk, numaralar yerinden kaymış.

Hazır olanlar: harekeli metin `../kaynak/erbain.txt` (M1–M5, 1–42, N37, H1); araçlar; eski ünitelerdeki **doğrulanmış dipnotlar** (`N dak 70 | …` satırları). Eski üniteler yalnız dipnot ve bilgi kaynağıdır; cümleleri taşınmaz.

## Yeni kuruluş: 44 ünite, kitabın kendi sırasıyla
`00` mukaddime · `01`–`42` her hadis **tek başına bir ünite** · `43` hâtime. N37 (müellifin notu) 37. hadisin ünitesindedir. Hiçbir hadis başka hadisle birleştirilmez; benzer hadise yalnız “bk. 6. hadis” diye gönderilir. Eski dosyalar `../kaynak/erbain-unite-eski/`’ye taşınır; `erbain-kur.py`’deki `GR`/`AC` listeleri 44 üniteye göre değiştirilir (serh dosyası numarası tek rakam: erbain1–9).

Ünite adı: “16. hadis: Öfkelenmemek”. Her ünitenin sırası:
1. **Metin** (harekeli), hemen altında **tercüme** (eksiksiz).
2. **Râvi ve kaynak:** râvi bir iki cümle; hadis nerede geçer, derecesi, âlimlerin sened hakkındaki farklı sözü.
3. **Kelimelerin açıklaması:** açıklanması gereken lafızlar şerhin içinde (w: satırı yine yok).
4. **Şerh:** hadisin cümleleri sırayla, **cümle cümle** açıklanır. En geniş bölüm budur. Hadis uzunsa her cümle için ayrı `sr:` başlığı.
5. **Hükümler ve ihtilaflar:** fıkhî hüküm varsa; Hanefî görüşü önce, öteki mezhepler kısaca, hepsi kaynağıyla.
6. **İlgili âyet ve hadisler** (`or:`, `hd:`).
7. **Hadisten çıkan hükümler ve dersler** (`oz:`, 3–6 madde), sonra 3 temrin, 4–5 soru.

Şerh yüzeysel geçilmez: kısa hadiste de cümlenin mânâsı, sebebi, sınırı ve delili anlatılır. Uzunluk hadise göredir (2, 23, 24, 29, 36, 38 uzun olur).

## Düzeltilecek sayfa düzeni (PDF ve okuma ekranı)
Bunlar 25 Aralık PDF’inde gözle görüldü:
- **Dipnot sayıları sırasız:** ekranda önce 8, sonra 1, 1, 2… çıkıyor. Sebep: `k:` satırları ekranda `kd:`’den önce gösteriliyor, `erbain-kur.py` ise yazılış sırasına göre numaralıyor. Numara, ekranda görünen sıraya göre (k → kd → dk) verilecek; şerh zaten ağırlıkla `k:` olacak.
- **Dipnot işaretleri satır aralığını açıyor:** `sup` için `line-height:0` ve daha küçük punto (hem `medreseler.html` hem `pdf_serh.py`).
- **PDF’te Arapça satır sayfa sonunda ortadan kesiliyor**, metin ve tercüme kutusu iki sayfaya bölünüyor (s. 106–107): kısa metin kutusu bölünmesin, uzun metin satır ortasından kesilmesin.
- Tablolar ait oldukları paragraftan uzağa, öbeğin en altına düşüyor. Tablo ancak gerçekten lâzımsa konur ve şerh tabloya bağlanmadan anlaşılır.
- Başlık sayfa sonunda yalnız kalmasın; hadis numarası ünite adıyla aynı olsun.
Ortak dosyadaki (`medreseler.html/js`, `pdf_serh.py`) değişiklik öteki kitapları bozmamalı: bir başka kitapla da (ör. bulug) dene.

## Usul
1. `git checkout erbain`. Oku: bu dosya, `SERH-DILI.md`, `KOMUT.md` (yalnız satır biçimi ve doğruluk).
2. Kaynak: `python3 tools/medreseler/kaynak/bulug-indir.py /home/claude/kay erb erb2 dak cam hid red` (dak: İbn Dakīkul‘îd, cam: İbn Receb, hid: Hidâye, red: Reddü’l-muhtâr). Oku: `erbain-oku.py dak 70-74`, ara: `erbain-ara.py cam "regex"`. Yazılmadan önce o hadisin **dak ve cam sayfaları okunur**. Şâmile bağlantısı varsa Nevevî’nin Müslim şerhi, Fethu’l-bârî, İbn Hacer el-Heytemî’nin el-Fethu’l-mübîn’i gibi şerhlere de bakılır.
3. Dipnot şartı sürer: şerhten alınan her bilgi `[[dak 70]]` ile işaretlenir, öbek sonunda `N dak 70 | ne alındı | sayfadaki Arapça ibare`. Kafadan bilgi yazılmaz.
4. **Önce yalnız 1. hadisi** yaz, derle, ekranını ve PDF sayfasını gözle kontrol et; dil ve düzen bu dosyaya uyuyorsa durmadan ötekilere geç.
5. `erbain-kur.py` (hata 0) → `serh.py erbain`. Her 6–8 hadiste bir `erbain` dalına kaydet ve gönder.

## Bitince
1. **İkinci okuma (kullanıcı şartı):** kitabın tamamı baştan sona hızlıca bir kere daha okunur: vaaz dili kalmış mı, tercüme tam mı, hadis atlanmış mı, dipnot sırası doğru mu. Bulunan düzeltilir.
2. PDF’in **bütün sayfaları** görüntüye çevrilip bakılır: kesik satır, boş yarım sayfa, kaymış sayı kalmasın. Sonra `qpdf` ile sıkıştırılır.
3. `kayit.py erbain hadiskitap ar "Kırk Hadis (el-Erbaûn)" "الأربعون النووية"`, `dene.py erbain`, son `main` birleştirilir, `?v=` ve `sw.js` sürümü yükseltilir, README’deki satır (18 ünite, 213 sayfa) düzeltilir.
4. **`main`’e yalnız kullanıcı onayıyla.** PDF kullanıcıya gönderilir, onay beklenir.

## Kullanıcı kararları
Kelime adımı yok (`KELSIZ`). Tercümeler tam. Durmadan bitirilir, “devam” yazdırılmaz, zamanlanmış hatırlatıcı konmaz, arada kısa haber verilir.
