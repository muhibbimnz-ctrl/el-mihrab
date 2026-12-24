# Akaid ve fıkıh kitapları: devam çizelgesi 
Komut: `KOMUT-AKAID-FIKIH.md`. Her seferinde tek kitap.

| Kitap | Metin | Ünite | Baştan sona okundu | Kayıt, PDF, ekran |
|---|---|---|---|---|
| berahin | tamam, kaynakla yalnız imlâ farkı var | 19 / 19 | evet, düzeltildi | tamam, yayında (sw v1121) |
| gaye | 1. kısım (mukaddime, tahâret, salât) tamam: `gaye1`–`gaye4` | 27 ünite yazıldı | hayır, ikinci okuma bekliyor | – |
| nurizah | metin hazırlanacak | – | – | – |

## Notlar
- `gaye` (dal: `gaye`): sıradaki iş 2. kısım, zekâttan başlanır; dosya `gaye5.txt`. Dosya adı tek rakamlı olmalı (`gaye0`–`gaye9`), kalan üç kısma beş dosya var.
- `gaye` bitmeden `SERH_N="0-9" python3 tools/medreseler/serh.py gaye --fark` ile denetle: bu kip çıktı yazmaz. Düz `serh.py gaye`, uygulamadaki tam metnin yerine yalnız biten bölümleri yazar.
- `gaye` için mu‘temed denetimi eksik: Büceyrimî hiç, el-İknâ‘ yalnız 1/19, 22, 34, 35, 68 okundu.
- `ky:` satırı `serh.py`, `pdf_serh.py` ve `medreseler.js`’e eklendi; eski kitapları etkilemez.
- Dipnot (`[^1]`) desteği kuruldu; `berahin` eski usulde “Kaynak” kutusuyla kaldı.
- Hocaya sorulacaklar (berahin): taklitle inananın imanı, istivâ, sebeplerin tesiri.
- `gaye` ve `nurizah` kaynakları (Şâmile): Metnü’l-Gāye 11370; Kifâyetü’l-ahyâr 6140; Fethu’l-karîb 35120; el-İknâ‘ 6121; Büceyrimî 21599. Nûru’l-îzâh 12117; Merâkı’l-felâh 412; Tahtâvî hâşiyesi 11993.
- `hnahv` ve `mirkat` `bes-kitap` dalındadır, bu dalda dokunulmadı.
- Ekran denemesindeki “el-Mukaddimetü’l-Cezeriyye” taşması eskiden vardır.
