"""deg.py unite <<< satırlar: eski ⇒ yeni (her satır bir kez değişir)"""
import sys
p='/home/claude/el-mihrab/tools/farsca-kelime/kaynak/%s.txt'%sys.argv[1];s=open(p).read()
for l in sys.stdin.read().strip().split('\n'):
    a,b=l.split('⇒')
    assert s.count(a)>=1,a
    s=s.replace(a,b,1)
open(p,'w').write(s)
