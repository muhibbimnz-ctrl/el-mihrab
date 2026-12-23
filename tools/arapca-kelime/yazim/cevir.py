import sys; sys.path.insert(0,'/home/user/el-mihrab/tools/arapca-kelime/yazim')
from ayet import ac
"""kısa metin -> kaynak/*.py. Bir dosyada birden çok ünite olabilir."""
import sys,re,pprint
sys.path.insert(0,'/home/user/el-mihrab/tools/arapca-kelime')
from okunus import ciplak
KD='/home/user/el-mihrab/tools/arapca-kelime/kaynak/'
TUR=dict(i='isim',f='fiil',s='sıfat',d='deyim',z='zarf')
def sp(l,n,yer):
    p=[x.strip() for x in l.split('|')]
    if len(p)!=n: raise SystemExit(f'{yer}: {len(p)} alan, {n} olmalı: {l[:120]}')
    return p
def yaz(U,b):
    r=repr
    o=[f"U=dict(id={U['id']!r},no={U['no']},seviye={U['seviye']!r},alt={U['alt']!r},alan={U['alan']!r},ad={U['ad']!r},tr={U['tr']!r})","U['kelimeler']=["]
    o+=[r(k)+',' for k in U['kelimeler']]+[']',"U['pasaj']=["]
    for q in U['pasaj']: o.append(f"dict(tur={q['tur']!r},baslik={q['baslik']!r},baslikTr={q['baslikTr']!r},p={q['p']!r},\n soru={q['soru']!r}),")
    o.append(']')
    if 'diyalog' in U:
        d=U['diyalog'];o.append(f"U['diyalog']=dict(baslik={d['baslik']!r},baslikTr={d['baslikTr']!r},durum={d['durum']!r},\n kisiler={d['kisiler']!r},satirlar=[")
        o+=[' '+r(s)+',' for s in d['satirlar']]+['],sorular=[']+[' '+r(q)+',' for q in d['sorular']]+['])']
    if 'tahlil' in U:
        t=U['tahlil'];o.append("U['tahlil']=dict(")
        for k,v in t.items():
            o.append(f" {k}="+(('[\n'+''.join('  '+r(x)+',\n' for x in v)+' ]') if isinstance(v,list) else r(v))+',')
        o.append(')')
    h=U['hikaye'];o.append(f"U['hikaye']=dict(baslik={h['baslik']!r},baslikTr={h['baslikTr']!r},p=[")
    o+=[r(p)+',' for p in h['p']]+['],sorular=[']+[r(q)+',' for q in h['sorular']]+['])']
    open(KD+b.replace('-','_')+'.py','w').write('\n'.join(o)+'\n')
def oku(f):
    U=None;bol=None;bek=None;out=[]
    def bitir():
        if U: yaz(U,U['id']);out.append(U['id'])
    for no,l in enumerate(ac(open(f,encoding='utf-8').read()).splitlines(True),1):
        l=l.strip();yer=f'{f}:{no}'
        if not l: continue
        if l.startswith('@'):
            bitir();i,alan,ad,tr=sp(l[1:],4,yer);n=int(i[3:]);sv=i[:2].upper()
            U=dict(id=i,no=n,seviye=sv,alt='B2' if sv=='B1' and n>20 else sv,alan=alan,ad=ad,tr=tr,kelimeler=[],pasaj=[]);bol='W';bek=None;continue
        if l.startswith('?'):
            s,t,a,b,c=sp(l[1:],5,yer);q=(s,t,[a,b,c])
            if bol=='P': U['pasaj'][-1]['soru']=q
            else: hed['sorular'].append(q)
            continue
        m=re.match(r'#([PDHT]) (.*)',l)
        if m:
            bol=m[1];bek=None
            if bol=='P': a,b,c=sp(m[2],3,yer);U['pasaj'].append(dict(tur=a,baslik=b,baslikTr=c,p=[]))
            if bol=='D':
                a,b,c,k=sp(m[2],4,yer);hed=U['diyalog']=dict(baslik=a,baslikTr=b,durum=c,kisiler={x.split('=')[0].strip():int(x.split('=')[1]) for x in k.split(',')},satirlar=[],sorular=[])
            if bol=='H': a,b=sp(m[2],2,yer);hed=U['hikaye']=dict(baslik=a,baslikTr=b,p=[],sorular=[])
            if bol=='T': a,b,e,mu=sp(m[2],4,yer);hed=U['tahlil']=dict(baslik=a,baslikTr=b,eser=e,muellif=mu,kaynak='',url='',tanit='',ham='',p=[],lugat=[],irab=[],belagat=[],sorular=[])
            continue
        if bol=='W':
            p=[x.strip() for x in l.split('|')]
            if len(p) not in(7,8): raise SystemExit(f'{yer}: kelime {len(p)} alan: {l[:90]}')
            k,t,ek,tr,ip,o,ot=p[:7]
            g=(p[7]+' ' if len(p)==8 else '')+ciplak(k)+' '+ciplak(ek)
            if TUR[t]=='deyim' : g=(p[7] if len(p)==8 else ciplak(k).split()[-1])
            elif ' ' in ciplak(k): g=p[7] if len(p)==8 else ciplak(k).split()[0]
            U['kelimeler'].append((k,TUR[t],ek,tr,ip,o,ot,' '.join(dict.fromkeys(g.split()))));continue
        if bol=='D':
            m=re.match(r'([^:]{1,25}): (.*)\|(.*)',l)
            if not m or m[1] not in hed['kisiler']: raise SystemExit(yer+': diyalog satırı '+l[:80])
            hed['satirlar'].append((m[1],m[2].strip(),m[3].strip()));continue
        if bol=='T':
            m=re.match(r'(kaynak|url|tanit|ham)= ?(.*)',l)
            if m: hed[m[1]]=m[2];continue
            m=re.match(r'([LIB]) (.*)',l)
            if m: hed[dict(L='lugat',I='irab',B='belagat')[m[1]]].append(tuple(sp(m[2],2 if m[1]=='L' else 3,yer)));continue
        ar=bool(re.search('[\u0621-\u064a]',l)) and len(re.findall('[\u0621-\u064a]',l))>len(re.findall('[A-Za-zçğıöşüÇĞİÖŞÜ]',l))
        if ar: 
            if bek: raise SystemExit(yer+': çeviri yok')
            bek=l
        else:
            if not bek: raise SystemExit(yer+': Arapçası yok '+l[:60])
            (U['pasaj'][-1] if bol=='P' else hed)['p'].append((bek,l));bek=None
    bitir()
    for i in out: print(i,end=' ')
    print()
oku(sys.argv[1])
