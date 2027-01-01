"""Teshîl tercümesini derler (depo kökünden): KAY=<klasör> python3 tools/medreseler/kaynak/teshilt/teshilt-kur.py [bölüm…]
metin/SSS.txt (harekeli Arapça) + unite/SSS-NNN.txt (tercüme) → data/medreseler/serh/teshilt/<n>.json + serh/teshilt.json. Bölüm verilirse yalnız denetler.
unite biçimi:  # 2:1-5 | Türkçe başlık | Arapça başlık   · b: sûre bilgisi   · @5 (@6-7; sûre başı bahsi @0)   · m: her âyet için bir meâl satırı
 düz satır = metindeki sıradaki parçanın tam tercümesi; {…} tefsir edilen âyetin mânâsı, ¦…¦ beyit   · k: bir önceki parçanın izahı
 dipnot: [[aty 1/58|sayfadaki ibare]]  ·  [[Buhârî 756; Müslim 394 @ tah 1/185|ibare]] (serbest söz + yerinden doğrulanan sayfa)  ·  [[bukhari 756|ibare]] (sitedeki numarayla)  ·  [[H: Hafs rivayetinde …]] (kıraat farkı)
metin: {…} âyet lafzı ve ﴿…﴾ iktibas, Verş mushafından yazılır; {=…} ve ﴿=…﴾ başka kıraat olduğu için olduğu gibi kalır; {#…} lugat maddesinin başı."""
import json,re,sys,os,glob,importlib.util
D=os.path.dirname(os.path.abspath(__file__))+'/';C='data/medreseler/serh/teshilt'
os.environ.setdefault('KAY','/home/claude/kay')
def yukle(ad,f):
    s=importlib.util.spec_from_file_location(ad,f);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
A=yukle('A',D+'../sasi-ara.py');MT=yukle('MT',D+'teshilt-metin.py');AR=yukle('AR',D+'teshilt-ara.py');HD=yukle('HD',D+'teshilt-hadis.py');isk=MT.isk
SURE=re.findall(r"'([^']*)'",re.search(r'const SURE=\[(.*?)\]',open('medreseler.js',encoding='utf8').read())[1])
SAR=['']+re.search(r'(الفاتحة\|البقرة[^"\']*)',open('index.html',encoding='utf8').read())[1].split('|')
ESAD={'أم القرآن':1,'براءة':9,'المؤمنين':23,'حم السجدة':41,'فصلت':41,'غافر':40,'المؤمن':40,'القتال':47,'داود':38,'ص':38,'الحواريين':61,'الصف':61,'المنافقين':63,'الملك':67,'ن':68,'القلم':68,'الإنسان':76,'النبإ':78,'لم يكن':98,'البينة':98,'إذا زلزلت':99,'الزلزلة':99,'أرأيت':107,'الماعون':107,'الكافرين':109,'المسد':111,'أبي لهب':111,'ألم نشرح':94,'الشرح':94,'السجدة':32,'بني إسرائيل':17,'الإسراء':17,'الدهر':76,'المطففين':83}
hz=lambda t:re.sub('[إأآٱ]','ا',re.sub('[\u064b-\u0652\u0670]','',t)).replace('ى','ي').strip()
SNO={hz(a):i for i,a in enumerate(SAR) if a};SNO.update({hz(a):i for a,i in ESAD.items()})
HATA=[];UYAR=[];OB=D+'dogrulanan.json';OK=set(json.load(open(OB,encoding='utf8'))) if os.path.exists(OB) else set()
nz=lambda t:re.sub(' +',' ',A.nz(t).replace('ئ','ي').replace('ؤ','و').replace('ء','')).strip();SF={}
def dip(q,yer):
    if q[:2]=='H:':return q[2:].strip()
    r,_,ib=q.partition('|');soz,at,r2=r.rpartition(' @ ');r=r2.strip()
    m=re.match(r'(\w+) ([\d.]+)$',r)
    if m and m[1] in HAD:
        an=f'{m[1]} {m[2]}|{HD.nz(ib)}'
        if an not in OK:
            if HD.nz(ib) and HD.nz(ib) in HD.yuk(m[1]).get(m[2],''):OK.add(an)
            else:HATA.append(f'{yer} HADİS İBARESİ YOK {q}')
        ks=f'{HAD[m[1]]} {m[2]}'
        if m[1]=='muslim':return soz.strip()   # sitedeki numara yaygın baskınınki değil: yalnız kitabı yazılır
        return f'{soz.strip()} ({ks})' if at else ks
    m=re.match(r'(\w+) (\d+)/(\d+)$',r)
    if not m or m[1] not in AR.AD:HATA.append(f'{yer} KAYNAK? {q}');return '?'
    k,a,b=m[1],int(m[2]),int(m[3]);an=f'{k} {a}/{b}|{nz(ib)}'
    if an not in OK:
        z=nz(ib)
        if len(z)<8:HATA.append(f'{yer} İBARE KISA {q}')
        elif not os.path.exists(os.environ['KAY']+'/'+k+'.txt'):HATA.append(f'{yer} KAYNAK DOSYASI YOK {q}')
        else:
            if k not in SF:SF[k]=A.yukle(k)
            Y=SF[k]
            if (a,b) not in Y:HATA.append(f'{yer} SAYFA YOK {q}')
            elif z not in nz(Y[(a,b)]):HATA.append(f'{yer} İBARE YOK {q} → {[f"{x}/{y}" for x,y in Y if abs(x-a)<3 and abs(y-b)<6 and z in nz(Y[(x,y)])][:5]}')
            else:OK.add(an)
    ks=f'{AR.AD[k]}, '+(f's. {b}' if k in AR.TEK else f'{a}/{b}')
    return f'{soz.strip()} ({ks})' if at else ks
HAD={'bukhari':'Buhârî','muslim':'Müslim','abudawud':'Ebû Dâvûd','tirmidhi':'Tirmizî','nasai':'Nesâî','ibnmajah':'İbn Mâce','mustedrek':'Hâkim','malik':'Muvatta’'}
HF={}
def hafs(s):
    if s not in HF:HF[s]={z['n'] for z in json.load(open(f'data/q/quran-uthmani/{s}.json',encoding='utf-8-sig'))['a']}
    return HF[s]
def metin(s):
    M={};c=None;f=f'{D}metin/{s:03d}.txt'
    for l in open(f,encoding='utf8'):
        l=l.rstrip('\n').partition('\t')[0].strip()
        if not l:continue
        m=re.match(r'@(\d+):(\d+)(?:-(\d+))?$',l)
        if m:c=M.setdefault(int(m[2]),{'m':int(m[3] or m[2]),'p':[]});continue
        c['p'].append(l)
    return M
W0={}
def kel(s,n,m):
    if s not in W0:W0[s]=[(k,w,isk(w)) for k,v in sorted(MT.mushaf(s).items()) for w in v.split()]
    return [w for w in W0[s] if n<=w[0]<=m]
def bul(W,L,i=0):
    for j in range(i,len(W)-len(L)+1):
        if all(W[j+x][2]==L[x] for x in range(len(L))):return j
    return -1
def vers(x,W,i=0):
    """lafzı Verş mushafının hattına çevirir; … ile kesilmiş lafız parça parça aranır"""
    R=[]
    for p in re.split(r'(\s*(?:…|\.\.+|\*)\s*)',re.sub(r'\s*\([\u0660-\u0669]+\)','',x)):
        K=[(w,isk(w)) for w in p.split() if re.search('[\u0621-\u064a]',w)]
        if not K:R.append(' … ' if p.strip() else '');continue
        L=[k for _,k in K];j=bul(W,L,i)
        if j<0:j=bul(W,L,0)
        if j<0:return None,i
        i=j+len(L);R.append(' '.join(w[1] for w in W[j:i]))
    return re.sub(' +',' ',''.join(R)).strip(),i
DUR='[\u06d6-\u06dc]'
def lafiz(s,n,m,L,yer):
    R=[];i=0;WA=kel(s,n,m) if s and n else [];WS=kel(s,1,999) if s else []
    def ik(mm):
        x,ref=mm[1].strip(),mm[2]
        if x[:1]=='=':return '﴿'+x[1:].strip()+'﴾'+(ref or '')
        y=None
        if ref:
            r=re.match(r'\s*\[([^\]:\d\u0660-\u0669]+):? ?([\u0660-\u0669\d]+)(?: ?[-،] ?([\u0660-\u0669\d]+))?',ref);q=SNO.get(hz(r[1])) if r else None
            if not q:UYAR.append(f'{yer} sûre adı? {ref}')
            else:
                a=int(r[2]);b=int(r[3] or a);y,_=vers(x,kel(q,a,b+1))
                if y is None:
                    y,_=vers(x,kel(q,1,999));
                    if y:UYAR.append(f'{yer} iktibas âyet numarası başka: {ref} {x[:40]}')
        elif s:
            y,_=vers(x,WA)
            if y is None:y,_=vers(x,WS)
        if y is None:
            if ref or s:UYAR.append(f'{yer} İKTİBAS MUSHAFTA YOK {x[:60]} {ref or ""}')
            y=x
        return '﴿'+re.sub(DUR+'$','',y).strip()+'﴾'+(ref or '')
    for l in L:
        l=l.replace('~','');P=[]
        for j,x in enumerate(re.split(r'\{(.*?)\}',l)):
            x=x.strip()
            if not x:continue
            if j%2==0:P.append(['m',re.sub(r'﴿([^﴾]*)﴾(\s*\[[^\]]*\])?',ik,x)]);continue
            if x[0]=='=':P.append(['k',x[1:].strip()]);continue
            if x[0]=='#':P.append(['h',x[1:].strip()]);continue
            y,i2=vers(x,WA,i)
            if y is None:HATA.append(f'{yer} LAFIZ MUSHAFTA YOK {x}');y=x
            else:i=i2
            P.append(['k',re.sub(DUR+'$','',y).strip()])
        R.append(P)
    return R
def tr_(t):
    t=re.sub(r'(?<=\w)\'(?=\w)','’',t);t=re.sub(r'(^|[\s(¦{—])\'',r'\1‘',t).replace("'",'’');return re.sub(r'(^|[\s(¦{—‘])"',r'\1“',t).replace('"','”')
def oku(f):
    U=None;c=None
    for no,l in enumerate(open(f,encoding='utf8'),1):
        l=l.strip()
        if not l:continue
        y=f'{os.path.basename(f)}:{no}'
        if l[0]=='#':
            m=re.match(r'# (\d+):(\d+)-(\d+) \| (.+?) \| (.+)$',l);assert m,y;U={'s':int(m[1]),'a':int(m[2]),'b':int(m[3]),'t':tr_(m[4]),'ta':m[5].strip(),'g':[],'o':[]};continue
        l=re.sub(r'\[\[.*?\]\]|[^\[]+|\[',lambda m:m[0] if m[0][:2]=='[[' else tr_(m[0]),l) if l[0]!='@' else l
        if l[:3]=='b: ':U['g'].append((l[3:],y));continue
        m=re.match(r'@(\d+)(?:-(\d+))?$',l)
        if m:c={'n':int(m[1]),'m':int(m[2] or m[1]),'f':[],'me':[],'y':y};U['o'].append(c);continue
        if l[:3]=='m: ':c['me'].append((l[3:],y));continue
        if l[:3]=='k: ':
            if not c['f']:HATA.append(y+' izahtan önce tercüme yok');continue
            c['f'][-1][1].append((l[3:],y))
        else:c['f'].append(((l,y),[]))
    return U
def fark():
    """metin dosyalarının harfleri, baskıdan kurulan metinle aynı mı (notlar/SSS.txt'deki 'eski → yeni' tashihleri dışında)"""
    B=json.load(open(os.environ['KAY']+'/teshil/bolum.json',encoding='utf8'));N=MT.N;z=0
    from difflib import SequenceMatcher
    for f in sorted(glob.glob(D+'metin/*.txt')):
        k=os.path.basename(f)[:3];t=' '.join(l.partition('\t')[0] for l in open(f,encoding='utf8') if l[0]!='@');y=lambda t:N.nz(re.sub(r'\([\u0660-\u0669]+\)|\[[^\]]*\]|[{}﴿﴾¦~=#]',' ',t))
        a=y(' '.join(MT.lig(l) for x,_,l in B[k][(1 if k!='000' else 0):] if not re.match(r'\[ ?﴿',l)));b=y(t);nt=open(f'{D}notlar/{k}.txt',encoding='utf8').read() if os.path.exists(f'{D}notlar/{k}.txt') else ''
        if a==b:continue
        for o,i,j,p,q in SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
            if o=='equal':continue
            e,n=' '.join(a[i:j]) or '∅',' '.join(b[p:q]) or '∅'
            if f'{e} → {n}' in nt:continue
            z+=1;print(f'  METİN FARKI {k}: {" ".join(a[max(0,i-3):i])} [{e} → {n}] {" ".join(a[j:j+3])}')
    print('metin farkı',z);return z
if __name__=='__main__':
    SEC=[x if '-' in x else f'{int(x):03d}-' for x in sys.argv[1:] if x[0]!='-']
    U=[oku(f) for f in sorted(glob.glob(D+'unite/*.txt')) if not SEC or any(os.path.basename(f).startswith(x) for x in SEC)];Z=[];kel_=izk=ds=ark=ay=0;kisa=[]
    for u in U:
        s=u['s'];M=metin(s);n=[0]
        def isle(t,y,L):
            def f(m):
                global ds
                ds+=1;n[0]+=1;L.append([n[0],tr_(dip(m[1],y))]);return f'[^{n[0]}]'
            t=re.sub(r' ?\[\[(.+?)\]\]',f,t)
            if '[[' in t or ']]' in t:HATA.append(y+' dipnot biçimi')
            return t
        z={'s':s,'a':max(u['a'],1),'b':u['b'],'t':u['t'],'ta':u['ta'],'g':[],'d':[],'o':[]};bek=u['a']
        if s and u['a']<=1:z['h']='';z['ad']=SAR[s]
        for t,y in u['g']:z['g'].append(isle(t,y,z['d']))
        for c in u['o']:
            if c['n']!=bek:HATA.append(f'{s}:{c["n"]} sıra bozuk, beklenen {bek}')
            bek=c['m']+1;m=M.get(c['n'])
            if not m or m['m']!=c['m']:HATA.append(f'{c["y"]} {s}:{c["n"]} metin öbeği uyuşmuyor {m and m["m"]}');continue
            if len(m['p'])!=len(c['f']):HATA.append(f'{c["y"]} {s}:{c["n"]} PARÇA SAYISI metin {len(m["p"])} tercüme {len(c["f"])}')
            o={'n':c['n'],'m':c['m'],'y':[],'yd':[],'c':lafiz(s,c['n'],c['m'],m['p'],c['y']),'f':[]}
            if s and c['n']:
                R=range(c['n'],c['m']+1);ay+=len(R)
                if len(c['me'])!=len(R):HATA.append(f'{c["y"]} MEÂL SAYISI âyet {len(R)} meâl {len(c["me"])}')
                for v,(t,y) in zip(R,c['me']):o['y'].append([MT.mushaf(s)[v],isle(t,y,o['yd'])])
            for i,((t,y),K) in enumerate(c['f']):
                if t.count('{')!=t.count('}') or t.count('¦')%2:HATA.append(y+' parantez')
                d=[];tt=isle(t,y,d);kk=[isle(x,yy,d) for x,yy in K];o['f'].append({'t':tt,'k':kk,'d':d})
                for x,yy in K:
                    izk+=len(x.split())
                tr=len(tt.split());kel_+=tr
                if i<len(m['p']):
                    ar=len(m['p'][i].split());ark+=ar
                    if tr<ar*.72 and ar>10:kisa.append(f'{y} {tr}/{ar}')
                    if ('{' in m['p'][i])!=('{' in t):HATA.append(y+' lafız işareti bir yanda var')
                    if '~' in m['p'][i]:HATA.append(y+' bakılmamış hareke ~')
            z['o'].append(o)
        if bek!=u['b']+1:HATA.append(f'{s}:{u["a"]} ünite {u["b"]}de bitmeli, {bek-1}de bitti')
        Z.append(z)
    print(len(Z),'ünite',ay,'âyet',ark,'Arapça',kel_,'tercüme',izk,'izah kelimesi',ds,'dipnot · hata',len(HATA))
    for h in HATA:print(' ',h)
    for h in UYAR:print('  uyarı',h)
    if kisa:print('KISA TERCÜME?',*kisa,sep='\n  ')
    json.dump(sorted(OK),open(OB,'w',encoding='utf8'),ensure_ascii=False,indent=0)
    if SEC:sys.exit(1 if HATA else 0)
    fz=fark()
    mk=D+'mukaddime.txt'
    if Z and os.path.exists(mk):
        L=[];
        for l in open(mk,encoding='utf8'):
            l=l.rstrip('\n')
            if not l.strip():continue
            if l[0]=='|':L[-1]['t'].append([tr_(x.strip()) for x in l.strip('|').split('|')])
            elif l[:3]=='tb:':L.append({'b':tr_(l[3:].strip()),'t':[]})
            else:L.append(tr_(l.strip()))
        Z[0]['mk']=L
    os.makedirs(C,exist_ok=True);yz=lambda f,v:open(f,'w',encoding='utf8').write(re.sub(r'¦((?:\[\^\d+\])+)',r'\1¦',json.dumps(v,ensure_ascii=False,separators=(',',':'))))
    for f in glob.glob(C+'/*.json'):os.remove(f)
    for i,z in enumerate(Z):yz(f'{C}/{i}.json',z)
    yz(C+'.json',[{'s':z['s'],'a':z['a'],'b':z['b'],'t':(f'{SURE[z["s"]]} {z["a"]}'+(f'-{z["b"]}' if z['b']>z['a'] else '')+': ' if z['s'] else '')+z['t']} for z in Z])
    sys.exit(1 if HATA or fz else 0)
