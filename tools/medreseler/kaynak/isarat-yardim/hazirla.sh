#!/bin/bash
# Yeni makinede bir kez: bash tools/medreseler/kaynak/isarat-yardim/hazirla.sh <scratchpad>
S=${1:?scratchpad klasörü}; R=/home/user/el-mihrab; Y=$R/tools/medreseler/kaynak/isarat-yardim; export KAY=/home/claude/kay
mkdir -p /home/claude/b $KAY $S/sahte $S/tel $S/i /tmp/i; cp $Y/* /home/claude/b/; chmod +x /home/claude/b/*; cp $Y/ocr.py $KAY/; cp $Y/tel.py $S/; cp $Y/ek.js $S/sahte/
cp $R/medreseler.js $S/sahte/ && patch -s $S/sahte/medreseler.js $Y/sahte.patch
(apt-get update -q >/dev/null 2>&1); apt-get install -y -q unar mdbtools poppler-utils tesseract-ocr tesseract-ocr-ara >/dev/null 2>&1
pip install -q --target $S/py playwright==1.66.1 >/dev/null 2>&1; pip install -q --break-system-packages pikepdf pymupdf pillow >/dev/null 2>&1
mkdir -p /tmp/amiri && (cd /tmp/amiri && npm pack -s @fontsource/amiri >/dev/null && tar xzf *.tgz)
cd $R; T=tools/medreseler/kaynak
python3 -I $T/isarat-metin.py indir; python3 -I $T/isarat-metin.py kaynak; python3 -I $T/isarat-metin.py kur | tail -1
python3 $T/isarat-ara.py indir & python3 $T/isarat-indir.py & wait
for k in tys beyz cbi nev sbk; do echo '#META#Header#End#' > $KAY/$k.txt; done
s(){ python3 $T/isarat-samila.py "$@" >/dev/null; }
s tys 2063 5719 3302 2436 578 2825; s beyz 23588 22; s cbi 22367 193 194; s nev 720 1101; s sbk 6739 1051-1064
s mec 61 74-78 115-134 153-156 3080-3085 3126 3127; s mrk 8176 511 512
echo "Sırada: OCR (uzun sürer, arka planda): python3 -W ignore $KAY/ocr.py alm; python3 -W ignore $KAY/ocr.py teb"
/home/claude/b/kur 5
