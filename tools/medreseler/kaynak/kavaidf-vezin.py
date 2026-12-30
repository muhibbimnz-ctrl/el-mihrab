# Recez denetimi: kavaidf.txt içindeki her şatrı hecelere ayırır, üç tef'ileye uyup uymadığına bakar.
# Kullanım: python3 kavaidf-vezin.py [dosya]   ->  uymayan şatırlar ve sayısı
import re,sys,os
H=os.path.dirname(os.path.abspath(__file__))
FA,DA,KA,SU,SH='\u064e','\u064f','\u0650','\u0652','\u0651'
TEN={'\u064b':FA,'\u064c':DA,'\u064d':KA}
GUN='تثدذرزسشصضطظلن'
def c0(L,n):
    return L[2][0]=='ل' and L[0][0] in 'كبوف' and L[2][1]<={KA} and n>4
def birim(t):
    """[(harf, hareke|'' , uzun)] -> hece listesi üretimi için (ünsüz, ünlü) dizisi; ünlü '' = sâkin"""
    t=t.replace('ـ','').replace('اللّٰه','اللَّاه').replace('لِلّٰه','لِللَّاه').replace('لِلَّاهِ','لِللَّاهِ')
    t=re.sub(r'(?<![\u0621-\u0652])هٰذ','هَاذ',t).replace('هٰذ','هَاذ').replace('ذٰلِ','ذَالِ').replace('لٰكِ','لَاكِ').replace('هٰكَ','هَاكَ').replace('هٰ','هَا').replace('ٰ','ا')
    t=re.sub('(?<=[فوبك][\u064e\u0650])ا(?=ل[\u064e\u0650]ا)','',t)
    t=re.sub('(?<![\u0621-\u0652])(ا?)([فوبك][\u064e\u0650])?ل([\u064e\u0650])ا(?=[\u0621-\u064a]\u0652)',r'\1\2ل\3',t)          # الَاصْل, الِاجتهاد: nakil / vasıl
    t=re.sub('أُول([\u0650\u064f])',r'أُل\1',t) if 'أُولِي' in t else t   # أُولِي'nin vavı okunmaz
    R=[];W=t.split()
    for wi,w in enumerate(W):
        L=[]
        for c in w:
            if 'ء'<=c<='ي' or c=='ٱ':L.append([c,set()])
            elif L:L[-1][1].add(c)
        i=0;n=len(L)
        while i<n:
            c,h=L[i];ilk=(i==0)
            v=next((x for x in (FA,DA,KA) if x in h),None);tn=next((TEN[x] for x in TEN if x in h),None)
            onceki=R[-1] if R else None
            # hemze-i vasl
            if c=='ا' and not v and not tn and SU not in h:
                vasl=(i==0) or (i==2 and L[0][0] in 'وف' and L[1][0] in 'كب' and n>3 and L[3][0]=='ل' and not L[3][1]&{FA,DA,KA}) or (i==1 and L[0][0] in 'وفبكل' and n>2 and (c0(L,n) or SU in L[2][1] or SH in L[2][1] or (L[2][0]=='ل' and not (L[2][1]&{FA,DA,KA})) ) and v is None and not (L[0][0] in 'وف' and False) )
                if i==1 and L[0][0]=='ل' and SU not in L[2][1] if n>2 else False: vasl=False
                if vasl:
                    if i==0 and wi==0:
                        # beyit başı: hareke üret
                        vv=FA if (n>1 and L[1][0]=='ل' ) else KA
                        R.append(['ء',vv,0])
                    # el- takısı: lam-ı şemsiyye
                    if i+1<n and L[i+1][0]=='ل' and not (L[i+1][1]&{FA,DA,KA,SU}) :
                        R.append(['V','',0])
                        if not(i+2<n and SH in L[i+2][1]):R.append(['ل','',0])
                        i+=2;continue
                    if i+1<n and L[i+1][0]=='ل' and (L[i+1][1]&{FA,DA,KA}) and SH not in L[i+1][1]: # الَاصل: nakil
                        R.append(['V','',0]);i+=1;continue
                    R.append(['V','',0]);i+=1;continue
                # med elifi
                if R and R[-1][1]==FA:R[-1][2]=1
                i+=1;continue
            if c=='ى':
                if R and R[-1][1]==FA:R[-1][2]=1
                elif R and R[-1][1]==KA:R[-1][2]=1
                i+=1;continue
            if c=='آ':R.append(['ء',FA,1]);i+=1;continue
            if c in 'وي' and not v and not tn and SH not in h and SU not in h and R:
                p=R[-1][1]
                if (c=='و' and p==DA) or (c=='ي' and p==KA):R[-1][2]=1;i+=1;continue
            if c=='ل' and not h and i+1<n and SH in L[i+1][1] : i+=1;continue  # لِلنَّ
            if SH in h:R.append([c,'',0])
            if tn:
                R.append([c,tn,0]);R.append(['ن','',0])
                if i+1<n and L[i+1][0] in 'اى':i+=1
            else:R.append([c,v or '',0])
            i+=1
        R.append(['|','',0])
    return R
def cozum(R):
    # vasl: V'den önce uzun ünlü kısalır; V önünde sâkin varsa (yazımda hareke verilmemiş) kesre
    S=[]
    for x in R:
        if x[0]=='|':continue
        if x[0]=='V':
            if S:
                if S[-1][2]:S[-1][2]=0
                elif S[-1][1]=='' :S[-1][1]=KA
            continue
        S.append(x[:])
    if S and S[-1][1]:S[-1][2]=1
    return S
def hece(S):
    o='';i=0;n=len(S)
    while i<n:
        c,v,u=S[i]
        if not v:
            return None,i   # iki sâkin
        if u:
            o+='-';i+=1
            if i<n and S[i][1]=='' :
                if i==n-1:i+=1
                else:
                    return None,i
            continue
        if i+1<n and S[i+1][1]=='':
            o+='-';i+=2
            if i==n-1 and S[i][1]=='':i+=1
        else:o+='u';i+=1
    return o,None
T=r'(--u-|u-u-|-uu-|uuu-)'
SON=r'(--u-|u-u-|-uu-|uuu-|---|u--)'
KAL=re.compile('^'+T+T+SON+'$')
def dene(sat):
    R=birim(sat);S=cozum(R);o,e=hece(S)
    if o and KAL.match(o):return o,''
    # caiz: zamirin işbâı / kısalması (هُ هِ هُمُ هِمُ), أنا
    kon=[i for i,x in enumerate(S[:-1]) if x[0]=='ه' and x[1] in(DA,KA) and not x[2] and S[i+1][1]] + [i for i,x in enumerate(S[:-1]) if x[0]=='م' and x[1]==DA and i and S[i-1][0]=='ه' and not x[2]]
    for m in range(1,1<<min(len(kon),6)):
        Z=[x[:] for x in S]
        for b,i in enumerate(kon[:6]):
            if m>>b&1:Z[i][2]=1
        o2,_=hece(Z)
        if o2 and KAL.match(o2):return o2,'işbâ'
    return (o or 'iki sâkin@%s'%''.join(x[0] for x in S[max(0,(e or 0)-3):(e or 0)+2])),None
if __name__=='__main__':
    n=h=0
    for l in open(sys.argv[1] if len(sys.argv)>1 else H+'/kavaidf.txt',encoding='utf-8'):
        if l[0]!='~':continue
        n+=1;_,a,b=l.rstrip('\n').split('~')
        for x in(a,b):
            o,d=dene(x)
            if d is None:h+=1;print(n,x,o)
    print('beyit',n,'uymayan şatır',h)
