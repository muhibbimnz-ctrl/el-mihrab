"""Metni kurar (depo kökünden): KAY=… python3 tools/medreseler/kaynak/ibnsalah-metin.py → kaynak/ibnsalah.txt
Girdi: $KAY/itr-h.json (ibnsalah-samila.py 22870 1 405), ibnsalah-plan.txt (üniteler), ibnsalah-duzelt.txt (`ünite| eski => yeni # sebep`; eski harekesiz yazılabilir, ünitede bir yerde geçmeli)."""
import re,json,os
K=os.environ.get('KAY','/home/claude/kay')+'/';C='tools/medreseler/kaynak/ibnsalah'
nz=lambda w:''.join(re.findall('[\u0621-\u064a]',re.sub('[أإآٱ]','ا',re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u0640]','',w)).replace('ى','ي').replace('ة','ه').replace('ؤ','و').replace('ئ','ي')))
def kur():
    O=json.load(open(K+'itr-h.json',encoding='utf8'));T=[]   # [kelime, sayfa]
    for p in range(2,406):
        s=re.sub('[⟦⟧]','',O[str(p)][2]).replace('...',' ').replace(' . .',' ');s=re.sub(r'\[ٍ\]|\[\s*\]','',s)
        s=re.sub(r'" ([^"\n]*?) ?"',r'«\1»',s)
        s=re.sub(r'\s+([،.؛:؟»)])',r'\1',s);s=re.sub(r'([«(])\s+',r'\1',s)
        T+=[[w,O[str(p)][1]] for w in s.split()]
    return T
HR='[\u0610-\u061a\u064b-\u065f\u0670\u0640]*'
def kal(e):
    e=re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u0640]','',e);return re.compile('(?<![\u0621-\u0652])'+''.join(re.escape(c)+HR for c in e)+'(?![\u0621-\u064a])')
def tirnak(s):   # tırnaklar neşrindir: düz tırnak kıvrığa çevrilir, eşi olmayan kaldırılır
    H='[\u064b-\u0652\u0670]*';K='(?:ف%s)?ق%sا%sل%s'%(H,H,H,H)
    s=re.sub(r'["«]\s*([^"«»]*?)\s*«('+K+r'):»\s*([^"«»]*?)\s*"',r'«\1» \2: «\3»',s)
    s=re.sub(r'«([^"«»]*?)\s*('+K+r'):»\s*([^"«»]*?)\s*"',r'«\1» \2: «\3»',s)
    s=re.sub(r'(:|فِيهِ)»\s+([^«»"]*?)\s*"',r'\1 «\2»',s)
    L=list(s);S=[]
    for i,c in enumerate(L):
        if c in '«»"':
            ac=c=='«' or (c=='"' and not re.match(r'\s*[،.؛:)]',s[i+1:]) and not(S and L[i-1]!=' ' and i and s[i-1]!=' '))
            if ac:L[i]='«';S.append(i)
            elif S:S.pop();L[i]='»'
            else:L[i]=''
    for i in S:L[i]=''
    s=''.join(L);s=re.sub(r'«\s+','«',s);s=re.sub(r'\s+»','»',s);return re.sub(r' {2,}',' ',s)
def plan():return [[x.strip() for x in l.split('|')] for l in open(C+'-plan.txt',encoding='utf8') if l.strip() and l[0]!='#']
def uniteler():
    T=kur();N=[nz(w) for w,_ in T];I=[i for i in range(len(N)) if N[i]];P=plan();Y=[];j=0;pn='0'
    NW=['الاول','الثاني','الثالث','الرابع','الخامس','السادس','السابع','الثامن','التاسع','العاشر']
    for u,n,b,_,t in P:
        q=[nz(x) for x in b.split()];bul=None
        for a in range(j,len(I)-len(q)):
            if [N[I[a+z]] for z in range(len(q))]==q:bul=a;break
        if bul is None:print('PLAN YERİ YOK',u,b);continue
        a=bul
        if n!=pn:   # nev‘ başlığı da ünitenin metnidir
            z=a
            while z>j and not(N[I[z]]=='النوع' and N[I[z+1]] in NW+['الحادي','العشرون','الموفي']):z-=1
            if a-z<26:a=z
            else:print('BAŞLIK UZAK',u,a-z)
        pn=n
        Y.append(I[a] if u!='1' else 0);j=bul+1
    D={}
    if os.path.exists(C+'-duzelt.txt'):
        for no,l in enumerate(open(C+'-duzelt.txt',encoding='utf8'),1):
            if l.strip() and l[0]!='#':
                x,r=l.rstrip('\n').split(' # ')[0].split('|',1);D.setdefault(int(x),[]).append((no,*[y.strip() for y in r.split('=>')]))
    U=[]
    for i,a in enumerate(Y):
        b=Y[i+1] if i+1<len(Y) else len(T);s=' '.join(w for w,_ in T[a:b])
        for no,e,y in D.get(i+1,[]):
            r=kal(e);c=len(r.findall(s))
            if c!=1:print('DÜZELTME',i+1,no,'yer sayısı',c,e[:70])
            s=r.sub(lambda _:y,s,count=1)
        s=re.sub('\\s+(?=[\u064b-\u0652])','',s)   # harfinden kopmuş hareke
        s=re.sub(r'\s+([،.؛:؟»)])',r'\1',re.sub(r'\s+',' ',s)).strip()
        s=tirnak(s).replace('.،','.')
        U.append((s,T[a][1],T[b-1][1],P[i][4]))
    return U
if __name__=='__main__':
    U=uniteler();o=["# Ma‘rifetü envâ‘i ilmi'l-hadîs (Mukaddimetü İbni's-Salâh), Ebû Amr İbnü's-Salâh (ö. 643/1245). Esas: Nûreddîn Itr neşri (Şâmile 22870).","# ibnsalah-metin.py kurar, elle değiştirilmez. Farklar: ibnsalah-notlar.txt, düzeltmeler: ibnsalah-duzelt.txt"]
    for i,(s,a,b,t) in enumerate(U):o+=[f'# {i+1}. {t} (Itr {a}–{b})',s]
    open(C+'.txt','w',encoding='utf8').write('\n'.join(o)+'\n');L=[len(x[0].split()) for x in U];print(len(U),'ünite',sum(L),'kelime; en büyük',sorted(((n,i+1) for i,n in enumerate(L)),reverse=True)[:8],'en küçük',sorted((n,i+1) for i,n in enumerate(L))[:8])
