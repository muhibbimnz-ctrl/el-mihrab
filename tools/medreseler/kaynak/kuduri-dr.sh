# derle + denetle: önce kurulur, sonra derleme ve metin farkı aynı anda çalışır
cd /home/claude/el-mihrab; export KAY=/home/claude/kay; python3 tools/medreseler/kaynak/serh-kur.py kuduri | python3 tools/medreseler/kaynak/kuduri-ibare.py
python3 tools/medreseler/serh.py kuduri > /tmp/kd1 2>&1 & python3 tools/medreseler/serh.py kuduri --fark > /tmp/kd2 2>/dev/null & wait
grep -v "^$" /tmp/kd1 | grep -i "yok\|bulunamad\|hata\|BİLİN\|bozuk\|bölüm\|Error" | cut -c1-260 | tail -12; tail -1 /tmp/kd2
