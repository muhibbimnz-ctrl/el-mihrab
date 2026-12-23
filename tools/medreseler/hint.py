"""Hint alt kıtası kitapları için yardımcı (Mîzân, Münşaib, Nahv-i Mîr …).
 python3 tools/medreseler/hint.py cek <mâzî> <muzâri> [bölüm]   → `tb:` tablosu basar (şerh dosyasına olduğu gibi yapıştırılır)
   bölümler: mazi mazim muz muzm lem lemm len lenm lam lamm hafife hafifem emr emrg emrm nehy nehym hepsi · mâzî/muzâri tam harekeli, sahih (sülâsî, rubâî, mezîd) veya sonu şeddeli (اِحْمَرَّ يَحْمَرُّ)
 python3 tools/medreseler/hint.py kontrol <kitap> → harekesiz metin, Latin okunuş şüphesi, tekrar eden paragraf, şık ve ünite ölçüleri"""
import sys,re,glob
F,D,K,S,SH='\u064e','\u064f','\u0650','\u0652','\u0651'
AD=['Gāib müzekker, müfred','Gāib müzekker, tesniye','Gāib müzekker, cem‘','Gāibe müennes, müfred','Gāibe müennes, tesniye','Gāibe müennes, cem‘','Hâzır müzekker, müfred','Hâzır müzekker, tesniye','Hâzır müzekker, cem‘','Hâzıra müennes, müfred','Hâzıra müennes, tesniye','Hâzıra müennes, cem‘','Mütekellim vahde','Mütekellim mea’l-gayr']
def bol(w):
    L=[]
    for c in w:
        if '\u064b'<=c<='\u0652' or c=='\u0670':L[-1][1]+=c
        else:L.append([c,''])
    return L
bir=lambda L:''.join(a+b for a,b in L)
def norm(w):return ''.join(a+''.join(sorted(b,key=lambda c:c!=SH)) for a,b in bol(w))
def govde(w,muz):
    """(harfler, sâkin gövde, harekeli gövde)"""
    L=bol(norm(w));son=L[-1]
    if SH in son[1]:  # muzaaf son: احمرّ → احمررْ
        a=[x[:] for x in L];a[-1][1]=SH
        b=[x[:] for x in L];c=b[-1][0];b[-1][1]=(K if muz and b[0][1]!=F else F if not muz else None) or K
        if not muz:b[-1][1]=F
        if muz and L[-2][1]==S:pass
        b.append([c,''])
        if len(b)>2 and len(L)>=2 and L[-2][1] in('',):pass
        return bir(a),bir(b)
    a=[x[:] for x in L];a[-1][1]='';g=bir(a);return g,g
def mazi(m):
    h,s=govde(m,0)
    if h!=s:  # اِقْشَعَرَّ → اِقْشَعْرَرْتُ
        L=bol(s)
        if len(L)>=6 and L[-3][1]==F and L[-4][1]==F:L[-3][1]=S;s=bir(L)
    return [h+F,h+F+'ا',h+D+'وا',h+F+'تْ',h+F+'تَا',s+S+'نَ',s+S+'تَ',s+S+'تُمَا',s+S+'تُمْ',s+S+'تِ',s+S+'تُمَا',s+S+'تُنَّ',s+S+'تُ',s+S+'نَا']
def mazim(m):
    L=bol(norm(m));sed=SH in L[-1][1]
    if sed:L[-1:]=[[L[-1][0],F],[L[-1][0],F]]
    if len(L)>=6 and sed and L[-3][1]==F and L[-4][1]==F:pass
    n=len(L)
    for i in range(n-2):
        a,b=L[i]
        if a in'اٱ' and i==0:L[i]=['ا',D];continue
        if a=='ا' and i>0:L[i]=['و',''];continue
        if S in b or b=='':continue
        L[i][1]=(SH if SH in b else '')+D
    L[-2][1]=(SH if SH in L[-2][1] else '')+K;L[-1][1]=F
    if sed:  # اُحْمِرَّ
        c=L[-3:];x=L[-3]
        if x[0]=='و' and x[1]=='':L=L[:-2]+[[L[-1][0],SH+F]]
        else:L=L[:-3]+[[x[0],K],[L[-1][0],SH+F]]
        w=bir(L);h,_=govde(w,0);y=bol(w);s=bir(y[:-2]+([[y[-2][0],D]] if y[-2][0]!='و' else [['و','']])+[[y[-1][0],K],[y[-1][0],'']])
        if y[-2][0]!='و' and len(y)>=5 and y[-3][1]!=S:s=bir(y[:-2]+[[y[-2][0],S],[y[-1][0],K],[y[-1][0],'']])
        return [h+F,h+F+'ا',h+D+'وا',h+F+'تْ',h+F+'تَا',s+S+'نَ',s+S+'تَ',s+S+'تُمَا',s+S+'تُمْ',s+S+'تِ',s+S+'تُمَا',s+S+'تُنَّ',s+S+'تُ',s+S+'نَا']
    return mazi(bir(L))
def mg(z):
    L=bol(norm(z));sed=SH in L[-1][1];h=bir(L[:-1]+[[L[-1][0],SH if sed else '']]);s=h
    if sed:
        p=[x[:] for x in L[:-1]];c=L[-1][0]
        if p[-1][1] in(K,F) and len(p)>=4 and p[-2][1]==F:p[-1][1]=S  # يَقْشَعِرُّ → يَقْشَعْرِرْنَ
        s=bir(p)+c+K+c
    return h,s,sed
def mechul(z):
    L=bol(norm(z));sed=SH in L[-1][1];L[0][1]=D
    for i in range(1,len(L)-1):
        a,b=L[i]
        if S in b or b=='':continue
        L[i][1]=(SH if SH in b else '')+F
    return bir(L)
def on(w,p):L=bol(w);L[0][0]=p;return bir(L)
def muz(z,kip,mec=0):
    h,s,sed=mg(z)
    if sed and mec:s=s[:-3]+s[-3:].replace(K,F)
    R=[]
    P='يييتتيتتتتتتأن'
    for i,p in enumerate(P):
        a,b=on(h,p),on(s,p);kd=i in(5,11);t=i in(1,4,7,10);c=i in(2,8);u=i==9
        if kip in('ref','nasb','cezm'):
            n=kip=='ref'
            if kd:r=b+S+'نَ'
            elif t:r=a+F+'ا'+('نِ' if n else '')
            elif c:r=a+D+('ونَ' if n else 'وا')
            elif u:r=a+K+('ينَ' if n else 'ي')
            else:r=a+(D if n else F if kip=='nasb' else (F if sed else S))
        else:
            sk=kip=='sak'
            if not sk and(kd or t):r='—'
            elif kd:r=b+S+'نَانِّ'
            elif t:r=a+F+'انِّ'
            else:r=a+(D if c else K if u else F)+('نَّ' if sk else 'نْ')
        R.append(r)
    return R
def emr(z,m):
    R=muz(z,'cezm');O=[]
    for i in range(6,12):
        L=bol(R[i])[1:];
        if L[0][1]==S:
            ha=bol(norm(m))[0];orta=next((x[1] for x in L[1:] if x[1] and x[1]!=S),K)
            if ha[0] in'أ' or (bol(norm(z))[0][1]==D):h='أَ'
            else:h='ا'+(D if len(bol(norm(m)))==3 and D in orta else K)
            r=h+bir(L)
        else:r=bir(L)
        O.append(r)
    return O
def tablo(b,L,i0=0):
    print('tb: '+b);print('| Sîga | Arapça |')
    for i,x in enumerate(L):
        if x!='—':print(f'| {AD[i+i0]} | {x} |')
def cek(m,z,bl):
    zm=mechul(z);o=lambda e,L:[e+' '+x if x!='—' else x for x in L]
    T={'mazi':('Mâzî ma‘lûm',lambda:mazi(m)),'mazim':('Mâzî mechûl',lambda:mazim(m)),'muz':('Muzâri ma‘lûm',lambda:muz(z,'ref')),'muzm':('Muzâri mechûl',lambda:muz(zm,'ref',1)),'len':('Te’kîd-i nefy-i istikbâl (لَنْ), ma‘lûm',lambda:o('لَنْ',muz(z,'nasb'))),'lenm':('Te’kîd-i nefy-i istikbâl (لَنْ), mechûl',lambda:o('لَنْ',muz(zm,'nasb',1))),'lem':('Cahd (لَمْ), ma‘lûm',lambda:o('لَمْ',muz(z,'cezm'))),'lemm':('Cahd (لَمْ), mechûl',lambda:o('لَمْ',muz(zm,'cezm',1))),'lam':('Lâm-ı te’kîd ve nûn-ı sakīle, ma‘lûm',lambda:['لَ'+x for x in muz(z,'sak')]),'lamm':('Lâm-ı te’kîd ve nûn-ı sakīle, mechûl',lambda:['لَ'+x for x in muz(zm,'sak',1)]),'hafife':('Lâm-ı te’kîd ve nûn-ı hafîfe, ma‘lûm',lambda:['لَ'+x if x!='—' else x for x in muz(z,'haf')]),'hafifem':('Lâm-ı te’kîd ve nûn-ı hafîfe, mechûl',lambda:['لَ'+x if x!='—' else x for x in muz(zm,'haf',1)]),'emr':('Emr-i hâzır ma‘lûm',lambda:emr(z,m)),'emrg':('Emr-i gāib ve mütekellim, ma‘lûm',lambda:['لِ'+x if not 6<=i<=11 else '—' for i,x in enumerate(muz(z,'cezm'))]),'emrm':('Emr, mechûl',lambda:['لِ'+x for x in muz(zm,'cezm',1)]),'nehy':('Nehy ma‘lûm',lambda:o('لَا',muz(z,'cezm'))),'nehym':('Nehy mechûl',lambda:o('لَا',muz(zm,'cezm',1)))}
    for b in(T if bl=='hepsi' else [bl]):tablo(T[b][0],T[b][1](),6 if b=='emr' else 0)
def kontrol(k):
    P={};U=0;n=0;sy={'k':0};top=0;yer=''
    def bit():
        if yer and not(4<=sy.get('s',0)<=8 and 3<=sy.get('al',0)<=6 and sy.get('oz',0)>=3):print('ÖLÇÜ',yer,'soru',sy.get('s',0),'temrin',sy.get('al',0),'özet',sy.get('oz',0))
    for f in sorted(glob.glob(f'tools/medreseler/serh/{k}[0-9].txt')):
        for no,l in enumerate(open(f,encoding='utf8'),1):
            l=l.strip();y=f'{f[-12:]}:{no}'
            if l[:2]=='##':bit();yer=y+' '+l[2:60];sy={};U+=1;continue
            m=re.match(r'(g|b|p|t|w|kd|k|dk|or|hd|oz|al|tb|s): *(.*)',l)
            if not m:continue
            t,v=m[1],m[2];sy[t]=sy.get(t,0)+1
            if t in('k','kd','dk','g'):
                n+=len(v.split())
                if v in P:print('TEKRAR',y,P[v])
                P[v]=y
            if t in 'bp':
                a=len(re.findall('[\u0621-\u064a\u0671-\u06d3]',v));h=len(re.findall('[\u064b-\u0652\u0670]',v))
                if a and h/a<.35:print('AZ HAREKE',y,round(h/a,2))
            if t=='s':
                q=[x.strip() for x in v.split('||')[0].split('|')]
                if len(set(q[1:]))!=4:print('ŞIK',y)
                if '||' not in v or not v.split('||')[1].strip():print('İZAHSIZ SORU',y)
            for x in re.findall(r'\((?:okunuş|telaffuz)[^)]*\)',v):print('OKUNUŞ?',y,x)
    bit();print(U,'ünite',n,'şerh kelimesi')
if __name__=='__main__':
    if sys.argv[1]=='cek':cek(sys.argv[2],sys.argv[3],sys.argv[4] if len(sys.argv)>4 else 'hepsi')
    else:kontrol(sys.argv[2])
