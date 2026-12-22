"""Tam harekeli Arapça metinden okunuş üretir (ders kitabındaki yazımla aynı: va, q, ḫ, ş, â î û)."""
import re
C=dict(zip('بتثجحخدذرزسشصضطظعغفقكلمنهوي',['b','t','s','c','h','ḫ','d','z','r','z','s','ş','s','d','t','z',"'",'ğ','f','q','k','l','m','n','h','v','y']))
C['ة']='t'
F,D,K,FF,DD,KK,S,Z,DG='\u064e\u064f\u0650\u064b\u064c\u064d\u0651\u0652\u0670'
V={F:'a',D:'u',K:'i',FF:'an',DD:'un',KK:'in'}
HAR=set(V)|{S,Z,DG}
UZ={'a':'â','u':'û','i':'î'}
ADLAR=set('نوح موسى يعقوب محمد فرعون هارون عائشة جعفر خالد مريم سلمى حسن زينب يوسف عمر ليلى أحمد فاطمة سعيد إبراهيم نور خالدا سعيدا أمل حسين خديجة بلال سارة عثمان سلمان جحا سارة إسماعيل يونس سلطان صالح ياسمين مازن هدى'.split())
def ciplak(w): return re.sub('[\u064b-\u0652\u0670\u0640]','',w)
def parcala(w):
    o=[]
    for c in w:
        if c in HAR and o: o[-1][1].add(c)
        else: o.append([c,set()])
    return o
def kelime(w,once):
    """once: önceki kelime ünlüyle bitti mi. döner: (yazı, birleşik mi)"""
    if ciplak(w)=='أنا': return 'ana',False
    p=parcala(w);out='';bir=False;i=0;n=len(p)
    def unl(h):
        for x in V:
            if x in h: return V[x]
        return ''
    while i<n:
        c,h=p[i];v=unl(h);son=out[-1:] 
        if c=='ا':
            nx=p[i+1] if i+1<n else None
            basta=(i==0) or (i==1 and p[0][0] in 'وفبك' and nx and nx[0]=='ل' and not unl(nx[1]) and n>i+2)
            if basta and nx and nx[0]=='ل' and not v and not unl(nx[1]) and DG not in nx[1]:   # harf-i tarif
                g=p[i+2];lafza=ciplak(w[-4:]).endswith('لله') 
                if S in g[1] and g[0]!='ل' or (S in g[1] and not lafza):
                    e=C.get(g[0],'')+'-';g[1].discard(S)
                elif lafza and S in g[1]: e='ll'; 
                else: e='l-'
                if i==0:
                    if once: out="'"+e;bir=True
                    else: out='a'+e
                else: out+="'"+e
                if lafza and S in g[1]:
                    out+='â';i+=3;continue
                i+=2;continue
            if i==0:
                if once: out="'";bir=True
                else: out=v or 'i'
                i+=1;continue
            if v: out+=v
            elif son=='a': out=out[:-1]+'â'
            i+=1;continue       # tenvin / vâv sonrası elif okunmaz
        if c=='ى':
            if son=='a': out=out[:-1]+'â'
            i+=1;continue
        if c=='آ': out+=('' if i==0 or out.endswith('-') else "'")+'â';i+=1;continue
        if c in 'أإؤئء':
            out+=('' if i==0 or out.endswith('-') else "'")+(v or ('i' if c=='إ' else ''))
            if DG in h: out=out.rstrip('a')+'â'
            i+=1;continue
        if c in 'وي' and not v and S not in h and Z not in h and DG not in h:
            u={'و':'u','ي':'i'}[c]
            if son==u: out=out[:-1]+UZ[u];i+=1;continue
        if c in C:
            t=C[c];out+=t*(2 if S in h else 1)+v
            if DG in h: out=(out[:-1] if v=='a' else out)+'â'
            i+=1;continue
        raise ValueError('harf? %r %s'%(c,w))
    if ciplak(w) in ADLAR or ciplak(w)=='علي' or re.sub('^[وفبل]','',ciplak(w)) in ADLAR and len(ciplak(w))>4:
        if ciplak(w) in ADLAR or ciplak(w)=='علي' and 'لِ' in w: j=1 if out[0]=="'" else 0;out=out[:j]+{'i':'İ','ı':'I'}.get(out[j],out[j].upper())+out[j+1:]
    return out,bir
KOKVAV=('وجه','وضع','واحد','وصل','وجد','ورق','وساد','والد','وقت','وقف','ولد','وسط','وزير','وطن','واسع','وادي','ورد','وعد','وصف','وحد','وزن','ورد','وسخ','وضو','وليم')
VKOK=re.compile('^وَ(?:د[\u064e\u0651]{2}ع|قَع|عْد|اد|ر[\u064e\u0651]{2}اق|هَنَ|افِي|جِيه|اضِعُ)')
VBAG=re.compile('^وَجَد[\u064b-\u0650]?\u0651')
def kel2(w,once):
    c=ciplak(w)
    if len(c)>2 and c[0]=='و' and w[1]==F and not VKOK.match(w) and (VBAG.match(w) or not c.startswith(KOKVAV)):
        y,b=kelime(w[2:],True);return 'va'+y if b else 'va '+y,False
    y,b=kelime(w,once);return y,b
def son(y):
    y=y.replace('-lâh',"lâh").replace("l'l",'l')
    m=re.search('[aiu]h([ui])$',y)
    return y[:-1]+UZ[m.group(1)] if m else y
def okunus(t):
    t=t.replace('\u0640','')
    o='';once=False;buyuk=True
    for tok in re.findall(r'[\u0621-\u0652\u0670]+|[^\u0621-\u0652\u0670]+',t):
        if re.match('[\u0621-\u0652]',tok):
            y,b=kel2(tok,once);y=son(y) if ciplak(tok)[-1]=='ه' and ciplak(tok)!='بدائه' else y.replace('-lâh','lâh')
            if re.match('^(?:[وف]\u064e)?لِلْ',tok): y=re.sub('^((?:va |fa)?)lil',r"\1li'l-",y)
            elif re.match('^(?:[وف]\u064e)?لِل[^\u064b-\u0652][\u064e-\u0652]*\u0651',tok) or re.match('^(?:[وف]\u064e)?لِل[^\u064b-\u0652]\u0651',tok): y=re.sub(r'^((?:va |fa)?)lil(.)\2',r"\1li'\2-\2",y)
            if b:
                o=o.rstrip(' ')
                if o[-1] in 'âîû': o=o[:-1]+{'â':'a','î':'i','û':'u'}[o[-1]]
            if buyuk and y: 
                k=1 if y[0]=="'" else 0
                y=y[:k]+{'i':'İ'}.get(y[k],y[k].upper())+y[k+1:]
            buyuk=False;o+=y;once=y[-1] in 'aiuâîû'
        else:
            o+=tok.translate(str.maketrans('،؛؟',',;?'))
            if tok.strip(): once=False
            if re.search('[.!?؟«)]',tok): buyuk=True
    return o.strip()
if __name__=='__main__':
    import sys
    for a,b in [('يَخْرُجُ مَازِنٌ إِلَى الجَامِعَةِ.',"Yaḫrucu mâzinun ila'l-câmi'ati."),('أَشْرَبُ القَهْوَةَ وَأَقْرَأُ.',"Aşrabu'l-qahvata va'aqra'u."),('السَّاعَةُ السَّابِعَةُ.',"As-sâ'atu's-sâbi'atu."),('إِنْ شَاءَ اللّٰهُ.',"İn şâ'a'llâhu."),('هٰذَا',"Hâzâ"),('لٰكِنَّهُ',"Lâkinnahu")]:
        print(okunus(a),'|',b)
