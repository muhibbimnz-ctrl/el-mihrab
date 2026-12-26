# sira.py C son [ilk] : C cildinin yazılmamış şerhini "son" sayfasına kadar numaralı paragraflarla döker (kur.py'nin paragraf bölüşüyle aynı); sonunda en-Nukāye satırları
import sys,re,glob,json,os
C,son=sys.argv[1],int(sys.argv[2]);D=os.path.dirname(os.path.abspath(__file__))+'/../'
sys.path.insert(0,'.');nz=lambda t:re.sub('[^ء-ي]','',re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u0640]','',t))
Z=json.load(open('/home/claude/el-mihrab/data/medreseler/serh/fethbab.json'));n=0
for i,z in enumerate(Z):
    if str(z['c'])==C:
        for o in json.load(open(f'/home/claude/el-mihrab/data/medreseler/serh/fethbab/{i}.json'))['o']:
            n+=sum(len(nz(x[1])) for c in o['c'] for x in c)+len(nz(o.get('h',[''])[0]))
pg=0;P=[];M=[];onc=None
for l in open(f'{D}metin-{C}.txt',encoding='utf8'):
    l=l.rstrip()
    if l[:2]=='@@':pg=int(l.split('/')[1]);ilk=True;continue
    if l[:2]=='%%':
        if n<=0 and pg<=son:M.append(l[3:])
        continue
    if pg>son:break
    k=len(nz(l))
    if n>=k:n-=k;ilk=False;continue
    if n>0:
        c=0
        for j,h in enumerate(l):
            if c>=n and h in ' ':break
            c+=len(nz(h))
        l=l[j:];n=0;P.append(f'[{pg}] '+l)
    elif ilk and P:P[-1]+=f' [{pg}] '+l
    else:P.append((f'[{pg}] ' if ilk or not P else '')+l)
    ilk=False
bas=int(sys.argv[3]) if len(sys.argv)>3 else 0;sy=0   # üçüncü sayı: bu sayfadan itibaren göster
for i,x in enumerate(P,1):
    v=re.findall(r'\[(\d+)\]',x);sy=int(v[-1]) if v else sy
    if sy>=bas:print(f'¶{i}',x.replace('صلى الله عليه وسلم','ﷺ').replace('عليه الصلاة والسلام','عم'))
print('%%',' '.join(M))
