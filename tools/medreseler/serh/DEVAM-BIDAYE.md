# Bidâyetü'l-müctehid: kalınan yer

Komut: `KOMUT-BIDAYE.md` (aynen). Dal: `claude/sira-bidaye`. Silme yok (sahibinin onayından sonra, kitap bitince).

## Durum
- TAM İKİNCİ OKUMA (sahibi "Oku" dedi, 31 Aralık): metin ile tercüme yan yana baştan sona okunuyor. Okunan: okuma dosyası 000–124 (TAMAMI). Düzeltilen: 20 (kunut duası “bize”), 34, 35, 38, 44, 45, 46, 49, 50, 58, 60, 61, 64, 65, 68, 69, 79, 82, 83, 86, 90, 91, 93, 94, 96, 101, 104, 108, 109, 115, 116. Düzeltmeler ünite dosyasında yapılır; sonunda kurma, PDF'nin değişen ciltleri ve yayın.
- ŞERH GENİŞLETME (BİTTİ, yayın sw v1277, `PDFS.bidaye:4`): sahibi İtikâf örneğini (40.txt) beğendi: "Hepsini böyle et… Şerhi yaz ama uzun olmasın, bu bana attığın güzeldi." 13. dosyadan 116’ya kadar hepsi bu ölçüde genişletilir, bitince yayınlanır. Uzun bölümler mesele mesele `bs:` ile ayrılır, şerh meselenin altına düşer; zor kelime açıklanır, ihtilafın sebebi sade anlatılır, her notta dipnot. Kaynak olarak uygulamadaki Fethu bâbi’l-inâye, Muhtâr, Şâfiî ve Mâlikî kitapları da kullanılabilir (sahibinin sözü). BİTEN: 13–116.
- İKİNCİ OKUMA BİTTİ, yayın sw v1275 (PDF `PDFS.bidaye:3`; `?v=2` adresinde eski 3. cilt önbellekte kaldı). Harekeler ayrıca denetlenmedi.
- KİTAP BİTTİ (sw v1273): 117 ünite. Mukaddime `bidaye-unite/0.txt`, `00.txt` rumuz tablosudur; sitede ünite numarası dosya numarasından bir fazladır. PDF 5 cilt (`bidaye-unite/ciltler.txt`), `CHROME=… python3 bidaye-pdf.py <1..5>`; metin değişirse PDF yeniden üretilir. Kalan: Fıkıh bölümüne sahibiyle birlikte bakmak.
- Örnek aşaması bitti: 1. ünite (1/13–1/17) ve ondan çıkan 4 Fıkıh meselesi (abdestin farz oluşu, niyet, elleri yıkamak, mazmaza ve istinşâk).
- 1. ünite ve Fıkıh meseleleri yayında (sw v1269). Sahibi "kitap bitene kadar durmadan devam et" dedi.
- Sahibinin sözü (31 Aralık): Fıkıh bölümü ilk hâlinde kalır, HİÇ dokunulmaz; yalnız kitap yazılır, Fıkıh’a kitap bitince bakılır. `bidaye-fikih.py` ÇALIŞTIRILMAZ, `bidaye-fikih/` yazılmaz (01, 02 duruyor).
- Biten üniteler: `kaynak/bidaye-unite/`daki son numaraya bak.
- Sahibinin sözü (31 Aralık, 9. üniteden sonra): "Şerhte veya haşiyede âyet ya da hadis yoksa sen ekleme" → 10. üniteden sonra `or:` ve `hd:` satırı YAZILMAZ; âyet ve hadis ancak metinde ya da dipnotlu kaynağın kendi sözünde varsa anılır. Bidâye’de Ezber adımı ve temrin YOK (`medreseler.js` TEKADIM). Her ünitenin sonunda toplayıcı özet (`oz:` maddeleri). Şerh gerektiği yerde geniş, dipnotlar bol; her meselede ihtilafın iki tarafı açıklanır. Üniteler konuya göre bölünür, uzun olabilir (plan 10. üniteden itibaren birleştirildi).
- Sahibinin sözü (12. üniteden sonra): "Şerh o kadar uzun da olmasın… gerekli yerde, izaha ihtiyaç duyulacak olan yerde verilsin… Kitabı bitir. En son bittiği zaman hepsini yayınlarsın." → 13. üniteden itibaren şerh KISA: yalnız anlaşılması güç yer, terim ve metinle mezhep kitabının ayrıldığı yer; mezhep notu her meselede bir satır. Yayın yalnız kitap bitince.
- Plan: `../kaynak/bidaye-plan.md` (264 birim). 130 bağsız mesele: `../kaynak/bidaye-bagsiz.md`. Metin notları: `../kaynak/bidaye-notlar.txt`.

## Metin usulü (sahibi kabul etti)
Metin Şâmile 21739'dan alınır; Şâmile 1149'daki (Vâilî) metinle karşılaştırılır; taranmış baskıya yalnız ikisi ayrışınca bakılır.

## Hat
1. `kaynak/bidaye-unite/NN.txt` yazılır.
2. `bidaye-kur.py`, sonra `bidaye-serh.py` (hata 0, fark 0 olmalı).
3. `kaynak/bidaye-fikih/NN.txt` ve `bolumler.txt`, `terimler.txt`.
4. Depo kökünden: `KAY=/home/user/bidaye-kaynak python3 tools/medreseler/kaynak/bidaye-fikih.py` (hata 0).
5. `python3 tools/kontrol.py`.
Kaynak klasörü `/home/user/bidaye-kaynak` depo dışındadır, kap kapanınca silinir; Şâmile'den yeniden indirilir (kitaplar: `bidaye-unite/kaynak.json`).

## Yayında yapılacaklar
- `hesap.js` sürümü v1268’de artırıldı (v=14).
- Eski meseleler şimdilik eski görünüşte; bölümü işlendikçe yeni görünüşe geçer.
- Kaldırma: sahibinin onayından sonra ve yalnız kitap bitince.
