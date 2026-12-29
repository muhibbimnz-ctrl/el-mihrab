"""Nüsha karşılaştırması (depo kökünden): KAY=… python3 tools/medreseler/kaynak/ibnsalah-fark.py [nev‘ no …] → esas (Itr, harekesiz) ile Fahl (fah), Bintü'ş-Şâtı' (bin), JK metni ve Ebnâsî/Irâkī'deki metin arasındaki kelime farkları.
Çıktı: [Itr sayfası] esas → fah: … ; bin: … ; jk: …   İki nüshanın birlikte ayrıldığı yer * ile gösterilir."""
import re,os,sys,difflib
K=os.environ.get('KAY','/home/claude/kay')+'/'
def nz(t):
    t=re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u0640]','',t);t=re.sub('[أإآٱ]','ا',t).replace('ى','ي').replace('ة','ه').replace('ؤ','و').replace('ئ','ي').replace('ء','').replace('ﷺ',' صلي الله عليه وسلم ');return re.findall('[\u0621-\u064a]+',t)
def oku(k,bas):
    t=open(K+k+'.txt',encoding='utf8').read().split('#META#Header#End#')[-1];t=re.sub(r'ms\d+','',t).replace('\n~~',' ');i=t.index(bas);t=t[i:];W=[];s=''
    P=re.split(r'(PageV\d+P\d+)',t)
    for j in range(0,len(P),2):
        s=str(int(P[j+1][-3:])) if j+1<len(P) else '';g=P[j]
        if k=='bin':   # dipnot ve Mehâsin parçaları satır başındaki işaretlerinden ayrılır
            g=re.split(r'\n# (?:\*+ ?"? ?(?:المحاسن|على هامش)|\(1\) |_{3,})',g)[0]
        W+=[(w,s) for w in nz(g)]
    return W
B='الهادي من استهداه'
if __name__=='__main__':
    E=oku('itr',B);F={k:oku(k,B) for k in('fah','bin','jk')};e=[w for w,_ in E];D={}
    for k,X in F.items():
        x=[w for w,_ in X];i=j=0;n=0
        # parça parça hizalama: 5 kelimelik tek geçen dayanaklar
        from collections import Counter
        G=lambda L:{tuple(L[q:q+5]):q for q in range(len(L)-4)};C=lambda L:Counter(tuple(L[q:q+5]) for q in range(len(L)-4))
        ce,cx=C(e),C(x);ge,gx=G(e),G(x);A=[(ge[t],gx[t]) for t in ge if ce[t]==1 and cx.get(t)==1];A.sort()
        import bisect
        L=[];pr=[]
        ys=[]   # en uzun artan dizi
        idx=[]
        for q,(a,b) in enumerate(A):
            r=bisect.bisect_left(ys,b)
            if r==len(ys):ys.append(b);idx.append(q)
            else:ys[r]=b;idx[r]=q
            pr.append(idx[r-1] if r else -1)
        q=idx[-1];Z=[]
        while q>=0:Z.append(A[q]);q=pr[q]
        Z=Z[::-1]+[(len(e),len(x))];a0=b0=0
        for a,b in Z:
            if a>a0 or b>b0:
                if a>=a0 and b>=b0:
                    for o,i1,i2,j1,j2 in difflib.SequenceMatcher(None,e[a0:a],x[b0:b],autojunk=False).get_opcodes():
                        if o!='equal':D.setdefault((a0+i1,a0+i2),{})[k]=' '.join(x[b0+j1:b0+j2])
            a0=max(a0,a+5 if a<len(e) else a);b0=max(b0,b+5 if b<len(x) else b)
    NV=[];
    for i in range(len(e)-3):
        if e[i]=='النوع' and e[i+1] in('الاول','الثاني','الثالث','الرابع','الخامس','السادس','السابع','الثامن','التاسع','العاشر','الحادي','العشرون','الموفي'):NV.append(i)
    for (a,b),v in sorted(D.items()):
        uz={k:(y if len(y.split())<16 else '…'+str(len(y.split()))+' kelime: '+' '.join(y.split()[:8])) for k,y in v.items()}
        c=Counter(v.values()).most_common(1)[0][1]
        print(f"[{E[min(a,len(E)-1)][1]}]{'*' if c>1 else ' '} {' '.join(e[max(0,a-3):a])} «{' '.join(e[a:b]) if b-a<16 else '…'+str(b-a)+' kelime: '+' '.join(e[a:a+6])}» → "+' ; '.join(f'{k}: {y or "—"}' for k,y in uz.items()))
