"""el-İhtiyâr metnini kurar (depo kökünden): KAY=… python3 tools/medreseler/kaynak/ihtiyar-metin.py [cilt…]  → kaynak/ihtiyar-metin/<cilt>.txt
Girdi: KAY/sm/1066/<n>.html (Şâmile 1066, harekeli). Üstteki el-Muhtâr metninin harfleri (س م سم ز ف) şerhin içindeki ( ) metnine kelime hizasıyla taşınır: ‹ز›.
Satırlar: `# s 1/13` sayfa · `# b başlık` nâşirin başlığı · öbür satırlar metin. ( ) el-Muhtâr, dışı el-İhtiyâr; ﴿ ﴾ âyet; «» hadis.
Düzeltmeler ihtiyar-duzelt.txt'den: `1/13 | eski => yeni # sebep`. Yerleşmeyen harf, üst metin ile şerh içi metin farkı KAY/ust-fark-<cilt>.txt'ye yazılır."""
import re,html,sys,os,difflib,glob
KAY=os.environ.get('KAY','/home/claude/kay');KK='tools/medreseler/kaynak/'
SIN={1:(1,174),2:(175,345),3:(346,524),4:(525,704),5:(705,834)}
def nz(t):t=re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u0640]','',t);t=re.sub('[أإآٱ]','ا',t).replace('ى','ي').replace('ة','ه');return re.findall('[\u0621-\u064a]+',t)
DZ={}
if os.path.exists(KK+'ihtiyar-duzelt.txt'):
    for l in open(KK+'ihtiyar-duzelt.txt',encoding='utf8'):
        if '=>' in l and l[0]!='#':
            y,r=l.rstrip('\n').split(' | ',1);a,b=r.split(' => ',1);b=re.sub(r' *# .*','',b);DZ.setdefault(y.strip(),[]).append((a.strip(),b.strip()))
def sayfa(n):
    t=open(f'{KAY}/sm/1066/{n}.html',encoding='utf8').read();i=t.find('class="nass');x=t[i:];x=x[:x.find('id="appended_pages"')];no=int(re.search(r'data-page-num="(\d+)"',x)[1]);x=x[x.find('>')+1:]
    x=re.sub(r'<a [^>]*class="btn_tag.*?</a>','',x,flags=re.S);x=re.sub(r'<span class="c4">(.*?)</span>',lambda m:'⟦'+m[1]+'⟧',x,flags=re.S);x=re.sub(r'<br ?/?>|</p>','\n',x);x=html.unescape(re.sub(r'<[^>]+>','',x));x=re.sub(r' *<(div|/div).*$','',x)
    P=[re.sub(r'[ \t\u00a0]+',' ',p).strip() for p in x.split('\n')];P=[p for p in P if p]
    k=next((j for j,p in enumerate(P) if p.strip('ـ')=='' ),None)
    return no,(P[:k] if k is not None else []),(P[k+1:] if k is not None else P)
def duz(p):
    p=p.replace('- صَلَّى اللَّهُ عَلَيْهِ وَسَلَّمَ -','ﷺ')
    p=re.sub(r' ?- ?((?:عَلَيْهِ|عَلَيْهِمُ?|رَضِيَ|رَحِمَ|صَلَّى|تَعَالَى|سُبْحَانَهُ|عَزَّ|صَلَوَاتُ|جَلَّ|كَرَّمَ)[^-]{2,60}?) ?-(?= |$|[،.:؛»)])',r' \1',p)
    p=p.replace(' ;','؛').replace(';','؛').replace('( ','(').replace(' )',')');p=re.sub(r' +([،.؛:؟»)])',r'\1',p);p=re.sub(r'«\s+','«',p)
    p=p.replace('"','');p=re.sub(r' +([،.؛:؟»)])',r'\1',p);p=re.sub(r'([(«])\s+',r'\1',p);p=re.sub(r'\{([^{}]*)\}',r'﴿\1﴾',p);return re.sub(r' {2,}',' ',p).strip()
def kur(c):
    U=[];S=[];a,b=SIN[c]   # U: üst metin kelimeleri (kelime, harf|None, sayfa)
    for n in range(a,b+1):
        no,u,s=sayfa(n);yer=f'{c}/{no}'
        for p in u:
            p=re.sub(r'⟦.*?⟧','',p)
            for m in re.finditer(r'\(([سمزف ]+)\)|([^\s()]+)',p):
                if m[1]:
                    if U:U[-1][1]+=re.findall('سم|س|م|ز|ف',m[1])
                else:
                    for w in nz(m[2]):U.append([w,[],yer])
        S.append(('s',yer))
        if c==1 and no==5:   # el-Muhtâr'ın kendi mukaddimesi (s. 5-6) şerhte tekrarlanmaz, üst metinden alınır
            for y2,uu in ((yer,u),('1/6',sayfa(n+1)[1])):
                S.append(('s',y2))
                for p in uu:
                    p=re.sub(r'⟦.*?⟧','',p).strip()
                    if p:S.append(('m','('+re.sub(r'\((سم|س|م|ز|ف)\)',r'‹\1›',p)+')'))
            S.append(('s',yer))
        for p in s:
            if re.fullmatch(r'⟦\[?الاختيار لتعليل المختار\]?⟧',p):continue
            for q in re.split(r'(⟦.*?⟧)',p):
                q=q.strip()
                if not q:continue
                if q[0]=='⟦' and (':' in q or re.search('[0-9٠-٩]',q)):
                    S.append(('a',q.strip('⟦⟧[] ')));continue   # âyetin yeri
                if q[0]=='⟦':S.append(('b',q.strip('⟦⟧[] ')));continue
                S.append(('m',q))
        # âyet yeri önceki parçayla sonraki parçayı aynı satırda birleştirir
    T=[]
    for i,(k,x) in enumerate(S):
        if k=='m' and T and T[-1][0]=='a':
            ay=T.pop()[1];T[-1]=('m',T[-1][1]+' ⁅'+ay+'⁆ '+x) if T[-1][0]=='m' else T[-1]
            if '⁅'+ay not in T[-1][1]:T.append(('m',x))
        else:T.append((k,x))
    T=[(('m',(T[j-1][1] if 0 else '')+x) if k=='a' else (k,x)) for j,(k,x) in enumerate(T)]
    out=[];yer=''
    for k,x in T:
        if k=='s':yer=x;out.append(['s',x]);continue
        if k=='b':out.append(['b',x]);continue
        if re.fullmatch(r'[^\u0621-\u064a]*',x) or re.fullmatch(r'\S+: [٠-٩0-9،, -]+',x):
            if out[-1][0]=='m':out[-1][1]+=' ⁅'+x+'⁆'
            continue
        x=duz(x)
        for e,y in DZ.get(yer,[]):
            if x.count(e)==1:x=x.replace(e,y);DZ[yer]=[z for z in DZ[yer] if z!=(e,y)]
        if x and out[-1][0]=='b':   # nâşirin köşeli ayraca aldığı kitap ve bâb adı el-Muhtâr'ın sözüdür; harekesi alt satırda kalmış başlık da metindendir
            m=re.match('[\u064b-\u0652]+',x);b=out[-1][1]
            if not re.match('فَصْلٌ|بَابُ|كِتَابُ',x) and (m or re.match('(باب|كتاب)$',(nz(b) or [''])[0])):
                x=x[len(m[0]) if m else 0:].strip();b=re.sub('[\u064b-\u0650\u0652]+$','',b)+(m[0] if m else re.search('[\u064b-\u0650\u0652]*$',b)[0])
                for e,y in DZ.get('b',[]):
                    if b==e:b=y
                if re.match(r'[^()]*\)|،',x):x='('+b+('' if x[0]=='،' else ' ')+x
                else:x='('+b+') '+x
        if x:out.append(['m',x.replace(') :','):')])
    for y,L in DZ.items():
        if y.startswith(f'{c}/'):
            for e,_ in L:print('DÜZELTME YERLEŞMEDİ',y,'|',e)
    # ( ) içi kelimeler: (satır no, bitiş yeri)
    M=[];ac=0;onc=0;yer=''
    for i,(k,x) in enumerate(out):
        if k=='s':yer=x
        if k!='m':continue
        for m in re.finditer(r'[()]|[^\s()]+',x):
            if m[0]=='(':ac+=1
            elif m[0]==')':ac-=1
            elif ac>0:
                for w in nz(m[0]):M.append((w,i,m.end(),yer,m.end()))
        b_=0;ek=0
        for h in x:
            b_+=(h=='(')-(h==')')
            if b_<0:ek+=1;b_=0
            if b_>1:print('İÇ İÇE',yer,x[:60]);b_=1
        if ek!=(1 if onc else 0):print('PARANTEZ',yer,'açılmamış ) ' if ek else 'önceki kapanmadı (',ek,'|',(re.search(r'^[^()]*\)|\)[^()]*\)',x) or [x[:90]])[0][-400:])
        onc=b_;ac=b_
    A=[u[0] for u in U];B=[m[0] for m in M];sm=difflib.SequenceMatcher(None,A,B,autojunk=False);ES={};F=[]
    for t,i1,i2,j1,j2 in sm.get_opcodes():
        if t=='equal' or (t=='replace' and i2-i1==j2-j1):
            for d in range(i2-i1):ES[i1+d]=j1+d
        if t!='equal':F.append(f"{U[min(i1,len(U)-1)][2]} üst[{' '.join(A[i1:i2])}] şerh içi[{' '.join(B[j1:j2])}] önce: {' '.join(A[max(0,i1-4):i1])}")
    yaz={};ky=0
    for i,u in enumerate(U):
        if not u[1] or u[2] in('1/5','1/6'):continue
        if i in ES:yaz.setdefault(M[ES[i]][1],[]).append((M[ES[i]][2],''.join(f' ‹{h}›' for h in u[1])))
        else:ky+=1;F.append(f"HARF YERSİZ {u[2]} {u[1]} kelime: {' '.join(A[max(0,i-5):i+1])}")
    for i,L in yaz.items():
        x=out[i][1]
        for e,h in sorted(L,reverse=True):
            q=re.match(r'[،.؛:]*',x[e:]);k2=re.search(r'[،.؛:]*$',x[:e]);e0=e-len(k2[0]);x=x[:e0]+h+x[e0:]
        out[i][1]=x
    os.makedirs(KK+'ihtiyar-metin',exist_ok=True)
    with open(KK+f'ihtiyar-metin/{c}.txt','w',encoding='utf8') as f:
        f.write(f'# el-İhtiyâr, {c}. cüz; ihtiyar-metin.py ile kuruldu, elle değiştirilmez (düzeltme: ihtiyar-duzelt.txt). s: Halebî baskısının sayfası · b: nâşirin başlığı\n')
        for k,x in out:f.write((f'# {k} ' if k!='m' else '')+(re.sub(r'^\(فصل [^()]*\) \] ','',x) if k=='m' else x)+'\n')
    open(f'{KAY}/ust-fark-{c}.txt','w').write('\n'.join(F))
    print(c,'cilt · kelime',sum(len(nz(re.sub('⁅.*?⁆|‹.*?›','',x))) for k,x in out if k=='m'),'metin kelimesi',len(M),'üst',len(U),'harf',sum(len(u[1]) for u in U),'yersiz',ky,'fark',len(F))
for c in map(int,sys.argv[1:] or range(1,6)):kur(c)
