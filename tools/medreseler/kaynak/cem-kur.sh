#!/bin/bash
# Yeni oturumda bir defa: bash tools/medreseler/kaynak/cem-kur.sh
# Kaynakları $K'ya indirir (depoya konmaz), yardımcı betikleri /home/claude'a koyar, metin hizasını (cem-hiza.pkl) kurar. Şâmile indirmesi yarım saat kadar sürebilir; kesilirse yeniden çalıştırılır, kaldığı yerden devam eder.
D=$(cd "$(dirname "$0")/../../.." && pwd); K=/home/claude/kay; mkdir -p "$K/ham"
[ -e /home/user/el-mihrab ] || { mkdir -p /home/user; ln -s "$D" /home/user/el-mihrab; }
cp "$D"/tools/medreseler/kaynak/cem-arac/{indir,ayir,nus,yaz,d}.py "$D"/tools/medreseler/kaynak/cem-arac/{s,oku,der}.sh /home/claude/
R=https://raw.githubusercontent.com/OpenITI
al(){ [ -s "$K/$1.txt" ] || curl -sSfL --retry 3 -o "$K/$1.txt" "$R/$2" || echo "İNMEDİ $1"; }
o(){ echo "$1/master/data/$2/$2.$3/$2.$3.$4"; }
al att2 "$(o 1250AH 1250IbnMuhammadCattarShafici HashiyaCalaJamcJawamic JK007102-ara1)"
al ans "$(o 0950AH 0926ZakariyyaAnsari HashiyaCalaSharhJamcJawamic ShamAY0038201-ara1)"
P="$D/tools/medreseler/kaynak/cem-kaynak-adres.txt"; while read -r a u; do case $a in ''|\#*) ;; *) al "$a" "$u";; esac; done < "$P"
for b in 21608:1048 122142:1929 14252:826 132415:1779 1469:396; do python3 /home/claude/indir.py ${b%:*} ${b#*:}; done
python3 /home/claude/ayir.py
cd "$D" && KAY=$K python3 tools/medreseler/kaynak/cem-hizala.py && KAY=$K python3 tools/medreseler/kaynak/cem-metin.py
# Bennânî hâşiyesi (OCR, sayfa numarası yok): https://archive.org/stream/2_20240114_20240114_0924/<ad>_djvu.txt → $K/arc/ben1.txt, ben2.txt (yalnız okumak için; dipnotta sayfasıyla gösterilemez)
