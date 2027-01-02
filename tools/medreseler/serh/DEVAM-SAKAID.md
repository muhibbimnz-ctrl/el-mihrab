# Şerhu'l-Akāid: kaldığımız yer
Komut: `KOMUT-TELHIS-SAKAID.md`. Dal: `claude/gallant-cray-xtutbu` (oturum yalnız buna izin verir; iki kitap bu dalda).
## Kurma
- Kaynaklar `/home/claude/kay` (OpenITI `.txt`, taranmış nüshalardan okunan `.jsonl`), rumuzları `tools/medreseler/kaynak/sakaid-unite/kaynak.json`.
- Çalışma betikleri ve ham metin `tools/medreseler/kaynak/sakaid-arac/` (asıl yeri `/root/n/sk/`): `al.sh` metni kurar, üniteleri derler, hataları yazar. Metin düzeltmesi `ham3.txt`'de yapılır (`esn.py`: `eski => yeni`).
- Başa konan tek parça Nesefî metni `tools/medreseler/kaynak/sakaid-metin.txt`; iki nüsha farkı `sakaid-arac/fark.txt`.
- Site: `telhis-site.py sakaid --yaz`; PDF: `telhis-pdf.py sakaid …`.
## Safha
**Şerhu'l-Akāid bitti, yayın onayı bekliyor.** 88 ünite (1: Nesefî metni; 2–87: şerh; 88: sözlük ve fırkalar cetveli) ve mukaddime, 497 dipnot, 279 soru, 703 sayfa PDF (8,4 MB).
- Denetlendi: Arapça–tercüme, Türkçe okuma, hareke, âyet, hadis, dipnot; PDF'in bütün sayfaları; 390/820/1440 açık ve gece; bütün ünitelerde taşma; Ezber, Alıştır, Sına; `varakat`, `katr`, `meani`, `siraci` ekran görüntüsü öncesiyle aynı; `kontrol.py` temiz.
- Raf (`calismalar.js`), arama sayfası, ana veri, README ve sürüm numaraları (v1296) iki kitap için dalda hazır. Yayın: dalı main'e almak.

### Sabah bakılacaklar
- Hareke Dâbhel baskısından alındı, taranırken düzeltildi; bir hocanın gözünden geçmesi iyi olur.
- Metinde Dâbhel'in "كاملة بالعقل" sözü Karaçi baskısı ve Nibrâs'a göre "بالفعل" yapıldı (87. ünite, dipnotta yazılı); "رب أنظرني" Mushaf'a göre "رب فأنظرني" yapıldı (84).
- Dâbhel'in hareke/dizgi yanlışı sayılan üç yer düzeltildi: "فجزمنا بأنا ما نستقبحه" → "بأن ما"; "والإخبار بالنسبة إلى الأزل لا تتصف" → "والأخبار" (fiil müennes); "وسئل عن علي بن أبي طالب عن المسح" → "وسئل علي".
- Kaynağı bulunamayanlar: "ألهمني ربي" lafzı; "القرآن كلام الله غير مخلوق" hadis olarak; "iki yüz yirmi dört bin" peygamber rivayeti; "أكرموا أصحابي" ve "نهى عن لعن المصلين" lafızları; Ashâb-ı Kehf köpeğinin konuşması; "إذا أحب الله عبدا لم يضره ذنب"; "إن العالم والمتعلم إذا مرا على قرية".
- Ulaşılamadı: Tebsıratü'l-edille; Siyâlkûtî hâşiyesi (elyazması, okunamadı).
- 84. ünitede ikinci Mu‘tezile delilinin cevabı Nibrâs'ta da boş; notta söylendi.
