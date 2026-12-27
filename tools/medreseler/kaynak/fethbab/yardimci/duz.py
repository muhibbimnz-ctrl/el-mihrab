# duz.py C  (stdin: "sayfa|M/S|harekesiz eski|yeni|sebep"): ham metinde harekesiz bulup harekeli hâliyle metin-duzelt.txt'ye yazar; yeni'de "+x" = öne x ekle, "()" = ayraçları kaldır
import json,sys,re
ek={'1':23,'2':736,'3':1306};C=sys.argv[1];o=''
H='[\u0610-\u061a\u064b-\u065f\u0670\u0640]'
def yalin(t):
    r=[]
    for i,c in enumerate(t):
        if re.match(H,c):continue
        c='ا' if c in 'أإآٱ' else 'ي' if c=='ى' else 'ه' if c=='ة' else c
        if c in '،,.:؟«»"؛' :continue
        if c.isspace():
            c=' '
            if r and r[-1][1]==' ':continue
        r.append((i,c))
    return r
for q in sys.stdin.read().strip().split('\n'):
    p,y,e,n,s=q.split('|');t=json.load(open('/home/claude/kay/sm/%04d.json'%(ek[C]+int(p))))['text'];k=t.find('\n===\n')
    b,off=(t[:k],0) if y=='M' else (t[k+5:],k+5)
    r=yalin(b);z=''.join(c for _,c in r);j=z.find(e)
    if j<0 or z.find(e,j+1)>=0 and len(sys.argv)<3:
        if j<0:print('YOK',q);continue
        print('BİRDEN ÇOK',q)
    a=r[j][0];son=r[j+len(e)-1][0]+1
    while son<len(b) and re.match(H,b[son]):son+=1
    ham=b[a:son];yeni=n[1:]+ham if n[:1]=='+' else ham.replace('(','').replace(')','') if n=='()' else n
    bas=max(0,a-6) if t.count(ham)>1 else a
    on=b[bas:a];x=f'{C}/{p}|{(on+ham)}|{(on+yeni)}|{s}'.replace('\n','\\n');print(x);o+=x+'\n'
open('metin-duzelt.txt','a',encoding='utf8').write(o)
