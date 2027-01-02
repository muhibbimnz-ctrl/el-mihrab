# Telhîsü’l-Miftâh: kaldığımız yer
Komut: `KOMUT-TELHIS-SAKAID.md`. Dal: `claude/gallant-cray-xtutbu` (oturum yalnız buna izin verir; iki kitap bu dalda, ayrı kayıtlarla).
## Kurma
- `bash tools/medreseler/kaynak/meani-kur.sh` → kaynaklar `/home/claude/kay`. `/root/n/indir.sh` mantığı: archive.org nüshaları `/root/n`'ye iner (.rar içinde .bok; `mdb-export`).
- Metin: `telhis-metin.py` (Muhtasar'daki Telhîs parçaları + `telhis-duzelt.txt`) → `telhis.txt`; nüsha farkı `telhis-nusha.py`.
- Derleme: `python3 tools/medreseler/kaynak/telhis-kur.py telhis --ara` (biçim dosyanın başında).
## Safha
**Telhîs bitti, yayın onayı bekliyor.** 75 ünite, 601 dipnot, 298 soru, 577 sayfa PDF (8 MB).
- Denetlendi: Arapça–tercüme, Türkçe okuma, hareke, âyet, hadis, beyit vezni (225 beyit), dipnot; PDF'in bütün sayfaları; 390/820/1440 açık ve gece; bütün ünitelerde taşma; Ezber, Alıştır, Sına; `varakat`, `katr`, `meani`, `siraci` ekran görüntüsü öncesiyle aynı; `kontrol.py` temiz.
- Yayında yapılacak: `medreseler.html`'de `?v=` numaraları, README sürüm satırı.

### Sabah bakılacaklar
- 22. ünite: Hz. Âişe sözü «ما رأيت منه ولا رأى مني» bu lafızla bulunamadı; İbn Mâce 662'deki benzer rivayet gösterildi.
- «أنا أفصح العرب…»: hadis kitaplarında senedi bulunamadı; dipnotta Süyûtî'nin sözüyle yazıldı.
- Nüsha: Karaçi baskısının dijital metninde iki beytin yalnız ilk mısraı var; bizde tamdır. Buhtürî beytinde Karaçi «وأشرقت… من غمده», bizde «فأشرقت… عن غمده».
- Yazır meâlinin sitedeki ortak dosyasında dizgi yanlışları var (birleşik yazılmış kelimeler gibi). Yalnız bu kitabın dipnotlarında düzeltildi, ortak dosyaya dokunulmadı.
- `meani` Ezber sekmesinde beyitler `{ … ~ … }` işaretiyle görünüyor. Öbür kitaba dokunulmadığı için bırakıldı.

