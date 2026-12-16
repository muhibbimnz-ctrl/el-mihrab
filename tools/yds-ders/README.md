# İngilizce C2 ve Farsça C2 = YDS hazırlık serisi · çalışma notları

2026-12-16, kullanıcı: «İngilizce ve Farsça ünite uygulamalarının C2'sine, Arapçada yaptığımız YDS serisinin (Arapça C1) aynısını ekle; hepsini bitir, benden izin bekleme.» Üniteler onay beklenmeden doğrudan yayınlanır.

## Durum
- Açık üniteler haritada `dosya` alanı olanlardır. Kalanı görmek için: `tools/yds-ders/durum.sh`
- Sıra: en 02, fa 02, en 03, fa 03 … (iki dil birlikte ilerler) → 24.

## Nerede ne var
- Kaynak: `tools/yds-ders/{en,fa}/c2-NN.txt` (düz metin). Kur ve denetle: `python3 tools/yds-ders/kur.py en 02` → `data/ingilizce/c2-02.json` ya da `data/farsca-ders/c2-02.json` + harita.
- Örnek üniteler: `en/c2-01.txt`, `fa/c2-01.txt`. Yazmadan önce ilgili dildekinin tamamını oku; biçim ve uzunluk aynısı olacak.
- Ünite adları ve konuları: `tools/ingilizce/c2_harita.py`, `tools/farsca/harita.py` (C2). Farsçanın eski edebî C2 planı aynı dosyada `C2_EDEBI` olarak duruyor.
- Sayfalar: `ingilizce-unite.html` (doğrudan düzenlenir), Farsça için `tools/farsca/_govde.html` → `sayfa_kur.py`. `tip: "yds"` ünitelerde sekmeler Arapça C1 ile aynı.
- Yayın: `tools/yds-ders/yayin.sh "YDS: İngilizce C2-02, Farsça C2-02"` (main'e gönderir).

- Kilit: yazmaya başlamadan `tools/yds-ders/kilit.sh al` (DOLU derse başka oturum yazıyordur, bırak), bitince `kilit.sh birak`.

## İçerik kuralları (Arapça C1 ile aynı)
- giriş 5+, gramer/strateji anlatımı (4–5 numaralı paragraf) + 1–3 tablo + kartlar + 2–4 not + 10 örnek; boşluk 8 (5 şık), seçim 8, eşleştirme 6; **deneme 20+** (5 şık, Türkçe çözüm); okuma 5 paragraf (260+ kelime), 5 soru; eşdizim 12, eşdizim sorusu 8; 20 akademik kelime; akademik parça 5 paragraf (330–520 kelime, 20 kelimenin hepsi geçer), 7 soru (5 şık).
- 01: her tipten karışık. 02–15: denemenin en az 12–14 sorusu ünitenin kendi soru tipinden, kalanı karışık (10 ve 11'de 4–5 ayrı parça × 4 soru). 16–23 (alan üniteleri): 4 Kelime · 2 Edat · 2 Gramer · 5 Cloze · 2 Cümle tamamlama · 1+1 çeviri · 2–3 Paragraf · 1 Yakın anlam · 1 Paragrafta boşluk · 1 Anlamı bozan; hepsi alanın konusundan. 24: genel tekrar.
- **Doğru şık her zaman ilk yazılır**; sayfa karıştırır. Bu yüzden çözüm açıklamasında «B şıkkı» gibi harf kullanma, şıkkı sözüyle an. Tek doğru cevap olduğundan emin ol: öteki dört şıkkı tek tek dene.
- Doğru şık sürekli en uzun şık olmasın.
- Metinler özgün yazılır; `data/yds-en`, `data/yds-fa` bankalarından soru kopyalanmaz. Olgusal bilgi (tarih, sayı, isim) yalnız kesinse yazılır; değilse WebSearch ile doğrula ya da çıkar.
- İki dilin aynı numaralı üniteleri aynı konuyu işleyebilir ama parçalar birbirinin çevirisi olmasın (01 hariç); Farsça parçalar İran/Fars dünyasından da konu alsın.
- Farsçada yarım boşluk `~` ile yazılır; okunuş yazılmaz. Dil yazı dilidir.
- Kelime önceki ünitelerde hedef olmamalı: `python3 tools/yds-ders/kur.py en bos word1 word2 …`
- İçerik el-Mihrâb'ın İslami çizgisine uygun.

## Kaynak biçimi
`#bölüm` satırı + satırlar; alanlar `|`, gruplar `||` ile ayrılır. Örnek ünitelerdeki sıra: giris, gramer, tablo, kart, not, ornek, bosluk, secim, esle, metin AD, deneme (`Tip: kök` / `= şıklar` / `> çözüm` / `@ AD` ya da `% metin`), okuma, okumas, esdizim, esdizims, kelime, parca, parcas.

## Yapılanlar (parça konuları; tekrar etme)
- en 01 / fa 01: *Bir test dili ölçebilir mi?* · okuma: sınav salonunda iki aday · deneme metinleri: uyku ve öğrenme, Ebbinghaus, tarama/göz gezdirme, çoktan seçmeli sınavlar.
- en 02: *Kelimeler zihne nasıl girer?* (tesadüfi edinim) · okuma: waterlogged örneği · deneme: arı dansı, Norman fethi ve İngilizce kelimeler.
- fa 02: *Kelimeleri toplayan adam* (Dihhudâ, 1314 Ferhengistân) · okuma: âb-giriftegî örneği · deneme: arı dansı, kanat (kârîz).
- en 03: *Yürüyüp giden deniz* (Aral Gölü) · okuma: küçük bağlaçlar · deneme: kahvehaneler (1675), James Lind ve iskorbüt, bambu.
- fa 03: *Dünyayı birbirine bağlayan yol* (İpek Yolu, kervansaraylar; UNESCO 2023, 54 yapı) · deneme: kahve ve İsfahan, yahdan (buz evi), bambu.
- Ölçü notu: Farsça ilk taslaklar kısa çıkıyor (parça ~285, okuma ~240); parçayı 5 × 75, okumayı 5 × 60 kelime yaz.
- en 04: *Artık var olmayan hastalık* (çiçek; Jenner 1796, DSÖ 1967, 1980) · okuma: «depend on»un kökeni · deneme: tuz vergisi, Borneo'da DDT, deve.
- fa 04: *Bir oyunun yolculuğu* (satranç: çaturanga → çatrang → şatranc) · okuma: edatların yön anlamı · deneme: tuz, göçebe halıları ve kök boya, deve.
- en 05: *Sırayı değiştiren tepe* (Göbekli Tepe) · okuma: gramer dedektifi · deneme: Terrakotta Ordusu, Ürdün'de 14.400 yıllık ekmek, ağaç halkaları.
- fa 05: *Baharla başlayan takvim* (Celâlî takvim 471/1079, 1304 yasası) · okuma: cümlelerin dedektifi · deneme: Terrakotta Ordusu, Merâga rasathanesi, ağaç halkaları.
- en 06: *Marangoz ve Deniz* (boylam, Harrison 1759, 1773) · okuma: cloze'un doğuşu (Taylor 1953) · deneme: Braille, kutup sumrusu, Roma betonu, deniz feneri.
- en 07: *98 kelime için 16 saat* (Atlantik kablosu 1858, 1866) · okuma: başkasının cümlesini bitirmek · deneme: şemsiye (Hanway), güvercin.
- en 08: *Üç yazıyla tek mesaj* (Reşid taşı, Champollion 1822) · okuma: beş tanık · deneme: altyazı çevirisi.
- en 09: *Ceylan derisi üzerinde okyanus* (Piri Reis 1513) · okuma: tünelin ucundaki fiil · deneme: İdrîsî 1154, parşömen.
- en 10: *Yazın gelmediği yıl* (Tambora 1815) · okuma: bavul ve etiket · deneme: çöl tohumları, halk kütüphaneleri 1850, açık ofis, ortak saat.
- en 11: *İnsanları okuyan at* (Hans, Pfungst) · okuma: kardaki izler · deneme: dar evler, penguenler, Perec, Wald.
- en 12: *Saniyenin onda ikisi* (konuşmada sıra) · okuma: kapının ardındaki ses · 13 diyalog.
- en 13: *İki kez söylenen köprü* (Mostar 1566, 1993, 2004) · okuma: terzinin sorusu · deneme: taş kemer.
- en 14: *Uyuyan tohumların kütüphanesi* (Svalbard 2008, 2015) · okuma: deredeki eksik taş.
- en 15: *Çobanların kara taşı* (kurşun kalem, Conté) · okuma: yanlış düğündeki konuk · deneme: sokak lambaları.
- en 16: *Kutunun içindeki gökyüzü* (Antikythera) · deneme: mikrodalga fırın, tekerlekli bavul, geko.
- en 17: *Doktor ve tulumba* (John Snow 1854) · deneme: penisilin, plasebo, Semmelweis.
- en 18: *Evine dönemeyen fakih* (İbn Battûta) · deneme: Bağdat 762, Selâhaddin 1187, İnka koşucuları, Hicaz Demiryolu.
- en 19: *Yanabilen para* (Çin ve Tebriz 1294) · deneme: Ford 1914, reçel deneyi, Venedik.
- en 20: *İlk kim yardım edecek?* (seyirci etkisi) · deneme: esneme, bavul bekleme, Asch.
- en 21: *Bir dil yapan çocuklar* (Nikaragua işaret dili) · deneme: Hay bin Yakzan, Parry ve sözlü destan, Kâşgarlı.
- en 22: *Kapanmaya başlayan delik* (ozon, Montreal 1987) · deneme: Yellowstone kurtları, turba, deniz kaplumbağası.
- en 23: *Unutmaya karşı bir kitap* (Dunant, Solferino 1859) · deneme: Magna Carta, Hılfü'l-fudûl, gizli oy.
- en 24: *Kitaplarından kuşkulanan adam* (İbnü'l-Heysem) · okuma: sınav sabahı · deneme: maraton, satranç belleği.
- **İngilizce C2 tamam (24/24).** 
- fa 06, 07, 08 konuları:
  Konular: fa 06 çapar ve Şahlık Yolu (okuma: halı onarımı; deneme: bâdgîr, karınca, inci) · fa 07 safran (okuma: ıslanan mektup; deneme: fîrûze) · fa 08 Kelîle ve Dimne (okuma: kuyumcu terazisi; deneme: altyazı ve taârof).
- Hız notu: kullanıcı üniteleri tek tek değil, toplu yazıp toplu yayınlamayı istiyor (bir komutta 3 ünite). Farsça parça paragrafları en az 75, okuma en az 60 kelime olsun.
- fa 06–08 yayında (konuları yukarıda).
- fa 09: *Kâşân'ın mavisi, Çin'in beyazı* (kobalt, Ebü'l-Kâsım Kâşânî 700 h.) · okuma: misafirin bavulu · deneme: Kirman halı ezgisi, Yezd evleri.
- fa 10: *Kâğıt üzerinde kalan şehir* (Rab‘-i Reşîdî vakfiyesi) · okuma: geri çekilen fotoğrafçı · deneme: devenin hörgücü, trafiğe kapanan meydan, Mercator 1569, veresiye.
- fa 11: *Balığın ağzındaki küçük bulut* (Abdurrahman es-Sûfî 964, Andromeda) · okuma: koridordaki ayakkabılar · deneme: Mâsûle, Scott 1912, sayfa numarası, kırlangıç defteri.
- fa 12: *Fidan dolu bir bavul* (Kâşifüssaltana ve çay) · okuma: duvarın ardındaki telefon · 13 diyalog.
- fa 13: *Güvercinler için kaleler* (Isfahan güvercin kuleleri) · okuma: bir meydanın iki fotoğrafı · deneme: korkuluk.
- fa 14: *Oturan köprü* (Hâcû Köprüsü) · okuma: kayıp basamak · deneme: deve çanları, Otis, kintsugi.
- fa 15: *Vakit içen kâse* (pengân, su saati) · okuma: beş kişilik davet · deneme: 1840 pulu.
- fa 16: *Beş yüzyıl bekleyen düğüm* (girih, Derb-i İmâm 1453, Lu 2007) · okuma: mutfakta deney · deneme: GPS, cırt cırt bant.
- fa 17: *Sayan hekim* (Râzî, çiçek/kızamık) · okuma: bekleme odası · deneme: kan grupları 1901, röntgen 1895.
- fa 18: *Dile gelen dağ* (Bîsütûn, Rawlinson) · okuma: aile fotoğrafı · deneme: Sultâniye kubbesi, Şehr-i Sûhte'de yapay göz.
- fa 19: *Yolcunun cebinde olmayan para* (süftece, Nâsır-ı Hüsrev) · okuma: cep harçlığı · deneme: lale 1637, Hanoi'de fareler 1902.
- fa 20: *Ödünç verilen süt* (vâre, kadınların süt imecesi) · okuma: boş sandalye · deneme: spot ışığı etkisi, Rosenthal.
- fa 21: *Okumayı öğreten kitap* (Gülistân 656/1258) · okuma: noktasız mektup · deneme: Goethe-Hâfız, FitzGerald 1859.
- fa 22: *Yüzünde gözyaşı olan hayvan* (Asya çitası, Marita) · okuma: pencerenin ardındaki bahçe · deneme: harra ormanları, 1958 serçe kampanyası.
- fa 23: *Şahın kulağına varan zincir* (Siyâsetnâme, mezâlim) · okuma: evimizin kanunu · deneme: Kadeş, Meşrutiyet 1906.
- fa 24: *Yeri dağın tepesinden ölçen adam* (Bîrûnî, Nendene) · okuma: son basamak · deneme: uyandırıcılar, Fosbury 1968.
- **Farsça C2 tamam (24/24). İki dilde de YDS serisi bitti.**
