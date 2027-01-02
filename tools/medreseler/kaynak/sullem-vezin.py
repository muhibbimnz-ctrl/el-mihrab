"""es-Süllemü’l-münevrak için cevhere-vezin.py'nin kopyası: python3 sullem-vezin.py sullem.txt (satır: no | sadr | acz). Recez denetimi: harekeli mısraı hece dizisine çevirir; üç tef'ilenin her biri مستفعلن (--v-), متفعلن (v-v-), مستعلن (-vv-), متعلن (vvv-), son tef'ile مستفعل(---)/فعولن(v--) olmalı."""
import re,sys
def hece(t):
    t=re.sub('([\u064b-\u0650\u0652])\u0651','\u0651\\1',t.replace('ٱ','ا'));H='[\u064b-\u0652]'
    t=re.sub('اللَّه','اللَاه',t).replace('لِلَّه','لِلْلَاه').replace('اللَاه','اللَّاه').replace('هَذ','هَاذ').replace('لَكِن','لَاكِن').replace('هَؤُ','هَاؤُ').replace('الرَّحْمَن','الرَّحْمَان')
    t=re.sub('ٍ ا(?=وْ)','ِنَ',t);t=re.sub('ٌ ا(?=وْ)','ُنَ',t)   # عَقْلٍ اوْ (nakil)
    t=re.sub('(?<=[\u064e\u0650])ا(?=[\u0621-\u064a]\u0652[\u0621-\u064a])','',t)   # لِاجْتِنَابِ، لِلَافْرَادِ
    t=t.replace('هَكَذَا','هَاكَذَا').replace('إِلَهٌ','إِلَاهٌ').replace('عَمْرٌو','عَمْرٌ')
    t=t.replace('لِلُاو','لِلُو').replace('أَنَا أَي','أَنَ أَي');t=re.sub('وَلِلد..عَا الْإِرْ','وَلِدْدُعَلْ إِرْ',t)
    t=re.sub('ٍ (?=ا)','ِنِ ',t);t=re.sub('ٌ (?=ا)','ُنِ ',t);t=re.sub('ً[اى]? (?=ا)','َنِ ',t)   # tenvin + vasıl
    t=t.replace('آ','ءَا');t=re.sub('[،؛:.]','',t)
    t=re.sub(r'هِ (?=[^ا])|هِ$',lambda m:m[0].replace('هِ','هِي'),t) if 0 else t
    W=t.split();s=''
    o=[]
    for n,w in enumerate(W):
        w=re.sub('^(اَ)','أَ',w);w=re.sub('^(اِ)','إِ',w);w=re.sub('^((?:[وف]\u064e)?[وفبك]?[\u064e\u0650]?)الِا','\\1~لِ',w) if n or w[0]!='ا' else re.sub('^الِا','أَلِ',w)
        # vasıl elifi
        if re.match('ا(?!\u064b)',w) and n:w=('~'+w[1:])
        elif re.match('ا',w):w='أَ'+w[1:]
        w=re.sub(r'^((?:[وف]\u064e)?[وفبك][\u064e\u0650])ا(?=[\u0621-\u064a](?:\u0652|ل|\u0651)|لْ|ل)',r'\1~',w)
        w=re.sub('~ل(?=[\u0621-\u064a]\u0651)','~',w);w=re.sub('^(أَ)ل(?=[\u0621-\u064a]\u0651)',r'\1',w)
        w=re.sub('^(لِ)ل(?=[\u0621-\u064a]\u0651)',r'\1',w)
        o.append(w)
    # vaslda uzun ünlü düşer
    x=' '.join(o);x=re.sub('ا? *~','~',x) if 0 else x
    x=re.sub(r'(?:وا|ا|ى|ي|و) ?~(?!\u0651)',lambda m:'~' if True else m[0],x) if 1 else x
    x=re.sub(r'\s*~','',x);x=re.sub('وا(?= |$)','و',x)
    x=re.sub('\u064bا|\u064b','\u064eن\u0652',x);x=re.sub('اً','\u064eن\u0652',x);x=re.sub('ى\u064b','\u064eن\u0652',x);x=x.replace('\u064c','\u064fن\u0652').replace('\u064d','\u0650ن\u0652')
    x=re.sub(r'([\u0621-\u064a])\u0651','\\1\u0652\\1',x);x=x.replace(' ','').replace('ى','ا')
    # harf dizisi: hareketli=1 sakin=0
    b='';L=re.findall('([\u0621-\u064a])([\u064b-\u0652]*)',x)
    for i,(c,h) in enumerate(L):b+='1' if re.search('[\u064e-\u0650]',h) else '0'
    return b
T={'1010110':'müstef‘ilün','110110':'mütef‘ilün','101110':'müste‘ilün','11110':'müte‘ilün'};S=dict(T);S.update({'101010':'mef‘ûlün','11010':'fe‘ûlün'})
def cozum(b):
    for v in (b,b+'0',re.sub('00$','0',b)):
        for a in T:
            if v.startswith(a):
                for c in T:
                    if v[len(a):].startswith(c) and v[len(a)+len(c):] in S:return [T[a],T[c],S[v[len(a)+len(c):]]]
    return None
if __name__=='__main__':
    n=k=0
    for i,l in enumerate(open(sys.argv[1],encoding='utf8'),1):
        if l[0]=='#':continue
        no,*z=l.split('|');i=no.strip()
        for m in z:
            m=m.strip().replace('هَهُنَا','هَاهُنَا').replace('ذَلِكَ','ذَالِكَ').replace('ٌ اوْ','ُنَوْ').replace('ًى','ً').replace('وَلِلتَّ','وَلِتَّ').replace('الرَّحْمَنِ','الرَّحْمَانِ').replace('أُولِي','أُلِي');b=hece(m);r=cozum(b)
            if not r:
                # hâ zamirinin işbâ'ı
                P=[q.start() for q in re.finditer('(?:ه|(?<=[هكت][\u064f\u0650])م)[\u064f\u0650](?= |$)',m)];ok=False
                for z in range(1,1<<len(P)):
                    y=m
                    for j in reversed(range(len(P))):
                        if z>>j&1:y=y[:P[j]+2]+('و' if m[P[j]+1]=='\u064f' else 'ي')+y[P[j]+2:]
                    if cozum(hece(y)):ok=True;break
                if not ok:print(i,m,b);k+=1
            n+=1
    print(n,'mısra, çözülemeyen',k)
