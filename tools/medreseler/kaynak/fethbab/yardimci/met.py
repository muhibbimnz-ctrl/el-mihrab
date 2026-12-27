# met.py cilt ilk son : metin deposundan sayfa dökümü
import sys
c,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);y=0
for l in open(f'/home/claude/el-mihrab/tools/medreseler/kaynak/fethbab/metin-{c}.txt',encoding='utf8'):
    if l[:2]=='@@':y=int(l.split('/')[1])
    if a<=y<=b:print(l.rstrip())
