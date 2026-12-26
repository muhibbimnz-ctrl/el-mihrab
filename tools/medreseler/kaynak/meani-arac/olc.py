# Uzun öbekler: python3 /tmp/olc.py <ilk ünite> [Arapça sınır] [tercüme sınır]
import json,sys,re,glob,os
a=int(sys.argv[1]);A=int(sys.argv[2]) if len(sys.argv)>2 else 80;B=int(sys.argv[3]) if len(sys.argv)>3 else 100
K='/home/claude/el-mihrab/';D=json.load(open(K+'data/medreseler/metin/meani.json'))
for f in sorted(glob.glob(K+'tools/medreseler/kaynak/meani-unite/[0-9]*.txt'),key=lambda x:int(os.path.basename(x)[:-4])):
    u=int(os.path.basename(f)[:-4])
    if u<a or u>len(D) or u<1:continue
    T=[];n=None
    for l in open(f,encoding='utf8'):
        if l.startswith('p: '):T.append([l[5:40].strip(),0])
        elif l.startswith('t: ') and T:T[-1][1]+=len(l.split())-1
    P=[x for x in D[u-1][1]]
    if len(P)!=len(T):print(u,'sayı farklı',len(P),len(T));P=(P+['']*9)[:len(T)]
    for i,(p,t) in enumerate(zip(P,T)):
        w=len(re.findall('[\u0621-\u0652]+',p))
        if w>A or t[1]>B or (i==0 and w>50):print(u,i+1,'ar',w,'tr',t[1],'|',p[:40],'…',p[-35:])
