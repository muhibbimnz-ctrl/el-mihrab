# İlmü usûli’l-fıkh komutu (sahibinin sözü, aynen)

muhibbimnz-ctrl/el-mihrab deposunda Abdülvehhâb Hallâf'ın İlmü usûli'l-fıkh'ını (ö. 1375/1956; anahtar: hallaf, raf: usul) baştan sona hazırla ve yayınla. Dal: claude/sira-hallaf; yoksa son main'den aç, varsa DEVAM-HALLAF.md'yi okuyup kaldığı yerden devam et.

ÖNCE İLK ÜNİTE
- Metni kur, planı çıkar, yalnız ilk üniteyi tam yaz. PDF'ini ve telefon görüntüsünü göster, dur, onayımı bekle.
- İlk üniteyle birlikte kitabın tahmini ünite ve PDF sayfa sayısını söyle.
- Onaydan sonra kitap bitene kadar durmadan yaz; "devam" bekleme, ara rapor verme.

ÖNCE OKU: tools/medreseler/serh/ içinde SERH-DILI.md, KOMUT.md, KOMUT-RUMUZLU.md, KOMUT-MUKDIHLEVI.md. Dil, mizanpaj, rumuz ve PDF düzeni Mukaddime-i Dihlevî'deki gibidir: DEVAM-MUKDIHLEVI.md, kaynak/mukdihlevi-unite/, kaynak/mukdihlevi-*.py, mukdihlevi-pdf.py. Usûl terimleri için: DEVAM-SASI.md, kaynak/sasi-unite/, data/medreseler/serh/sasi.json ve cem.json. Araçları hallaf-* adıyla kopyala, asıllarını değiştirme. Bu komut ile o dosyalar ayrılırsa bu komut geçerlidir.

BU KİTABIN DÜZENİ
- Her konu için 1 veya 2 soru bulunur, fazlası konmaz. Sorular ünitenin sonunda, konu sırasıyla durur.
- Istılah her üniteye konmaz. Yalnız ünitede açıklanması gereken terim varsa eklenir, yoksa bölüm hiç açılmaz.
- Ünite sonunda bölüm özeti bulunur. Özet, sorular ve gerekiyorsa ıstılah dışında bir şey konmaz: temrin, mesele ve kelime listesi yoktur.
- Bizden âyet ve hadis eklenmez, "or:" ve "hd:" bölümü açılmaz. Müellifin metnindeki âyet mushaftan, hadis hadis kitabından doğrulanır, yeri dipnotla gösterilir. Metinde yanlış yazılmış sûre ve âyet numarası düzeltilir, notlara yazılır.
- Alıştır ve Sına adımları telefonda boş veya bozuk görünmemelidir; ilk ünitede bakılır.

ŞERH
- Metin yeni ve açık bir Arapçadır. Şerh, metnin zaten söylediğini tekrar etmez; metnin kısa geçtiği, misalini çözmediği veya delilini söylemediği yeri açar.
- Her terimde: lugat ve ıstılah mânâsı, tarifin kayıtları ve neyi dışarıda bıraktığı, kısımları, misali, hükmü, ihtilaf varsa sahipleriyle görüşler.
- Her kaidede müellifin misali adım adım çözülür: nas, delâlet yolu, çıkan hüküm.
- Hanefîlerle cumhurun ayrıldığı yerde (mefhûmü'l-muhâlefe, âmmın delâleti, müşterek, istihsan, sahâbî kavli gibi) iki görüş kendi kitabından verilir; tercih bizden yapılmaz. Müellifin kendi tercihi varsa "müellif bunu tercih eder" diye ona nisbet edilir.
- Müellif bir görüşü bir mezhebe nisbet ediyorsa, o mezhebin usûl kitabından bakılır. Uymuyorsa metin değişmez, fark dipnotta kaynağıyla söylenir.
- Müellif, misallerini Mısır kanunlarından da verir. Bunlar eksiksiz tercüme edilir, hangi kanun olduğu metindeki kadar söylenir. Bugünkü Mısır veya Türkiye kanunuyla karşılaştırılmaz, kanun hakkında hüküm verilmez.
- Birbirine yakın terimler birer tabloyla gösterilir: deliller; illet, sebep, hikmet; kıyasın rükünleri; hükmün kısımları; ibâre, işaret, delâlet, iktizâ; zâhir, nas, müfesser, muhkem; hafî, müşkil, mücmel, müteşâbih; zarûrî, hâcî, tahsînî.
- Usûlü'ş-Şâşî (sasi, 70 ders), Cem'u'l-cevâmi' (cem, 311 ders) ve kavaidf sitede şerhlidir. Oradaki şerh kopyalanmaz; daha genişi için doğru ders numarasıyla oraya gönderilir.

ÜNİTELER
- Üniteyi kısa tutma: ortalama 700 Arapça kelime. Kitap yaklaşık 57.000 kelimedir, 80 ünite civarında tutar.
- Yaklaşık dağılım: giriş 2.500; birinci kısım, şer'î deliller 19.900; ikinci kısım, şer'î hükümler 11.300; üçüncü kısım, lugavî kaideler 15.000; dördüncü kısım, teşrîî kaideler 8.900 kelime. Kesin sayıyı metni kurunca çıkar.
- Dört kısmın sırası bozulmaz: on delil (Kur'an, sünnet, icmâ, kıyas, istihsan, maslahat-ı mürsele, örf, istishâb, önceki şeriatlar, sahâbî mezhebi); hâkim, hüküm, mahkûmun fîh, mahkûmun aleyh; yedi lugavî kaide; beş teşrîî kaide.
- Uzun bahis kendi içinde bölünür (kıyas, teklîfî ve vaz'î hüküm, âmm gibi). Kısa bahisler bir ünitede toplanabilir; her konu kendi bs: başlığıyla ayrı işlenir.
- Plan, kelime sayılarıyla önce DEVAM-HALLAF.md'ye yazılır.

METİN
- Esas: Şâmile 12380 (Matbaatü'l-Medenî), yalnız birinci kitap, dijital sayfa 5-204. Sondaki "Hulâsatü târîhi't-teşrî'" ayrı kitaptır, alınmaz.
- Karşılaştırma: Şâmile 10767 (Mektebetü'd-Da'va, 8. baskı, 232 sayfa). Basılı kitabın görüntüsü archive.org'da: osol_fikh_khallaf (Da'va baskısı), Pdf3962 (Dârü'l-Kalem), 20200416_20200416_0215.
- İki neşir ayrılıyor. Meselâ teâruz bahsinde 12380 "لا يتحقق التعارض بين نص قطعي وبين نص ظني" der, 10767'de "لا" düşmüştür ve mânâ tersine dönmüştür. 10767'de "النصوص الشرعية" yerine "النصوص الشعرية" yazılmıştır. Bütün farklar kaynak/hallaf-notlar.txt'ye, mânâyı değiştiren fark derse yazılır.
- Müellifin 1942 ve 1947 tarihli iki önsözü alınır. Nâşirin yazdığı hayat hikâyesi ve Ebû Zehre'nin 7. baskı önsözü müellifin değildir; metne alınmaz, mukaddimede kaynak olarak kullanılır.
- Köşeli parantezli başlıklardan nâşirin veya Şâmile'nin eklediği, müellife nisbet edilmez; basılı sayfadan bakılır.
- Bütün metin harekelenir; şüpheli kelimede sayfanın görüntüsüne bakılır.
- archive.org dosyası izinsiz sunucuya yönlenir ve proxy reddederse, gereken sunucuya izni benden iste.

İZAH KAYNAKLARI
- Müellifin kendi kitabı: Mesâdirü't-teşrîi'l-İslâmî fîmâ lâ nassa fîh (archive.org: Pdf4732, BBib-Alex-09930). Kıyas, istihsan, maslahat ve örf bahislerinde önce buna bakılır.
- Hanefî usûlü (Şâmile): Serahsî, Usûl (6301); Abdülazîz el-Buhârî, Keşfü'l-esrâr (9062); Debûsî, Takvîmü'l-edille (13782); Teftâzânî, et-Telvîh (9508); Usûlü'ş-Şâşî (6302).
- Cumhur usûlü (Şâmile): Gazzâlî, el-Müstasfâ (5459); Âmidî, el-İhkâm (10801); Karâfî, Şerhu Tenkīhi'l-fusûl (21813); İsnevî, Nihâyetü's-sûl (7332); Zerkeşî, el-Bahrü'l-muhît (21593); Şâtıbî, el-Muvâfakāt (11435); Şevkânî, İrşâdü'l-fuhûl (11437).
- Kitabın yazılı bir şerhi ayrıca aranır. archive.org'daki Ebü'l-Hâris şerhi yalnız ses kaydıdır, dinlenmeden ona atıf yapılmaz.
- Ulaşılamayan kaynağa atıf yapılmaz, raporda söylenir.

KESİN KURALLAR
- Kitabın TAMAMI ilk ünitenin genişliğinde yazılır. Hiçbir yer kısaltılmaz, atlanmaz.
- Komuta aynen uy, kafana göre bir şey yapma. Bildirim ve zamanlanmış görev kurma, alt çalışan açma. Sohbet özetlenirse aynı komutla sürdür.
- Açıp okumadığın sayfadan veya hafızadan yazma. Her izahın cilt ve sayfası olur. Sıhhat hükmü yalnız sahibiyle yazılır.
- Arapçadaki her kayıt, istisna ve "veya" tercümede bulunur. İzah tercümeyi tekrar etmez.
- Dil: Türkçe düşünülmüş, kısa ve açık cümle. Terim tek karşılıkla, Şâşî ve Cem'deki karşılıklarla aynı. "Sen" hitabı, hikâye, süslü söz, Latin harfli okunuş yok.
- Metin öbeği 60 kelimeyi geçmez; her Arapça parça tercümesiyle aynı sayfada durur.
- Her ünitede hata 0, fark 0; PDF ve telefon görüntüsüne bakılır.
- Yalnız kendi dalında çalış, başka kitabın dosyasına dokunma. Ara kayıt mesajı "[CF-Pages-Skip] " ile başlar. Her kayıtta DEVAM-HALLAF.md güncellenir ve dala gönderilir.

MUKADDİME (en son yazılır; el-Mihrâb'ın ağzından, uzunca, izahlı ve güzel bir üslupla)
- Kitap, müellifin hayatı ve usûldeki yeri, kitabın niçin yazıldığı (kendi önsözlerinden), usûl-i fıkıh ilmi, Hanefî ve cumhur usûl yazma yolu ile bu kitabın yeri, Usûlü'ş-Şâşî ve Cem'u'l-cevâmi' ile farkı, hangi medresede hangi sınıfta okunduğu (yalnız kaynağı bulunursa; Nedve'nin 2026 programı, aliya-syllabus-2026.pdf s. 8, bu kitabı yazar), baskı farkları ve hangi baskının kimin olduğu, rumuzlar.

KİTAP BİTİNCE (atlanmaz)
1. Birinci okuma: Arapça ile tercüme cümle cümle karşılaştırılır.
2. İkinci okuma: kitap baştan sona yalnız Türkçe okunur, takılan cümle düzeltilir. Okunmayana "okundu" deme.
3. Bütün PDF sayfalarına ve ünitelerin telefon görüntüsüne bakılır, bozuk olan düzeltilir. PDF 25 MB'ı geçmez; geçerse kısımlara göre bölünür.
4. Mukaddime yazılır. Sitedeki mevcut hallaf kaydı kullanılır, yeni kayıt açılmaz. Sonra KELSIZ, RUMUZLU, PDF, dene.py, kontrol.py, README.
5. Son main'i al, sürüm numaralarını üstüne artır, main'e yayınla, onay sorma, canlı siteyi kontrol et. Aynı kayıt dala ve main'e birlikte gönderilmez. Yarım kitap yayınlanmaz.

RAPOR: ünite, dipnot, soru, PDF sayfası, ulaşılamayan kaynaklar, hocaya sorulacaklar (önce kaynaklarda kendin ara). Hoca görmediği yazılır. En sonda Twitter için 1-3 görsel ve paylaşım yazısı ver.
