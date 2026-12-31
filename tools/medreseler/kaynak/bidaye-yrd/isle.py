"""isle.py <spec>: ünitelere başlık ve şerh koyar.
@13            ünite
B 12 Başlık     12. tercümenin metninden önce yeni başlık
K 12 not       12. tercümeden sonra şerh (D: mezhep notu)
M 3 12         3. eski not 12. tercümenin altına
S 3            3. eski not kalkar (yerine genişletilmişi yazıldıysa)
R eski => yeni  bs satırını değiştirir
Dipnot: [[src|ne|ibare]] sayfa kendisi bulunur; [[src 4/110|ne|ibare]] en yakın sayfa seçilir
{12|ne}: 12. tercümenin kendi metnine dipnot (ibare ve sayfa kendisi bulunur)"""
import sys,re,pickle
C={};ER=[]
def y(k):
    if k not in C:C[k]=pickle.load(open(f'/home/user/bidaye-kaynak/on_{k}.pkl','rb'))
    return C[k]
kat=lambda x:' '.join(w for w in x.replace('ؤ','و').replace('ئ','ي').split() if len(w)>1)
def nz(t):t=re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u0640]','',t);t=re.sub('[أإآٱ]','ا',t).replace('ى','ي').replace('ة','ه').replace('ﷺ','');return kat(' '.join(re.findall('[\u0621-\u064a]+',t)))
def dn(m,yer):
    b,ne,ib=[q.strip() for q in m[1].split('|')];k,_,h=b.partition(' ');i=nz(ib)
    r=[a for a,t in y(k).items() if i in t]
    if not r:ER.append(f'{yer} YOK {k} {ib}');return m[0]
    if len(r)>1:
        if h:c,p=map(int,h.split('/'));r.sort(key=lambda a:abs((a[0]-c)*10000+a[1]-p))
        else:ER.append(f'{yer} ÇOK {k} {ib} {r[:6]}')
    return f'[[{k} {r[0][0]}/{r[0][1]}|{ne}|{ib}]]'
def oz(L,m,yer):
    t,ne=m[1].split('|');i=next(i for i,e in enumerate(L) if e[1]==('t',int(t)))
    while L[i][0][:2]!='p:':i-=1
    w=nz(L[i][0]).split();B=y('bid')
    for n in (9,7,5):
        for j in range(0,max(1,len(w)-n+1)):
            q=' '.join(w[j:j+n]);r=[a for a,x in B.items() if q in x]
            if len(r)==1:return f'[[bid {r[0][0]}/{r[0][1]}|{ne}|{q}]]'
    ER.append(f'{yer} metin bulunamadı {t}');return m[0]
U={}
u=None
for l in open(sys.argv[1],encoding='utf8'):
    l=l.rstrip()
    if not l:continue
    if l[0]=='@':u=l[1:].strip();U[u]=[];continue
    U[u].append(l)
yaz={}
for u,I in U.items():
    p=f'/home/user/el-mihrab/tools/medreseler/kaynak/bidaye-unite/{u}.txt'
    L=[[x,None] for x in open(p,encoding='utf8').read().split('\n')];n=k=0
    for e in L:
        if e[0][:2]=='t:':n+=1;e[1]=('t',n)
        elif e[0][:2] in('k:','kd'):k+=1;e[1]=('k',k)
    ix=lambda a,b:next(i for i,e in enumerate(L) if e[1]==(a,int(b)))
    def alt(t):   # t'nin altındaki şerhlerin sonu
        i=ix('t',t)+1
        while i<len(L) and L[i][0][:2] in('k:','kd'):i+=1
        return i
    for l in I:
        try:
            c,_,r=l.partition(' ')
            if c in'KD':
                t,_,z=r.partition(' ');z=re.sub(r'\[\[(.+?)\]\]',lambda m:dn(m,f'{u}/{t}'),z)
                z=re.sub(r'\{(\d+\|[^}]+)\}',lambda m:oz(L,m,f'{u}/{t}'),z)
                if '[[' not in z:ER.append(f'{u}/{t} DİPNOTSUZ')
                i=ix('t',t)+1
                if c=='D':i=alt(t)
                else:
                    while i<len(L) and L[i][0][:2]=='k:' and L[i][1] is None:i+=1
                L.insert(i,[('k: ' if c=='K' else 'kd: ')+z,None])
            elif c=='B':
                t,_,z=r.partition(' ');i=ix('t',t);j=i
                while L[j][0][:2]!='p:':j-=1
                if L[j-1][0][:3]=='bs:':ER.append(f'{u}/{t} başlık zaten var');continue
                L[i][0]=L[i][0].replace('t: ¶ ','t: ');L.insert(j,['bs: '+z,None])
            elif c=='M':
                a,b=r.split();e=L.pop(ix('k',a));L.insert(alt(b),e)
            elif c=='S':L.pop(ix('k',r))
            elif c=='R':
                a,b=r.split(' => ');q=[e for e in L if e[0]=='bs: '+a];assert len(q)==1,a;q[0][0]='bs: '+b
            else:ER.append('?'+l)
        except Exception as h:ER.append(f'{u} {l[:50]} {h!r}')
    yaz[p]='\n'.join(e[0] for e in L)
if ER:print('\n'.join(ER));print('YAZILMADI');sys.exit(1)
for p,t in yaz.items():open(p,'w',encoding='utf8').write(t)
print('yazıldı',list(U))
