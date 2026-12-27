cd /home/claude/el-mihrab; export KAY=/home/claude/kay
sed -i "s/'mutem','fusulekb'\])/'mutem','fusulekb','kuduri'])/g" medreseler.js
python3 tools/medreseler/kayit.py kuduri fikih ar "Muhtasarü’l-Kudûrî" "مختصر القدوري" >/dev/null; python3 tools/medreseler/pdf_serh.py kuduri "Muhtasarü’l-Kudûrî" "مختصر القدوري" "Ebü’l-Hüseyn el-Kudûrî" | tail -2; git checkout -q medrese.js medreseler-veri.js medreseler.js
rm -rf /tmp/pg; mkdir /tmp/pg; cd /tmp/pg; pdfinfo /home/claude/el-mihrab/data/medreseler/pdf/kuduri.pdf | grep Pages
pdftoppm -r 30 -f ${1:-1} -png /home/claude/el-mihrab/data/medreseler/pdf/kuduri.pdf p; i=10; ls p-*.png | xargs -n 60 | while read l; do i=$((i+1)); montage $l -tile 10x6 -geometry +3+3 -background '#888' s$i.png; done; ls s*
