# o.sh N "sorgu"... : s.sh çıktısını satır başına N harfte keser
n=$1; shift; bash /home/claude/s.sh "$@" > /tmp/o.txt 2>&1
python3 -c "
import sys
for l in open('/tmp/o.txt',encoding='utf8',errors='replace'):
    l=l.rstrip('\n'); print(l[:$n])"
