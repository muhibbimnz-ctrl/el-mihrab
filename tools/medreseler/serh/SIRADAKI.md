el-Mihrâb uygulamamda (GitHub: muhibbimnz-ctrl/el-mihrab, dal: main) Dünya Medreseleri bölümü için DERS-İ NİZÂMÎ (Pakistan) BİRİNCİ SENE kitaplarını geniş şerhle yazacaksın. Örnek düzey: Nehcü'l-enâm, Nûbihar, Tahâviyye ve Sefînetü'n-necât şerhleri. Yenileri onlardan daha iyi olmalı.

KİTAPLAR (altısını birlikte, aynı anda yazdır; bir daha sormadan başla)
1. Mîzânü's-sarf (mizan) — Farsça sarf metni; Pakistan, Deobend ve Pondok'ta ortak
2. Münşaib (munsaib) — Mîzân'ın devamı, bâblar; Pakistan ve Deobend'de ortak
3. Nahv-i Mîr (nmir) — Seyyid Şerîf el-Cürcânî (ö. 816/1413), Farsça nahiv; üç medresede ortak
4. Şerhu Mieti âmil (serhmie) — yüz âmilin şerhi, Arapça; Pakistan, Deobend, Pondok ve Karadeniz'in ikinci basamağında ortak
5. Cemâlü'l-Kur'ân (cemal) — Eşref Ali et-Tânevî (ö. 1362/1943), Urduca tecvid
6. Safvetü'l-mesâdir (safve) — masdar ve kelime ezberi; Pakistan ve Nedve'de ortak

ALTISI BİTER VE LİMİT KALIRSA (önce müellifini, vefat yılını ve telifini doğrula)
- İlmü'n-nahv (ilmnahv), İrşâdü's-sarf (irsad), Teysîrü'l-ebvâb (teysireb), Teshîlü'n-nahv (tesnahv), en-Nahvü'l-yesîr (nyesir), Câmiu'l-kelim (kelim).
- Bir kaynağa göre İlmü'n-nahv ile Safvetü'l-mesâdir'in müellifi Müştâk Ahmed Charthâvalî'dir (ö. 1372/1952); ikinci bir kaynaktan teyit et. Yeni ilâveli baskılarda eklenen kısımlar başkasınındır, onları alma.
- Vefatının üzerinden yetmiş yıl geçmemiş veya vefatı bulunamayan müellifin metnini koyma; adını bana bildir, medreseler-veri.js'te TELIF'e ekle.

YAZILMAYACAKLAR
- Telifi süren: el-Minhâc fi'l-kavâid ve'l-i'râb (minhac), et-Tarîkatü'l-asriyye (asriyye).
- Çalışma kitabı veya geniş şerhi uygulamada hazır olan hiçbir kitap yeniden yazılmaz: emsile, bina, maksud, izzi, avamil, birgivi, izhar, zuruf, kavaid, ajurrumiyye, katr, kafiye ve SERH listesindekiler (nubihar, nehc, tuhfe, cezeriyye, sefine, beykuni, tahavi ve sonradan eklenenler). Başlamadan önce depodaki son SERH listesine bak; başka sohbette yazılan varsa onu da atla.

ÖNCE OKU
- README.md "Dünya Medreseleri" bölümü, tools/medreseler/serh/KOMUT.md (kuralların hepsi orada), tools/medreseler/serh.py, cekim.py, pdf_serh.py, dene.py.
- Üslup örneği: tools/medreseler/serh/ içindeki nehc2.txt, nubihar2.txt, tahavi2.txt, sefine1.txt.

METNE ULAŞ
- Asıl metni bul: uygulamadaki taranmış PDF'ler (kitap-pdf.json: mds:mizan, mds:munsaib, mds:nmir, mds:serhmie, mds:cemal), Internet Archive, Şâmile, OpenITI, rekhta, üniversite tezleri. Kabuktan archive.org kapalıysa bulut tarayıcıyla aç; OCR bozuksa sayfa resmini büyütüp oku.
- Mîzânü's-sarf'ın 1905 baskısı: archive.org kimliği in.ernet.dli.2015.433705. Şerhu Mieti âmil: Sharah_miata_aamil ve 20230215.
- Eski eserin asıl metni serbesttir. Yeni baskının tahkikini, dipnotunu, önsözünü, hâşiyesini ve tercümesini alma.
- Taranmış metni en az iki kere, mümkünse ikinci nüshayla karşılaştır. Okunamayan yeri uydurma, işaretle. Hiçbir cümle atlanmasın.
- Kaynak metni tools/medreseler/kaynak/<kitap>.txt olarak sakla; serh.py --fark bununla karşılaştırsın.

MUTEBER ŞERHLERE DAYAN
- Açıklamayı kafana göre yazma; önce klasik şerhi oku, üzerine kur. Aşağıdaki adları da kaynağından doğrula, daha iyisini bulursan onu kullan:
  • Mîzân ve Münşaib: Hindistan'da basılmış eski Farsça ve Arapça hâşiyeleri; kaideler için Şerhu'ş-Şâfiye (Radî, Şâmile'de), Merâhu'l-ervâh ve Dikunkuz şerhi (uygulamada merah), Teftâzânî'nin İzzî şerhi (uygulamada serhizzi)
  • Nahv-i Mîr: eski hâşiyeleri; kaideler için Molla Câmî'nin el-Fevâidü'z-Ziyâiyye'si (uygulamada cami), Radî'nin Kâfiye şerhi, İbn Akīl (uygulamada akil)
  • Şerhu Mieti âmil: metin zaten şerhtir; Abdülkāhir el-Cürcânî'nin Avâmil'i (uygulamada) ve onun eski şerhleri. Şârihi ihtilaflıdır: piyasada Abdülkāhir'e nisbet edilir, ihtilafı kaynağıyla anlat
  • Cemâlü'l-Kur'ân: Cezeriyye şerhleri; Ali el-Kārî'nin el-Minehu'l-fikriyye'si, Zekeriyyâ el-Ensârî'nin şerhi, İbnü'l-Cezerî'nin en-Neşr'i
  • Safvetü'l-mesâdir: Lisânü'l-Arab, el-Misbâhu'l-münîr, el-Müfredât, Tâcü'l-arûs
- Müellifi asırlar önce vefat etmiş şerhlerden önemli yerleri Arapçasından veya Farsçasından güzel, akıcı Türkçeye çevir; kelime kelime değil, mânâyı ver.
- Alınan yerin sonuna kaynağı yaz: "(Radî)" gibi. Yalnız gözünle okuduğun yere atıf koy. Kendi izahını âlimin sözü gibi gösterme. İhtilafı görüş sahiplerine vererek yaz.
- Yeni şerhleri (Urduca yeni şerhler dahil), hazır Türkçe tercümeleri ve ders notlarını kopyalama.
- Ulaşamadığın şerhi ulaşmış gibi yazma; kitabın girişinde ve bana vereceğin özette dürüstçe söyle.

NASIL YAZILACAK
- Hiç bilmeyen hocasız açtığında anlasın, bilen de istifade etsin.
- Her öbekte: harekeli asıl metin (Farsça ve Urduca kitapta aslı), Türkçe tercüme, zor kelimeler, klasik şerhten tercüme veya özet, sade izah, gündelik misal, kaide ve istisna, sık yapılan hata, âyet misali ve tablo.
- HİÇBİR YERDE LATİN HARFLİ OKUNUŞ YOK (Arapça, Farsça, Urduca, Kürtçe fark etmez).
- Her ünitenin sonunda özet, 4-6 temrin, 5-8 soru; her sorunun tek doğru cevabı olsun.
- Kısa kesme, ama sayfa doldurmak için tekrar da etme. Sade, sıcak, düzgün Türkçe.
- En az şerh hacmi: Mîzân 12.000, Münşaib 9.000, Nahv-i Mîr 16.000, Şerhu Mieti âmil 16.000, Cemâlü'l-Kur'ân 12.000, Safvetü'l-mesâdir 9.000 kelime.

KİTABA GÖRE DİKKAT
- Mîzân ve Münşaib: Emsile, Bina ve Maksûd'daki dersleri tekrar etme; onlara bağlantı ver, bu kitapların farkını ve sırasını göster. Hint usulü sîga sayısı ve adları bizimkinden farklıysa tabloyla karşılaştır. Çekimleri `ck:` ile program üretsin; elle çekim yazma, cekim.py denet çıktısına tek tek bak.
- Nahv-i Mîr: Farsça cümleyi ve terimi doğru çevir; her kaideye âyetten misal ve i'râbını ver. Avâmil ve Âcurrûmiyye ile terim farklarını tabloyla göster.
- Şerhu Mieti âmil: yüz âmilin her biri için âmil, ma'mûl, ameli, misali ve tam i'râbı. Sayıyı ve tasnifi (lafzî-mânevî, semâî-kıyâsî) metinden doğrula. Âyet ve şiir şahitlerini ayrı ayrı kontrol et.
- Cemâlü'l-Kur'ân: Âsım kıraati Hafs rivayeti esas; mahreç, sıfat, vakıf. Tuhfe ve Cezeriyye ile ayrıldığı yerleri söyle. Medd miktarı gibi vecihleri kaynağıyla ver.
- Safvetü'l-mesâdir: her masdarın bâbı, mâzî-muzâri'i, mânâsı ve âyeti; bâb ve mânâ lügatten doğrulansın. Kelime kartına uygunsuz kelime koyma.

DOĞRULUK: BİZE KİMSE GÜLMESİN
- Âyetler mushaftan, hadisler uygulamadaki hadis kitaplarından otomatik doğrulansın. Kaide, hüküm, kişi ve kitap nisbeti ezberden yazılmasın.
- 1. kontrol: yazan kendi kitabını baştan sona okur. 2. kontrol: kitabı yazmamış ayrı bir çalışan hoca gözüyle satır satır okur, her yanlışı kaynağıyla kaynak/<kitap>-denetim-N.txt'e yazar; düzeltilen yere yeniden bakılır.
- Sen de her kitaptan rastgele beş ünite oku. Zayıf olanı yeniden yazdır. Satır satır okunmamış kitaba "bitti" deme.

TELEFON, TABLET VE BİLGİSAYAR
- Sayfanın üç cihaza uyumu yapıldı; tasarımı değiştirme. Yeni kitapları tools/medreseler/dene.py ile şu boyutların hepsinde, gündüz ve gece görünümünde dene ve ekran görüntüsüne bak: 390×844, 820×1180, 1180×820, 1440×900. Oku, Kelime, Alıştır, Ezber, Sına, bitirme denemesi, plan ve kitap sayfalarında yatay taşma, üst üste binme, küçük yazı kalmasın. Geniş i'râb ve çekim tabloları kendi içinde kaysın. Farsça ve Urduca harfler (پ چ ژ گ ک ی ٹ ڈ ڑ ں ے) her ekranda doğru çıksın.

ÇALIŞMA DÜZENİ
- Altı kitabı alt çalışanlara (subagent) paylaştır, aynı anda yazsınlar; uzun kitabı ikiye böl. Herkes yalnız kendi dosyasını değiştirsin.
- Başka oturumlar da bu depoda çalışıyor olabilir; göndermeden önce son hâli çek, kimsenin işini ezme.
- Her biten bölüm hemen dosyaya yazılsın. Limit yaklaşırsa bitenleri kaydet, kalanları söyle; yarım kitabı bitmiş gibi gösterme.

UYGULAMAYA EKLEME
- serh ve metin dosyalarını, altı PDF'i üret. medreseler-veri.js içinde SERH, OKU, KEL ve gereken K, ACIK, DIS, ROTA kayıtlarını; medrese.js içindeki CALISMALAR raflarını güncelle. ?v= numaralarını ve sw.js sürümünü yükselt, README'ye not düş.
- Kitaplar uygulama paketine girmesin, siteden gelsin; isteyen indirsin.
- Bütün üniteleri, bitirme denemesini, PDF'i, uygulamaya indirmeyi ve internetsiz açılışı dene.

BİTİNCE
1. Kısa özet ver: kitap başına ünite, şerh kelimesi, âyet ve soru sayısı; kullanılan klasik şerhler; ikinci kontrolde kaç yanlış bulunup düzeltildiği; bir hocaya sorulması gereken yerler. Yayın için benden onay iste.
2. SIRADAKİ KOMUTU YAZ: bir sonraki medresenin ilk senesi için, yeni sohbete yapıştıracağım, bu komut kadar kapsamlı bir komut hazırla. Bu komuttaki bütün bölümler onda da bulunsun. Kitap listesini medreseler-veri.js'ten al; şerhi yazılmış (SERH) ve çalışma kitabı hazır olanları çıkar, telifi sürenleri ayrı listele, her kitap için klasik şerhlerini adlarıyla ve özel dikkat notunu yaz. Komutun sonuna bu "sıradaki komutu yaz" maddesini de koy ki zincir devam etsin.
   Medrese sırası: Deobend, Pondok, Pesantren, Ezher, Mahzara, Karaviyyîn, Nedve, Kum ve Necef. Hepsinin ilk senesi bitince Doğu ve Karadeniz'in ikinci basamağına geç.
