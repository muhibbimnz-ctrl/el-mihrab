# Bidâyetü'l-müctehid: kalınan yer

Komut: `KOMUT-BIDAYE.md` (aynen). Dal: `claude/sira-bidaye`. Silme yok (sahibinin onayından sonra, kitap bitince).

## Durum
- Örnek aşaması bitti: 1. ünite (1/13–1/17) ve ondan çıkan 4 Fıkıh meselesi (abdestin farz oluşu, niyet, elleri yıkamak, mazmaza ve istinşâk).
- 1. ünite ve Fıkıh meseleleri yayında (sw v1269). Sahibi "kitap bitene kadar durmadan devam et" dedi.
- Sahibinin sözü (31 Aralık): Fıkıh bölümü ilk hâlinde kalır, HİÇ dokunulmaz; yalnız kitap yazılır, Fıkıh’a kitap bitince bakılır. `bidaye-fikih.py` ÇALIŞTIRILMAZ, `bidaye-fikih/` yazılmaz (01, 02 duruyor).
- Biten üniteler: `kaynak/bidaye-unite/`daki son numaraya bak.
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
