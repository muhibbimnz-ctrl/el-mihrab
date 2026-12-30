# Sahibinin tam komutu: Kafvü'l-eser (30 Aralık 2026, aynen)

muhibbimnz-ctrl/el-mihrab deposunda Kafvü'l-eser fî safvi ulûmi'l-eser'i (Radıyyüddîn İbnü'l-Hanbelî el-Halebî el-Hanefî, ö. 971/1563; anahtar: kafv, raf: hadis) baştan sona hazırla ve yayınla. Dal: claude/sira-kafv; yoksa son main'den aç, varsa DEVAM-KAFV.md'yi okuyup kaldığı yerden devam et.

ÖNCE İLK ÜNİTE
- Metni kur, planı çıkar, yalnız ilk üniteyi tam yaz. PDF'ini ve telefon görüntüsünü göster, dur, onayımı bekle.
- Onaydan sonra kitap bitene kadar durmadan yaz; "devam" bekleme, ara rapor verme.

ÖNCE OKU: tools/medreseler/serh/ içinde SERH-DILI.md, KOMUT.md, KOMUT-RUMUZLU.md, KOMUT-ISARAT.md. Hadis usûlü örneği ve terimler: data/medreseler/serh/nuhbe.json, kaynak/nuhbe-serh-notlar.txt, DEVAM-IBNSALAH.md. Hanefî usûlü terimleri ve araçlar: DEVAM-SASI.md, kaynak/sasi-kur.py, sasi-ara.py, kaynak/sasi-unite/. Araçları kafv-* adıyla kopyala, asıllarını değiştirme.

NÜZHETÜ'N-NAZAR İLE FARKI
- Nüzhetü'n-nazar (nuhbe, 60 ders) sitede şerhli olarak vardır. Oradaki şerh kopyalanmaz; ortak bahiste tarif ve misal kısaca verilir, genişi için doğru ders numarasıyla oraya gönderilir.
- Müellif bu metni Nuhbe şerhinden ve kendi hâşiyesinden çıkarmış, Hanefîlerin görüşünü eklemiştir. Her fasılda Nüzhe'den aldığı ve ondan ayrıldığı yer gösterilir. Şerhin ağırlığı Hanefîlerin ayrıldığı yerlerdedir.
- Nüzhe'deki doğrulanmış dipnotlar kullanılabilir; kullanılan dipnotun sayfası yeniden açılıp bakılır.

KİTAP
- Metin tek renktir ve müellifindir. Eksiksiz tercüme edilir; şerhi biz yazarız.
- Dîbâce ve 42 fasıldır. Sıra bozulmaz, hiçbir fasıl atlanmaz.

ÜNİTELER
- Üniteyi kısa tutma: ortalama 300-350 Arapça kelime. Kitap yaklaşık 8.500 kelimedir, 26-28 ünite tutar.
- Uzun fasıl kendi içinde bölünür (mürsel, râviye ta‘n, cerh ve ta‘dîl gibi). Birkaç satırlık fasıllar (sondaki "ve mine'l-mühim" fasılları gibi) her biri kendi bs: başlığıyla ayrı işlenerek bir ünitede toplanır.
- Plan, kelime sayılarıyla önce DEVAM-KAFV.md'ye yazılır.

METİN
- Esas: Şâmile 1531 (Ebû Gudde neşri, Halep, 2. baskı; kısmen harekeli). Dizgi ve hareke hatası olabilir, olduğu gibi alınmaz.
- Karşılaştırma: OpenITI 0975AH, QafwAthar.JK000989 (satır numaraları metne karıştırılmaz); basılı kitabın görüntüsü archive.org'da qafwathar ve lionsunna_KAFWU_ALATHAR. Şüpheli kelimede sayfanın görüntüsüne bakılır.
- Metin Nüzhetü'n-nazar'la da karşılaştırılır (data/medreseler/metin/nuhbe.json; Şâmile 1565 ve 316).
- Bütün metin harekelenir. Neşredenin dipnotu metne karıştırılmaz. Farklar kaynak/kafv-notlar.txt'ye, mânayı değiştiren fark derse yazılır.
- archive.org dosyası izinsiz sunucuya yönlenir ve proxy reddederse, gereken sunucuya izni benden iste.

İZAH KAYNAKLARI (Şâmile)
- Hadis usûlü: Ali el-Kārî, Şerhu Şerhi Nuhbeti'l-fiker (5989); Münâvî, el-Yevâkīt ve'd-dürer (5979); Zebîdî, Bulgatü'l-erîb (5980); Leknevî, er-Ref‘ ve't-tekmîl (5973); Süyûtî, Tedrîbü'r-râvî (9329).
- Hanefî usûlü: Serahsî, Usûl (6301); Abdülazîz el-Buhârî, Keşfü'l-esrâr (9062); Usûlü'ş-Şâşî (6302). Başka bir usûl kitabı ancak sayfası okunursa kullanılır.
- Ulaşılamayan kaynağa atıf yapılmaz, raporda söylenir.

HER FASILDA
- Tarif, kayıtların çıkardığı şeyler, kısımlar, misal, hüküm.
- Hadisçilerle Hanefîler ayrılıyorsa iki görüş delilleriyle yan yana, tabloyla verilir (meşhur, mürsel, mestûrun rivayeti, râvinin rivayetine aykırı ameli gibi; yalnız metinde geçtiği yerde). Hanefîlerin kendi içindeki ihtilaf da söylenir. Tercih bizden yapılmaz.
- Hadis misali depodan doğrulanır; sıhhat hükmü yalnız sahibiyle ve sayfasıyla yazılır.

KESİN KURALLAR
- Kitabın TAMAMI ilk ünitelerin genişliğinde yazılır. Hiçbir yer kısaltılmaz, atlanmaz. Boy sorulmaz.
- Komuta aynen uy, kafana göre bir şey yapma. Bildirim ve zamanlanmış görev kurma, alt çalışan açma. Sohbet özetlenirse aynı komutla sürdür.
- Açıp okumadığın sayfadan veya hafızadan yazma. Her izahın cilt ve sayfası olur.
- İzah tercümeyi tekrar etmez. Arapçadaki her kayıt, istisna ve "veya" tercümede bulunur.
- Dil: Türkçe düşünülmüş, kısa ve açık cümle; terim tek karşılıkla, Nüzhe ve Şâşî'deki karşılıklarla aynı. "Sen" hitabı, hikâye, süslü söz, Latin harfli okunuş, kelime listesi yok.
- Metin öbeği 60 kelimeyi geçmez; her Arapça parça tercümesiyle aynı sayfada durur.
- Her ünite sonunda özet, en az 5 mesele, en az 6 soru.
- Her bahiste hata 0, fark 0; PDF ve telefon görüntüsüne bakılır.
- Yalnız kendi dalında çalış, başka kitabın dosyasına dokunma. Ara kayıt mesajı "[CF-Pages-Skip] " ile başlar. Her kayıtta DEVAM-KAFV.md güncellenir ve dala gönderilir.

KİTAP BİTİNCE (atlanmaz)
1. Birinci okuma: Arapça ile tercüme cümle cümle karşılaştırılır.
2. İkinci okuma: kitap baştan sona yalnız Türkçe okunur, takılan cümle düzeltilir. Okunmayana "okundu" deme.
3. Bütün PDF sayfalarına ve ünitelerin telefon görüntüsüne bakılır, bozuk olan düzeltilir. PDF 25 MB'ı geçmez; geçerse bölünür.
4. Mukaddime en son yazılır, el-Mihrâb'ın ağzından, uzunca ve izahlı: kitap, müellif, Nuhbe ile ilgisi, Hanefî hadis usûlündeki yeri, medrese ve sınıf (yalnız kaynağı bulunursa), nüsha farkları ve hangi nüshanın kimin olduğu, rumuzlar. Kitap müfredat kaydında yoktur, yeni kayıt açılır. Sonra KELSIZ, RUMUZLU, PDF, dene.py, kontrol.py, README.
5. Son main'i al, sürüm numaralarını üstüne artır, main'e yayınla, onay sorma, canlı siteyi kontrol et. Aynı kayıt dala ve main'e birlikte gönderilmez. Yarım kitap yayınlanmaz.

RAPOR: ünite, dipnot, soru, PDF sayfası, ulaşılamayan kaynaklar, hocaya sorulacaklar. Hoca görmediği yazılır.

## Sonraki sözü (ilk ünite yazılırken)

Birinci üniteyi yazdıktan sonra bana gönder ve devam et yanlışlar olursa ben yazdığın müddetçe sana bildiririm
