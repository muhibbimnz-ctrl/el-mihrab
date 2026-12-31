"""Meşârik hadislerinin sitedeki Buhârî/Müslim numarası (depo kökünden): KAY=<kaynak klasörü> python3 tools/medreseler/kaynak/mesarik-numara.py [ILK SON]
Kutu numarasıyla çalışır; data/hadis/ara/bukhari.json ve muslim.json'da lafız örtüşmesi, râvi ve Keşfü'l-Meşârik dipnotundaki kitap adına göre en uygun hadisi seçer.
ILK SON verilirse şüphelilerin (üçüncü değişken: hepsinin) adaylarını metinleriyle basar (gözle bakmak için); verilmezse bütün kitabı mesarik-numara.txt'ye yazar (elle doğrulananlar mesarik-numara-elle.txt'den), şüphelileri mesarik-numara-bak.txt'ye."""
import json,re,sys,os
from multiprocessing import Pool
from collections import defaultdict
from difflib import SequenceMatcher as SM
R=os.environ.get('KAY','/home/user/mesarik-kaynak')+'/js/'
H=json.load(open(R+'H.json'));FN={c:json.load(open(f'{R}c{c}.json'))['fn'] for c in range(1,6)}
def nz(t):
    t=re.sub(r'\[\[\d+\]\]','',t);t=re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u0640]','',t);t=re.sub('[أإآٱ]','ا',t).replace('ى','ي').replace('ة','ه').replace('ؤ','و').replace('ئ','ي')
    return re.findall('[\u0621-\u064a]+',t)
KB={x['k']:x['b'] for x in json.load(open('data/hadis/kutub.json')) if x['k'] in('bukhari','muslim')};D={}
for k in KB:
    L=[];ix=defaultdict(set)
    for x in json.load(open(f'data/hadis/ara/{k}.json')):
        w=nz(x[1]);L.append((x[0][-1] if isinstance(x[0],list) else x[0],w))
        for a,b in zip(w,w[1:]):ix[a,b].add(len(L)-1)
    D[k]=(L,ix)
kit=lambda k,n:next((b[1].split(' (')[0] for b in KB[k] if b[2]<=n<=b[3]),'?')
sd=lambda s:re.sub('[^a-z]','',s.lower().translate(str.maketrans('âîûçğıöşüāīūḳ','aiucgiosuaiuk')))
OZ={'ابن مسعود':['بن مسعود','عن عبد الله قال','عن عبد الله رضي','عن عبد الله عن النبي','عبد الله قال'],'اسامه بن زيد':['اسامه'],'ام سلمه':['ام سلمه'],'سعد بن ابي':['سعد']}
def adlar(rv):
    if rv in OZ:return OZ[rv]
    L=[rv]
    if rv.startswith('ابن '):L=[' '+rv[1:]+' ',rv]
    elif rv.startswith('ابو '):L=[rv[4:]]
    w=rv.split()
    if len(w)>2 and w[1]=='بن':L.append(' '.join(w[:3]))
    return L
ARA={}   # (kitap, sitedeki bölüm) → [(bâb/hadis sırası, sitedeki no)]: birinci turda kesin bulunanlar; ikinci turda aralık daraltır
def aralik(k,kb,sn):
    for (a,b),L in ARA.items():
        if a==k and (sd(kb)[:6] in sd(b) or sd(b)[:6] in sd(kb)):
            al=max([n for y,n in L if y<sn] or [0]);us=min([n for y,n in L if y>sn] or [0]);esit=[n for y,n in L if y==sn]
            if esit:al,us=min(esit),max(esit)
            if al and us and 0<=us-al<90:return al-3,us+3
def bul(q,rv,kb,k,m=6,sn=0):
    L,ix=D[k];s=defaultdict(float);A=adlar(rv) if rv else []
    for bg in set(zip(q,q[1:])):
        c=ix.get(bg,())
        for i in c:s[i]+=1/(1+len(c)/200)
    r=[]
    AL=aralik(k,kb,sn) if ARA and kb else None;ad=sorted(s,key=lambda i:-s[i])[:60]
    if AL:ad=list(dict.fromkeys(ad+[i for i in range(len(L)) if AL[0]<=L[i][0]<=AL[1]]))
    Q=set(zip(q,q[1:])) or {(q[0],'')}
    for i in ad:
        w=L[i][1];ms=SM(None,q,w,autojunk=False).get_matching_blocks();c=max(sum(b.size for b in ms)/len(q),.98*len(Q&set(zip(w,w[1:])))/len(Q));ic=bool(AL) and AL[0]<=L[i][0]<=AL[1];j=' '+' '.join(w)+' ';ra=any(a in j for a in A);kt=kit(k,L[i][0]);ka=bool(kb) and (sd(kb)[:6] in sd(kt) or sd(kt)[:6] in sd(kb))
        r.append((round(c+.15*ra+.12*ka+.12*ic,3),max(b.size for b in ms)/len(q),L[i][0],round(c,2),ra,ka,kt,i,ic))
    r.sort(key=lambda x:(-x[0],-round(x[1],1),x[2]));return r[:m]
KISA={'el-Cihâd ve’s-siyer':'Cihâd','el-Mesâcid ve mevâzıu’s-salât':'Mesâcid','ez-Zikr ve’d-duâ ve’t-tevbe ve’l-istiğfâr':'Zikir ve dua','ez-Zühd ve’r-rekāik':'Zühd','el-İ‘tisâm bi’l-kitâb ve’s-sünne':'İ‘tisâm','el-Birr ve’s-sıla ve’l-âdâb':'Birr ve sıla','Vudû’':'Vudû'}
def yap(n,AY=0):
        h=H[n-1];rm=h[6] or '';q=nz(' '.join(re.findall('«(.*?)»',h[3])) or h[3]);bas=nz(re.split('«|:',re.sub(r'\(ت\..*?\)','',h[3]))[0]);bas=[w for w in bas if w not in('ق','خ','م')]
        i=next((j for j,w in enumerate(bas) if w in('رضي','قال','قالت')),len(bas));rv=' '.join(bas[:i][:3]);w=rv.split();rv=' '.join(w[:2]) if w[:1] in(['ابو'],['ابن'],['ام']) else rv
        y=' '.join(FN[h[0]][x] for x in re.findall(r'\[\[(\d+)\]\]',h[3]) if 'Buhârî' in FN[h[0]][x] or 'Müslim' in FN[h[0]][x]);S=[];sup=0;KS=[]
        for ad,k in(('Buhârî','bukhari'),('Müslim','muslim')):
            if not((rm and rm in {'Buhârî':'قخ','Müslim':'قم'}[ad]) or not rm and f'{ad}, ' in y):S.append('-');continue
            m=re.search(ad+r', ([^;]*?), (\d+)',y);yer=f'{KISA.get(m[1],m[1])}, {m[2]}. {"bâb" if k=="bukhari" else "hadis"}' if m else '';sn=int(m[2]) if m else 0;r=bul(q,rv,m[1] if m else '',k,6,sn)
            if AY:
                for x in r[:2]:
                    w=D[k][0][x[7]][1];b=max(SM(None,q,w,autojunk=False).get_matching_blocks(),key=lambda b:b.size);print(f"   {k[0]} [{yer}] {x[2]} {x[3]} {'r' if x[4] else '-'}{'k' if x[5] else '-'}{'i' if x[8] else '-'} {x[6]}: {' '.join(w[max(0,b.b-14):b.b+22])}")
            if m and re.match(r'[^;]*benzer',y[m.end():]) and (not r or r[0][3]<.5):   # Keşf dipnotu 'benzeriyle' diyor: aynı bölümde aynı râvi
                z=[x for x in bul(q,rv,m[1],k,60,sn) if x[4] and x[5]]
                if z and z[0][3]>=.15:
                    if z[0][3]<.3:sup=max(sup,1)
                    S.append(f'{z[0][2]}; {yer}; mânaca yakın lafızla');r=z;
                    if AY:print('   benzeri',z[0][2],z[0][3],' '.join(D[k][0][z[0][7]][1])[-260:])
                    continue
            if not r or r[0][3]<(.3 if r[0][4] and r[0][8] else .5):S.append(f'0; {ad}’de bu lafızla bulunamadı');sup=2;continue
            c=r[0];ne=[] if c[3]>=.8 else ['yakın lafızla']
            if not yer:yer=c[6]
            if not c[4] and not c[8]:sup=max(sup,1)
            if c[3]<.62 and not(c[8] and c[4]) or not c[5] and m:sup=max(sup,1)
            if c[3]>=.85 and c[4] and c[5]:KS.append((k,c[6],sn,c[2]))
            S.append(f'{c[2]}; {yer}'+''.join('; '+x for x in ne))
        if AY:print(n,rm,rv,'|',' '.join(q)[:300],'|',re.sub(r'(Buhârî|Müslim), [^;]*?, \d+[;.]?','',y).strip()[:200])
        return n,' | '.join(S),sup,KS
def ONCE(R):
    for x in R:
        for k,kt,sn,no in x[3]:ARA.setdefault((k,kt),[]).append((sn,no))
    for a,L in ARA.items():   # sırayı bozan eşleşme alınmaz
        L.sort();ARA[a]=[x for x in L if sum((x[0]-y[0])*(x[1]-y[1])<0 for y in L)<=max(1,len(L)*.12)]
if __name__=='__main__':
    if len(sys.argv)>2:
        with Pool() as P:ONCE(P.map(yap,range(1,len(H)+1),chunksize=40))
        SU=set() if len(sys.argv)>3 else {int(l.split('|')[0]) for l in open('tools/medreseler/kaynak/mesarik-numara-bak.txt',encoding='utf8') if l[:1].isdigit()}
        for n in range(int(sys.argv[1]),int(sys.argv[2])+1):
            if not SU or n in SU:yap(n,1)
    else:
        B='tools/medreseler/kaynak/mesarik-numara';E={int(l.split('|')[0]):l.strip() for l in open(B+'-elle.txt',encoding='utf8') if re.match('-?[0-9]',l)}
        with Pool() as P:R=P.map(yap,range(1,len(H)+1),chunksize=40)
        ONCE(R)
        with Pool() as P:R=P.map(yap,range(1,len(H)+1),chunksize=40)
        R=[x[:3] for x in R]
        open(B+'.txt','w',encoding='utf8').write('# mesarik-numara.py yazar; elle değiştirilmez (mesarik-numara-elle.txt)\n'+''.join((E.get(n) or f'{n} | {s}')+'\n' for n,s,_ in R)+''.join(E[n]+'\n' for n in sorted(E) if n<0))
        b=[f'{n} | {s}' for n,s,x in R if x and n not in E];open(B+'-bak.txt','w',encoding='utf8').write('\n'.join(b)+'\n');print(len(R),'hadis ·',len(b),'gözle bakılacak ·',sum(' 0; ' in f' {s}' for _,s,_ in R),'bulunamayan')
