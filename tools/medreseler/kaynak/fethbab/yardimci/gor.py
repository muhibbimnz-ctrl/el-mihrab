# gor.py C sayfa/M sayfa/S:başlangıç … : ham metnin en-Nukāye satırlarını yahut şerhte verilen (harekesiz) başlangıcı gösterir
import json,sys,re
ek={'1':23,'2':736,'3':1306};C=sys.argv[1]
def yalin(t):
    o=[];
    for i,c in enumerate(t):
        if re.match('[\u0610-\u061a\u064b-\u065f\u0670\u0640]',c):continue
        o.append((i,'ا' if c in 'أإآٱ' else 'ي' if c=='ى' else 'ه' if c=='ة' else c))
    return o
for q in sys.argv[2:]:
    p,_,r=q.partition('/');t=json.load(open('/home/claude/kay/sm/%04d.json'%(ek[C]+int(p))))['text'];a,_,b=t.partition('\n===\n')
    if r=='M':print(p,'M',repr(a));continue
    w=r[2:];y=yalin(b);s=''.join(c for _,c in y);k=s.find(w)
    print(p,'S',repr(b[max(0,y[k][0]-25):y[k][0]+110]) if k>=0 else 'YOK '+w)
