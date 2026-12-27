# derle + denetle: önce kurulur, sonra derleme ve metin farkı aynı anda çalışır
cd "$(dirname "$0")/../../.."; export KAY=${KAY:-/home/claude/kay}; K=tools/medreseler/kaynak
python3 $K/serh-kur.py minhactalib | python3 $K/minhactalib-ibare.py; python3 $K/minhactalib-bicim.py $1
python3 tools/medreseler/serh.py minhactalib > /tmp/kd1 2>&1 & python3 tools/medreseler/serh.py minhactalib --fark > /tmp/kd2 2>/dev/null & wait
grep -v "^$" /tmp/kd1 | grep -i "yok\|bulunamad\|hata\|BİLİN\|bozuk\|Error" | cut -c1-260 | tail -12; grep "kaynak:" /tmp/kd2 | head -5 | cut -c1-300; tail -1 /tmp/kd2
