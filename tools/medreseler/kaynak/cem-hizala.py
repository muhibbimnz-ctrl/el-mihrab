"""Cem'u'l-cevâmi' kaynaklarını hizalar (depo kökünden bir defa): KAY=… python3 tools/medreseler/kaynak/cem-hizala.py
Girdi: $KAY/cemmet.txt (Attâr basımının üst kısmı, harekeli, Şâmile 21608), $KAY/ans.txt (Zekeriyyâ el-Ensârî hâşiyesi basımı: صاحب المتن / الشارح / المحشي),
$KAY/att2.txt (OpenITI JK007102), tes, gay, dur, asl.
Çıktı: cem-ham.txt (harekeli, noktalamalı metin; ( ) Sübkî, dışı Mahallî; ﴿﴾ âyet; satır başında @cilt/sayfa Attâr) ve $KAY/cem-hiza.pkl (nüsha farkları, sayfa eşlemesi)."""
import re,difflib,os,pickle
K=os.environ.get('KAY','/home/claude/kay')+'/';C='tools/medreseler/kaynak/cem'
def nz(w):
    w=re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u0640]','',w);w=re.sub('[أإآٱ]','ا',w).replace('ى','ي').replace('ة','ه').replace('ؤ','و').replace('ئ','ي');return ''.join(re.findall('[\u0621-\u064a]',w))
H='\u064b-\u0652\u0670';HR='[\u0621-\u065f\u0670]+'
def hrk(w):   # tek kelimede hareke tamamlama
    w=re.sub('إ(?!['+H+'])','إِ',w);w=re.sub('ك$','كَ',w) if len(nz(w))>1 else w
    return w
a=open(K+'cemmet.txt',encoding='utf8').read().split('#META#Header#End#')[1]
a=re.sub(r'(?m)^[ .]+$\n?','',a);a=re.sub(r'(?m)^\[مُقَدَّمَة الْكِتَاب\]\n','',a).replace('[خَاتِمَةٌ]','(خَاتِمَةٌ)')
a=re.sub(r'\{([^}]*)\} *\[([^\]]*)\]',lambda m:'﴿'+m[1].strip()+'﴾'+'⟦'+m[2].strip()+'⟧',a)
T=[];L=[];pg=[];mt=0;ay=0   # T: [kelime, matn?, âyet?, sonraki noktalama, sayfa, ayraç öncesi, ayraç sonrası, tanım]
bek='';REF={}
for m in re.finditer(r'PageV(\d+)P(\d+)|⟦([^⟧]*)⟧|('+HR+r')|([()﴿﴾«»])|([.،؛:؟!]+)|(\n)',a):
    if m[1]:
        for x in T[len(pg):]:pg.append(f'{int(m[1])}/{int(m[2])}')
        if T and T[-1][3]=='.':T[-1][3]=''
        if T and T[-1][3]=='.\n':T[-1][3]=''
    elif m[3]:REF[len(T)-1]=m[3]
    elif m[4]:
        if not nz(m[4]):continue
        T.append([m[4],mt,ay,'',bek]);bek=''
    elif m[5]:
        if m[5]=='(':mt=1
        elif m[5]==')':mt=0
        elif m[5]=='﴿':ay=1
        elif m[5]=='﴾':ay=0
        elif m[5]=='«':bek='«'
        elif T:T[-1][3]+='»'
    elif m[6]:
        if T:T[-1][3]+=m[6]
    elif T and T[-1][3].endswith('.'):T[-1][3]+='\n'
for x in T[len(pg):]:pg.append('2/535')
N=[nz(x[0]) for x in T];print('metin',len(T),'kelime; Sübkî',sum(x[1] for x in T))
# hareke: tek kelime + vasl
for i,x in enumerate(T):
    if x[2]:continue
    x[0]=hrk(x[0])
    if i+1<len(T) and x[0].endswith('ْ'):
        y=T[i+1][0]
        if re.match('ا(?!ً)',y) and not re.match('ا[\u064b-\u0650]',y) or y.startswith('الْ') :
            b=x[0][:-1];n=nz(x[0])
            x[0]=b+('َ' if n in('من',) and y.startswith('ال') else 'ُ' if re.search('(هُم|كُم|تُم|مُذ|هِم)$',b) else 'ِ')
# Ensârî basımı
t=open(K+'ans.txt',encoding='utf8').read().split('#META#Header#End#')[1].replace('\n~~',' ');t=re.sub(r' ?ms\d+','',t);t=re.sub(r'\((?=[^()]*\) *[\u0621-\u064a ]+ *: *\d)','(',t);t=re.sub(r'(\)) *(?:[\u0621-\u064a]+ ){0,2}[\u0621-\u064a]+ *: *\d+[ ،\d]*',r'\1',t)
S=[];M=[];st='';HS=[];spg='1/1'
for l in t.split('\n'):
    HS+=[('PG',f'{int(a_)}/{int(b_)}') for a_,b_ in re.findall(r'PageV(\d+)P(\d+)',l)]
    l=re.sub(r'PageV\d+P\d+','',l.lstrip('# ')).strip();m=re.match(r'(الشارح|المحشي|صاحب المتن)\s*:',l)
    if m:st=m[1];l=l[m.end():]
    if st=='المحشي' and l:
        if HS and HS[-1][0]=='PG':HS.insert(-1,(len(S),l)) if len(re.findall('PageV',l)) else HS.append((len(S),l))
        else:HS.append((len(S),l))
    if st in('الشارح','صاحب المتن'):
        O=S if st=='الشارح' else M
        for q in re.finditer('('+HR+r')|([.،؛:؟!]+)',l):
            if q[1]:
                if nz(q[1]):O.append([nz(q[1]),'',q[1]])
            elif O:O[-1][1]+=q[2]
        if O and not O[-1][1]:O[-1][1]='.'
def esle(P,Q):
    E={};F=[]
    for o,i,j,c,d in difflib.SequenceMatcher(None,P,Q,autojunk=False).get_opcodes():
        if o=='equal':
            for q in range(j-i):E[i+q]=c+q
        else:F.append((i,j,c,d))
    return E,F
E1,F1=esle(N,[x[0] for x in S]);print('Ensârî şerh eşleşen',len(E1),'fark',len(F1))
MI=[i for i,x in enumerate(T) if x[1]];MN=[N[i] for i in MI]
E2,F2=esle(MN,[x[0] for x in M]);print('Ensârî metin eşleşen',len(E2),'fark',len(F2))
at=re.findall(HR,open(K+'att2.txt',encoding='utf8').read().split('#META#Header#End#')[1].replace('\n~~',' ').replace('فارغة',''));at=[x for x in at if nz(x)];E3,F3=esle(N,[nz(x) for x in at])
fark={'ans':[(i,j,' '.join(x[2] for x in S[c:d])) for i,j,c,d in F1],'ansm':[(MI[min(i,len(MI)-1)],j-i,' '.join(x[2] for x in M[c:d])) for i,j,c,d in F2],'jk':[(i,j,' '.join(at[c:d])) for i,j,c,d in F3]}
NK=re.compile('[^.،؛:؟!]')
for i,x in enumerate(T):
    k=x[3].replace('\n','');so='»' if '»' in k else ''
    if i in E1:
        p=NK.sub('',S[E1[i]][1])[:1]
        if not p:p='؛' if '؛' in k else '.' if x[3].endswith('.\n') else ''
    else:p=NK.sub('',k)[:1]
    if p=='!':p='.'
    x[3]=so+p
mno={}
for q,i in enumerate(MI):mno[i]=NK.sub('',M[E2[q]][1])[:1] if q in E2 else ''
# Sübkî metni öbür şerhlerde: ص: satırları (tes, gay), «قوله: "…"» (dur), bütün metin (asl)
SY={}
for k in('tes','gay','dur','asl'):
    z=open(K+k+'.txt',encoding='utf8').read().split('#META#Header#End#')[1];R=[];PG=[]
    if k in('tes','gay'):
        for s in re.split(r'(PageV\d+P\d+)',z):
            m=re.match(r'PageV(\d+)P(\d+)',s)
            if m:PG+= [f'{int(m[1])}/{int(m[2])}']*(len(R)-len(PG));continue
            for l in s.split('\n'):
                if re.match(r'\s*[(\[]?\s*ص\s*[)\]]?\s*[:：]',l):st=1
                elif re.match(r'\s*[(\[]?\s*ش\s*[)\]]?\s*[:：]',l):st=0
                elif l.strip() and k=='tes':st=0
                if st==1:R+=[x for x in re.findall(HR,re.sub(r'^\s*[(\[]?\s*ص\s*[)\]]?\s*:|\([^()]{1,3}/[^()]*\)','',l)) if nz(x)]
        PG+=['?']*(len(R)-len(PG))
    else:
        z2=re.split(r'(PageV\d+P\d+)',z)
        for s in z2:
            m=re.match(r'PageV(\d+)P(\d+)',s)
            if m:PG+=[f'{int(m[1])}/{int(m[2])}']*(len(R)-len(PG));continue
            for l in ([''.join(q) for q in re.findall(r'قوله:?\s*(?:"([^"]*)"?|«([^»]*)»?)',s)] if k=='dur' else [s]):R+=[x for x in re.findall(HR,l) if nz(x)]
        PG+=['?']*(len(R)-len(PG))
    E,F=esle(MN,[nz(x) for x in R]);print(k,len(R),'eşleşen',len(E))
    SY[k]={MI[i]:PG[j] for i,j in E.items()};fark[k]=[(MI[min(i,len(MI)-1)],j-i,' '.join(R[c:d]),PG[min(c,len(PG)-1)]) for i,j,c,d in F]
AH=[];ps='1/3';bek_=[]
for a_,b_ in HS:   # sayfa işareti sayfanın sonundadır
    if a_=='PG':
        AH+=[(x,b_,y) for x,y in bek_];bek_=[]
    else:bek_.append((a_,b_))
AH+=[(x,'son',y) for x,y in bek_]
ters={j:i for i,j in E1.items()};son=0;R2=[]
for x,pp,y in AH:
    q=x-1
    while q>=0 and q not in ters:q-=1
    R2.append((ters.get(q,0),pp,y))
pickle.dump({'ansh':R2,'T':T,'pg':pg,'ref':REF,'fark':fark,'sy':SY,'mno':mno},open(K+'cem-hiza.pkl','wb'))
