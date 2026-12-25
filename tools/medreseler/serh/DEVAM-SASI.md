# Usûlü’ş-Şâşî (fıkıh usulü): başlangıç notu

Hanefî usulünün ilk ders kitabı; `medreseler-veri.js`’te anahtarı `sasi`, geniş şerhi yok. **Kırk Hadis bittikten sonra, ayrı sohbette** yazılır. Dal: `sasi` (son `main`’den; `SERH-DILI.md` ile bu dosya `main`’de yoksa `erbain` dalından alınır).

## Önce oku
Bu dosya, **`SERH-DILI.md`** (bağlayıcı), `KOMUT.md` (satır biçimi ve doğruluk).

## Kaynak
- Asıl metin: el-Mektebetü’ş-Şâmile, kitap 6302 (`https://shamela.ws/book/6302/1`), ilk sayfası s. 13. Dijital metinde kelime ve hemze hataları var (ör. «الأ قسام»); ikinci bir nüshayla karşılaştırılır. Hareke elle konur. Uygulamada `metin/sasi.json` yok, eklenecek.
- Şerh: Usûlü’ş-Şâşî’nin kendi şerhleri aranır (Fusûlü’l-havâşî, Umdetü’l-havâşî, Ahsenü’l-havâşî); bulunamayan şerhe atıf yapılmaz. Destek: Usûlü’s-Serahsî, Keşfü’l-esrâr, Nûru’l-envâr. Yalnız gözle okunan sayfaya dipnot konur.
- Müellif ve vefatı ihtilaflıdır (uygulamada “Nizâmeddîn eş-Şâşî, IV/X. yy, kesin değil”; Şâmile “Ebû Ali eş-Şâşî” der). İhtilaf mukaddimede söylenir, kesin yazılmaz.

## Kuruluş
Kitabın kendi sırası ve fasılları: Kitap (hâs, âmm…), Sünnet, İcmâ, Kıyas. **Her fasıl kendi ünitesidir**; uzun fasıl kendi içinde bölünür, ayrı fasıllar birleştirilmez. Her öbek: metin → tercüme → şerh. Şerhte: terimin lugat ve ıstılah mânâsı, kaide, müellifin verdiği fıkıh misalinin adım adım çözümü, Şâfiî ile ayrıldığı yer ve sebebi, dipnotlar. Ünite sonunda özet, temrin, soru.

## Sıra
1. Metnin tamamını hazırla, ünite listesini çıkar, bu dosyaya yaz. 2. İlk üniteyi yaz, ekranda kontrol et, sonra durmadan devam et. 3. Birkaç ünitede bir kaydet ve gönder; nerede kalındığını buraya yaz. 4. Bitince kitabı hızlıca ikinci defa baştan sona oku, PDF’in bütün sayfalarına bak. 5. `medrese.js` > `CALISMALAR`’da fıkıh usulü rafı yok; `['usul', 'Fıkıh usulü', 'أصول الفقه', …]` satırı açılır, `kayit.py sasi usul ar "Usûlü’ş-Şâşî" "أصول الشاشي"`. 6. **`main`’e yalnız kullanıcı onayıyla.**

## Durum: BİTTİ (25 Aralık 2026)
70 ünite, 514 dipnot; kitap ikinci defa okundu, PDF’in 626 sayfasına bakıldı. Fıkıh usulü rafı açıldı, `sw` v1149.
- Ünite kaynakları `tools/medreseler/kaynak/sasi-unite/NN.txt`; derleyen ve dipnotu denetleyen `tools/medreseler/kaynak/sasi-kur.py`, sonra `serh.py sasi`, `pdf_serh.py sasi …`. Yalnız ünite dosyaları düzeltilir, `serh/sasiN.txt` elle değiştirilmez.
- Metin notları (nüsha farkı, tamamlanan ibareler): `tools/medreseler/kaynak/sasi-notlar.txt`.
- Kitabın kendi şerhleri bulunamadı; onlara atıf yoktur. Dipnotlar Serahsî, Merginânî, Zeylaî, Kâsânî, İbn Âbidîn, Teftâzânî, Abdülazîz el-Buhârî gibi okunan sayfalaradır.
- Hocaya sorulacak ibareler: 26, 55, 56, 62 ve 69. derslerin “Dikkat / Kaide ve istisna” notları.

### Üniteler
1. Mukaddime: fıkhın dört aslı
2. Hâs ve âmm faslı (1): Hâs
3. Hâs ve âmm faslı (2): Âmm
4. Mutlak ve mukayyed
5. Müşterek ve müevvel
6. Hakikat ve mecaz
7. Hakikatin kısımları ve mecazın hakikate halef oluşu
8. İstiârenin yolu
9. Sarih ve kinaye
10. Karşılıklı kavramlar (1): Zâhir ve nas
11. Karşılıklı kavramlar (2): Müfesser ve muhkem
12. Karşılıklı kavramlar (3): Hafî, müşkil, mücmel, müteşâbih
13. Lafızların hakikatinin terk edildiği yerler (1): Örf ve sözün kendisi
14. Lafızların hakikatinin terk edildiği yerler (2): Sözün gelişi, konuşan ve mahal
15. Nassların delâlet yolları (1): İbâre ve işaret
16. Nassların delâlet yolları (2): Delâlet
17. Nassların delâlet yolları (3): İktizâ
18. Emir (1): Tarifi ve sîgası
19. Emir (2): Mutlak emrin mûcebi
20. Emir (3): Emir tekrar gerektirir mi
21. Me’mûrun bih (1): Vakte bağlı olmayan
22. Me’mûrun bih (2): Vakte bağlı olan
23. Me’mûrun bih (3): Emredilenin güzelliği
24. Vâcibin yerine getirilmesi (1): Edâ
25. Vâcibin yerine getirilmesi (2): Kazâ
26. Nehiy (1): Nev‘ileri ve mûcebi
27. Nehiy (2): Meseleleri
28. Nassların muradını tanıma (1): Doğru yollar
29. Nassların muradını tanıma (2): Zayıf istidlâller
30. Mânâ harfleri (1): Vâv
31. Mânâ harfleri (2): Fâ
32. Mânâ harfleri (3): Sümme
33. Mânâ harfleri (4): Bel
34. Mânâ harfleri (5): Lâkin
35. Mânâ harfleri (6): Ev
36. Mânâ harfleri (7): Hattâ
37. Mânâ harfleri (8): İlâ
38. Mânâ harfleri (9): Alâ
39. Mânâ harfleri (10): Fî
40. Mânâ harfleri (11): Bâ
41. Beyan çeşitleri (1): Beyân-ı takrîr
42. Beyan çeşitleri (2): Beyân-ı tefsîr
43. Beyan çeşitleri (3): Beyân-ı tağyîr ve ta‘lîk
44. Beyan çeşitleri (4): İstisna ve benzerleri
45. Beyan çeşitleri (5): Beyân-ı zarûret
46. Beyan çeşitleri (6): Beyân-ı hâl
47. Beyan çeşitleri (7): Beyân-ı atıf
48. Beyan çeşitleri (8): Beyân-ı tebdîl, nesih
49. İkinci bahis: Sünnet — Haberin kısımları
50. Râvinin kısımları
51. Haber-i vâhidle amelin şartı
52. Haber-i vâhidin hüccet olduğu dört yer
53. Üçüncü bahis: İcmâ
54. Ayrım yapanın bulunmaması
55. Müctehide vâcip olan
56. İki delilin tearuzu
57. Dördüncü bahis: Kıyas ve hücceti
58. Kıyasın sahih olmasının şartları
59. Şer‘î kıyas: nas ve icmâ ile bilinen illet
60. Kıyasın hükmü ve re’y ile bulunan illet
61. Kıyasa yöneltilen itirazlar: mümânaat ve kavl bi-mûcebi’l-ille
62. Öteki itirazlar: kalb, aks, fesâd-ı vaz‘, nakz, muâraza
63. Hüküm, sebep ve illet
64. Sebebin illet hükmünde olması ve onun yerine geçmesi
65. Hükümlerin sebepleri: namazın sebebi
66. Öteki ibadetlerin sebepleri
67. Mâniler
68. Farz, vâcip, sünnet, nâfile
69. Azîmet ve ruhsat
70. Delilsiz ihticâc
