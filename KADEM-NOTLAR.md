# Kadem — Devam Notları

Diyanet personeli için sınav hazırlık bölümü. Her çalışma oturumunun sonunda bu dosya güncellenir.
Yeni bir sohbete başlarken: "el-mihrab deposundaki KADEM-NOTLAR.md dosyasını oku, kaldığımız yerden devam edelim" demen yeterli.

## Yapı
- Sayfa: `kadem.html` (ana sayfadaki "Kadem" kutucuğu buraya açılır)
- Sınav listesi: `data/kadem/sinavlar.json`
- Her sınavın içeriği: `data/kadem/<id>.json` — id'ler `sinavlar.json` içinde (dhbt, aday, mbsts, kbys, kurumici, ihtisas, vaizlik, ilcemuftu, muftuyrd, egitimgorevlisi, gys, murakip, diyk, diu, mufettis, yurtdisi, musavir, mevzuat, arapca)
- `sinavlar.json`'da her sınavın `grup`, `yapi` (resmî biçim/konu maddeleri) ve `kaynak` (resmî duyuru linki) alanları var; sınav sayfasında "Sınav hakkında" olarak görünür
- Çevrimdışı: `sw.js` içinde kabuğa eklendi; `data/kadem/` önce ağdan, yoksa telefondaki kopyadan gelir

### `data/kadem/<id>.json` biçimi (3. oturumda genişletildi)
```json
{"deneme":{"soru":60,"dakika":90,"yanlisGoturur":false},
 "harita":{"kaynak":"…","dersler":[{"ad":"Hadis","soru":7,"uniteler":[{"ad":"…","oncelik":3,"konu":"hadis-1"}]}]},
 "konular":[{"ref":"hadis-1"}]}
```
- Konular ortak dosyalarda durur: `data/kadem/konu/<konu>.json`. Bir sınav onları `{"ref":"…"}` ile çağırır; aynı konu MBSTS, DHBT, kariyer sınavlarında tekrar yazılmadan kullanılır.
- Konu dosyası:
```json
{"id":"hadis-1","ad":"…","ders":"Hadis","sinavlar":["mbsts","dhbt"],
 "anlatim":["paragraf",{"b":"Ara başlık"},{"not":"…"},{"ayet":"meal","kay":"Nahl, 16/44"},{"hadis":"metin","kay":"Buhârî, İlim, 39"},
            {"tablo":[["başlık","başlık"],["hücre","hücre"]]},{"kontrol":"Hoca kontrolü bekleyen bilgi"}],
 "ozet":["madde"],"kartlar":[{"o":"ön yüz","a":"arka yüz"}],
 "sorular":[{"id":"h1-01","z":1,"s":"kök","c":["A","B","C","D","E"],"d":2,"a":"genel açıklama","ac":["A neden…","B neden…","…"],"kay":"kaynak"}]}
```
- Sabit tam denemeler (5. oturum): `data/kadem/deneme/<sınav>-<n>.json` → `{"id":"mbsts-1","ad":"1. Deneme","aciklama":"…","sorular":[{"id":"md1-01","ders":"Tefsir",…}]}`. Sorular konu testlerinde yoktur; her sorunun `ders` alanı haritadaki ders adıyla aynı olmalı. `kontrol.py` dosya adının önekine (`mbsts-`) bakarak sınavın `denemeler` listesini kendisi kurar ve dağılım haritadan farklıysa uyarır.
- Konu dosyasındaki `sinavlar` listesi, konunun hangi sınavlarda görüneceğini belirler; `kontrol.py` her sınav dosyasının `konular` listesini buna göre yeniden kurar (elle düzenlemeye gerek yok).
- Anlatımda yeni öğe: `{"madde":"metin","kay":"633 sayılı Kanun, md. 1"}` (mevzuat maddesi kutusu).
- `d` doğru şık (0 = A), `z` zorluk (1 kolay, 2 orta, 3 zor), `ac` her şıkkın neden doğru/yanlış olduğu, `id` kalıcı soru anahtarı (yanlış defteri buna bağlı; değiştirme).
- Konunun `ders` adı haritadaki ders adıyla birebir aynı olmalı (deneme, soruları ders ağırlığına göre bu adla seçer). Kesme işareti olarak ’ kullanılıyor: “Kur’an Bilgisi”.
- Dosyası olmayan sınav "Hazırlanıyor" olarak görünür.

### Sayfanın yaptıkları
- Görünüm (5. oturumda yenilendi): kâğıt rengi zemin, serif başlıklar, ince çizgiler, künye tablosu, optik form gibi yuvarlak şıklar; her sınavın kendi rengi yalnız vurgu rengi olarak kullanılıyor. Karanlık tema var.
- Sınav sayfası: künye (kimler girer, biçim, puanlama, hazır içerik, ilerleme), Denemeler, bugünkü tekrar, yanlış defteri, çalışma programı, konu haritası, derslere göre konular
- Denemeler sayfası: sabit tam denemeler (son sonuçla), her seferinde yeni karma deneme (konu havuzundan resmî ağırlıkla), ders denemeleri (tek dersten 20 soru, süreli), deneme geçmişi. Aynı anda tek yarım deneme tutulur; yenisine başlarken sorulur.
- Çalışma programı (`pl.<sınav>`): 4/6/8/12 hafta seçilir; konular dersler iç içe geçecek şekilde günlere dağılır, haftada 5 konu günü + 1 deneme günü (sırayla sabit denemeler, sonra karma) + 1 dinlenme; sık çıkan (★★★) konular sonda tekrar edilir; bugünkü gün işaretlenir, testi çözülen konu üstü çizili görünür.
- Konu: sekmeler Anlatım · Özet · Kartlar · Test. Ayet/hadis kutuları kaynağıyla, tablolar, ⚑ "Kontrol bekliyor" kutuları
- Konu testi kolaydan zora sıralı; her cevaptan sonra doğru cevap, seçilen şıkkın neden yanlış olduğu, bütün şıkların açıklaması ve kaynak
- Deneme (ÖSYM biçimi): süre sayacı, soru haritası, işaretleme, cevap değiştirme/silme, süre dolunca otomatik bitiş, sayfa kapansa da kaldığı yerden devam. Sorular haritadaki ders ağırlıklarıyla seçilir; hazır ders azsa deneme kısalır, süre orantılı (1,5 dk/soru)
- Sonuç: doğru/yanlış/boş, ham puan veya net (yanlisGoturur), aynı denemenin önceki sonucu, ders ders başarı çubukları, zayıf derslere öneri, soruları açıklamalı inceleme; geçmişteki her deneme `&t=sonuc&r=<zaman>` ile açılır (son 30 deneme saklanır)
- Yanlış defteri + aralıklı tekrar: yanlış soru 1-3-7-15-30 gün arayla sorulur; beşinde de doğruysa defterden düşer, yanlışsa baştan başlar
- Telefonda saklananlar (`localStorage` "kadem.v1"): `p.<sınav>.<konu>` yüzde, `d.<sınav>` defter, `dn.<sınav>` deneme geçmişi, `a.<sınav>` yarım deneme. Eski `y.<sınav>` listesi otomatik taşınır

## Oturum günlüğü

### 1. oturum — 24 Kasım 2026
- Bölümün adı "Kadem" olarak seçildi.
- İskelet kuruldu: kutucuk, `kadem.html`, sınav listesi, test motoru. Henüz konu ve soru yok.
- Sınavlar: DİB-MBSTS (60 soru · 90 dk · ÖSYM), DHBT, Müftü Yardımcılığı, Din İşleri Uzmanlığı, Görevde Yükselme, Mevzuat.

### 2. oturum — 24 Kasım 2026
- Diyanet'teki sınavlar resmî kaynaklardan (ÖSYM, Diyanet İK, Dış İlişkiler, Diyanet Akademisi, mevzuat.gov.tr) tarandı.
- 19 sınav/ders, 7 grupta listelendi: Giriş (DHBT, aday din görevlisi sözlüsü) · Kariyer (MBSTS, kariyer basamakları, kurum içi unvan geçişi) · İhtisas ve vaizlik (yüksek ihtisas kursiyer seçimi, vaizliğe giriş) · Müftülük ve yönetim (ilçe müftülüğü, il müftü yardımcılığı, eğitim görevliliği, görevde yükselme, murakıplık) · Merkez (DİYK uzman yrd., Diyanet işleri uzman yrd., müfettiş yrd.) · Yurt dışı (uzun süreli din görevlisi, müşavirlik/ataşelik) · Ortak (mevzuat, Arapça).
- Her sınava resmî biçim, konu/puan dağılımı ve kaynak linki eklendi.
- İl müftülüğü sınavla değil, atama ile gelinen bir görev; ayrı sınavı yok.
- Bilgiler Kasım 2026 itibarıyla; her içerik yazımından önce o sınavın en güncel duyurusu yeniden kontrol edilmeli.



### 3. oturum — 24 Kasım 2026 (MBSTS başlangıcı)
- **Resmî kapsam doğrulandı.** ÖSYM DİB-MBSTS kılavuzu (2024): 60 soru, 90 dk, beş seçenekli; yanlış doğruyu götürmez, ham puan = doğru sayısı, standart puan 20-100. Dağılım: Fıkıh ve İlmihal 20 · Kur’an Bilgisi 7 · Tefsir 7 · Akaid ve Kelam 7 · Hadis 7 · Siyer ve İslam Tarihi 7 · Mezhepler Tarihi 3 · Dinler Tarihi 2. 29 Mart 2026 sınavı (kullanıcının "2026 MBTS.pdf" dosyası) bu dağılımla birebir uyuşuyor: 1-7 Kur’an, 8-14 Tefsir, 15-21 Kelam, 22-41 Fıkıh, 42-48 Hadis, 49-55 Siyer-İT, 56-58 Mezhepler, 59-60 Dinler.
- **MBSTS’de mevzuat yok.** Mevzuat; kariyer basamakları, ilçe müftülüğü, müftü yardımcılığı gibi sınavlar için ayrıca hazırlanacak.
- **MBSTS ≠ DHBT.** DHBT: KPSS’nin parçası, 40 soru/60 dk (DHBT-1 20 ortak: inanç, ibadet, Kur’an bilgisi, siyer, ahlak; DHBT-2 20, öğrenim düzeyine göre: tefsir, fıkıh, hadis, kelam, İT, dinler-mezhepler, hitabet). ÖSYM DHBT için ders başına soru sayısı yayımlamıyor. KPSS’de 4 yanlış 1 doğruyu götürür. Alanlar büyük ölçüde ortak olduğu için konular `data/kadem/konu/` altında ortak yazılıyor; DHBT’ye özgü üniteler (İslam ahlakı, din hizmetleri/hitabet) ayrıca eklenecek.
- Konu haritası (37 ünite, 8 ders) `data/kadem/mbsts.json` → `harita` içinde; uygulamada "Konu haritası" sayfası. **Kullanıcı onayı bekliyor.**
- Örnek ünite: **Hadis** (3 konu, 59 soru, 61 kart, özetler, ayet/hadis kaynakları). Konu seçimi 2017-2020 ve 2026 sınavlarındaki ~35 hadis sorusunun dökümüne göre yapıldı: eser türleri (müsned, sünen, câmi’, müstahrec, müstedrek, zevâid, etrâf) ~7; zayıf hadis türleri ~6; hadis tarihi (yazım, tedvin, rihle, Zührî/Goldziher) ~6; râvi/cerh-ta’dil ~5; râvi sayısı ~3; sahih-hasen-merfû/mevkûf/muhtelif ~3; tahammül yolları ~2; sünnetin konumu ~3.
- kadem.html yeniden yazıldı (yukarıdaki "Sayfanın yaptıkları"). Chrome ile uçtan uca denendi: konu, özet, kart, test, defter, tekrar, deneme (yenileme sonrası devam), sonuç, inceleme.
- `sw.js` sürümü artırılmadı (main ile çakışmasın diye); kadem.html önbellekten açılıp arkada yenilendiği için ikinci açılışta güncellenir. main’e birleştirirken sürüm artırılabilir.

### Hoca kontrolü bekleyenler (Hadis ünitesi)
- hadis-1: muksirûn rivayet sayıları (anlatımda ⚑ ile işaretli).
- hadis-2: maklûb örneğinin Müslim’deki yeri (⚑).
- hadis-3: Hz. Ebû Bekir’in 500 hadisi yaktığı rivayeti — anlatıma alınıp alınmayacağı (⚑, soruda kullanılmadı).
- Bütün hadis numaraları bab numarasıyla verildi (ör. Buhârî, İlim, 39). Bab/numara sistemi baskıya göre değişebileceği için kaynak satırlarının genel kontrolü iyi olur.
- Ayet mealleri kendi cümlelerimizle, Diyanet mealine yakın yazıldı.

## Kitap envanteri (kullanıcının "mbstttt" klasörü, 25 PDF)
Tür: KA = konu anlatımı, SB = soru bankası, D = deneme, ÇS = çıkmış soru, N = not/özet. Kalite: ★ zayıf · ★★ orta · ★★★ iyi.

| Dosya | Tür | Kapsam | Kalite / not |
|---|---|---|---|
| Tüm Yıllar MBSTS.pdf (ve Tum-Yillar-MBSTS_… aynısı) | ÇS | 2017, 2018, 2019, 2020 MBSTS (taranmış, 50 sf) | ★★★ En değerli kaynak: konu ağırlığı ve soru tarzı. Cevap anahtarı var |
| 2026 MBTS .pdf | ÇS | 29 Mart 2026 MBSTS, 60 soru, her sayfada cevap (taranmış) | ★★★ Güncel dağılımın kanıtı |
| mtsb.pdf | KA+SB+D | Diyanet-Sen 2017 "Konu Anlatımlı MBSTS Soru Bankası", 572 sf, 7 alan + 3 deneme | ★★★ MBSTS’ye en uygun kitap; yer yer tanım hataları var (ör. meşhur hadis "en az iki râvi" diye yanlış) |
| MBSTS TEFSİR TARİHİ ve USULÜ – Salih Köklü (22 sf) | ÇS/SB | Tefsir; çıkmış MBSTS sorularından derleme | ★★★ |
| MBSTS İSLAM TARİHİ – Salih Köklü (15 sf) | ÇS/SB | Siyer-İT | ★★★ |
| MBSTS İSLAM MEZHEPLERİ TARİHİ – Salih Köklü (7 sf) | ÇS/SB | Mezhepler | ★★★ |
| MBSTS TECVİT – Salih Köklü (4 sf) | ÇS/SB | Tecvid | ★★★ |
| MBSTS & DHBT KİTABI (GENCO) (iki kopya, metinleri aynı) | KA (kodlamalı) | Tecvid, tefsir usulü, fıkıh (ibadet, aile), hadis usulü, akaid, kelam, siyer, mezhepler, dinler; 217 sf | ★★ Kodlamalı özet; kaynak gösterilmemiş |
| mbsts özet bilgiler şabettin Akyol.pdf | N (el yazısı, taranmış) | Tefsir, akaid… özet şemalar | ★★ OCR zor; yalnız kontrol amaçlı |
| mbsts- dhbt özel notlar.pdf | N (soru-cevap) | Siyer ağırlıklı karışık bilgiler, 36 sf | ★★ |
| DHBT DKAB MBSTS notlar.pdf (Çoban) | N (madde madde) | Akaid, kelam, karışık | ★ Hatalı maddeler var (ör. "Reca" ↔ ric’at); doğrulamadan kullanılmamalı |
| DHBT 1-2 KONU ANLATIMLI ÇÖZÜMLÜ SORU BANKASI (İhtiyaç, 2014) | KA+SB | DHBT bütün alanlar, 680 sf | ★★ Eski (dört seçenekli dönemden kalma kısımlar var) |
| DHBT 1-2 TÜM KONULAR SORU BANKASI(1) / DHbt-Soru-Bankasi (aynı dosya) | N (soru-cevap) | DHBT bütün alanlar, 149 sf | ★ Klasik soru-cevap; ÖSYM tarzı değil |
| rauf şara dhbt 1 soru bankası 2025 (347 sf, taranmış) | SB (çözümlü) | DHBT-1: ibadet, inanç, Kur’an, siyer, ahlak | ★★★ Güncel, çözümlü, ÖSYM tarzı |
| rauf şara dhbt 2 soru 2025 (348 sf, taranmış) | SB (çözümlü) | DHBT-2: tefsir, hadis, fıkıh, kelam, İT… | ★★★ |
| Rauf şara soru bankası .pdf (392 sf, taranmış) | SB (çözümlü) | Kur’an ilimleri ağırlıklı | ★★ |
| muhkem dhbt 2 önlisans-lisans soru bankası 2020 (ZOR DENEMELER… dosyası bunun aynısı) | SB | DHBT-2 lisans/önlisans | ★★ |
| muhkem dhbt 2 ortaöğretim soru bankası 2020 | SB | DHBT-2 ortaöğretim | ★★ |
| DHBT ÇÖZÜMLÜ 5 DENEME (Yönerge, taranmış) | D | DHBT-1/2, 5 deneme | ★★ |
| Mûtenâ Akademi DHBT 2. Deneme / Özel DHBT Deneme (Harun Sancı) | D | DHBT 1-2 | ★★ |

Kullanım ilkesi: kitaplardan yalnızca bilgi alınır; metin ve sorular kendi cümlelerimizle yazılır. Çıkmış sorular konu ağırlığını ve soru tarzını belirlemek için kullanılır, aynen kopyalanmaz. Taranmış kitaplar Tesseract (tur) ile okunuyor.

### 4. oturum — 24 Kasım 2026 (MBSTS içeriği tamamlandı)
- Kullanıcı onay beklenmeden bütün MBSTS’nin hazırlanmasını istedi. Hadis ünitesindeki üç ⚑ kontrol notu araştırılıp kapatıldı (muksirûn sayıları not olarak kaldı; maklûb rivayeti Müslim, Zekât, 91 / no. 1031 olarak doğrulandı; Hz. Ebû Bekir’in 500 hadis rivayeti zayıf olarak işaretlendi). Şu anda içerikte açık ⚑ yok.
- MBSTS’nin 8 dersi de hazır: **23 konu, 297 soru**, her konuda anlatım (tablolar, ayet/hadis kutuları), özet, tekrar kartları ve kolaydan zora açıklamalı test.
- 60 soruluk, 90 dakikalık tam deneme artık resmî dağılımla (7-7-7-20-7-7-3-2) kendiliğinden oluşuyor; Chrome’da baştan sona denendi.
- Doğru şıkların A–E arasında dengeli dağılması için `dengele.py` mantığı kullanıldı (sıralı şıklı sorulara dokunulmaz).

### 5. oturum — 24-25 Kasım 2026 (görünüm, denemeler, DHBT, mevzuat)
- **Görünüm yenilendi** (kullanıcı “şablon hoş durmadı, yapay zekâ yapmış gibi durmasın” dedi): renkli yuvarlak kartlar yerine kâğıt zemin, serif başlıklar, ince çizgili tablolar, optik form şıkları; üst çubuk sade.
- **Deneme sistemi genişletildi:** sabit tam denemeler, karma deneme, ders denemeleri, deneme geçmişi, sonuç karşılaştırma; çalışma programı sayfası eklendi.
- **MBSTS derinleştirildi:** Fıkıh 125 → 202, Mezhepler 8 → 22 (mezhep-2), Dinler 8 → 22 (dinler-2), diğer derslere 3-5’er soru; **5 tam deneme (300 soru)** yazıldı.
- **DHBT:** `dhbt.json` açıldı (40 soru, 60 dk, 4 yanlış 1 doğru). ÖSYM ders başına sayı vermediği için ağırlıklar kullanıcının klasöründeki yayınevi denemelerinden (Yönerge 5 Deneme – OCR, Mûtenâ Akademi 1. ve 2. deneme) soru sırası sayılarak çıkarıldı: DHBT-1 ≈ inanç 3, ibadet 5, Kur’an-tecvid 6, siyer 4, ahlak 2; DHBT-2 ≈ tefsir 3, fıkıh-usul 4, hadis 3, kelam 3, İslam tarihi 2, mezhepler 1, dinler 2, din hizmetleri-hitabet 1-2. Harita lisans düzeyine göredir. Yeni konular: ahlak-1 (İslam Ahlakı), hitabet-1 (Din Hizmetleri ve Hitabet).
- **Mevzuat ünitesi:** mevzuat-1 (633 sayılı Kanun; 04.06.2025 konsolide metne göre: Başkan 5 yıl/2 dönem, en fazla 5 başkan yardımcısı, DİYK 16 üye/5 yıl, Mushaf Kurulu başkan+12, yurt dışı 3+1 yıl, 40 müşavir/40 Başkanlık müftüsü, md. 10/A, 25, 34, 35), mevzuat-2 (657 DMK: ilkeler, ödevler, haklar, yasaklar, adaylık, izinler, disiplin, görevden uzaklaştırma), mevzuat-3 (Kariyer Basamakları Yönetmeliği: basamaklar, 6/4/8 yıl şartları, sözlü puanlar 30-30-30-10 ve 70-20-10, başarı 70, itiraz 7/15 gün, duyuru 15/30 gün; yurt dışı seçimde son 3 yılın en yüksek MBSTS’si).
- Doğrulama: Chrome (headless) ile sabit deneme başlat-cevapla-bitir-incele, karma DHBT denemesi, çalışma programı, konu testi, karanlık tema denendi; konsol hatası yok.

### Hoca kontrolü bekleyenler (5. oturum)
- mevzuat-1: DİYK üyelerinin seçim usulü (12 üyenin Aday Tespit Kurulunun belirlediği adaylar arasından seçilmesi) — 633/5 ve 20’nin güncel metniyle bir kez daha karşılaştırılmalı.
- mevzuat-2: 657 md. 102 (iznin devri), md. 104 (mazeret izni ayrıntıları) — güncel metinle kontrol.
- mevzuat-3: yurt dışı mülakat puan kalemleri (yalnız ikisi doğrulandı: mevzuat 15, hizmet alanı bilgisi 15).
- Deneme 3, soru md3-35 (Hukûk-ı Âile Kararnâmesi – gaip kocanın durumu) ve md4-40 (Hanefî’de fetva sıralaması) — ifade ayrıntıları.

### 6. oturum — 25 Kasım 2026 (yayın, şifre, sade ana sayfa, 6-10. denemeler)
- **Yayın:** kadem dalı main’e alındı (sw v170). Bundan sonra her iş hem `kadem` hem `main`’e gönderiliyor.
- **ŞİFRE (önemli):** Kadem içeriği şifreli. `data/kadem/**/*.json` artık git’e girmez (.gitignore); yayına yalnız `*.enc` dosyaları gider. Şifre depoda YOK; kullanıcıda. Çalışmaya başlarken:
  `KADEM_SIFRE='…' python3 tools/kadem/sifre.py ac` → düz .json dosyaları oluşur; iş bitince sırayla dengele → kontrol → harita → `KADEM_SIFRE='…' python3 tools/kadem/sifre.py kapat` → commit.
  Biçim: AES-256-GCM, anahtar PBKDF2-SHA256 (250.000 tur, tuz `data/kadem/anahtar.json`). Tarayıcı şifreyi bir kez sorar, türetilen anahtarı cihazda `kadem.anahtar` olarak saklar. Şifre değişirse `anahtar.json` silinip yeni şifreyle `kapat` çalıştırılır; eski cihazlar otomatik olarak giriş ekranına döner.
  Not: Şifreden önceki commit’lerde içerik düz metin olarak git geçmişinde duruyor (depo herkese açık).
- **Sınav ana sayfası sadeleşti:** konu listesi yerine “Bugünün işi” kartı (programdan ya da sıradaki çalışılmamış konu), 4 karo (Denemeler, Tekrar, Yanlış defteri, Program), ders kartları (sınavdaki soru sayısı, konu/soru sayısı, ilerleme), zayıf konular (yanlış defterinden), çalışma araçları. Konular ders sayfasında (`&ds=<ders>`): ders denemesi, dersin özeti, dersin kartları. Yeni: **Son tekrar kitapçığı** (`&t=ozet[&ds=]`, bütün özetler, yazdırılabilir), **Karışık kartlar** (`&t=kartlar[&ds=]`). Sınav bilgisi katlanır kutuda.
- **MBSTS 6-10. denemeler (300 soru):** son yılların ÖSYM tarzında (uzun paragraf kökü, olay senaryosu, I-II-III öncüllü, eşleştirme, “bu parçada sözü edilen…”). Kullanıcının klasöründeki “2026 MBTS.pdf” (60 soruluk görüntü PDF) OCR ile yalnız tarz ve konu dağılımı için incelendi; ilk taslakta birebir benzeyen sorular çıkınca tamamı farklı örnek ve öncüllerle yeniden yazıldı. Kural aynı: çıkmış soru alınmaz, tarz alınır.
- Toplam: 32 konu, 521 konu sorusu + 600 deneme sorusu = **1121 soru**; MBSTS’de 10 tam deneme.

### 7. oturum — 25 Kasım 2026 (MBSTS’yi konu listesine göre yeniden kurma: Kur’an Bilgisi bitti)
- **Kullanıcının yeni hedefi:** MBSTS’den en az 80 alınabilecek, başka kaynak gerektirmeyen içerik. Her ders, kullanıcının verdiği konu listesine göre (aşağıda “Yeniden yapılanma planı”) **her konu ayrı dosya**, ders kitabı derinliğinde. Şimdilik yalnız MBSTS; DHBT bekliyor. Sıra: Kur’an Bilgisi → Tefsir → Kelam → Siyer-İT → Hadis → Mezhepler → Dinler → Fıkıh.
- **Her konu dosyasında olması gerekenler:** her alt başlık bir merak sorusu (`{"merak":…}`) ya da olayla açılır; bilgi sebep-sonuç içinde anlatılır, listeler tabloyla özetlenir; karıştırılan kavramlar karşılaştırma tablosuyla verilir; ayet/hadis kaynaklı; `{"sinav":…}` (“Sınavda nasıl sorulur?”, ÖSYM tuzakları) ve `{"akil":…}` (“Aklında kalsın”) kutuları; özet 10-20 madde; en az 12 kart; en az 12 soru (paragraf, senaryo, I-II-III, eşleştirme; her şıkka ayrı açıklama, şık açıklamalarında harf geçmez çünkü dengele şıkları karıştırır). Emin olunmayan bilgi `{"kontrol":…}`. Fıkıh Hanefî. Çıkmış soru birebir alınmaz.
- **Kur’an Bilgisi tamamlandı: 13 konu (kuran-1 … kuran-13), 196 soru, 196 kart.** Eski kuran-1 (vahiy-tarih-yapı) ve kuran-2 (tecvid) bölündü; eski 32 sorunun id’leri korunarak yeni konulara taşındı (k1-xx → kuran-1,3,4,5,6,7,8; k2-xx → kuran-11,12,13). 2026 sınavına neredeyse birebir benzeyen 6 soru (k1-04, k1-05, k1-06, k1-08, k2-04, k2-05) aynı id ile farklı örneklerle yeniden yazıldı. Yeni soru id’leri `kb<konu>-<n>`.
- Kaynak: mtsb.pdf Kur’an Bilgisi bölümü (sf. 9-50; metin katmanında “a/d” harfleri düşüyor ama okunuyor), GENCO, Köklü Tecvit (2018-2024 çıkmış tecvid soruları), 2026 MBTS ve Tüm Yıllar MBSTS (OCR). mtsb Kur’an bölümünde “Kur’an’ı anlama ve meal bilgisi” de var → kuran-5 (sure kimlikleri) ve kuran-6 (kısa surelerde kelime anlamları, sure içerikleri) içine alındı.
- **Görünüm:** Kadem ana sayfası sadeleşti: üstte iki büyük kart (MBSTS, DHBT; ilerleme çubuğu, “Kaldığın yer” – son açılan konu `son.<sınav>` ile hatırlanır), diğer 17 sınav katlanır “Diğer sınavlar” listesinde (yalnız ad + biçim; açılışta yüklenmez, ana sayfa hızlandı). Sınav sayfasında karolar ve kart ızgarası kaldırıldı: Bugünün işi → numaralı ders listesi (ilerleme çizgili) → tek satır araç bağlantıları (Denemeler, Tekrar, Yanlış defteri, Program, Özet kitapçığı, Kartlar, Konu haritası). Konu anlatımına yeni bloklar: `merak`, `sinav`, `akil`.
- **Windows’ta çalışma (bu oturumda bilgisayarda yapıldı):** Python 3.12 (`%LOCALAPPDATA%\Programs\Python\Python312\python.exe`, `pip install cryptography pymupdf`), Tesseract 5.4 (`C:\Program Files\Tesseract-OCR`, Türkçe model `%USERPROFILE%\tessdata\tur.traineddata` → `--tessdata-dir`). Araçları **`PYTHONUTF8=1`** ile çalıştır (yoksa Türkçe JSON cp1254 ile okunur). Araçlar artık JSON’u LF ile yazıyor ve `sifre.py` iv’yi `/` ayraçlı yolla hesaplıyor; böylece değişmeyen dosyaların .enc’i Windows’ta da değişmez.
- Tarayıcı denemesi (uygulama içi tarayıcı; Chrome eklentisi bağlı değildi): giriş, ana sayfa, MBSTS sayfası, Kur’an Bilgisi ders sayfası (13 konu), kuran-8 anlatımı (merak/sınav/aklında kalsın kutuları, tablolar), kuran-11 testi (yanlış cevap açıklaması, şık açıklamaları) — sorun yok.

### Yeniden yapılanma planı (mevcut dosya → yeni konular)
Kullanıcının konu listesindeki her satır ayrı dosya olacak. Bir ders yazılırken eski dosyaların soruları id’leri korunarak ilgili yeni konuya taşınır, eski dosya yeni numarayla üzerine yazılır.
| Ders | Hedef | Eski dosyalar → yeni konular |
|---|---|---|
| Kur’an Bilgisi | 13 | ✅ bitti |
| Tefsir | 9 | tefsir-1 (ulûm, usul) → tefsir-1…4; tefsir-2 (tarih, ekoller) → tefsir-5…8; tefsir-9 (seçme sure ve ayetler) yeni |
| Akaid ve Kelam | 12 | kelam-1 → kelam-1…10; kelam-2 (ekoller) → kelam-11; kelam-12 (felsefe, yeni ilm-i kelam, deizm-ateizm) yeni |
| Siyer ve İslam Tarihi | 16 | siyer-1 → siyer-1…7; siyer-2 → siyer-8…16 (Endülüs-Mısır, Türk-İslam, Haçlı-Moğol, Osmanlı kurumları, medeniyet büyük ölçüde yeni) |
| Hadis | 10 | hadis-1 → hadis-1, 2, 6; hadis-2 → hadis-3, 4, 5; hadis-3 → hadis-7, 8, 9; hadis-10 (yorum ilkeleri, seçme hadisler) yeni |
| Mezhepler Tarihi | 10 | mezhep-2 → mezhep-1, 2, 4, 6, 8; mezhep-1 → mezhep-3, 10; mezhep-5 (Mu’tezile), 7 (fıkhî mezhepler), 9 (Alevîlik-Bektaşîlik) yeni |
| Dinler Tarihi | 10 | dinler-2 → dinler-1, 2, 6, 10; dinler-1 → dinler-3, 4, 5, 7, 8, 9 |
| Fıkıh ve İlmihal | 22 | fikih-1 → 1; fikih-2 → 2, 3, 4; fikih-3 → 6, 7; fikih-4 → 8, 9, 10; fikih-5 → 11; fikih-6 → 12; fikih-7 → 13, 14; fikih-8 → 14, 15; fikih-9 → 16, 17, 18; fikih-10 → 19, 20, 21, 22; fikih-5 (kaideler-makāsıd) yeni. **Dikkat:** fikih-N numaraları anlam değiştiriyor; Fıkıh tek seferde yazılmalı (önce bütün eski soruları bir yere dök). |

### 8. oturum — 25-26 Kasım 2026 (bütün dersler paralel yazılıyor; ara kayıt)
- Kullanıcı “teker teker değil, bütün dersleri aynı anda yaz; sorular zor olsun; hızlı ol” dedi. 11 alt ajan paralel çalıştırıldı (Tefsir, Kelam 1-6, Kelam 7-12, Siyer 1-7, Siyer 8-16, Hadis, Mezhepler, Dinler, Fıkıh 1-11, Fıkıh 12-22, Kur’an Bilgisi zorlaştırma). Ortak talimat ve denetim betiği: oturum scratchpad’indeki `BRIEF.md` ve `kontrol_konu.js` (yeni ölçüt: anlatım ≥15.000 karakter, her ara başlık merak ile açılır ve akil ile biter, ≥3 sinav kutusu, ≥3 tablo, ≥14 soru, en fazla 2 kolay, en az %40 zor, ≥2 I-II-III sorusu, şık açıklamasında harf yok, id tekrarı yok).
- Ajanlar 5 saatlik kullanım sınırına iki kez takıldı. Kullanıcı ara commit istedi; bu commit **yarım durumdadır**.
- **Yazılmış yeni konular (69):** kuran-1…13 (1-11 zorlaştırıldı; 12, 13 zorlaştırma yarım), tefsir-1…4, kelam-1…4, 7…11, siyer-1…4, 8…13, hadis-1…6 (hadis-6 yarım: 7 soru), mezhep-1…6, dinler-1…7, fikih-1…4, 12…15.
- **Henüz yazılmayanlar:** tefsir-5…9; kelam-5, 6, 12; siyer-5, 6, 7, 14, 15, 16; hadis-7…10 (+hadis-6 tamamlanacak); mezhep-7…10; dinler-8…10; fikih-5…11, 16…22.
- **Köprü dosyaları (geçici):** Yazılmamış konuların eski içeriği kaybolmasın diye eski dosyalar `eski-<eski id>.json` olarak geri kondu (ör. eski-fikih-5 = eski oruç konusu); içlerinde yalnız henüz yeni dosyalara taşınmamış sorular var (id tekrarı yok). Ad: “… (önceki anlatım; yeni konular hazırlanıyor)”. **Bir dersin bütün yeni konuları yazılınca o dersin eski-* dosyalarındaki kalan sorular yeni konulara taşınmalı ve eski-* dosyaları SİLİNMELİ** (köprüdeki her soru id’si bir yeni dosyada olmalı). Eski dosyaların tam yedeği ajanların kullandığı scratchpad’de (`eski_konu/`); scratchpad silinirse eski içerik git geçmişindeki .enc dosyalarından `sifre.py ac` ile geri alınabilir (commit 83daa29).
- **Sonraki iş:** (1) kalan konuları yaz (yukarıdaki liste; aynı talimat), köprüleri kaldır; (2) kullanıcının isteği: MBSTS’ye **10 yeni tam deneme (mbsts-11…20)**, zor ağırlıklı, ÖSYM tarzı; talimat `DENEME-BRIEF.md`, denetim `kontrol_deneme.js` (60 soru resmî sıra 7-7-7-20-7-7-3-2, id md<N>-01…60, en fazla 6 kolay, en az 24 zor, ≥8 I-II-III, ≥25 uzun kök, doğru şıklar dengeli, her şık açıklaması ≥25 karakter); (3) sonra DHBT (İslam Ahlakı, Din Hizmetleri-Hitabet genişletme, DHBT denemeleri). Öncelik MBSTS.
- Müfredat kontrolü: ÖSYM MBSTS kılavuzunda bu 8 ders dışında ders yok; 2026 sınavı aynı dağılımla yapıldı.


### 9. oturum — 25 Kasım 2026 (claude.ai sohbetinden; MBSTS konuları bitti)
- Kullanıcı Claude Code yerine sohbetten çalışmayı istedi (sınır tasarrufu): alt ajan yok, ders ders yazıp her dersten sonra commit.
- **MBSTS’nin 102 konusunun hepsi yazıldı**: tefsir-5…9, kelam-5, 6, 12, siyer-5, 6, 7, 14, 15, 16, hadis-7…10 (hadis-6 tamamlandı), mezhep-7…10, dinler-8…10, fikih-5…11, 16…22; kuran-13 zorlaştırma bitti. **Bütün eski-* köprü dosyaları silindi**; eski soruların hepsi id’leri korunarak yeni konulara taşındı (`tools/kadem/tasi.py`).
- Yeni konuların anlatımı 6.500–12.000 karakter (önceki 15.000 hedefinden kısa); her konuda ≥14 soru, ≥%40 zor, ≥2 I-II-III, ≥12 kart, ≥10 özet. Yeni soru id’leri: tefsir tf5-…, kelam kl5-/kl6-/kl12-, siyer sy5-…, hadis hd7-…, mezhep mz7-…, dinler dn8-…, fıkıh fq5-… .
- Yeni araçlar: `tools/kadem/kontrol_konu.py` (konu ölçütleri; Mezhepler/Dinler için anlatım alt sınırı 7000, diğerleri 6500), `tools/kadem/tasi.py` (köprü sorularını taşır, boşalan köprüyü siler).
- Görünüm: sınav sayfasında her ders açılır kutu (details); konular doğrudan dersin altında listelenir, son çalışılan ders açık gelir. Araç düğmeleri ve ders sayfası düğmeleri eşit ızgara.
- Denetim: yerelde `python3 -m http.server` + Playwright/Chrome ile telefon boyutunda ekran görüntüsü alındı.
- DHBT’ye özgü ahlak-1, hitabet-1 ve mevzuat-1…3 eski biçimde (yeni ölçütleri karşılamıyor).


### 10. oturum — 25 Kasım 2026 (gece)
- MBSTS zor denemeleri 11–20 yazıldı (her biri 60 soru, ≥24 zor). Araç: `tools/kadem/deneme_yaz.py kaynak.txt N "açıklama" [sınav]` — ders dağılımını sınavın haritasından okur; DHBT için `dhbt` (40 soru).
- DHBT 1. deneme yazıldı (`data/kadem/deneme/dhbt-1`). Sıradaki: DHBT 2–5, mevzuat denemeleri (30 soru).
- ahlak-1, hitabet-1, mevzuat-1…3 yeni ölçütlere taşındı (`tools/kadem/konu_ek.py` ile kutu/özet/kart/soru eklenir). Artık bütün konular `kontrol_konu.py`’den geçiyor.
- Arayüz “adım adım yol” olarak yenilendi: her konu 4 adım (Oku → Özet → Kartlar → Test). Anlatım başlıklara göre bölüm bölüm gösterilir (`&g=oku&b=N`, `b=hepsi` tek sayfa). Adım ilerlemesi `ad.<sınav>.<konu>` anahtarında, son okunan bölüm `bl.<sınav>.<konu>`’da. Sınav sayfası: genel ilerleme çubuğu, “Sıradaki adım” kartı, yol haritası (4 nokta), 3 ana araç + “Diğer araçlar”. Test bitince “Sıradaki konu” düğmesi.
- İki görünüm (tema) eklendi: `a` Gece Mavisi (varsayılan), `b` Sabah Ferahlığı. `localStorage['kadem.tema']`, `html[data-tema]` CSS’i; seçici giriş ve sınav sayfasının altında (“Görünüm”). Temalarda: hero (ilerleme halkası, seri, haftalık şerit), renkli ders simgeleri/halkaları, alt menü (#altnav), sabit alt düğme çubuğu. Çalışma günleri `gn.<sınav>` anahtarında.

### KALDIĞIM YER (7. oturum sonu — artık geçerli değil, 8. oturuma bak)
- **Sıradaki ders: TEFSİR** (tefsir-1 … tefsir-9). Önce mtsb.pdf Tefsir bölümü (sf. 51-116), Köklü “Tefsir Tarihi ve Usulü” (çıkmış sorular) ve GENCO tefsir kısmı okunacak. Eski tefsir-1 ve tefsir-2 sorularının id’leri korunacak; çıkmış soruya çok benzeyenler aynı id ile yeniden yazılacak.
- Kur’an Bilgisi’nde açık ⚑ kontrol kutuları: kuran-1 (fetret süresi), kuran-2 (Mekkî-Medenî sayıları; leylî-firâşî örnekleri), kuran-3 (Kureyş okuryazar sayısı), kuran-4 (Osman nüshaları sayısı/kâriler, Topkapı-Taşkent mushafları, basma mushaf tarihleri), kuran-5 (diğer ayet sayımları; mufassal sınırları; Türkiye’de hizb), kuran-9 (TİEM 73 tarihi; Diyanet meal heyetleri; Batı tercümelerinin yılları), kuran-11 (gunne süresi), kuran-12 (uzatma miktarları).

## İçerik durumu (25 Kasım 2026, 5. oturum sonu)
Toplam: **32 konu, 521 konu sorusu + 300 deneme sorusu = 821 açıklamalı soru.**

| Ders (MBSTS / DHBT soru) | Konu dosyaları | Soru |
|---|---|---|
| Kur’an Bilgisi (7 / 6) | kuran-1 … kuran-13 (7. oturumda yeniden kuruldu) | 196 |
| Tefsir (7 / 3) | tefsir-1, tefsir-2 | 33 |
| Akaid ve Kelam (7 / 6) | kelam-1, kelam-2 | 33 |
| Fıkıh ve İlmihal (20 / 9) | fikih-1 … fikih-10 (her birinde “Sık sorulan ek bilgiler” tablosu) | 202 |
| Hadis (7 / 3) | hadis-1, hadis-2, hadis-3 | 59 |
| Siyer ve İslam Tarihi (7 / 6) | siyer-1, siyer-2 | 34 |
| Mezhepler Tarihi (3 / 1) | mezhep-1 (Şîa, gulât, modern), mezhep-2 (milel-nihal, Hâricîler, Mürcie, Cebriyye-Kaderiyye, Ehl-i sünnet, tarikatlar) | 22 |
| Dinler Tarihi (2 / 2) | dinler-1 (büyük dinler), dinler-2 (din bilimleri, teoriler, eski Türk, Çin-Japon, Yahudi-Hristiyan ibadeti, yeni hareketler) | 22 |
| İslam Ahlakı (– / 2) | ahlak-1 | 20 |
| Din Hizmetleri ve Hitabet (– / 2) | hitabet-1 | 18 |
| Mevzuat | mevzuat-1 (633), mevzuat-2 (657), mevzuat-3 (Diyanet yönetmelikleri) | 46 |

**Denemeler:** MBSTS’de 5 sabit tam deneme (`data/kadem/deneme/mbsts-1…5.json`, her biri 60 soru, 7-7-7-20-7-7-3-2) + sınırsız karma deneme + her ders için ders denemesi. DHBT ve Mevzuat’ta karma ve ders denemeleri var; sabit deneme henüz yok.

**Sınavlara bağlanan konular:** mbsts 25 konu · dhbt 27 · kbys, ilcemuftu, muftuyrd, egitimgorevlisi 28 (bütün dinî konular + mevzuat) · ihtisas, vaizlik 25 · aday 11, kurumici 14 (temel ilmihal, siyer, tecvid, ahlak, hitabet) · gys, murakip, yurtdisi 4 (mevzuat + hitabet) · mevzuat 3. Bu sınavların denemesi yok (sözlü ya da biçimi belirsiz); yalnız konu çalışması ve testler.

Fıkıh hükümleri Hanefî mezhebine göredir; mezhep farkları ayrıca belirtilmiştir.

## Araçlar (`tools/kadem/`)
- `kontrol.py`: bütün konu ve deneme dosyalarını doğrular; her sınav dosyasının `konular` (konu dosyasındaki `sinavlar` alanına göre) ve `denemeler` (dosya adı önekine göre) listesini yeniden kurar · `dengele.py [dosya…]`: doğru şıkları A–E arasında dengeler (deneme dosyaları için yolu açıkça ver: `dengele.py data/kadem/deneme/*.json`) · `harita.py`: haritası olan her sınavda ünite listelerini hazır konulardan günceller (sırayla çalıştır: dengele → kontrol → harita).
Yeni içerik eklenince yapılacak kontroller: her sorunun 5 şıkkı ve 5 şık açıklaması (`ac`) olmalı, `d` 0-4, `z` 1-3, `id` benzersiz; doğru şıklar A–E arasında dengeli; yeni konu `mbsts.json` → `konular` listesine `{"ref":"…"}` olarak ve haritadaki ilgili derse `"konu":"…"` ile eklenmeli; konunun `ders` adı haritadaki adla birebir aynı olmalı.

### 11. oturum — 26 Kasım 2026 (gece)
- **Şifre düzeni değişti:** sınav listesi, sınav dosyaları (`data/kadem/*.json`) ve her dersin ilk ünitesi (`konu/*-1.json`) artık AÇIK (düz json, git’e girer); diğer konular ve bütün tam denemeler şifreli (.enc). Kural `sifre.py` içindeki `acik()` ile `kadem.html` içindeki `acik()` aynı olmalı. Şifresiz kullanıcı ana sayfada “Giriş” şeridini görür; kilitli konu/deneme 🔒 ile gösterilir, tıklanınca şifre ekranı açılır (`#giris=1` ya da kilitli konunun kendisi). Şifre kontrolü artık `konu/kuran-2.enc` ile yapılıyor.
- **Ortak tema dosyaları:** `tema.css` + `tema.js` (Gece Mavisi a / Sabah Ferahlığı b / klasik 0; anahtar `mihrab.tema`, `kadem.tema` ile eşitlenir). ŞU AN YALNIZ KADEM KULLANIYOR. Kullanıcı kararı: **yeni şablon yalnız Kadem’de; uygulamanın diğer sayfalarına uygulanmayacak.**
- **Ana sayfa (index.html):** yalnız ev ekranının üstüne `ust.js` ile koyu-mavi alan eklendi (selam, el-Mihrâb, المِحْرَاب amblemi, sıradaki vakit, kaldığın âyet, Kadem konusu; büyük logo gizli, üst çubuk aynı renk). Vakitleri ana sayfanın sakladığı `mihrab.loc`/`mihrab.pt2`’den, âyeti `beyan2.last`’ten okur. Diğer sayfalarda yok (kullanıcı istemedi).
- **Kadem ekranları:** denemeler sayfası kart listesi; ders, özet, kartlar, harita, program, defter, deneme başlangıç ve sonuç sayfalarına `sayfaBas()` üst alanı (başlık + 3 özet sayı); deneme çözerken ilerleme çubuğu ve sabit alt Önceki/Sonraki çubuğu; program süre seçimi kartları.
- **DHBT 2–5. tam denemeler** yazıldı (40’ar soru, zor ağırlıklı); DHBT’de artık 5 sabit deneme var.
- **Mevzuat 1. tam deneme** (30 soru; 633, 657, kariyer yönetmeliği). Mevzuat deneme id öneki `mvd` (eski `mz` mezhep soru id’leriyle çakışıyordu; `deneme_yaz.py` düzeltildi).
- Ana sayfa üst alanı son hâli: başlık “El-Mihrâb”, alt yazı yok, المِحْرَاب Reem Kufi hattıyla altın renkte (`ust.js?v=3`).
- Ekran görüntüsü: yerel sunucu açmak engellendi; `/home/claude/shot.py` Playwright isteklerini doğrudan depodan karşılıyor (https://site.test, şifre ekranı için güvenli bağlam gerekli).

### 12. oturum — 26 Kasım 2026
- Kullanıcı şablonu beğendi, Kadem’de kalıyor.
- **Donma önlemleri (kadem.html):** ana liste artık konu dosyalarını indirmiyor (`hafifOzet`: konu adları haritadan, ilerleme cihazdan); sınav sayfasında dosyalar `sirali(L,6,…)` ile en fazla 6’şar yükleniyor; `getir()` her isteğe 20 sn zaman aşımı koyuyor. Kullanıcıya donmanın hangi ekranda olduğu soruldu; cevap gelirse oraya bakılacak.
- **Çocuk Köşesi Arapça ve İngilizce (5–12 yaş):** `cocuk-dil.js` + `data/cocuk/dil.json` (üretici `tools/cocuk/dil_veri.py`). İki dilde 16’şar ünite (harfler/alfabe, sayılar, renkler, hayvanlar, meyveler, aile · selamlaşma, vücut, okul, yiyecek, günler, doğa-hava, duygular · zamirler, fiiller, ilk cümleler). Yaş seçimi (5–7 / 8–10 / 11–12, `cocuk.dilSev`). Etkinlikler: kartlar (sesli, yavaş dinle), dinle-bul, eşleştir (hafıza), yazma (İngilizce eksik harf, Arapça doğru yazılış). %75 başarıda yıldız (`S.ok['dil.<ar|en>.<ünite>.<etkinlik>']`). Ses: telefonun metin okuma motoru (ar-SA / en-US); ses yoksa uyarı verir.

## Sıradaki iş (26 Kasım 2026 itibarıyla güncel)

### A. Kadem içerik
1. (bitti) DHBT tam denemeleri 1–5 ( 40’ar soru; dağılım dhbt.json haritasından: Akaid 6, Fıkıh 9, Kur’an Bilgisi 6, Tefsir 3, Hadis 3, Siyer 6, Ahlak 2, Mezhepler 1, Dinler 2, Hitabet 2). Araç: `python3 tools/kadem/deneme_yaz.py kaynak.txt N "açıklama" dhbt` → yayın: `KADEM_SIFRE=… /home/claude/yay.sh "mesaj" data/kadem/deneme/dhbt-N.json`.
2. Mevzuat: 1. deneme bitti; istenirse 2. deneme (`… 2 "açıklama" mevzuat`).
3. Diğer sınavlar (vaizlik, ilçe müftülüğü, müftü yrd., eğitim görevlisi, kbys, ihtisas…) şu an karma deneme kullanıyor; gerekirse sabit deneme eklenebilir. Sınavların özel konuları (ör. Arapça, hitabet ayrıntısı) eksikse yazılmalı.
4. (bitti) Denemeler kart listesi ve Kadem ekranlarının şablona uyarlanması.

### B. Site geneli
- İPTAL: kullanıcı yeni şablonun yalnız Kadem’de kalmasını istedi. Ana sayfada yalnız üst alan (ust.js) var.

### Hatırlatma
- Şifre hiçbir dosyaya, commit’e yazılmaz; kullanıcı yeni oturumda yeniden verir.
- Her yayında sw.js sürümü artırılır (yay.sh yapar), kadem ve main dallarına birlikte itilir.

### 13. oturum — 26 Kasım 2026 (eksik sınavlar: İhtisas, Murakıplık, Yurt Dışı, Arapça)
- Kaynaklar: kullanıcının yüklediği 17 PDF (2025 yurt dışı duyurusu, 2022 ve 2025 mülakat soruları, OKK notları, “Yurt dışında sıkça sorulan dinî sorular”, Almanca fetvalar, 2024 murakıplık mevzuat derlemesi, 657 disiplin tablosu, 2025 ihtisas çözümleri, vaizlik denemesi…) ve bilgisayardaki klasörler (murakıp: 2012-2018 soruları ve 2026 duyurusu; ihtisas: 2026 A kitapçığı, müfettiş ve VHKİ 2026 duyuruları; umre-hac ve manevi danışmanlık notları).
- Kullanıcı ilkesi: soru biçimi gerçek sınava (ihtisas kitapçığı, murakıplık kitapçıkları, mülakat soruları) uysun; kolay olmasın; bilgi doğrulanmadan yazılmasın.
- **Yeni araç:** `tools/kadem/konu_yaz.py kaynak.txt` — sade metinden konu JSON’u (P, B, M, S, A, N, K, AY/HD/MD, T tablo, O özet, C kart, Q soru; dosya başında `#id | ad | ders | sınavlar | öncelik`, `@on` soru id öneki). Kaynak metinler oturum klasöründe (`/home/claude/src`), depoda değil.
- **Arapça (yeni ders, 5 konu, 75 soru):** arapca-1 (kelime, vezin, bâblar), -2 (aksâm-ı seb‘a, çekim, meçhul, i‘lâl), -3 (mastar, müştaklar, maksûr-mankûs-memdûd, cemi, gayr-i munsarif), -4 (i‘rab, mübteda-haber, fâil, kâne/inne), -5 (mef‘ûller, hâl, temyiz, istisna, münâdâ, bedel, mâ/lâ/lev). Yeni sınav dosyası `arapca.json` (30 soru/45 dk).
- **İhtisas:** 2026 A kitapçığına göre 80 soru, 120 dk, yanlış götürmez; harita: Arapça 24, Kur’an 4, Tefsir 7, Fıkıh 18, Hadis 12, Kelam 9, Siyer 4, Dinler 1, Mevzuat 1. (Gerçek sınav 4 seçenekli; uygulama 5 seçenek kullanıyor.)
- **Mevzuat (5 yeni konu):** mevzuat-4 Anayasa · -5 4982, 3071, 6245 · -6 4483, TCK memur suçları (3628 md. 17 izin istisnası), CMK · -7 5018, 4734, Taşınır Mal · -8 5442 ve Görev ve Çalışma Yönetmeliği (murakıp md. 36, cami görevlileri, Kur’an kursu). **turkce-1** (yazım, noktalama, anlatım bozukluğu; yeni ders “Türkçe”).
- **Murakıplık:** harita 50 soru/70 dk (2018 dağılımı: din 23, Türkçe 2, mevzuat 25); din konuları murakıba bağlandı; **murakip-1** tam deneme (50 soru, 36 zor). Deneme id öneki `mrd`.
- **Yurt Dışı:** sinavlar.json 2025 duyurusuna göre güncellendi; harita 40 soru/60 dk (13 ders); yeni konular **ydh-1** (Avrupa-Avrasya Müslümanları, DİTİB/ISN/ATİB, yurt dışı teşkilatı, İslamofobi), **ydh-2** (gayrimüslim soruları, helal gıda, faizli kredi, kutup bölgesi vakitleri, cenaze nakli), **genel-1** (uluslararası kuruluşlar, komşular-sınır kapıları, edebiyat, akımlar); yeni dersler “Yurt Dışı Din Hizmetleri”, “Genel Kültür”. **yurtdisi-1** tam deneme (40 soru, mülakatlarda sorulan konulardan). Öneki `ydd`.
- Düzeltme: 657 md. 125 — resmî araç-gereci **özel işlerinde kullanmak kınama (B-e)**, **özel menfaat için kullanmak aylıktan kesme (C-c)**; huzur ve sükûnu bozmak kınama; amire fiilî tecavüz memurluktan çıkarma.
- Toplam soru: ~3600.

## Sıradaki iş (26 Kasım 2026, 13. oturum sonu)
1. **Müfettiş yardımcılığı** (`mufettis.json` yok): 2026 duyurusu — yazılı: Anayasa, 633 ve Başkanlık mevzuatı, 657, 4483, TCK, CMK, Türkçe kompozisyon, Arapça; sözlü: Kur’an, tefsir, hadis, akaid, fıkıh, siyer, Türk-İslam tarihi, genel kültür. Konular büyük ölçüde hazır (mevzuat-1…8, arapca-1…5); sınav dosyası açılıp CMK/TCK genişletilmeli.
2. **İhtisas denemesi** (80 soru, 24 Arapça) — `deneme_yaz.py … ihtisas`. Arapça soruları 2025-2026 kitapçık tarzında (ayetten kelime i‘rabı, aksâm-ı seb‘a, edat türü).
3. **Vaizlik, il müftü yardımcılığı, ilçe müftülüğü:** haritalar (2025 il müftü yardımcılığı sınav soruları taranmış PDF; OCR gerekir) ve denemeler.
4. **Yeni sınav adayları:** Hac-umre görevlisi mülakatı (klasör: “umre görevi ve hac”), Manevi danışmanlık (hastane/cezaevi), Görevde yükselme VHKİ 2026 duyurusu.
5. Yurt dışı: ezber sureler (Yâsin, Mülk, Fetih, Hucurât, Rahmân, Amme) için ayrı konu; konulu ayet-hadis ezberi (Mesleğe Hazırlık “Konulu Ayet ve Hadisler”); 2. ve 3. denemeler.

### 7. oturum — 26 Kasım 2026 (açık örnek, X bağlantısı)
- Açık (şifresiz) olanlar artık yalnız: sınav dosyaları (`data/kadem/*.json`), **ilk dersin ilk konusu** `konu/kuran-1.json` ve **1. MBSTS denemesi** `deneme/mbsts-1.json`. Diğer bütün konular (öbür derslerin ilk üniteleri dâhil) ve denemeler şifreli. Kural iki yerde aynı: `tools/kadem/sifre.py` (`ACIK`) ve `kadem.html` (`acik()`); `.gitignore` istisnaları da bu iki dosya.
- Kilit ekranında ve sınav sayfasındaki kilit şeridinin altında X kutusu: “Devamı için bize yazın” → https://x.com/hohrzade340 (`XADR`, `xKutu()` kadem.html’de).

## 14. oturum — paketler
- Üç paket (hesap-ayar.js KADEM_SATIS.paketler): **Pro · MBSTS 300 TL**, **Pro · YDS Arapça 300 TL**, **Max 500 TL** (bütün Kadem sınavları + YDS Arapça). Süre 1 yıl.
- Şifreleme (sifre.py, kilit.js): ana anahtar + alt(p)=HMAC(ana,'kadem:'+p). mbsts.json'daki konu/deneme ref'leri `mbsts` alt anahtarıyla, geri kalan Kadem içeriği ana anahtarla, YDS bankası (data/yds/banka.json → banka.enc, git'e girmez) `yds` alt anahtarıyla şifrelenir. Açık örnek: data/yds/ornek.json (1. deneme).
- Firestore: uyeler/{eposta}.paketler ["mbsts"|"yds"|"max"]; kadem/anahtar (Max), kadem/anahtar-mbsts, kadem/anahtar-yds. yonetim.html üçünü şifreden türetip yazar.
- YDS Arapça'da açık: 1. deneme, ilk alanın ilk okuma metni, sınav rehberi. Okuma metinleri modern.json'dan gelir ve Medrese › Modern Arapça'da ayrıca açıktır.

## 15. oturum — 26 Kasım 2026 (yeni denemeler)
- **MBSTS 21. deneme** (60 soru, 49 zor; doğru şıklar 12'şer). Masaüstü/mbstttt/“2026 MBTS.pdf” OCR ile yeniden incelendi; gerçek kalıplar uygulandı: paragraf kökü (“Bu parçada sözü edilen…”), senaryo (abdest, umre-temettu, imam sehvi), maddeli tanım (• … • …), “Yalnız I / I ve III” öncüllü, sıralama (bayram-teravih-kuşluk hükmü), tablo yer değiştirme (tefsir-müellif). Kaynak metin: /home/claude/src/mbsts21.txt (depoda değil).
- **YDS Arapça 13. deneme** (dn=13, 80 soru; banka artık 13 deneme, 1040 soru). Okuma bölümü 6 uzun parça (230-280 kelime, çok paragraflı): İbn Haldun-asabiyet, uyku-bellek, sanal su, Tuleytula tercüme okulu, yapay zekâ-iş, dil ölümü (4+4+3+3+3+3 = 20 soru). Paragraf soruları ve şıkları Arapça, her soruda Türkçe açıklama var. Diğer dağılım: kelime 6, gramer 10, cloze 10 (2 parça), tamamlama 10, çeviri 6, diyalog 5, yakın anlam 4, parçada boşluk 4, anlamı bozan 5. Üretici: /home/claude/src/yds13.py (banka.json'a ekler, id/parça çakışmasını denetler, doğru şıkları 16'şar dengeler).
- Kullanıcının klasörlerinde YDS Arapça çıkmış sorusu bulunamadı (Masaüstü ve İndirilenler tarandı); YDS denemesi ÖSYM YDS kalıbına göre yazıldı. Çıkmış YDS kitapçığı gelirse sonraki denemeler ona göre ayarlanmalı.
- MBSTS 22. deneme yayımlandı (60 soru).
- MBSTS 23. deneme yayımlandı (60 soru).
- MBSTS 24. deneme yayımlandı (60 soru).
- MBSTS 25. deneme yayımlandı (60 soru).
- MBSTS 26. deneme yayımlandı (60 soru).
- MBSTS 27. deneme yayımlandı (60 soru).
- MBSTS 28. deneme yayımlandı (60 soru).
- MBSTS 29. deneme yayımlandı (60 soru).
- MBSTS 30. deneme yayımlandı (60 soru).

## 16. oturum — 27 Kasım 2026 (YDS: 14. deneme, uzun C1 metinler, sözlük/hareke/süre)
- **YDS 14. deneme** (80 soru; 6 uzun parça elle harekeli: Cezerî, mercan resifleri, plasebo, doğrulama yanlılığı, hareke-noktanın tarihi, Osmanlı İstanbul’unun suyu). Üretici artık depoda: `tools/yds/deneme_yaz.py kaynak.txt [--yeniden]` (biçim dosyanın başında; id/pasaj çakışması, dağılım, 4+4+3+3+3+3, ≥230 kelime denetimi, doğru şıklar 16’şar). Kaynak metin depo dışında: /home/claude/src/yds14.txt. banka.json’da yeni anahtar `sozluk` {pasaj id → [[kelime, anlam]]}.
- **Arayüz (medrese.js):** okuma parçalarında ve modern metinlerde her kelime dokunulabilir (`.w`), alttaki `#kpop` kartında anlam: metnin sözlüğü → YDS/modern sözlükleri → data/roman/sozluk_ar.json (arkok.js `arAday` ile kök/ek ayıklama). **Harekele** düğmesi yalnız elle harekeli metinlerde çıkar (kullanıcı otomatik harekeyi istemedi; kaldırıldı). Deneme başında **Süreli (180 dk) / Süresiz** seçimi (`medrese.ydsD.sur`).
- **Uzun C1 metinler:** kullanıcı isteği: eski metinler kalsın, her alana 5 uzun (≥250 kelime) C1 metin + 4 yeni alan (her birine 5). Uzunlar alan listesinde başta. Araç: `tools/yds/c1_ekle.py tools/yds/c1/*.txt` (kaynaklar depoda, `uzun:1` alanı). Çok kısa eski metinler aynı alandaki yakın konulu kısa metinlerle birleştirilecek.
- **Durum:** 16 alanın her birinde 5 uzun C1 metin var (80 metin, `c1-*` id’li, `uzun:1`, hepsi elle harekeli; 17. oturumda Sağlık ve Eğitim de harekelendi); 4 yeni alan: felsefe, psikoloji, cografya, is. modern.json toplam 324 metin.
- **Yarım kalanlar (sıradaki oturum):**
  1. Çok kısa (≈<100 kelime) eski metinleri aynı alandaki yakın konulu kısa metinlerle birleştirmek (kullanıcı istedi). Önerilen eşleşmeler: sağlık [saglikli-uyku+alzheimer], [diyabet+su-icmek]; eğitim [kitap-okuma+ogretmen-mektubu], [sinav-kaygisi+ezber-anlama]; sosyal [sosyal-medya+dijital-bagimlilik], [mahalle-kulturu+yaslilar]; edebiyat [nesir-cahiz+makame], [kalile-dimne+cocuk-edebiyati], [ibn-hazm-tavk+endulus-siiri], [arapca-dunya+turkcedeki-arapca]; bilim [yapay-zeka-tip+yapay-zeka-sinirlar], [mikroplar+dna]; çevre [iklim-tarim+kuraklik-cölleşme], [ari+ormanlar], [gida-israf+geri-donusum]; ekonomi [para-tarihi+dijital-para], [karz-hasen+islami-finans], [paylasim-ekonomisi+kucuk-isletme]; tarih [semerkand+ipek-yolu], [kanuni+istanbul], [endulus+kurtuba-camii]; din [ramazan+ramazan-dayanisma], [cuma+mescid-medeniyet], [komsu-hakki+birrul-valideyn], [hicret+kuran-cem], [akl-iman+ilim-yolculugu]; hukuk [hk-anayasa+hk-yargi], [hk-secim+hk-belediye], [hk-bm+hk-diplomasi], [hk-insan-haklari+cocuk-haklari+hk-multeci], [hk-tuketici+arabuluculuk]; medya [md-gazete+md-basin-ozgurlugu+md-vatandas], [md-yalan-haber+dijital-iz], [md-podcast+radyo], [md-reklam+md-fenomen+md-cocuk-ekran], [md-belgesel+md-altyazi]; sanat [sn-hat+ebru], [sn-resim+sn-mimari], [sn-muzik+arap-muzik-makam], [sn-sinema+sn-tiyatro], [sn-olimpiyat+sn-yuruyus], [sn-futbol+sn-satranc]. Birleşen metinde ilk id korunur; ikinci parçanın başlığı ara başlık olur (modMetin’e “§ ” paragrafını başlık gösterme eklenmeli), sözlük ve sorular birleştirilir.
  2. Sağlık ve Eğitim C1 metinlerini (tools/yds/c1/saglik.txt, egitim.txt) elle harekelemek ve `c1_ekle.py` ile yeniden yazmak.
  3. YDS 15–20. denemeler (kullanıcı “denemeleri 20’ye çıkar” dedi): `tools/yds/deneme_yaz.py` ile; uzun parçalar elle harekeli, 6 parça ≥230 kelime. Kaynak biçimi örneği: /home/claude/src/yds14.txt (depo dışında; oturum kapanınca kaybolur — biçim deneme_yaz.py’nin başında yazılı).

## 17. oturum — 27 Kasım 2026
- **Kural değişti (kullanıcı):** Denemelerdeki okuma parçaları uzun olmayacak, ÖSYM YDS kalıbında: tek paragraf, 90–200 kelime (deneme_yaz.py bunu denetliyor). 13. ve 14. denemenin 6’şar parçası bu boya indirildi; sorular aynı, cevaplar metinde. Uzun (240+) metinler yalnız Okuma metinleri (modern.json, C1) bölümünde.
- Önbellek: sw.js’de data/yds ve data/modern artık önce ağdan alınıyor (yeni içerik hemen görünür). YDS denemeleri ve okuma metinlerinin çoğu üyelikle açılır; kullanıcı kendi hesabıyla giriş yapmadan 14. deneme kilitli görünür.
- **Kısa metinler birleştirildi:** `tools/yds/birlestir.py` (bir kez çalıştı) 42 grupta 45 kısa metni yakın konulu kardeşine kattı; modern.json 279 metin. İlk id korunur; ek parçalar “§ başlık” paragrafıyla ayrılır, modMetin bunları ara başlık (`.mara`) olarak gösterir.
- **15. deneme eklendi** (kaynak depo dışında: /home/claude/src/yds15.txt; parçalar 95–103 kelime, harekeli). Konular: İdrîsî, arıların dansı, kahvenin yayılışı, çoklu görev, Montagu ve aşılama, Çin’de kâğıt para. **Sırada: 16–20. denemeler** (aynı biçim; yeni konular seçilmeli, bankada aynı soru kökü olmamalı).

## 18. oturum — 27 Kasım 2026 (YDS 16–20)
- **16. deneme** yayımlandı (kaynak depo dışında: /home/claude/src/yds16.txt; parçalar 94–105 kelime, harekeli). Konular: Râzî ve çiçek-kızamık, ahtapot zekâsı, Dunning-Kruger, Pîrî Reis haritası, Ebbinghaus ve aralıklı tekrar, Mansa Musa’nın haccı ve Kahire’de altın. Kısa parçalar: tasarruf, halk çarşıları, rüzgâr kuleleri, dinleme, Nilometre, gürültü; vaha, işaret dili, pusula, gülme, çadır.
- **17. deneme** yayımlandı (/home/claude/src/yds17.txt; parçalar 90–107 kelime, harekeli). Konular: Kâtip Çelebi ve Keşfü’z-zunûn, tardigradlar, seyirci etkisi (Darley-Latané), Zheng He seferleri, kentsel ısı adası, lale çılgınlığı. Kısa parçalar: günlük tutmak, posta güvercini, sebiller, erteleme, baobab, gözlük; penguen, Hint-Arap rakamları, muvakkit, nar, yanardağ.
- **18. deneme** yayımlandı (/home/claude/src/yds18.txt; parçalar 90–106 kelime, harekeli). Konular: İbnü’n-Nefîs ve küçük kan dolaşımı, yarasaların ekolokasyonu, çapalama etkisi (Tversky-Kahneman), Timbuktu yazmaları, ışık kirliliği, Grameen Bankası/mikrokredi. Kısa parçalar: ilk yardım, posta pulu, Osmanlı hamamı, takım uyumu, Tassili kaya resimleri, cam geri dönüşümü; hurma, Everest, gökkuşağı, kunduz, Morse.
- **19. deneme** yayımlandı (/home/claude/src/yds19.txt; parçalar 90–103 kelime, harekeli). Konular: Uluğ Bey rasathanesi, fillerin infrasesi (Katy Payne), marşmelov deneyi ve 2018 tekrarı, Evliya Çelebi, Körfez’de deniz suyu arıtma, havale sistemi. Kısa parçalar: balkon bahçeciliği, Büyük Yeşil Duvar, dhow gemileri, spor ve ruh sağlığı, Elhamra, sis ağları (Fas); tembel hayvan, Çin Seddi, safran, İskenderiye Feneri, kivi.
- **20. deneme** yayımlandı (/home/claude/src/yds20.txt; parçalar 91–108 kelime, harekeli). Konular: Benû Mûsâ ve Kitâbü’l-hiyel, yaprak kesen karıncalar, salt maruz kalma etkisi (Zajonc), Reşid Taşı ve Şampolyon, muz (Gros Michel → Cavendish), Süveyş Kanalı. Kısa parçalar: elektrik tasarrufu, sıbyan mektepleri, Petra, eleştiriye açıklık, kaktüs, hava uyduları; yunus, Tac Mahal, mantar meşesi, ayçiçeği, kirpi.
- Kullanıcı 10 deneme daha istedi (21–30).
- **21. deneme** yayımlandı (/home/claude/src/yds21.txt). Konular: İbn Mâcid, aksolotl, çerçeveleme etkisi, Çatalhöyük, mikroplastik, Gresham yasası. Kısa parçalar: diş bakımı, kitap fuarları, deniz fenerleri, akran öğretimi, mangrov, hızlı tren; zürafa, Antarktika buzu, kakao, Amazon, sinekkuşu.
- **22. deneme** yayımlandı (/home/claude/src/yds22.txt). Konular: Zehrâvî, monark kelebeği, IKEA etkisi, Göbeklitepe, Himalaya buzulları, Big Mac endeksi. Kısa parçalar: kan bağışı, metro, bedesten, müzik ve beyin, argan, kiralık scooter; koala, Baykal, incir, Ağrı Dağı, panda.
- **23. deneme** yayımlandı (/home/claude/src/yds23.txt). Konular: İbn Rüşd, karga zekâsı, Pygmalion etkisi (Rosenthal), Derinkuyu yeraltı şehri, kum kıtlığı, Medici Bankası. Kısa parçalar: erken kalkmak, ucuz havayolları, Hama norları, roman ve empati, fener balığı, meslek okulları; flamingo, İznik çinisi, Nil timsahı, ipek böceği, Pamukkale.
- **24. deneme** yayımlandı (/home/claude/src/yds24.txt). Konular: Fergânî, deniz kaplumbağalarının göçü, Hawthorne etkisi, Selçuklu kervansarayları, Toz Çanağı (1930’lar), Yap taş paraları. Kısa parçalar: gıda etiketleri, sesli kitaplar, Şibam, çabayı övmek, sinek kapan, sokak kitaplıkları; Galata Kulesi, ağaçkakan, kiraz, Van kedisi, Halley.
- **25. deneme** yayımlandı (/home/claude/src/yds25.txt). Konular: Takiyüddin’in İstanbul rasathanesi, somon göçü, bilişsel çelişki (Festinger), Mohenjo-daro, bambu, Hansa Birliği. Kısa parçalar: ders çalışma aralıkları, fotoğrafçılık, Kayrevan Camii, şükür defteri, kuş evleri, uzaktan muayene; bukalemun, Kapadokya balonları, Antep fıstığı, Sfenks, kar leoparı.
- **26. deneme** yayımlandı (/home/claude/src/yds26.txt). Konular: İbn Fadlân ve Zeki Velidî Togan’ın bulduğu yazma, baykuşun sessiz uçuşu, hale etkisi (Thorndike), Ayasofya kubbesi, dikey tarım, Abdülmelik’in para reformu. Kısa parçalar: yavaş yemek, okul tiyatrosu, Selimiye, yalnızlık, likenler, Lüksemburg’da ücretsiz ulaşım; çita, Efes, fındık, Salda, albatros.
- **27. deneme** yayımlandı (/home/claude/src/yds27.txt). Konular: Abbas b. Firnâs, örümcek ipeği, seçim fazlalığı (reçel deneyi), Machu Picchu, Aral Gölü, Ahilik. Kısa parçalar: eşyayı yeniden kullanmak, İzlanda jeotermali, imaretler, hatasını kabul eden lider, çekirge sürüleri, self-servis kasalar; Nemrut, kanguru, kilim, narval, Mostar Köprüsü.
- **28. deneme** yayımlandı (/home/claude/src/yds28.txt). Konular: Battânî, Avrupa yılanbalığı ve Sargasso, Pareto ilkesi, Angkor Vat, hızlı moda, akçenin tağşişi ve 1589 yeniçeri ayaklanması. Kısa parçalar: yapılacaklar listesi, kent parkları, Nureddin Bîmâristanı, çocukları dinlemek, guguk kuşu, araç paylaşımı; İshak Paşa Sarayı, denizatı, Sümela, lokum, kutup ayısı.
- **29. deneme** yayımlandı (/home/claude/src/yds29.txt). Konular: İbn Cübeyr, ateş böcekleri, Zeigarnik etkisi, İnka yolları ve kipu, Venedik ve MOSE bariyerleri, konteyner devrimi (McLean 1956). Kısa parçalar: sesli mesajlar, hayvanat bahçeleri, Müstansıriye, can sıkıntısı ve yaratıcılık, küstüm otu, gece vardiyası; Ani, kırlangıç, Mardin, yarasa, Osmanlı sanatında lale.
- **30. deneme** yayımlandı (/home/claude/src/yds30.txt). Konular: Matrakçı Nasuh, ölümsüz denizanası, Stroop etkisi, Pompeii, yeraltı sularının tükenmesi, Bretton Woods. Kısa parçalar: yetişkinlere yüzme, gezici kütüphane, Divriği, elle not almak, okçu balık, dört günlük iş haftası; Yerebatan, hüdhüd, Isparta gülü, kutup tilkisi, Zeugma.
- **Durum (18. oturum sonu):** banka 30 deneme, 2400 soru, 505 pasaj; 16–30 parçaları 90–108 kelime, tam harekeli (harekesiz kelime denetimi temiz). 16–30’da doğru şıklar her harfte 240.
- **Kullanılmış okuma konuları (16–30):** Râzî, ahtapot, Dunning-Kruger, Pîrî Reis, Ebbinghaus, Mansa Musa; Kâtip Çelebi, tardigrad, seyirci etkisi, Zheng He, ısı adası, lale çılgınlığı; İbnü’n-Nefîs, yarasa, çapalama, Timbuktu, ışık kirliliği, mikrokredi; Uluğ Bey, fil infrasesi, marşmelov, Evliya Çelebi, arıtma, havale; Benû Mûsâ, yaprak kesen karınca, salt maruz kalma, Reşid Taşı, muz, Süveyş; İbn Mâcid, aksolotl, çerçeveleme, Çatalhöyük, mikroplastik, Gresham; Zehrâvî, monark, IKEA etkisi, Göbeklitepe, buzullar, Big Mac; İbn Rüşd, karga, Pygmalion, Derinkuyu, kum, Medici; Fergânî, deniz kaplumbağası, Hawthorne, Selçuklu hanları, Toz Çanağı, Yap taşları; Takiyüddin, somon, bilişsel çelişki, Mohenjo-daro, bambu, Hansa; İbn Fadlân, baykuş, hale etkisi, Ayasofya, dikey tarım, Abdülmelik sikkesi; Abbas b. Firnâs, örümcek ipeği, seçim fazlalığı, Machu Picchu, Aral, Ahilik; Battânî, yılanbalığı, Pareto, Angkor, hızlı moda, akçe tağşişi; İbn Cübeyr, ateş böceği, Zeigarnik, İnka yolları, Venedik, konteyner; Matrakçı, denizanası, Stroop, Pompeii, akiferler, Bretton Woods.
- **Eski denemelerde aynı kök (bu oturumdan önce):** d5_yakin1 = d11_yakin1, d7_kelime1 = d12_kelime3 — değiştirilmedi, ileride birinin kökü yenilenmeli.
- Araç notu: yayın adımları /home/claude/src/yayinla.sh’de toplandı (depo dışında; sw.js artır, 3 kontrol, kapat, commit, iki dala push).

## 19. oturum — 27 Kasım 2026 (Farsça ses, Okunan kitaplar, açılış ekranı)
- **Farsça ses (farsca.html):** Sebep: iPhone’da (ve Claude mobil uygulamasında) Farsça (fa-IR) cihaz sesi yok; sayfa yine de metni ses seçmeden `fa-IR` ile cihaz motoruna veriyordu → iOS susuyor ya da yanlış okuyordu. Claude sesi (`claude.use("tts")`) yalnız claude.ai içinde var; hata verince sayfa başka yola geçmiyordu. Yeni sıra (Otomatik): Claude sesi (dili destekliyorsa) → cihazda Farsça ses varsa o → **İnternet sesi** (`functions/api/ses.js`, GET `/api/ses?v=f|m&t=…`; Microsoft Edge sinir ağı sesleri Dilara/Farid; önce Translator jeton yolu, olmazsa Edge WebSocket yolu; Cloudflare önbelleğinde 1 yıl). Bir yol hata verirse sıradakine geçer; “Ses çalınamadı” (? düğmesi) yalnız hiçbiri çalışmazsa. Kaynak seçicisine “İnternet sesi” eklendi. Uzun metinler 280 harflik parçalara bölünür; hız `playbackRate` ile. sw.js `/api/` isteklerine dokunmuyor (ses dosyalarında Range istekleri bozulmasın).
  - DİKKAT: `/api/ses` resmî olmayan Microsoft uç noktalarını kullanıyor; oturumda dış ağ kapalı olduğu için canlı denenemedi. Yayından sonra `https://el-mihrab.com/api/ses?t=سلام` açılıp ses geliyor mu bakılmalı; 502 dönerse Cloudflare günlüklerinde “ses yol1/yol2” satırlarına bakılır (çoğu zaman `Sec-MS-GEC-Version` sürümünün güncellenmesi yeter).
  - roman.html’de sesli okuma yok (aynı motoru kullanmıyor); orada değişiklik gerekmedi.
- **Roman › Okunan kitaplar (roman.html):** liste ekranında telefonda üstte iki sekme (Kitaplar / Okunan kitaplar, `#okunan`), geniş ekranda (≥960px) sağda sabit yan bölme. Her kitap: ad, dil, kaldığı bölüm / toplam, yüzde, son okuma tarihi; dokununca kaldığı bölümden açılır. “Okumaya devam” ve “Bitenler” ayrı. Kayıt aynı `mihrab.roman` nesnesinde: mevcut `ok` (biten bölümler) + yeni `son` alanı `{kitap: {b: bölüm, z: zaman}}`; eski kullanıcıların `ok` kayıtları da listede görünür (tarihsiz). B2/C2 seviye renkleri eklendi.
- **Gmail girişi sessiz (hesap.js?v=6):** girişten sonra pencere kapanır; “Hoş geldin” ve “İlerlemen hesabından yüklendi” bildirimleri kaldırıldı. Girişsiz ilk açılış karşılaması, salavat ekranı kapanana kadar bekler.
- **Açılış ekranı (salavat.js):** uygulama her açılışta (oturum başına bir kez; iç geçişlerde ve #adresle açılışta çıkmaz) salavat ekranı: Arapça salavat, Ahzâb 33/56 meali, “Sallallâhu aleyhi ve sellem” düğmesi (kapatır), altında **günün nasihati**. Nasihatler `data/nasihat.json` (üretici `tools/nasihat_yaz.py`, 31 kayıt: başlık, âyet/hadis meali, kaynak, kısa açıklama); gün sırasına göre döner.
- **Nasihatler kitabı:** `nasihat.html`, Namaz ve Kur’an › Namaz grubuna “Nasihatler” olarak eklendi (Delâil’in yanında).

## 20. oturum — 27 Kasım 2026 (akşam)
- **Farsça › Akademik metinler açılmıyordu:** ilk 8 metinde (her kategorinin ilki) gramer kutusunun örnek listesi (`g.e`) yok; `lesson()` `L.g.e.forEach` ile çöküyordu. farsca.html artık `g.e` yoksa yalnız açıklamayı gösteriyor. 64 metnin hepsi tek tek açılarak denendi.
- **Akademik metin eklendi:** `tools/fa_metinler9.py` (her kategoriye 1, toplam 8, B2): fotosentez, Nizâmülmülk ve Nizâmiyeler, Mevlânâ ve Mesnevî, iyi alışkanlıklar, lityum piller, Lut Çölü, egzersiz ve kalp, tasarruf ve aile bütçesi. `python3 tools/farsca_metin_ekle.py` ile veri/farsca.js’e yazıldı (Akademik 56 → 64).
- **Nasihatler:** 31 âyet-hadise 35 büyüklerin sözü eklendi (Hz. Ömer, Hz. Ali, Hasan-ı Basrî, Fudayl, Süfyân-ı Sevrî, İbnü’l-Mübârek, dört imam, Cüneyd, Bâyezîd, Tüsterî, Râbia, Gazâlî, İbn Atâullah, Mevlânâ, Yesevî, Yunus Emre, Hacı Bayram, Hacı Bektâş, Bahâeddîn Nakşibend, Harakānî, Sa‘dî). Kaydında `t:'s'` ve `kim` var; kaynağı kesin olmayanlarda “… nispet edilir”. Gün sırası âyet-hadis ile sözler dönüşümlü (66 gün). nasihat.html iki bölüm: “Âyet ve hadisler”, “Büyüklerin sözleri” (kişiye göre gruplu).
- **Açılış ekranı:** salavat ekranı kalıyor (kullanıcı beğendi); “Geç” düğmesi büyütüldü (çerçeveli, 44px). Günün nasihati her gün yerel gece yarısında değişir. `salavat.js?v=2`.

## 21. oturum — 27 Kasım 2026 (gece)
- **Ana ekran üst alanı:** El-Mihrâb başlığının altına italik “Beni dualarınızda unutmayın” satırı (`.mh-dua`). Ana sayfadaki üst alan index.html’e GÖMÜLÜ (ust.js yalnız diğer sayfalar için); ikisine de eklendi. Renkler temaya göre: varsayılan #8A6A2E, mihrab #D9B66C, gece #E2C27A (iki yanı çizgili, ortalı), sabah #2E4A35.
- **Nasihatler:** “İlim ve okumak” grubu eklendi (`il:1`): 38 âyet-hadis + 20 büyüklerin sözü (Alak 1-5, Zümer 9, Tâhâ 114, Mücâdele 11…; “İlim farzdır”, “cennete yol”, “peygamberlerin vârisleri”…; Hz. Ali, Muâz, Ebü’d-Derdâ, İbn Abbâs, İmam Şâfiî’nin altı şartı, Zernûcî’nin Ta‘lîmü’l-müteallim’i…). Eski listedeki 10 ilim sözü de bu gruba alındı. Toplam 124 nasihat, 68’i ilim ve okuma. Gün sırası: her üç günün ikisi ilim-okuma. nasihat.html’de üç bölüm: İlim ve okumak · Âyet ve hadisler · Büyüklerin sözleri.

## 22. oturum — 27 Kasım 2026 (Kadem ve YDS ŞİMDİLİK ÜCRETSİZ)
- **Kullanıcı kararı:** Kadem’in bütün sınavları (MBSTS, DHBT, kariyer, ihtisas…) ve YDS Arapça şimdilik herkese açık, şifresiz.
- Nasıl: `tools/kadem/sifre.py` → `UCRETSIZ=True` (kapat artık .enc üretmez, düz .json bırakır; YDS’de banka.enc silinir, banka.json yayına gider). `.gitignore`’daki Kadem/YDS satırları “(şimdilik ücretsiz, kapalı)” diye yoruma alındı. `kadem.html` → `var UCRETSIZ=true` (`acik()` hep true; kilit şeridi yerine destek kartı). `medrese.js` → `YDS_UCRETSIZ=true` (banka.json doğrudan yüklenir).
- **Destek mesajı:** Kadem ana sayfasında ilk girişte bir kez kart (“Bu bölüm artık ücretsiz”, X’ten mesaj yaz / Kapat; `localStorage kadem.destek`); kapatınca sayfa sonunda tek satır “Bu çalışmaya katkıda bulunmak isterseniz X’ten bize yazın ›”. YDS ana sayfasında aynı tek satır. Bağlantı: https://x.com/hohrzade340.
- 22b: X adresi kullanıcının kendi hesabı **https://x.com/Elmihr** oldu (eski @hohrzade340 bütün sayfalarda değişti: kadem, medrese, index, gizlilik, iade, mesafeli satış, üyelik). Metne “uygulamanın reklamsız ve ücretsiz kalabilmesi için” eklendi.
- Uygulama açılışında ayrıca bir pencere YOK (salavat ekranı zaten var; üst üste pencere istenmedi).
- **Yeniden kilitlemek istenirse:** iki bayrağı (sifre.py, kadem.html, medrese.js) false yap, .gitignore satırlarını geri aç, YENİ bir şifreyle `sifre.py kapat` (eski içerik git geçmişinde açık kaldığı için eski şifre artık anlamsız), yonetim.html’deki anahtarları yeni şifreden yeniden yaz. Not: yonetim.html şifre doğrulaması `mbsts-2.enc` kullanıyordu; ücretsiz dönemde bu dosya yok.
- Bu dönemde kontrol için `sifre.py ac` gerekmez; konular düz json.

## 23. oturum — 27 Kasım 2026 (tablet ve web)
- Destek metni: “Bu çalışmanın reklamsız ve ücretsiz sürmesine katkıda bulunmak isterseniz…” (Kadem kartı, alt satır, YDS).
- **Salavat ekranı (salavat.js?v=4; v=4’te telefonda taşma düzeltildi):** tam ekran; yazılar ekran boyuyla büyür (clamp); 700px+ geniş sütun; 960px+ ve yatay ekranda iki sütun (solda salavat, sağda günün nasihati); açıkken arka sayfa kaymaz (`html.slv-acik`).
- **Ana ekran tablet düzeni:** index.html `<style id="tablet">`: yüklü uygulamada (`html.uyg`) 700px ve üstü, tarayıcıda (`html.web`) 700–899px (900+ masaüstü düzeni zaten vardı). Üst alan tam genişlik ve kemerin içinde, büyük başlık ve özet kutuları; dikey tablette 2×2 büyük kutu, yatayda 4 kutu yan yana + Kadem şeridi.

## 24. oturum — 28 Kasım 2026 (Kadem ana sayfası yenilendi)
- Eski düzen: yalnız MBSTS ve DHBT büyük kartta, 17 sınav “+ Diğer sınavlar” altında gizliydi; altta büyük “Görünüm” kutuları.
- Yeni `liste()` (kadem.html): 19 sınavın hepsi açıkta, `sinavlar.json` gruplarına göre bölümler (Diyanet’e giriş, Kariyer, İhtisas ve vaizlik, Müftülük ve yönetim, Merkez uzmanlıkları, Yurt dışı, Ortak dersler). Her satır: renkli kısaltma rozeti (`kisalt()`), ad, tam ad, “N konu · N deneme” + biçim, ilerleme çubuğu ve yüzde. Üstte arama kutusu (ad + tam adda arar, grup sayıları güncellenir) ve kaydırılabilir kategori düğmeleri. Çalışılan bir sınav varsa en üstte “Kaldığın yer” kartı (son çalışılan sınav; `sz.<sınav>` zaman damgası artık konu açılınca yazılıyor). Görünüm seçimi altta küçük tek satır.
- `hafifOzet()` artık `denemeler` de döndürüyor. Bütün sınav dosyaları ana sayfada yükleniyor (~160 KB, önbellekte).
- `#toast` boşta görünmez (iPhone alt çubuğunda ucu görünüyordu).
- `ANA_ID` artık ana sayfada kullanılmıyor (başka yerde kullanılıyorsa duruyor).

## 25. oturum — 28 Kasım 2026 (İhtisas bölümü düzenlendi)
- **Ana sayfa (ihtisas.html `liste()`):** alan kartları sadeleşti (solda renkli şerit + Arapça ad, sağda ad, iki satır açıklama, basamak/kitap sayısı, ilerleme); telefonda tek, 700px+ iki sütun. En üstte “Kaldığın yer” kartı (`localStorage ihtisas.son` = son açılan ilim + sekme; `alan()` her açılışta yazar).
- **Bütün ilimlerde arama:** “kitap, âlim ya da terim” kutusu; ilk yazışta 8 ilmin dosyası bir kez yüklenir (~1,3 MB, önbellekte). Sonuçlar Kitaplar / Şahsiyetler / Terimler diye gruplanır (her grupta en çok 8). Sonuca dokununca ilgili ilmin Kitap rehberi / Şahsiyetler / Terimler sekmesi açılır ve sekmedeki arama kutusu aynı kelimeyle doldurulur (`window.__ihq`).
- **Alan sayfası sekmeleri:** yana kayan gizli şerit yerine bütün sekmeler görünen düğme ızgarası.
- Program sekmesindeki emojiler kaldırıldı (“Hedef:” yazısı); boştaki `#toast` gizlendi.

## 26. oturum — 28 Kasım 2026 (Medrese, YDS ve Dirâset görünümü)
- **Medrese ana sayfası (`medrese.js home()`):** renkli büyük kutular yerine İhtisas’la aynı dilde kartlar (`.md-k`: solda renkli şerit + Arapça ad, sağda ad, açıklama, kitaplar). Gruplar: Dil bilgisi (Sarf, Nahiv, Kur’an i‘râbı) · Arapça (YDS, Modern Arapça, el-Lügat) · Pekiştir (Oyunlar). Üstte dört küçük kutu: Bugünün tekrarı (sayı; varsa altın çerçeve), Yanlışlarım, Zayıf konularım, Öğrenme haritam. 700px+ iki, 1000px+ üç sütun.
- **YDS ana sayfası:** üç sayı kutusu (deneme, soru, 80 soru · 180 dk), tek büyük “Deneme sınavları” düğmesi, altında Kelime kartları ve Sınav rehberi; son deneme puanı; okuma metinleri renkli kutular yerine sade liste (Türkçe ad + Arapça ad + metin sayısı; genişte iki sütun). Destek satırı sayfa sonuna alındı; kilit emojileri metinle değişti.
- **Dirâset seçimi (index.html `#hStudy` → `#dsSec`):** büyük renkli düğmeler yerine aynı kart dili; başlık, kısa açıklama, “Kapat”; telefonda alttan açılır, 700px+ ortada pencere; koyu temalarda koyu zemin. Düğme kimlikleri (dsK, dsH, dsF, dsY, dsA, dsAk) aynı kaldı.

## 27. oturum — 30 Kasım 2026 (eksik sınavların denemeleri)
- **Kullanıcı isteği:** MBSTS ve DHBT dışındaki her sınava **en az 5 deneme**; sorular zor, müfredata ve gerçek sınav kalıbına uygun. Paralel ajan yok (limit); tek tek yazılıyor.
- Kaynaklar (bilgisayar klasörleri, bu oturumda izin verildi): ihtisas 2025 ve 2026 A kitapçıkları (Arapça 24 sorunun ~16’sı sarf-nahiv, ~8’i diyalog, boşluk, eş/zıt anlam, çıkarım, çeviri, anlam bütünlüğü; diğer derslerde mezhep karşılaştırması ve DİYK kararları sık), “2025 İlçe Müftülüğü Yazılı Sınavı” (50 soru, 5 şık; dosya adı ‘İl müftü yardımcılığı’; mevzuat yaklaşık beşte bir: 657 izin hesabı, 4483 süreleri, disiplin, Anayasa, harcırah; genel kültür: eser-şehir), Diyanet Akademisi çevrimiçi vaizlik denemesi, hac-umre mülakat notları.
- **Yeni haritalar:** ilcemuftu, muftuyrd, egitimgorevlisi (50 soru/75 dk: Kur’an 4, Tefsir 4, Arapça 4, Kelam 5, Fıkıh 9, Hadis 5, Siyer 5, Mezhepler 1, Dinler 1, Genel Kültür 3, Mevzuat 9) · vaizlik (50/75: Kur’an 6, Tefsir 7, Arapça 6, Kelam 5, Fıkıh 9, Hadis 6, Siyer 4, Mezhepler 2, Dinler 1, Hitabet 4). genel-1 bu üç sınava bağlandı.
- **Yayımlanan denemeler:** ihtisas-1…5 (80’er; İHTİSAS TAMAM), ilcemuftu-1 (50).
- **Şık düzeni:** tools/kadem/sirala.py öncüllü soruların şıklarını kanonik sıraya koyar (Yalnız I → I, II ve III), “sırasıyla” sorularının şıklarını karıştırır; sonra dengele. Yazarken öncüllü soruların doğru cevabını çeşitlendir (her zaman “I, II ve III” olmasın). Kaynak metinler depo dışında /home/claude/src/ (oturum kapanınca kaybolur). Yayın: tools/kadem/yay.sh "mesaj" [dosyalar] (sw.js +1, commit, kadem ve main).
- **KALDIĞIM YER / sıra:** ilcemuftu 4–5 (2 ve 3 30. oturumda yazıldı) → vaizlik 1–5 → muftuyrd 1–5 → egitimgorevlisi 1–5 → murakip 2–5 → yurtdisi 2–5 → mevzuat 2–5 → arapca 1–5 → mufettis.json (2026 duyurusu: Anayasa, 633, 657, 4483, TCK, CMK, Türkçe, Arapça) → yeni sınavlar: hac-umre görevlisi mülakatı (klasör “umre görevi ve hac”), manevi danışmanlık.
- Kullanılmış konular (tekrar etme): ihtisas-1/2 ve ilcemuftu-1 sorularının köklerine `data/kadem/deneme/` dosyalarından bak.

- Yazım kuralı (kullanıcı): sorular zor, müfredata ve gerçek sınav kalıbına uygun; deneme_yaz.py denetimi: kolay ≤%10, zor ≥%40, öncüllü ≥%13, her yanlış şık açıklaması ≥15 harf. Akış: kaynak.txt → deneme_yaz.py → sirala.py → dengele.py → kontrol.py → harita.py → yay.sh.

## 28. oturum — 30 Kasım 2026 (Farsça YDS)
- **Kullanıcı kararı:** Farsça YDS Kadem’de DEĞİL; Farsça bölümünde ayrı kutucuk (**farsca.html › “Farsça YDS”** → `farsca-yds.html`). YDS Arapça’ya ne yapıldıysa (denemeler, kelime kartları, rehber, okuma metinleri, kelime temaları, konu konu çalışma) Farsça YDS’ye de yapılacak. Kadem’e geçici eklenen `ydsfarsca` sınavı silindi.
- **ÖSYM’den doğrulanan biçim:** 2026 e-YDS kılavuzu: 80 soru, 180 dk, yalnız doğrular sayılır; Farsça yalnız e-YDS (2026/3: 18 Nisan, 2026/11: 17 Ekim). Dağılım (2019-YDS/1 Farsça %10 kitapçığı): 1–6 kelime · 7–16 dil bilgisi · 17–26 cloze (2×5) · 27–36 cümle tamamlama · 37–42 çeviri (3 Fa→Tr, 3 Tr→Fa) · 43–62 okuma (5 parça × 4) · 63–67 diyalog · 68–71 yakın anlam · 72–75 paragraf tamamlama · 76–80 anlam bütünlüğünü bozan. (2016’da diyalog 4, yakın anlam 5 idi.) YDS Arapça’daki 4+4+3+3+3+3 okuma düzeni Farsça’da kullanılmadı.
- **Veri:** `data/yds-fa/banka.json` {pasajlar, sorular[{id fdN-NN, tip, dn, z, p?, q, k[5], d, a, ac[5]}], kelime[[fa,tr]], sozluk{}}. Her şıkkın ayrı açıklaması (`ac`) var (Arapça bankada yok).
- **Üretici:** `python3 tools/yds-fa/deneme_yaz.py kaynak.txt N` (biçim dosyanın başında; `¦` = nim-fasıla ZWNJ, ي/ك → ی/ک; dağılım, 5×4 okuma, 2×5 cloze, kolay ≤8, zor ≥52, açıklama ≥15 harf denetimi; doğru şıklar 16’şar; I–V şıkları sabit). Kaynak metinler depo dışında /home/claude/src/yfN.txt.
- **Sayfa:** `farsca-yds.html` (tek dosya): ana sayfa, denemeler (süreli/süresiz, soru haritası, yarıda kalanı sürdürme `fyds.yarim`), sonuç (tür bazında, açıklamalı cevap anahtarı), konu konu çalışma (anında doğru/yanlış + bütün şık açıklamaları), kelime kartları, sınav rehberi; parçalarda kelimeye dokununca anlam (banka kelime/sözlük) + Ferheng bağlantısı (`sozluk.html?dil=fa&q=`). sw.js: `data/yds-fa` önce ağdan.
- **Kadem’de kalan küçük iyileştirmeler:** kadem.html soru kökü/şıklarda Arapça-Farsça satırlar sağdan sola (`kokH`, `yon`); konusuz ama denemesi olan sınav sayfası; tools/kadem/sirala.py ve dengele.py I–V şıklarını sabit tutuyor; deneme_yaz.py `%` parça bloğu.
- **Yazılan denemeler: 1–10 (TAMAM)** — 800 soru (her denemede 56 zor, 24 orta, 0 kolay; doğru şıklar her harfte 16), 70 parça, 297 kelime kartı. Bankada id/parça/kök tekrarı yok; Arapça ي/ك yok.
- Kullanılmış okuma konuları: D1 Firdevsî, uyku-bellek, Nizâmiyeler, İran halısı, Tahran kirliliği · D2 Hâfız falı, Persepolis, Bîrûnî, kâğıt-ekran okuma, Nakş-ı Cihan · D3 İbn Sînâ Kânûn, Mevlânâ’nın göçü, Bam depremi, Harvard mutluluk araştırması, Hazar mersin balığı · D4 Tûsî-Merâga, Asya çitası, Mantıku’t-tayr, uzaktan çalışma, Sibirya turnası «Ümid» · D5 Reşîdüddîn, Sîstan 120 gün rüzgârı, mikrobiyota, Osmanlı’da Farsça, altın-tasarruf · D6 Şeyh Bahâî, Hürmüz adası, karar yorgunluğu, Meşrutiyet, iki dillilik · D7 Kâbusnâme, Lut çölü, bildirimler-dikkat, Tütün boykotu, Körfez incisi · D8 Goethe-Hâfız, Mescid-i Süleyman petrolü, D vitamini, köyden kente göç, Nâsır-ı Hüsrev · D9 Fuzûlî, Zagros meşeleri, gönüllülük, Kasr-ı Şirin, İsfahan bisiklet · D10 Tezkiretü’l-evliyâ, Hazar seviyesi, makine çevirisi, başkentin İsfahan’a taşınması, ekmek israfı.
- Cloze konuları: Gülistan, kanat · Hayyâm, heft-reng kaşı · Tebriz çarşısı, Yeldâ · Nizâmî, Gîlân pirinci · Kelîle ve Dimne, Si-o-se Pol · Sühreverdî, Fin bahçesi · Câmî, Ali Sadr mağarası · İbn Sînâ türbesi, çay · Siyasetnâme, kilim · Fîhi mâ fîh, Tahran metrosu.
- Yardımcı betikler (depo dışı, /home/claude/bin): uzat.py (15 harften kısa şık açıklamalarını uzatır), orta.py (zor sayısını 56’ya indirir). yay.sh artık itmeden önce origin/main üstüne rebase yapıyor (otomatik haber güncellemeleri main’e itiliyor).

### KALDIĞIM YER (28. oturum)
- Farsça YDS 1–10. denemeler bitti. Kullanıcı daha fazla deneme isterse 11’den devam: aynı araç, yukarıdaki konu listesini tekrarlama; okuma bölümünde **5 parça** olduğunu say (birkaç kez 4 yazıldı, araç yakaladı).
- Sıradaki büyük iş: YDS Arapça ile eşitlemek için: Farsça YDS’ye okuma metinleri (alan alan uzun metinler; farsca.html’deki akademik/İslami metinlerden ayrı), kelime temaları, parça sözlükleri (`sozluk` alanı) ve “Haber Farsçası” rehberi.

### Farsça YDS — uzun okuma metinleri (28. oturum, devam)
- Kullanıcı isteği: YDS Arapça’daki gibi **uzun okuma metinleri** (Arapça’da 16 alan × 5 uzun C1 metin = 80).
- **Araç:** `python3 tools/yds-fa/metin_ekle.py tools/yds-fa/metin/*.txt` → `data/yds-fa/metinler.json` {alanlar, metinler[{id, alan, baslik, fa_baslik, seviye C1, kelime, fa[], tr[], sozluk[[fa,tr]], sorular[{s, k[4], d, a(dayanak)}]}]}. Biçim dosyanın başında (tools/yds/c1 ile aynı; `¦` = ZWNJ). Kural: ≥250 kelime, ≥4 paragraf, ≥10 sözlük, ≥5 soru (4 şık + Farsça dayanak). Kaynak metinler **depoda**: `tools/yds-fa/metin/`.
- **Sayfa:** farsca-yds.html ana sayfada “Okuma metinleri” alan kutuları → `#/alan/<id>` → `#/metin/<id>` (Türkçesini göster, kelimeye dokununca metin sözlüğü/Ferheng, sözlük tablosu, anında geri bildirimli sorular + dayanak; okunanlar `fyds.metinOk`).
- **Alanlar (16, dosya 1’de tanımlı):** saglik, egitim, sosyal, edebiyat, bilim, cevre, ekonomi, tarih, din, hukuk, medya, sanat, felsefe, psikoloji, cografya, is.
- **Yazılanlar (16 metin, her alanda 1; ~280–340 kelime):** saglik: fa-antibiyotik · egitim: fa-konkur · sosyal: fa-hanevade · edebiyat: fa-sabk-hendi · bilim: fa-yapay-zeka-tib · cevre: fa-ab-mojazi · ekonomi: fa-tavarrom · tarih: fa-jondishapur · din: fa-vaqf (vakıf, Rab'-ı Reşîdî) · hukuk: fa-tafkik-qova (Montesquieu) · medya: fa-khabar-nadorost (MIT 2018 yanlış haber) · sanat: fa-nastaliq · felsefe: fa-ensan-moallaq (İbn Sînâ) · psikoloji: fa-ehmalkari (erteleme) · cografya: fa-qanat (Gonabad) · is: fa-dorkari (uzaktan/hibrit çalışma).

### KALDIĞIM YER (okuma metinleri)
- **32. oturumda 96’ya çıktı (bkz. aşağı).** **TAMAM (29. oturum): 16 alan × 5 = 80 metin** (dosyalar 1–20; 5–20 yeni, her biri 4 alan × 1 metin, ~320–420 kelime, 13–15 sözlük, 5 soru; yeni dayanakların hepsi metinden birebir). Kullanıcı isterse daha fazla metin 21-…txt’den devam; aşağıdaki konuları tekrarlama. (Eski not: 16 alanın hepsinde 1’er metin vardı; her alanı 5 metne tamamla.) Yeni dosyalar `5-…txt`, `6-…txt` diye eklenir (ör. dosya başına 4 alan × 1 metin ya da 1 alan × 4 metin); aynı id verilirse metin güncellenir. Yukarıdaki konuları tekrarlama.
- Dayanak (`=`) metinden birebir alınmalı (yeni metinlerde denetlendi; eski 6 dayanakta bilerek “...” kısaltması var).
- Her ekleme sonrası: `python3 tools/yds-fa/metin_ekle.py tools/yds-fa/metin/*.txt` → `bash tools/kadem/yay.sh "mesaj" data/yds-fa tools/yds-fa KADEM-NOTLAR.md`.
- **29. oturum (metinler 2–5):** dosya başına 4 alan × 1 metin. Plan (yazıldıkça ✓):
  - 5 ✓ saglik fa-vaksan (aşı, toplum bağışıklığı) · egitim fa-maktabkhane · sosyal fa-mohajerat-nokhbe (beyin göçü) · edebiyat fa-rudaki
  - 6 ✓ bilim fa-kharazmi · cevre fa-urmia · ekonomi fa-yarane (sübvansiyon) · tarih fa-manshur-kurosh (Kiros silindiri)
  - 7 ✓ din fa-taziye · hukuk fa-hoquq-kudak · medya fa-vaqaye (ilk gazete) · sanat fa-behzad
  - 8 ✓ felsefe fa-farabi-madine · psikoloji fa-dunning-kruger · cografya fa-yazd-badgir · is fa-pareto
  - 6–20 ✓ hepsi yazıldı. 9–12 ikinci tur: tuz/tansiyon, oyunla öğrenme, kahvehane, Nîmâ · CRISPR, yer çökmesi, kaynak laneti, Moğol-Nişabur · Nevruz, veri mahremiyeti, filtre balonu, zurhâne · Molla Sadrâ, büyüme zihniyeti, Demavend, toplantılar
  - 13–16 üçüncü tur: Râzî çiçek-kızamık, okuma yazma seferberliği, toplumsal güven, Kör Baykuş · Mirzâhânî, Hirkan ormanları, davranışsal iktisat, İpek Yolu kervansarayları · dört eyvanlı cami, seçim sistemleri, podcast, destgâh musikisi · Gazzâlî’nin şüphesi, marshmallow testi, Kandovan, Kaizen
  - 17–20 dördüncü tur: hareketsizlik, aralıklı tekrar, kent çeperi (hâşiyenişinî), Ferhengistan · uzay çöpü, mikroplastik, karz-ı hasen, Dârülfünun · fütüvvet, deniz hukuku/Hazar, veri gazeteciliği, çevgân · Theseus’un gemisi, seyirci etkisi, Mâsûle, girişimlerin başarısızlığı
- **32. oturum (metinler 21–…, beşinci tur; dosya başına 4 alan × 1, ≥320 kelime, 13–15 sözlük):** yazıldıkça ✓
  - 21 ✓ saglik fa-diabet (tip 2 diyabet) · egitim fa-pish-dabestani (Perry, Heckman) · sosyal fa-peyvand-zaif (Granovetter, zayıf bağlar) · edebiyat fa-parvin (Pervin İ‘tisâmî)
  - 22 ✓ bilim fa-gps-nesbiyat (GPS ve görelilik) · cevre fa-marjan (mercan ağarması) · ekonomi fa-gheyr-rasmi (kayıt dışı ekonomi) · tarih fa-chaldoran (Çaldıran 1514)
  - 23 ✓ din fa-ramazan (İran’da Ramazan gelenekleri) · hukuk fa-divan-keyfari (Uluslararası Ceza Mahkemesi) · medya fa-golha (Radyo Tahran ve Gülhâ) · sanat fa-sinama (İran sineması: Kiyarüstemî, Mecîdî, Ferhâdî)
  - 24 ✓ felsefe fa-teramva (tramvay ikilemi) · psikoloji fa-gharqegi (akış/flow, Csikszentmihalyi) · cografya fa-abyaneh (Ebyâne) · is fa-sherkat-khanevadegi (aile şirketleri)
  - **KALDIĞIM YER (32. oturum sonu):** 21–24 yazıldı → **16 alan × 6 = 96 metin**. Devam istenirse `25-saglik-egitim-sosyal-edebiyat.txt`’den (aynı dört alan sırası: 25 sağlık-eğitim-sosyal-edebiyat · 26 bilim-çevre-ekonomi-tarih · 27 din-hukuk-medya-sanat · 28 felsefe-psikoloji-coğrafya-iş). Yukarıdaki bütün konuları, deneme okuma ve cloze konularını tekrarlama. Denetim betiği (depo dışı, /home/claude/bin/kmetin.py) ≥320 kelime, 13–15 sözlük, 5 soru, dayanak birebir, sözlük kelimesi metinde mi diye bakıyordu; oturum kapanınca kaybolur, gerekirse yeniden yaz.

## 30. oturum — 30 Kasım 2026 (Namaz ve Kur'an, Diller, İlçe Müftülüğü 2–3)
- DİKKAT: main dalı kadem’in önündeydi (başka oturum Diller’i yaptı). Çalışmaya `git fetch origin main` ile main’den başla; yay.sh main’i kadem’e de iter.
- **Namaz ve Kur’an ekranı (index.html):** grup başlıkları (Kur’an, Namaz, İzle·Dinle, İlim·Haber) kaldırıldı; tek ızgara, 24 kutucuk (telefonda 3, 560px+ 4 sütun, satırlar tam dolu). Kutucuk: krem-altın degrade zemin, koyu yeşil daire içinde altın simge, serif ad. Üstteki “Mushaf” ve “Tefsirli okuma” devam satırları gizlendi (`#gDevam{display:none}`). Çocuk Köşesi yanına Arapça (Çocuk) ve İngilizce (Çocuk) eklendi.
- **Diller (diller.html):** YDS sekmesinde okuma metinleri artık sayfanın içinde (alan alan açılır liste; Arapça data/modern/modern.json, Farsça data/yds-fa/metinler.json; okunanlar işaretli) + Arapça kelime temaları. Eski YDS ana sayfaları kalktı: medrese.html#/yds ve #/yds/alan/… → diller.html#yds; farsca-yds.html#/ ve #/alan/… → diller.html#yds (`ydsDillere()`, `dillere()`). Alt sayfalarda geri düğmesi Diller › YDS’ye döner (deneme sayfası hariç: deneme listesine). Diller ana sayfasına “Çocuklar için” ve “Sözlükler” grupları eklendi (masaüstünde yalnız yan menüde görünüyordu).
- **Kadem:** ilcemuftu-2 ve ilcemuftu-3 (50’şer) yayımlandı. Kullanılan konular: istinsah heyeti, yedi kurrâ râvileri, Mekkî-Medenî ölçütleri, Ebû Müslim ve nesih, Taberî, Râzî, Hak Dini, el-İtkân/el-Burhân, iyyâke, tefâ‘ul/tefe‘‘ul, kâne haberi, lâ-yı nefy-i cins, Eş‘arî-Mâtürîdî farkları, selbî sıfatlar, adl, peygamber sıfatları, Te’vîlât, kahkaha/kusma, teyemmüm vakti, namazın vâcipleri, cuma sıhhat şartları, keffâret, zekât verilecekler, hac vâcipleri, miras (eş+oğul+kız), radâ‘ süresi, İbn Mâce ve kütüb-i sitte, tedlîs, şerhler, Tirmizî, Haşr 7, gazveler kronolojisi, Akabe, Hz. Ömer dönemi, Abdurrahman ed-Dâhil, Mûte, Kerrâmiyye, kutsal metinler, Sinan, eser-müellif (Atebe), İİT, 657 md. 104/126/127/55/108/11/125/29, DİYK 16 üye, Anayasa 2/24/101/136, 4483 md. 3 (D3) · vahyin geliş şekli, besmele/Kevser, mukattaa 29, mütecâniseyn, İbn Teymiyye Mukaddime, modern tefsirler, umûmu’l-lafz, Âl-i İmrân 7, hâl, tebtîl, levlâ, ism-i tafdîl, kaza-kader, rü’yet, Hârût-Mârût, Şerhu’l-Akāid, istidrâc, asr-ı sânî, kerahat vakti, seferîlik, kurban ortaklığı, fıtır vücubu, iddet (kur’), amel-i ehl-i Medîne, ribâ illeti, şehid, azîz, muhadram, musannef, tedvin, Buhârî Îmân 4, hicret, Usâme ordusu, Ebû Eyyûb, Talas, Hz. Peygamber’in eşleri, Zeydiyye, İznik Konsili, Ebüssuûd, türbeler, Şeyh Hamdullah.
- Görseller (bu oturum): Farsça ve Farsça YDS için 4 adet 1200×1200 tanıtım görseli (depo dışı, /home/claude/gorsel/kart.html’den üretildi; Farsça yazı tipi olarak yalnız DejaVu Sans vardı).

## 31. oturum — 30 Kasım 2026 (İlçe Müftülüğü 4–5)
- ilcemuftu-4 ve ilcemuftu-5 (50’şer) yayımlandı → İLÇE MÜFTÜLÜĞÜ 5 DENEME TAMAM. Kaynak: Masaüstü/vaiz vaizelik/“2025 yılı İl müftü yardımcılığı sınav soruları” (aslında 2025 İlçe Müftülüğü).
- Kullanılan konular (D4): Ebû Bekir cem‘i, mîm-i sâkin, son inen âyet (İbn Abbâs), sarfe-Nazzâm, Ebû Hayyân, vücûh-nezâir, tâbiûn ekolleri, Mâide 6 ercüleküm, istif‘âl talep, mef‘ûlün leh, muhtâr, innemâ, imkân delili, sebr-taksîm/in‘ikâs, va‘d-vaîd, kelam eser-müellif, ihânet, işâretü’n-nass, sehiv, keffâret, hayvan nisabı, vakfeden önce cima, baldız, vasiyet, ric‘î talak, Şâfiî-istihsan, mu‘dal, zayıf râvi eserleri, Muvatta’, din nasihattir, İbn Sîrîn-isnad, Hudeybiye, Hz. Osman dönemi, mihne, Mekke kronolojisi, Selçuklu savaşları, sefîrler, Kadıköy, cami-şehir, Muhammediyye, Börekçi, 657/105/133/135/125/28/104, 4483/9, Anayasa 101/129 · (D5) Kur’an’ın isimleri, med çeşitleri, İbnü’l-Cezerî şartları, Hişâm b. Hakîm, Vâhidî, Tercümânü’l-Kur’ân, el-Mühezzeb, Mukātil, lefîf, iki mef‘ûl, kad, taaccüp, kelâm-ı nefsî, Hanefî iman, Cehm, A‘râf, akılla vücûb, farz-vâcip, namaz farzları/selam, cem‘, tilâvet secdesi, öşür, veda tavafı, selem, mehir, gamûs, el-Müctebâ, sahabe eserleri, sahih şartları, hadis eser-müellif, muhtelifü’l-hadîs, Tebük üçlüsü, ridde, I. Velîd fetihleri, 3 Mart 1924, Ezher, Mürcie, mokşa, İznik medresesi, Sultanahmet, 1950 ezan, derece 3 yıl, 40 saat, Anayasa 68/174, 4483 suçüstü, yurt dışı teşkilatı, 657/48, 3628, 657/3.
- Uygulama boyutu (ölçüm): Play paketi el-mihrab-v6.aab ≈0,45 MB; çevrimdışı kabuk 52 dosya ≈2,3 MB; depo (git hariç) ≈470 MB, bunun 437 MB’ı data/ (hadis 217, fıkıh 127).
- Tanıtım görselleri (depo dışı): /home/claude/gorsel/kadem/1-4.html → kadem-1..4.png (1080×1350).
- **KALDIĞIM YER:** vaizlik 1–5 → muftuyrd 1–5 → egitimgorevlisi 1–5 → murakip 2–5 → yurtdisi 2–5 → mevzuat 2–5 → arapca 1–5 → mufettis → hac-umre, manevi danışmanlık.

## 32. oturum — 30 Kasım 2026 (indir düğmesi)
- **Kullanıcı isteği:** web sitesinde herkesin görebileceği bir “indir” düğmesi (insanlar uygulamayı kuramıyordu). Eski #instB yalnız okuyucu üst çubuğunda gizli simgeydi; yalnız Chrome sinyal verirse görünüyordu.
- **indir.js?v=1** (ortak): `beforeinstallprompt` varsa tek dokunuşla kurar; yoksa cihaza göre adım adım pencere (iPhone Safari/Chrome, Android Chrome/Samsung/Firefox, Instagram-Facebook-TikTok içi tarayıcı → “Tarayıcıda aç” + Android’de `intent://…package=com.android.chrome` bağlantısı + bağlantıyı kopyala, masaüstü Chrome/Edge/Safari/Firefox). Yüklü uygulamada hiçbir şey göstermez; `[data-indir]` öğeleri düğme olur; `#indirAdim` varsa adımlar oraya yazılır; `?indir` ile açılınca pencere kendiliğinden açılır; sw.js’i kaydeder.
- **index.html:** ana sayfa üst alanında ayarların yanında altın “Uygulamayı indir” (≤480px “İndir”) düğmesi (MutationObserver ile `.mh-sat`’a eklenir; yalnız tarayıcıda).
- **tanitim.html:** hero’da ve “Hemen başla”da büyük “⬇ Uygulamayı indir”, başlıkta “İndir” (≤420px gizli).
- **indir.html (el-mihrab.com/indir):** paylaşılabilir indirme sayfası: büyük düğme + cihaza göre elle ekleme adımları. Sosyal medyada bu bağlantı paylaşılmalı.

## 33. oturum — 1 Aralık 2026 (Ezan vakti, bildirim, kıble, cami, namaz kutucukları)
- **Vakit kaynağı Diyanet oldu (aladhan kalktı):** `functions/api/namaz/[[yol]].js` (/api/namaz/vakitler/<ilçe>) (Cloudflare Function) Diyanet’in ülke/il/ilçe listelerini ve ilçe vakitlerini verir (ezanvakti.emushaf.net aynası; olmazsa namazvakitleri.diyanet.gov.tr tablosu). Vakitler Ezan Vakti Pro/Semerkand ile aynı kaynak; **kullanıcı isteğiyle dakika düzeltmesi YOK**, birebir Diyanet. “Güneş” = Diyanet’in temkinli Gunes alanı.
- **vakit.js (window.MV, ortak):** konum `mihrab.loc` = {k:'d<ilçeID>', ilce, sehir, ulke, name, il, ilceAd, osmIlce?, lat?, lng?}; ham veri `mihrab.vk.ham`; diğer sayfalar için `mihrab.pt2` eski biçimde yazılır (ust.js, cami, kıble okur; `kible` alanı = Diyanet kıble saati, `hicri`). GPS → Nominatim → Diyanet listesinde il/ilçe eşleme (`nz()` Türkçe katlama); ilçe Diyanet’te yoksa il merkezi (ör. Kadıköy → İstanbul 9541, ekranda “Kadıköy · İstanbul vakti”). Elle seçici: Ülke › İl › İlçe (`MV.secici`). Eski konum biçimi (lat/lng) açılışta kendiliğinden ilçeye çevrilir; şehir yazılmış eski kayıt seçici ekranı gösterir. İnternet yok ve veri yoksa `ptCalc` (yerel hesap) yedek.
- **Ezan Vakti ekranı (index.html #vakit):** konum başlığı + Değiştir, miladi + Diyanet hicrî tarih, yeşil kart (gün yayı, geri sayım, ilerleme çubuğu, ramazanda “İftara/Sahurun bitmesine kalan”), 6 vakit satırı + her satırda zil (vakit sayfası: “vakit girince bildir”, “önceden hatırlat 5–60 dk”), “Vakit bildirimlerini aç” kartı, 31 günlük imsakiye, dinî günler, kaynak notu. Sağ üstte ayar paneli (bildirim ana anahtarı, vakit vakit tablo, deneme bildirimi, konum).
- **Bildirimler:** ayar `mihrab.vk.bil` {acik, Fajr:{v,o},…} (varsayılan 10 dk önce + vakitte; Güneş kapalı). Plan 14 gün, Cache Storage `mihrab-plan` / `/__vakit-plan`. Uygulama açık/arka plandayken sayfa zamanlayıcısı; kapalıyken Web Push: `functions/api/bildirim.js` (D1 `VAKIT_DB`, VAPID ilk istekte üretilir) + `tools/bildirim/worker.js` (her dakika cron). sw.js: push / notificationclick (`./?vakit` açar) / message. **Kurulum kullanıcıda bekliyor:** HESAP-KURULUM.md → “Namaz vakti bildirimleri” (D1 + Pages bağlantısı + Worker + cron). Kurulmadan da açık/arka planda çalışır.
- **Kıble (kible.html):** yeni kadran (Kâbe simgesi, hizalanınca yeşil hale + titreşim, ortada “sağa/sola X°”), **manyetik sapma düzeltmesi** (`functions/api/sapma.js` → NOAA WMM-2025; yoksa Türkiye için yaklaşık ~5,4–6,3°), kartlar: kıble açısı, Kâbe’ye uzaklık, kıble saati (Diyanet’in KibleSaati varsa o), güneş arkada.
- **Cami Bul (cami.html):** 4 Overpass sunucusu (12 sn zaman aşımı), az sonuçta aramayı 3→10 km’ye kendisi genişletir, 7 gün telefonda saklama, listede yön oku + yürüme süresi, üstte “Sıradaki vakit”.
- **Namaz ve Kur’an kutucukları:** sade/naif tarz (ince çizgi, yarı saydam zemin, açık yeşil/altın tonlu daire, ince simge). **Mushaf okumada âyet menüsündeki “Tefsir” düğmesi kaldırıldı** (Dinle, Meâl, Kopyala kaldı).
- Gizlilik sayfası vakit/bildirim kısmı güncellendi.
- Deneme: Playwright’ta sahte Diyanet cevaplarıyla (bin/vshot.py, depo dışı). Gerçek Diyanet bağlantısı sandbox’tan denenemedi; yayından sonra el-mihrab.com/api/namaz/vakitler/9541 açılıp bakılmalı.

## SIRADAKİ İŞ (34. oturum için — kullanıcı 1 Aralık 2026 03:26’da istedi)
**A. Ezan vakti bildirim ve konum**
1. ✓ (33. oturumda yapıldı: `o` dizi, varsayılan [30,20,10] + vakitte; ayar tablosunda 30/20/10/Vakitte sütunları, zil sayfasında 5–60 çoklu seçim) **Önceden hatırlatma çoklu olsun:** bir vakit için aynı anda **10, 20 ve 30 dakika önce** seçilebilsin (şu an tek seçim: `mihrab.vk.bil[v].o` sayı). Öneri: `o` → dizi (`[10,20,30]`), eski sayı kayıtları diziye çevrilsin; zil sayfasında çoklu seçim düğmeleri (10/20/30 + 5/15/45/60), ayar tablosunda “Önce” sütunu çoklu; `plan()` her biri için ayrı bildirim (`tag` sonuna dakika). Varsayılan: 10 dk önce + vakitte.
2. ✓ (33. oturumda yapıldı: önce hassas GPS 12 sn, olmazsa ağ konumu; Nominatim zoom=14 → olmazsa BigDataCloud; köy/mahalle adı başlıkta; `MV.konumHata()` açık hata mesajları) **Konum tespiti sağlam olsun:** “Bulunduğum yeri bul” her telefonda çalışsın — izin reddi/zaman aşımı/düşük doğrulukta açık uyarı, `enableHighAccuracy` önce, olmazsa ağ konumu; Nominatim’e `zoom=14` ile köy/mahalle adı; Nominatim cevap vermezse ikinci yol (ör. BigDataCloud reverse-geocode-client, anahtarsız) ve en son il/ilçe seçici. Bulunan köy/mahalle adı ekranda görünsün (şu an `l.yer` kaydediliyor ama gösterilmiyor).
3. ✗ **KARAR (kullanıcı, 1 Aralık 03:33): “köy sorunluysa yapma” → yapılmadı; vakitler Diyanet’le birebir kalır.** (Eski not:) **“Köyüne kadar dakika-saniye düzgün”:** Diyanet yalnız ilçe (çoğu yerde il merkezi) vakti yayımlıyor. Kullanıcı köy düzeyinde doğruluk istiyor. Seçenek: Diyanet vakti esas kalsın (Ezan Vakti Pro ile birebir), ayarlarda “Konumuma göre hassas vakit” açılırsa köyün koordinatıyla Diyanet yöntemiyle (imsak 18°, yatsı 17°, temkin: güneş −7, öğle +5, ikindi +4, akşam +7 dk; ikindi Şâfiî gölge) hesaplansın ve ilçe vaktinden farkı gösterilsin. **Önce kullanıcıya hangisini istediğini sor** (Diyanet’le birebir mi, köy koordinatına göre mi); ikisi aynı anda “birebir Diyanet” olamaz. Geri sayım saniyeli zaten.
4. ✓ Uygulama kapalıyken bildirim KURULDU (1 Aralık, Claude tarayıcıdan): D1 `el-mihrab-vakit`, Pages `VAKIT_DB`, Worker `el-mihrab-bildirim` Workers Builds ile GitHub’dan (kök /tools/bildirim, main; cron `* * * * *`). Sahte abonelikle denendi: plan satırı dakikasında işlenip silindi. Not: `/api/...` uçlarına bot araçları (WebFetch) 4xx/5xx alıyor; gerçek tarayıcıdan çalışıyor.
- Not: Aynı saatlerde başka bir oturum Android uygulamasına (TWA) yerel bildirim paneli ekledi (android/…/Vakit*.java, commit f25099f); index.html’e de dokundu.
- Not: Cloudflare’de `/api/vakit` yolu ve `?t=` sorgu parametreleri dışarıdan ulaşmıyor (bilinmeyen bir kural); bu yüzden uç nokta `/api/namaz/<tür>/<id>` (yol biçimi). Yeni uç noktalarda sorgu parametresi yerine yol kullan.

**B. Kadem eksik denemeler** (27. oturumdaki kural: her sınava en az 5 deneme; zor, müfredata ve gerçek sınav kalıbına uygun; akış kaynak.txt → tools/kadem/deneme_yaz.py → sirala.py → dengele.py → kontrol.py → harita.py → yay.sh; tek tek, paralel ajan yok)
- Mevcut sabit denemeler (1 Aralık): dhbt 5, mbsts 30, ihtisas 5, ilcemuftu 5 ✓ · murakip 1, yurtdisi 1, mevzuat 1 · **hiç yok:** vaizlik, muftuyrd, egitimgorevlisi, arapca, aday, kbys, kurumici, gys · dosyası yok: diyk, diu, mufettis, musavir.
- Sıra (27. oturum planı): **vaizlik 1–5 → muftuyrd 1–5 → egitimgorevlisi 1–5 → murakip 2–5 → yurtdisi 2–5 → mevzuat 2–5 → arapca 1–5 → mufettis.json** (2026 duyurusu: Anayasa, 633, 657, 4483, TCK, CMK, Türkçe, Arapça) → aday, kbys, kurumici, gys.
- Kullanılmış soru köklerine `data/kadem/deneme/` dosyalarından bak; tekrar etme.

## 34. oturum — 1 Aralık 2026 (kalıcı vakit bildirimi, vaizlik)
- A1–A2 aynı anda çalışan başka bir oturumda yapıldı (69ed60e). A3 için kullanıcı kararı: **yalnız Diyanet birebir**; köy koordinatına göre hesap EKLENMEYECEK.
- **Bildirim panelinde sürekli duran vakitler (Android, Ezan Vakti Pro gibi):** yerel kod `android/app/src/main/java/app/elmihrab/quran/` — VakitVeri (SharedPreferences “vakit”: acik, ilce, ad, g{YYYYMMDD:[6 saat]}, t; indirme: el-mihrab.com/api/namaz/vakitler/<id> → ezanvakti.emushaf.net), VakitBildirim (kanal `vakit_sabit` IMPORTANCE_LOW, ID 7001, ongoing; küçük görünüm 6 sütun + başlıkta geri sayım kronometresi, büyük görünüm “X vaktine kalan” + kronometre; şimdiki vakit kalın + yeşil zemin; sıradaki vakitte AlarmManager ile yenilenir, kesin alarm izni yoksa yaklaşık), VakitAlici (açılış, güncelleme, saat/dilim değişimi, alarm; ≤8 gün kalınca indirir), VakitAyarActivity (görünmez; `elmihrab://vakit?ac=1&ilce=&ad=&g=YYYYMMDD+6×HHMM,…`; Android 13+ bildirim izni; bir kez “Alarm ve hatırlatıcılar” ayarı).
- Web (index.html): `vkTWA()` (document.referrer android-app://app.elmihrab.quran → `mihrab.twa`), `vkSabitGonder(ac)` intent:// bağlantısı + `S.browser_fallback_url=…?vakit&eski=1` (eski uygulamada “Play Store’dan güncelleyin”), kayıt `mihrab.vk.sabit` {acik, ilce}. Vakit ayarlarında “Bildirim panelinde vakitler” anahtarı, vakit ekranında “Vakitleri bildirim panelinde göster / güncelle” kartı; konum değişince kendiliğinden yeniden gönderir.
- CI derlemesi başarılı (android.yml). **Play’e yüklemek için** yükleme anahtarıyla (el-mihrab-anahtar.zip) imzalanmış yeni .aab gerekiyor; kullanıcıdan anahtar gelmedi.
- **Kadem vaizlik-1** (50) yayımlandı. Kullanılan konular: iklâb/idgâm-ı misleyn/izhâr-ı şefevî, Latince ilk tercüme (Ketton), fetret-Müddessir, i‘câz müellifleri, seb‘u’t-tıvâl, vakıf işaretleri · mübhemât (Süheylî), tefsir yönelimleri (Cessâs Hanefî), Âyetü’l-kürsî, Bintüşşâtî/Emîn el-Hûlî, nesih çeşitleri, Fâtiha’nın isimleri, isrâiliyât · ecvef-yâî, mastarlar (tefa‘‘ul), müştak isimler, إِنَّ muahhar isim, istisnâ nasbı, münâdâ · hudûs/imkân/inâyet delilleri, tefvîz, irhâs, ahiret (Ehl-i sünnet), kesb · vaz‘î hüküm, tâli deliller, beş temel kaide, gusül farzları (Hanefî), sâhib-i tertip, teşrîk 23 vakit, itikâf, kira binası zekâtı, nikâh şahit · lafzî mütevâtir, mürsel/munkatı‘, ta‘dîl lafızları, hadis edebiyatı türleri, kabir ziyareti neshi, takrîrî sünnet · Medine Yahudileri, Abbâsîler, Satuk Buğra Han, Süleymaniye · Hâricî kolları, tarikat pîrleri · Tanah · hutbe (Hanefî), Hz. Ali “anlayacakları şekilde”, ethos, vaazda zayıf hadis.
- **Kadem vaizlik-2** (50) yayımlandı. Konular: râ ince/kalın, kıraat eserleri (Tayyibe), Şûrâ 51 vahiy şekilleri, nokta-hareke tarihi, aksâm, fevâsıl-seci · Mâtürîdî tefsir-te’vil, esbâb-ı nüzûl sîgaları, Kurtubî, mecaz inkârı, Türkiye tefsirleri (Bilmen), Asr-Şâfiî, En‘âm 82 · rubâî mücerred, muzâaf fekk, قِيلَ meçhul, nâib-i fâil, sayı-ma‘dûd, mef‘ûl-i mutlak (تَكْلِيمًا) · Nesefî bilgi sebepleri, esmânın tevkîfîliği, melek görevleri, iman-amel (Mürcie), Gazzâlî’nin üç meselesi · mefhûm-i muhâlif, zâhirü’r-rivâye, mâ-i müsta‘mel, mesh süresi, cenaze (Fâtiha), bayram zevâid tekbirleri, hata ile oruç, temettu-kıran hedyi, kız+anne+baba mirası · Kütüb-i sitte (Nesâî el-Müctebâ), azîz, merfû-mevkûf-maktû‘/kudsî, sahîfeler (Hemmâm), en-Nihâye, sahâbenin adaleti · Hilfü’l-fudûl, Sevîk, Hz. Ali dönemi, Emevîler (Kerbelâ) · İmâmiyye-Zeydiyye, Bâbîlik · Budizm · hutbe sünnetleri, İbn Mes‘ûd (bıktırmama), Nahl 125, Veda Hutbesi.
- **KALDIĞIM YER:** vaizlik 3–5 → muftuyrd 1–5 → egitimgorevlisi 1–5 → murakip 2–5 → yurtdisi 2–5 → mevzuat 2–5 → arapca 1–5 → mufettis → aday, kbys, kurumici, gys. Kaynak metin depo dışında /home/claude/src/vzN.txt.
- **Kıble (1 Aralık 03:55, kullanıcı Ezan Vakti Pro ekranını örnek gösterdi):** kible.html EVP düzeninde yeniden yapıldı: üstte turkuaz halkalı ok + “Sola/Sağa dönün / Kıbleye dönüksünüz”, sabit kırmızı üst çizgi, dönen kadran (çentikler, dik duran K D G B, iç halkalar, kıble yönünde Kâbe ve kırmızı ok), büyük anlık derece, Kıble Açısı/Saati/km, sol altta doğruluk çubukları (oynamaya göre yeşil/sarı/kırmızı, kırmızıda “8 çizin” uyarısı), sağ altta Google Qibla Finder bağlantısı (“Harita”). **Girer girmez çalışır:** `requestPermission` varsa önce kendiliğinden denenir (yeni Chrome dokunmadan izin verir), olmazsa (iPhone) “Pusulayı başlat” düğmesi çıkar. Önemli hata dersi: SVG `<g>`’ye CSS `transform-origin` verilirse `rotate(a 200 200)` kayar — kullanma.
- **Kıble düzeltmesi (04:04, kullanıcı “çalışmıyor” dedi):** Pusula artık üç kaynağı aynı anda dinler: `deviceorientationabsolute`, `deviceorientation` (iOS webkitCompassHeading / absolute) ve Chrome `AbsoluteOrientationSensor` (kuaterniyondan yön). İzin isteğini beklemeden hemen dinlemeye başlar (Chrome’da `requestPermission` var ama dokunuşsuz cevap vermeyebiliyordu → eski sürüm “hazırlanıyor”da kalıyordu). 1,5 sn veri yoksa “Pusulayı başlat”, 5 sn yoksa nedenini yazar. Kadran konumsuz da döner. Konum: kayıtlı → hızlı ağ konumu (6 sn) → hassas GPS; hiçbiri yoksa seçili ilçe adından (Nominatim search) yaklaşık. Gri “Pusula: …” satırı hangi kaynağın çalıştığını gösterir (kullanıcı hata bildirirse bunu sor).

## 35. oturum — 1 Aralık 2026 (vaizlik 3–5 ve devamı)
- **Kadem vaizlik-3** (50; 25 zor) yayımlandı. Konular: med-i lâzım harfî müsakkal (الٓمٓ), âyet/sûre tertibi + Neml besmelesi, Beytü’l-izze (İbn Abbâs), kıraat-i seb‘a (Ya‘kûb), Rahmân nakaratı 31, en uzun âyet/en kısa sûre · Beyzâvî-Keşşâf, işârî tefsirler, Bakara 37/A‘râf 23, ahkâm tefsirleri–mezhep, Râgıb Müfredât, Bakara 256 sebebi, Bakara 187 Adî b. Hâtim · ifʿilâl (اِسْوَدَّ), misâl emri (صِلْ), nisbet temyizi, lafzî izâfet, “leyse’ş-şedîd” çevirisi, müzâriyi cezmedenler · mucize şartları, Kur’an’da adı geçmeyen (Hızır), zelle, kabir-şefaat-mîzan-aslah, kelamın adları (ilm-i hilâf) · Hanefî abdest bozanlar, mesbûk, vitir kunutu, fidye, çocuğun zekâtı/öşür/borç, Arafat vakfe zamanı, kurban yaşları, kefâet, sedd-i zerâi · hasen li-gayrihî, müdrec, Bulûğu’l-merâm, muksirûn, innema’l-a‘mâl, Câbir’in Şam rıhlesi · Bedir esirleri, Hendek, Ömer b. Abdülazîz, Hıttîn · usûl-i hamse, Kaderiyye · Talmud · “Müflis kimdir”, Yûsuf 111 kıssa, mukaddime, “yessirû”.
- **Kadem vaizlik-4** (50; 25 zor) yayımlandı. Konular: vakf-ı kabîh (Nisâ 43), arza-i ahîre, idgâm-ı mütekāribeyn (قُلْ رَبِّ), sûrelerin diğer adları, Zehrâveyn/Hâmîmler/Tavâsîn, Venedik basımı · mevzûî tefsir, İbn Kesîr, Cürcânî nazm–Keşşâf, Bakara 240/234 neshi, Bakara 17-20 temsilleri, makbul re’y şartları, Vâkıa 79 · لَمْ يَرْمِ, قَائِلٌ, haberin takdimi, nekre (كِتَابُ رَجُلٍ), zarf–mef‘ûlün bih, Zâriyât 56 meali · sıfat-ı nefsiyye, tekvîn (Mâtürîdî), büyük alametler, keramet, mukallidin imanı · mushaftan okumak (Ebû Hanîfe), teravih, cenaze rükünleri, oruçta niyet zamanı, nisap gramları, ihramda koku, hul‘, mirasa engeller, âmmın delaleti · mütâbi‘/şâhid, ricâl eserleri (Fethu’l-Bârî değil), müsned, Râmhürmüzî, “lâ yü’minu ehadüküm”, mevzû alametleri · Fil olayı, Tâif–Addâs, hicretin 1. yılı (kıble 2. yıl), Kutadgu Bilig · İsmâiliyye–Fâtımîler, Eş‘arî · Hinduizm · hutbeyi kısa tutmak (Müslim), irticâl, vurgu, Lokmân 18-19.
- **Kadem vaizlik-5** (50; 25 zor) yayımlandı → **VAİZLİK 5 DENEME TAMAM**. Konular: Lafzatullah lâmı, Hafs sekteleri, Bi’r-i Maûne kurrâsı, vahiy kâtipleri (Bilâl değil), Kur’an’da adı geçen sahâbî (Zeyd), tehaddî (Hûd 13 on sûre) · Medine ekolü (Übey), Kehf kıssaları, isrâiliyât râvileri, Bikāî münasebet, ref‘u’l-haraç âyetleri, Zemahşerî–mukattaa, Nisâ 129 · if‘âl ta‘diye, mehmûz emirler (سَلْ), bedel-i ba‘z, يُجْزَ cezmi, mâ-yı Hicâziyye, “ekser tebessümen” çevirisi · temânu‘, haberî sıfat, cinler, berzah, hidâyet–dalâlet · affedilen necâset, kıraat miktarı (Ebû Hanîfe–İmâmeyn), îmâya gücü yetmeyen hasta, orucu bozanlar (sürme/kusma/misvak/burun), zekâtta temlik, umre, kurban vakti, şuf‘a, mekruh-ı tahrîmî · münâvele, Nevevî Erbaûn (42), şerh eşleştirme (Tuhfetü’l-ahvezî), sahâbî tanımı, tağyîr-i münker, muallak · ilk Müslümanlar, Habeşistan hicreti, âmü’l-cemâa, Yavuz’un Mısır seferi · gaybet-i kübrâ, Tahâvî · 1054 ayrılığı · kavl-i leyyin, hutbe–vaaz farkı, üç kez tekrar, ad hominem.
- **Kadem muftuyrd-1** (50; 21 zor) yayımlandı. Konular: ihfâ-i şefevî, Kûfe sayımı 6236, vahyin sözlük anlamları (arı/Mûsâ’nın annesi/gökler), Hicr 9 · İbn Abbâs’tan en zayıf yol (Kelbî), Âlûsî Rûhu’l-meânî, Abese sebebi, Enfâl 65/66 neshi · نِعْمَ mahsûs bi’l-medh, ism-i âlet, ثُمَّ, Ra‘d 11 meali · lâ hüve ve lâ gayruhû, resûl-nebî, suhuf sayıları, maktûlün eceli, aklî mucize · Şâfiî abdest farzları, teyemmüm (Hanefî), ezan hükmü, cemaat (Hanefî–Hanbelî), bayramda oruç, ticaret malı arsa, mîkâtlar (Yelemlem), mehr-i misil, delâletü’n-nass · kütüb-i tis‘a, manevî mütevâtir (duada el), “et-tuhûru şatru’l-îmân”, Ebû Hüreyre’nin adı, Sahîh-i Müslim · Halîme/Benî Sa‘d, Ficâr, Uhud, Kıbrıs fethi, Akşemseddin · Harûriyye · Zerdüştlük · GK: Divriği, Safahat, Sahn-ı Semân · Mevzuat: 633 md.1, Anayasa 4, 70/128, 657 md. 4, 13, 102, 94; 4982 (15/30 iş günü), Resmî Yazışma gizlilik dereceleri.
- **Kadem muftuyrd-2** (50; 21 zor) yayımlandı. Konular: med-i muttasıl, en çok anılan peygamber (Mûsâ), Verş rivayeti, kalkale · Fî Zılâl, Hucurât 6 (Velîd b. Ukbe), İsrâ 24 istiare, Mişkâtü’l-envâr · hemze-i vasl, cem-i müzekker mülhakları, vâv-ı hâliyye, “hayruküm men teallem” · ihsâ (99 isim), hüsün-kubuh (Mâtürîdî), kabir sorgusu, iman-ı icmâlî, müteahhirîn (Gazzâlî) · hayız süresi, namazın şartları, cumanın farz olmadığı kişi (yolcu), cebîreye mesh, zekâtın sekiz sınıfı/müellefe, açık havada hilal, kudûm tavafı, velisiz nikâh (Ebû Hanîfe), mudârebe · âlî isnad, mürselin hücciyeti, Zerkeşî el-İcâbe, “lâ yüldeğu’l-mü’min”, cerh-i müfesser · elçiler-hükümdarlar, Hz. Peygamber’in çocukları, Mekke fethi, Bağdat (Mansûr–Hülâgû), Nasrîler · Vâsıl b. Atâ · Sihizm · GK: Risâletü’n-nushiyye, Keşfü’z-zunûn, Seyahatnâme · Mevzuat: Anayasa 10, 3071 (30 gün), 657 md. 7, 21, 26, 27, 36, 54-56, 64.
