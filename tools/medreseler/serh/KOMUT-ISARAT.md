# İşârâtü'l-merâm: sahibinin komutu (29 Aralık 2026, aynen)

muhibbimnz-ctrl/el-mihrab deposunda İşârâtü'l-merâm min ibârâti'l-İmâm'ı (Kemâleddîn Ahmed b. Hasan el-Beyâzî, Beyâzîzâde, ö. 1098/1687; anahtar: isarat, raf: akaid) baştan sona hazırla ve yayınla. Dal: claude/sira-isarat; yoksa son main'den aç, varsa DEVAM-ISARAT.md'yi okuyup kaldığı yerden devam et.

ÖNCE İLK ÜNİTE
- Önce metni kur, planı çıkar, yalnız ilk üniteyi tam yaz. PDF'ini ve telefon görüntüsünü bana göster, dur ve onayımı bekle.
- Onay verince kalan bütün üniteleri durmadan yaz. O andan sonra "devam" bekleme, ara rapor verme.

ÖNCE OKU: tools/medreseler/serh/ içinde SERH-DILI.md, KOMUT.md, KOMUT-RUMUZLU.md, KOMUT-AKAID-FIKIH.md. İki renkli metin-şerh örneği: DEVAM-CEM.md, kaynak/cem-unite/, kaynak/cem-*.py. Son biten kitap: DEVAM-IBNSALAH.md, kaynak/ibnsalah-*.py. Araçları isarat-* adıyla kopyala, asıllarını değiştirme.

KİTAP
- Kitap iki katlıdır, iki renk gösterilir: parantez içindeki asıl metin Beyâzî'nin İmâm-ı A‘zam'ın eserlerinden derlediği el-Usûlü'l-münîfe'dir; gerisi yine Beyâzî'nin şerhidir. İkisi de eksiksiz tercüme edilir; tercümede de iki renk ayrılır.
- İmâm'ın sözünün hangi eserden geldiği (el-Fıkhu'l-ekber, el-Fıkhu'l-ebsat, er-Risâle, el-Âlim ve'l-müteallim, el-Vasıyye) her yerde korunur ve gösterilir.
- Bölümleri: şârihin hutbesi, mukaddime, üç bab ve fasılları; son iki fasıl nesih ile keramet ve istidracdır. Bab ve fasıllar birleştirilmez. Baskılardaki köşeli parantezli başlıklar ve dipnotlar muhakkikindir, metne karıştırılmaz.
- Mâtürîdîlerle Eş‘arîler arasındaki ihtilaflı meseleler müellifin sırasıyla ve sayısıyla eksiksiz verilir, ayrıca tabloyla gösterilir.

ÜNİTELER UZUN OLACAK
- Üniteyi kısa tutma. Bir ünite bir meseleyi başından sonuna alır; ölçüsü aşağı yukarı 1200-1600 Arapça kelimedir. Kitabın tamamı 60-70 ünite civarıdır. Yalnız fasıl kendisi kısaysa ünite kısa olabilir.
- Uzun ünite kendi içinde bs: başlıklarıyla bölünür. İzahın genişliği ünite uzadı diye azaltılmaz.
- Önce ünite planı kelime sayılarıyla DEVAM-ISARAT.md'ye yazılır.

METİN
- Harekeli nüsha yoktur; hareke bizden konur. Metin en az iki ayrı dizgiden kurulur, şüpheli her kelimede baskının sayfa görüntüsüne bakılır.
- Ana metin: Halebî baskısı (Yûsuf Abdürrezzâk neşri, Kahire 1368/1949), archive.org: isharatal-maram_min_ibarat_al-imam. İçindeki .rar'da Şâmile'nin .bok dosyası vardır, metni temizdir; PDF'i 356 sayfadır.
- Karşılaştırma: İlmiyye baskısı (Ahmed Ferîd el-Mezîdî neşri, Beyrut 2007), archive.org: isharatal-maram_min_ibarat_al-imam_abi_hanifa_an-numan (.bok ve PDF).
- Asıl metin için: el-Usûlü'l-münîfe, archive.org: al-usul_al-munif_lil-imam_abi_hanifa (harekeli .bok ve PDF).
- Zemzem baskısı (isharatal-maram_min_ibarat_al-imam_202002) ile Ezheriyye baskısı Halebî ile aynı dizgi gibi görünüyor; bakılır, öyleyse ayrı nüsha sayılmaz. OpenITI 1098KamalDinBayadi düzeltilmemiş OCR'dır, tek başına delil olmaz.
- .bok açmak için: apt-get install unar mdbtools, sonra mdb-export. archive.org/download adresi izinsiz sunucuya yönlenirse dosya metadata'daki d1/d2 sunucusundan doğrudan alınır (ia902807, ia902806, ia902804.us.archive.org).

İZAH KAYNAKLARI
- Kitabın kendi şerhi varsa aranır, bulunamazsa raporda söylenir.
- İmâm'ın eserleri: el-Fıkhu'l-ebsat (Şâmile 6387), el-Fıkhu'l-ekber (Şâmile 6388); el-Âlim ve'l-müteallim, er-Risâle ve el-Vasıyye'nin baskıları aranır.
- Mâtürîdî kaynaklar: İmam Mâtürîdî, Kitâbü't-Tevhîd (Şâmile 6365) ve Te'vîlât; Ebü'l-Muîn en-Nesefî, Tebsıratü'l-edille, et-Temhîd, Bahru'l-kelâm; Nûreddîn es-Sâbûnî, el-Bidâye; Gaznevî, Usûlü'd-dîn (Şâmile 6371); İbnü'l-Hümâm, el-Müsâyere; Aliyyü'l-Kārî, Minahu'r-ravzi'l-ezher.
- Eş‘arî görüşü kendi kitabından: Teftâzânî, Şerhu'l-Makāsıd; Seyyid Şerîf, Şerhu'l-Mevâkıf; Gazzâlî, el-İktisâd (Şâmile 9217).
- Fırkalar için: Şehristânî, el-Milel ve'n-nihal (Şâmile 11812); Bağdâdî, el-Fark beyne'l-fırak (Şâmile 6520).
- Müellifin hayatı: Muhibbî, Hulâsatü'l-eser (Şâmile 6678). Vefat yılında kaynaklar ayrılıyor (1097, 1098); ihtilaf mukaddimede söylenir.
- Müellifin adını verip naklettiği söz, o kitaba ulaşılabiliyorsa yerinden doğrulanır; nakil farklıysa derse yazılır.
- OCR metinden dipnot verilecekse sayfanın görüntüsüne bakılır. Ulaşılamayan kaynağa atıf yapılmaz, raporda söylenir.
- Farklar kaynak/isarat-notlar.txt'ye, mânayı değiştiren fark derse yazılır.

KESİN KURALLAR
- Kitabın TAMAMI ilk ünitenin genişliğinde yazılır. Hiçbir yer kısaltılmaz, atlanmaz. Boy sorulmaz.
- Komuta aynen uy, kafana göre bir şey yapma. Bildirim ve zamanlanmış görev kurma, alt çalışan açma. Sohbet özetlenirse aynı komutla sürdür.
- Açıp okumadığın sayfadan veya hafızadan yazma. Her izahın cilt ve sayfası olur. Âyet ve hadis depodan doğrulanır. Müellifin getirdiği her hadisin yeri gösterilir; sıhhat hükmü yalnız sahibiyle ve sayfasıyla yazılır. Yeri bulunmayan hadiste bulunmadığı söylenir.
- Her meselede: meselenin ne olduğu, terimin lugat ve ıstılah mânâsı, İmâm'ın sözü, aklî ve naklî delil, muhalifin görüşü ve şüphesi, müellifin cevabı. Metinde ve kaynakta olmayan başlık doldurulmaz.
- Kelâm delili adım adım çözülür: mukaddimeleri, neticesi, itirazı ve cevabı ayrı ayrı gösterilir. Gerekiyorsa tablo veya şema konur.
- Her görüş sahibinin adıyla yazılır. Mâtürîdî, Eş‘arî, Mu‘tezile, Cebriyye, Kerrâmiyye, Müşebbihe, Hâricî ve Mürcie görüşleri birbirine karıştırılmaz. Müellifin bir fırkaya nisbet ettiği görüş, o fırkanın kitabıyla veya makālât kitabıyla karşılaştırılır.
- Müellifin muhalif hakkındaki sert sözü tercümede aynen verilir; izahta sakin dil kullanılır, bizden tekfir ve tercih yapılmaz.
- Müteşâbih sıfatlar, rü'yet, kelâm, irade, kesb ve tekvîn bahislerinde ifade kaynaktaki kayıtlarla yazılır; teşbihe veya inkâra kapı açan gevşek cümle kurulmaz.
- Arapçadaki her kayıt, istisna ve "veya" tercümede bulunur. Müellifin kısa ve kapalı cümlesinde zamirin nereye gittiği izahta söylenir. İzah tercümeyi tekrar etmez.
- Dil: Türkçe düşünülmüş, kısa ve açık cümle. Terim kitap boyunca tek karşılıkla verilir, ilk geçtiği yerde açıklanır. "Sen" hitabı, hikâye, süslü söz, Latin harfli okunuş yok. Kelime listesi yerine yalnız kelâm ıstılahları konur ve ünitenin en sonunda durur.
- Metin öbeği 60 kelimeyi geçmez; her Arapça parça tercümesiyle aynı sayfada durur.
- Her ünite sonunda özet, en az 5 mesele, en az 6 soru.
- Her bahiste hata 0, fark 0; PDF ve telefon görüntüsüne bakılır.
- Yalnız kendi dalında çalış, başka kitabın dosyasına dokunma. Ara kayıt mesajı "[CF-Pages-Skip] " ile başlar. Her kayıtta DEVAM-ISARAT.md güncellenir ve dala gönderilir.

KİTAP BİTİNCE (atlanmaz)
1. Birinci okuma: Arapça ile tercüme cümle cümle karşılaştırılır; iki rengin sınırı da kontrol edilir.
2. İkinci okuma: kitap baştan sona yalnız Türkçe okunur, takılan cümle düzeltilir. Okunmayana "okundu" deme.
3. Bütün PDF sayfalarına ve ünitelerin telefon görüntüsüne bakılır, bozuk olan düzeltilir. PDF dosyası 25 MB'ı geçmez; geçerse bölünür.
4. Mukaddime yazılır (el-Mihrâb'ın ağzından: kitap ve asıl metni, müellif, İmâm'ın beş eseri ve bunların ona nisbeti hakkında söylenenler, kitabın Mâtürîdî kelâmındaki yeri, medrese ve sınıf, rumuzlar). Hangi medresede okunduğu kaynakta bulunmazsa uydurulmaz, bulunmadığı söylenir. Kitap sitede yoksa yeni kayıt açılır. Sonra KELSIZ, RUMUZLU, PDF, dene.py, kontrol.py, README.
5. Son main'i al, sürüm numaralarını üstüne artır, main'e yayınla, onay sorma, canlı siteyi kontrol et. Aynı kayıt dala ve main'e birlikte gönderilmez; main ayrı kayıtla gönderilir. Yarım kitap yayınlanmaz.

RAPOR: ünite, dipnot, soru, PDF sayfası, ulaşılamayan kaynaklar, hocaya sorulacaklar. Hocaya sorulacakları önce kaynaklarda kendin ara, bulduğunu ekle; yalnız bulunamayanı bana yaz.

## Sonraki sözleri
- İlk ünite onaylandı: "Süper durmadan yaz"
- "Nüsha farklılıklarını kimin ne olduğunu mukaddimede belirt. Mukaddimeyi biraz uzun izahlı yaz ama en son."
- "Bitene kadar yazoyorsun durmak yok"
