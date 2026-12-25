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
