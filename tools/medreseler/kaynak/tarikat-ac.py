"""Taslağı üniteye açar: python3 tarikat-ac.py <hazır klasörü> <taslak dosyası …>  → tarikat-unite/NN.txt
Taslakta `p: @3 kelime kelime` = hazırlığın 3. parçası; yazılan harekeli kelimeler sırayla şahitsiz yerlere konur. `!kelime` şahitli kelimeyi değiştirir.
`@3[..kelime]` 3. parçanın kelimeye kadarki kısmı (dahil), `@3[kelime..]` kelimeden sonrası (hariç). `@1 @2` art arda birleşir. Tercümede `@@` sıradaki âyetin yerini yazar."""
import sys,re,json,os
D=os.path.dirname(os.path.abspath(__file__))+'/';H=sys.argv[1]+'/';KEL=re.compile('[\u0621-\u0652\u0670\u0671]+')
sil=lambda t:re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u0640\u06d6-\u06ed]','',t);nk=lambda w:re.sub('[أإآٱ]','ا',sil(w)).replace('ى','ي')
SU='Fâtiha,Bakara,Âl-i İmrân,Nisâ,Mâide,En‘âm,A‘râf,Enfâl,Tevbe,Yûnus,Hûd,Yûsuf,Ra‘d,İbrâhim,Hicr,Nahl,İsrâ,Kehf,Meryem,Tâhâ,Enbiyâ,Hac,Mü’minûn,Nûr,Furkān,Şuarâ,Neml,Kasas,Ankebût,Rûm,Lokmân,Secde,Ahzâb,Sebe’,Fâtır,Yâsîn,Sâffât,Sâd,Zümer,Mü’min,Fussılet,Şûrâ,Zuhruf,Duhân,Câsiye,Ahkāf,Muhammed,Fetih,Hucurât,Kāf,Zâriyât,Tûr,Necm,Kamer,Rahmân,Vâkıa,Hadîd,Mücâdele,Haşr,Mümtehine,Saf,Cuma,Münâfikūn,Tegābün,Talâk,Tahrîm,Mülk,Kalem,Hâkka,Meâric,Nûh,Cin,Müzzemmil,Müddessir,Kıyâme,İnsan,Mürselât,Nebe’,Nâziât,Abese,Tekvîr,İnfitâr,Mutaffifîn,İnşikāk,Bürûc,Târık,A‘lâ,Gāşiye,Fecr,Beled,Şems,Leyl,Duhâ,İnşirâh,Tîn,Alak,Kadir,Beyyine,Zilzâl,Âdiyât,Kāria,Tekâsür,Asr,Hümeze,Fîl,Kureyş,Mâûn,Kevser,Kâfirûn,Nasr,Tebbet,İhlâs,Felak,Nâs'.split(',')
KISA={'ص':'صَلَّى اللّٰهُ عَلَيْهِ وَسَلَّمَ','رض':'رَضِيَ اللّٰهُ عَنْهُ'}
bad=0
for f in sys.argv[2:]:
    for blok in re.split(r'(?m)^=== ?(?=\d)',open(f,encoding='utf8').read())[1:]:
        no,blok=blok.split('\n',1);no=int(no);K=json.load(open(H+f'{no}.json',encoding='utf8'));YR=[re.findall(r'\[(\d+:[\d-]+)\*?\]',l) for l in open(H+f'{no}.txt',encoding='utf8') if l[0]=='@']
        kul=[];cik=[];ys=[]
        for l in blok.split('\n'):
            if not l.strip():continue
            if l[:4]=='p: @':
                son=[];ek=[]
                X=[];LW=[];LV=[]
                for m in re.finditer(r'@(\d+)(?:\[([^\]]*)\])?([^@]*)',l[3:]):
                    pn=int(m[1])-1;P=K[pn];n=len(P['w']);a,b=0,n;W=[x[0] for x in P['w']]
                    if m[2]:
                        x,y=[[nk(q) for q in KEL.findall(z)] for z in m[2].split('..')];nw=[nk(q) for q in W]
                        def bul(z):
                            v=[i for i in range(n) if nw[i:i+len(z)]==z]
                            if len(v)!=1:print('YER',no,pn+1,z,len(v))
                            return v[0]+len(z) if v else n
                        if x:a=bul(x)
                        if y:b=bul(y)
                    kul.append((pn,a,b,n));X.append((pn,P,a,b,n,len(LW),m[2]));LW+=W[a:b];LV+=[x[1] for x in P['w'][a:b]]
                BO=[not v for v in LV];i=0;du=lambda w:''.join(sorted(w))
                for w in re.sub(r'@\d+(\[[^\]]*\])?','',l[3:]).split():
                    ov=w[0]=='!';w=w.lstrip('!');A=[j for j in range(i,len(LW)) if nk(LW[j])==nk(w)];c=[j for j in A if ov or BO[j]]
                    if not c:
                        if not A:print('OTURMADI',no,l[3:10],w);bad+=1
                        elif du(w) not in[du(LV[j]) for j in A]:print('FARKLI',no,l[3:10],w,'≠',LV[A[0]])
                        continue
                    if any(BO[j] and not LV[j] and nk(LW[j])==nk(w) for j in range(i,c[0])):print('SIRA?',no,w)
                    LV[c[0]]=w;i=c[0]+1
                g=[LW[j] for j in range(len(LW)) if not LV[j]]
                if g:print('BOŞ',no,l[3:10],' '.join(g));bad+=1
                for pn,P,a,b,n,o0,kes in X:
                    W=[x[0] for x in P['w']];V=[None]*n;V[a:b]=LV[o0:o0+b-a]
                    sp=[x.span() for x in KEL.finditer(P['t'])];t='';o=sp[a][0] if a else 0
                    if a:o=re.compile(r'[\s،.؛:!؟»}]*').match(P['t'],sp[a-1][1]).end()
                    e=re.compile(r'[،.؛:!؟»} ]*').match(P['t'],sp[b-1][1]).end() if b<n else len(P['t'])
                    for j in range(a,b):t+=P['t'][o:sp[j][0]]+(V[j] or W[j]);o=sp[j][1]
                    t+=P['t'][o:e];son.append(t.strip())
                    ks=P['t'][:sp[a][0] if a else 0].count('}');ke=P['t'][:e].count('}');ys+=YR[pn] if not kes else YR[pn][ks:ke]
                p=re.sub(r' +([،.؛:!؟»}])',r'\1',' '.join(son));p=re.sub(r'\}([^\s.،؛:»)])',r'} \1',p);p=re.sub(r'\s+',' ',p);cik.append('p: '+p);continue
            if l[:3]=='t: ':
                def y(m):
                    if not ys:print('ÂYET FAZLA',no,l[:60]);return '?'
                    s,a=ys.pop(0).split(':');return f'({SU[int(s)-1]} {s}/{a})'
                l=re.sub('@@',y,l)
                if ys:print('ÂYET YERİ YAZILMADI',no,ys,l[:50]);ys=[];bad+=1
            cik.append(l)
        HZ=open(H+f'{no}.txt',encoding='utf8').read()
        for q in cik:
            if q[:3]=='t: ':
                for m in re.finditer(r'([A-ZÂÎÛİ][^()\[\];,“”.:?]*(?:, (?:Kebîr|Evsat|Sagîr))?) \[([\d, ]+)\]',re.sub(r'\[\[.*?\]\]','',q)):
                    for z in m[2].split(', '):
                        if f'{m[1]} {z} (' not in HZ and not re.search(r'\b'+z+r'\b',HZ):print('HADİS NO',no,m[0]);bad+=1
        for q in cik:   # i'rab süzgeci
            if q[:3]!='p: ':continue
            w=re.findall('[\u0621-\u0652\u0670\u0671]+',re.sub(r'\{[^{}]*\}',' ؛ ',q));HR_=lambda x:re.sub('[^\u064b-\u0650\u0652]','',x[-2:])[-1:]
            for a,b in zip(w,w[1:]):
                a0,b0=sil(a),sil(b);k='';e=HR_(b)
                if re.fullmatch('و?ف?(في|من|عن|الى|إلى|على|عند|بين|بعد|قبل|مع)',a0) and a[:2]!='مَ' and 'مَنْ' not in a and 'مَنِ' not in a and e and e in '\u064f\u064c\u064e\u064b' and b0[-1] not in 'اىي' and b0[-2:] not in('ين','ون') and re.match('ال',b0):k='cer'
                if re.fullmatch('[وف]?(أن|لن|كي|لكي|حتى)',a0) and a[-1:]=='\u0652' and re.match('[يتن]',b0) and e=='\u064f' and len(b0)>3:k='nasb'
                if re.fullmatch('[وف]?(لم)',a0) and e=='\u064f' and re.match('[يتن]',b0) and '\u0651' not in b[-3:]:k='cezm'
                if a.endswith('\u0652') and re.match('ا(?![\u064b-\u0650])',b):k='vasıl'
                if e=='\u0650' and b0=='الله' and HR_(a)=='\u064e' and re.match('.\u064e',a) and len(a0)<=5 and re.search('(\u064e.|\u0651\u064e|\u064e\u0651)$',a[:-1]+'x') and a0 not in('سبحان','عبد','رسول','كتاب','سبيل','بعد','عند','إن'):k='fâil?'
                if k:print('İRAB',no,k,a,b)
            for x in re.findall('\\S*ى[\u064b-\u0650]\\S*',q):print('ى',no,x)
        g=0;s=0
        for pn,a,b,n in kul:
            if (pn,a)!=(g,s):print('SIRA',no,'@%d'%(pn+1),a,'beklenen',g+1,s);bad+=1
            g,s=(pn+1,0) if b==n else (pn,b)
        if g!=len(K):print('EKSİK PARÇA',no,g+1,'..',len(K));bad+=1
        open(D+f'tarikat-unite/{no:02d}.txt','w',encoding='utf8').write('\n'.join(cik)+'\n')
print('taslak hatası',bad)
