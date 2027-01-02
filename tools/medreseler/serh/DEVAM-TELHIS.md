# Telhîsü’l-Miftâh: kaldığımız yer
Komut: `KOMUT-TELHIS-SAKAID.md`. Dal: `claude/gallant-cray-xtutbu` (oturum yalnız buna izin verir; iki kitap bu dalda, ayrı kayıtlarla).
## Kurma
- `bash tools/medreseler/kaynak/meani-kur.sh` → kaynaklar `/home/claude/kay`. `/root/n/indir.sh` mantığı: archive.org nüshaları `/root/n`'ye iner (.rar içinde .bok; `mdb-export`).
- Metin: `telhis-metin.py` (Muhtasar'daki Telhîs parçaları + `telhis-duzelt.txt`) → `telhis.txt`; nüsha farkı `telhis-nusha.py`.
- Derleme: `python3 tools/medreseler/kaynak/telhis-kur.py telhis --ara` (biçim dosyanın başında).
## Safha
