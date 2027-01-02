# esn.py <<E : "eski => yeni" hareke sırasına ve boşluğa bakmadan; tek eşleşme ister
import re,sys
H='[\u064b-\u0652\u0670]*'
t=open('/root/n/sk/ham3.txt').read()
def rx(a):
    o=''
    for c in a:
        if re.match('[\u064b-\u0652\u0670]',c):continue
        o+=r'\s+' if c==' ' else re.escape(c)+(H if '\u0621'<=c<='\u064a' or c=='\u0671' else '')
    return o
for l in sys.stdin:
    if '=>' not in l:continue
    a,b=[x.strip('\n').strip() for x in l.split('=>')]
    M=list(re.finditer(rx(a),t))
    if len(M)!=1:print(len(M),a);continue
    t=t[:M[0].start()]+b+t[M[0].end():]
open('/root/n/sk/ham3.txt','w').write(t)
