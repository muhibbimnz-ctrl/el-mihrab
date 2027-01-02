"""es-Sirâcî: siraci-unite/NN.txt → serh/siraci.json ve metin/siraci.json (katr-kur.py'den uyarlandı; tek adımda derler, mesele cetvellerini kendi hesaplar).
Kullanım (depo kökünden): KAY=<Şâmile sayfaları> [CIKTI=<deneme>/data/medreseler] python3 tools/medreseler/kaynak/siraci-kur.py
Metin siraci.txt'dedir, cümleciklere bölünür; `p: 4-6` o sıradaki cümlecikleri aynen alır (harekeye dokunulmaz, atlanan/çift alınan hata verir). `z: 36` metindeki şekil cetvele çevrilmiştir.
Satırlar: ## Ar | Tr · g: giriş · bs: ara başlık · p:/t: metin ve tercümesi · k: izah · ms: misal, adım adım çözüm · kd: kaide · dk: tenbih · tb: başlık || a|b || … · oz: · s: soru | doğru | yanlış… | | açıklama
he: başlık | Koca:1:1/2 ; Öz kız kardeş:5:2/3 | a=6 v=7 t=35   → cetveli hesaplar, sonucu kitabın verdiğiyle karşılaştırır. Pay: kesir · k2 (kalandan 2 pay) · 1/6+k1 · - (düşer). a asıl, v avl, r red, t tashih.
Dipnot [[kod c/s|ne söylendiği|sayfadaki ibare]] · [[N|nüsha notu]] · [[A 4:11]]. srf ve beh resimden okundu: ibareleri siraci-el-kaynak.txt'ye yazılır."""
import sys,re,glob,os,json,functools,html
from fractions import Fraction as F
from math import lcm,gcd
K='siraci';B='tools/medreseler/kaynak/';KL=B+K+'-unite/';CK=os.environ.get('CIKTI','data/medreseler');KAYD=os.environ.get('KAY','/root/s/kay')+'/'
KY=json.load(open(KL+'kaynak.json',encoding='utf8'));ER=0
def hata(*a):
    global ER;ER+=1;print('HATA',*a)
def nz(t):
    t=re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u0640\u06d6-\u06ed«»]','',t);t=re.sub('[أإآٱ]','ا',t).replace('ى','ي').replace('ة','ه').replace('ؤ','و').replace('ئ','ي').replace('ﷺ','').replace('ک','ك').replace('ی','ي')
    return ' '.join(re.findall('[\u0621-\u064a]+',t))
# --- metin ---
S=[];buf=[];pg=0;bas=''
def at():
    t=' '.join(buf).strip();buf.clear()
    for c in re.split(r'(?<=[.؛:؟])\s+(?![^«]*»)',t) if t else []:S.append((pg,c.strip()))
for l in open(B+K+'.txt',encoding='utf8'):
    l=l.strip()
    if not l:continue
    if re.match(r'@\d+',l):pg=int(l[1:]);continue
    if l[0]=='#' or l[:2]=='%%':at();S.append((pg,l));continue
    buf.append(l)
    if l[-1] in '.؟':at()
at()
# --- kaynaklar ---
HAD={'buh':'bukhari','msl':'muslim','tir':'tirmidhi','edv':'abudawud','nes':'nasai','ibm':'ibnmajah','ahm':'ahmed','mlk':'malik','byh':'beyhaki','drk':'darekutni','ibs':'ibnebiseybe'};RES={'srf','beh'};EL=set()
@functools.lru_cache(None)
def sayfalar(k):
    D={}
    if k in HAD:
        for x in json.load(open(f'data/hadis/ara/{HAD[k]}.json',encoding='utf8')):
            a=(1,int(x[0][-1] if isinstance(x[0],list) else x[0]));D[a]=D.get(a,'')+' '+nz(x[1])
        return D
    for l in sorted((json.loads(l) for l in open(KAYD+k+'.jsonl',encoding='utf8')),key=lambda x:x['id']):
        a=(l['c'],l['s']);D[a]=D.get(a,'')+' '+html.unescape(re.sub('<[^>]+>',' ',re.sub(r'<a [^>]*btn_tag.*?</a>','',l['h'],flags=re.S)))
    return {a:nz(t) for a,t in D.items()}
def bul(k,c,s,an):
    T=sayfalar(k).get((c,s))
    return None if T is None else nz(an).replace(' ','') in T.replace(' ','')
Q={};ML={}
def icirt(t):t=t.replace('biriananın','biri ananın').replace("'",'’');t=re.sub('"([^"]*)"',r'‘\1’',t.replace('“','‘').replace('”','’'));return re.sub('^"','‘',t).replace('"','’')
def aye(s,a):
    if s not in Q:
        Q[s]={x['n']:x['t'].replace('\ufeff','') for x in json.load(open(f'data/q/quran-simple/{s}.json',encoding='utf8'))['a']};ML[s]={x['n']:x['t'] for x in json.load(open(f'data/q/tr.yazir/{s}.json',encoding='utf8'))['a']}
    return re.sub(' ?[\u06d6-\u06ed]','',Q[s][a]).strip()
SRA=re.findall(r"'([^']*)'",re.search(r'const SURE=\[(.*?)\]',open('medreseler.js',encoding='utf8').read())[1])
# --- hesap ---
KR=('Koca','Eş')
def hesap(u,bsl,sp,bek):
    """vârislerin hissesini kesirle bulur: farz, kalan, avl, red; tashih = fert hisselerinin en küçük ortak mahreci"""
    V=[]
    for x in sp.split(';'):
        y=[q.strip() for q in x.split(':')];ad,n,p=y[0],int(y[1]),y[2];f=F(0);w=0
        if p!='-':
            for q in p.split('+'):
                if q[0]=='k':w+=int(q[1:] or 1)
                else:f+=F(q)
        V.append([ad,n,p,f,w,y[3] if len(y)>3 else None])
    ft=sum(v[3] for v in V);wt=sum(v[1]*v[4] for v in V);a=lcm(*[v[3].denominator for v in V]);son={};H=[]
    if ft>1:
        av=int(ft*a);son={'a':a,'v':av};H=[v[3]*a/av for v in V];sh=[v[3]*a for v in V];asl=av
    elif wt:
        H=[v[3]+(1-ft)*F(v[1]*v[4],wt) for v in V];asl=a if a>1 else wt
        son={'a':asl};sh=[h*asl for h in H]
    elif ft<1:   # red
        es=[v for v in V if v[0].split()[-1].split('(')[0] in KR or v[0] in KR or v[0].startswith(KR)];eo=sum(v[3] for v in es);R=[v for v in V if v not in es and v[3]]
        rt=sum(v[3] for v in R);H=[v[3] if v in es else (1-eo)*v[3]/rt for v in V]
        if len(R)==1:asl=eo.denominator if es else R[0][1]
        else:
            m=lcm(*[v[3].denominator for v in R]);pay=[int(v[3]*m) for v in R];g=gcd(*pay);rm=sum(pay)//g
            if not es:asl=rm
            else:
                d=eo.denominator;kal=d-eo.numerator;asl=d if kal%rm==0 else d*rm
        son={'a':a,'r':asl};sh=[h*asl for h in H]
    else:asl=a;son={'a':a};H=[v[3] for v in V];sh=[h*a for h in H]
    t=lcm(*[(h/v[1]).denominator for h,v in zip(H,V)],asl)
    if t!=asl:son['t']=t
    if sum(H)!=1:hata('TOPLAM',u,bsl,sum(H))
    if bek.strip():
        b={x[0]:int(x[2:]) for x in bek.split()}
        for k in set(b)|set(son):
            if k=='a' and 'r' in son and 'a' not in b:continue
            if b.get(k)!=son.get(k):hata('HESAP TUTMADI',u,bsl,'kitap',b,'hesap',son);break
    else:hata('BEKLENEN YOK',u,bsl,son)
    fr=lambda x:str(x.numerator) if x.denominator==1 else f'{x.numerator}/{x.denominator}'
    def py(v):
        if v[5]:return v[5]
        if v[2]=='-':return 'düşer'
        return ' + '.join(x for x in ([fr(v[3])] if v[3] else [])+(['kalan'] if v[4] else []))
    cok=any(v[1]>1 for v in V);T=[['Mirasçı','Payı','Sehmi']+(['Tashihte'] if 't' in son else [])+(['Her birine'] if cok else [])]
    for v,h,s in zip(V,H,sh):
        say='' if v[1]==1 else {2:'İki ',3:'Üç ',4:'Dört ',5:'Beş ',6:'Altı ',7:'Yedi ',8:'Sekiz ',9:'Dokuz ',10:'On ',12:'On iki ',15:'On beş ',18:'On sekiz '}[v[1]]
        ad=(say+v[0][0].lower().replace('i̇','i')+v[0][1:]) if say else v[0]
        if v[0][0]=='İ' and say:ad=say+'i'+v[0][1:]
        if say and (m:=re.match(r'(Oğlun|\d\..* derecedeki) (.*)',v[0])):ad=m[1]+' '+say.lower()+m[2]   # “oğlun üç kızı”
        T.append([ad,py(v)]+([fr(s)]+([fr(h*t)] if 't' in son else [])+([fr(h*t/v[1])] if cok else []) if h else ['—']*(len(T[0])-2)))
    T.append(['Toplam','',fr(sum(sh))]+([str(t)] if 't' in son else [])+([''] if cok else []))
    bs=(f'red ile {son["r"]}’'+'den' if 0 else '')
    ac=' · '.join([f'aslı {son["a"]}']+([f'avl ile {son["v"]}'] if 'v' in son else [])+([f'red ile {son["r"]}'] if 'r' in son else [])+([f'tashihi {son["t"]}'] if 't' in son else []))
    if not re.search('göre|önce|derece|sayıl|olsaydı|ölüm|kişi|tesir|Her bir|malı',bsl):
        R=[r for r in T[1:-1]];son_='t' in son;ix=3 if son_ else 2;ad=[r[0][0].lower().replace('i̇','i')+r[0][1:] if r[0][0]!='İ' else 'i'+r[0][1:] for r in R]
        ht='; '.join(f'{r[0]}: '+(f'{r[ix]}'+(f', her birine {r[ix+1]}' if cok and v[1]>1 else '') if r[ix]!='—' else 'almaz') for r,v in zip(R,V))
        AE.append([(son_)+('v' in son)+('r' in son),f'Ölenin mirasçıları: {", ".join(ad)}. Meselenin aslını ve hisseleri bul.',f'{ac[0].upper()+ac[1:]}. {ht}.'])
    return {'b':f'{bsl} — {ac}','t':T}
# --- üniteler ---
OUT=[];MT=[];AE=[];dip=0;KUL=set();AL=[];HS=0;SG=0;SAY={}
BSL=[]
for f in sorted(glob.glob(KL+'[0-9]*.txt')):
    u=int(os.path.basename(f)[:2])
    if not u:continue
    Z={'a':'','t':'','gr':None};O=[];oz=[];g=[];SO=[];o=None;EL_=[];AE.clear()
    for l in open(f,encoding='utf8'):
        l=l.strip()
        if not l:continue
        if l[:2]=='##':Z['a'],Z['t'],Z['gr']=[x.strip() for x in l[2:].split('|')];continue
        m=re.match(r'(\w+): ?(.*)',l)
        if not m:hata('SATIR',u,l[:60]);continue
        t,v=m[1],m[2]
        if t=='g':g.append(v);continue
        if t=='oz':oz.append(v);continue
        if t=='s':
            so=[x.strip() for x in v.split('|') if x.strip()]
            if len(so)!=5:hata('SORU',u,v[:60])
            SO.append(so);continue
        if t=='al':EL_.append([x.strip() for x in v.split('|')]);continue
        if t=='bs':o={'h':['',v],'N':[]};O.append(o);continue
        if o is None:hata('BAŞLIKSIZ',u,l[:50]);continue
        if t in('p','z'):
            a,b=(map(int,v.split('-')) if '-' in v else (int(v),)*2);AL+=range(a,b+1)
            if t=='z':continue
            if o.get('dz'):o={'N':[]};O.append(o)   # izahtan sonra gelen metin yeni öbek açar
            if any(S[i][1][0] in '#%' for i in range(a,b+1)):hata('BAŞLIK METİNDE',u,v)
            if a and S[a-1][1][0]=='#':   # bölüm başlığı kendi yerinde görünür; ünitenin adıysa tekrarlanmaz
                bb=S[a-1][1][1:].strip();BSL.append(a-1)
                if bb!=Z['a']:o.setdefault('h',['',''])[0]=bb
            o.setdefault('p',[]).append(' '.join(S[i][1] for i in range(a,b+1)));o['son']='p';continue
        if t=='hs':   # hs: F(1,6)*… == … → özel hesabın sağlaması, doğru çıkmazsa hata
            SG+=1
            try:ok=eval(v,{'F':F,'lcm':lcm,'gcd':gcd,'sum':sum})
            except Exception as e:ok=e
            if ok is not True:hata('SAĞLAMA',u,v[:80],ok)
            continue
        if t=='he':
            y=v.split('|');o['dz']=o.get('dz','')+'c';o.setdefault('tb',[]).append(hesap(u,y[0].strip(),y[1],y[2] if len(y)>2 else ''));HS+=1;continue
        def dn(x):
            global dip
            y=[q.strip() for q in x[1].split('|')]
            if y[0][:2]=='A ':
                s,a=map(int,y[0][2:].split(':'))
                if len(y)>2:   # âyetin yalnız ilgili parçası: Arapçası mushafta aranır
                    if y[1] not in aye(s,a):hata('ÂYET PARÇASI YOK',s,a,y[1],aye(s,a))
                    n=[f'{SRA[s]} {s}/{a}',f'﴿{y[1]}﴾ “{y[2]}”']
                else:n=[f'{SRA[s]} {s}/{a}',f'﴿{aye(s,a)}﴾ “{icirt(ML[s][a])}”']
            elif y[0]=='N':n=['*',y[1]]
            else:
                k,p=y[0].split(' ',1);c,s=(p.split('/') if '/' in p else (1,p))
                if k not in KY:hata('KAYNAK YOK',u,y[0]);return ''
                if len(y)<3:hata('İBARESİZ',u,y[0]);return ''
                if k in RES:EL.add((k,int(s),y[2]))
                elif not (r:=bul(k,int(c),int(s),y[2])):
                    yr=[f'{a}/{b}' for (a,b),T in sayfalar(k).items() if nz(y[2]).replace(' ','') in T.replace(' ','')][:5];hata('SAYFA YOK' if r is None else 'İBARE YOK',u,y[0],y[2],yr)
                KUL.add(k);n=[KY[k][0]+' '+(p if KY[k][2]==0 else str(s)),y[1]]
            if n in o['N']:return f'[^{o["N"].index(n)+1}]'
            o['N'].append(n);dip+=1;return f'[^{len(o["N"])}]'
        v=re.sub(r'\[\[(.+?)\]\]',dn,v)
        if t=='t':
            if o.get('son')!='p':hata('SIRA',u,l[:60])
            o['t']=o['t']+'\n¶'+v if o.get('t') else v;o['son']='t'
        elif t=='tb':
            b,*r=v.split('||');T=[[c.strip() for c in x.split('|')] for x in r]
            if len({len(x) for x in T})!=1:hata('CETVEL EŞİT DEĞİL',u,b)
            o['dz']=o.get('dz','')+'c';o.setdefault('tb',[]).append({'b':b.strip(),'t':T})
        elif t in('k','ms','kd','dk'):o['dz']=o.get('dz','')+{'k':'h','ms':'s','kd':'q','dk':'d'}[t];o.setdefault({'k':'mh'}.get(t,t),[]).append(v)
        else:hata('SATIR TÜRÜ',u,t)
    for o in O:
        if len(o.get('p',[]))!=len(o.get('t','').split('\n¶') if o.get('t') else []):hata('METİN–TERCÜME SAYISI',u,o.get('h','-'))
        o.pop('son',0);N=o.pop('N')
        if N:o['ky']=N
    if not 3<=len(oz)<=7:hata('ÖZET',u,len(oz))
    for q in SO:
        if len(q)<4:hata('SORU',u,q[0])
    AE=[x for i,x in enumerate(AE) if x[1] not in [y[1] for y in AE[:i]]];n6=max(0,6-len(EL_));sec=sorted(sorted(range(len(AE)),key=lambda i:-AE[i][0])[:n6])
    al=EL_+[AE[i][1:] for i in sec]
    if len(al)<3:hata('ALIŞTIRMA AZ',u,len(al))
    Z.update({'g':g,'o':O,'s':SO,'oz':oz,'al':al,'e':0});SAY[u]=sum(len(o.get('ky',[])) for o in O);OUT.append(Z);MT.append([Z['a'],[p for o in O for p in o.get('p',[])]])
BSL_=[t for i,(p,t) in enumerate(S) if t[0]=='#' and i not in BSL]
if BSL_:hata('BAŞLIK GÖRÜNMÜYOR',BSL_)
TUM=[i for i,(p,t) in enumerate(S) if t[0]!='#']
if sorted(set(AL))!=AL or len(set(AL))!=len(AL):hata('SIRA YAHUT ÇİFT CÜMLECİK',[x for x in AL if AL.count(x)>1][:9],[b for a,b in zip(AL,AL[1:]) if b<a][:9])
eks=[i for i in TUM if i not in set(AL)]
if eks and '--ara' not in sys.argv:hata('ATLANAN CÜMLECİK',len(eks),eks[:12])
if os.path.exists(KL+'00.txt') and OUT:
    mk=[]
    for l in open(KL+'00.txt',encoding='utf8'):
        l=l.rstrip('\n')
        if not l.strip():continue
        if l[:4]=='mk: ':mk.append(l[4:])
        elif l[:4]=='mt: ':mk.append({'b':l[4:],'t':[]})
        elif l[0]=='|':mk[-1]['t'].append([c.strip() for c in l.strip().strip('|').split('|')])
    OUT[0]['mk']=mk;j=json.dumps(mk,ensure_ascii=False)
    for q in KUL:
        if f'"{KY[q][0]}"' not in j:hata('MUKADDİMEDE RUMUZ YOK',q)
open(B+K+'-el-kaynak.txt','w',encoding='utf8').write('# Resimden okunan kaynaklardan dipnotlara alınan ibareler (kod sayfa| ibare). srf: basılı sayfa = PDF sayfası; beh: görüntü sayısı\n'+''.join(f'{a} {b}| {c}\n' for a,b,c in sorted(EL)))
if not ER or os.environ.get('CIKTI'):
    for d,x in(('serh',OUT),('metin',MT)):os.makedirs(f'{CK}/{d}',exist_ok=True);json.dump(x,open(f'{CK}/{d}/{K}.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
print(len(OUT),'ünite ·',dip,'dipnot ·',HS,'hesaplanan mesele · hata',ER,'· kalan cümlecik',len(eks),SAY)
