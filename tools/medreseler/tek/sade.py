"""İlk sarf ve nahiv kitaplarını yeni kitapların düzenine getirir (31 Aralık 2026, kullanıcı kararı): kelime listesi kalkar, soru ve alıştırma azalır.
Kullanım (depo kökünden): python3 tools/medreseler/tek/sade.py [kitap…]     birlestir.py veya serh.py bu kitaplardan birini yeniden yazınca bir daha çalıştırılır; tekrar çalıştırmak zararsızdır.
 Sına     : ünitede en çok 5 soru; şıklı ve izahlı olan öne geçer, birbirine benzeyenlerden biri kalır, doğru–yanlış en çok 2 (şıklısı yetmezse 3'e tamamlanır)
 Alıştır  : ünitede en çok 4 etkinlik, her türden bir tane; şerhin aynısı olan “Hatırla” ve metin ezberinden boşluk doldurma kalkar; bir etkinlikte en çok 5 madde
            Çıkan etkinliğin yerine null konur: sıra numarası, dolayısıyla talebenin eski puanı değişmez
 Temrin   : ünitede en çok 3
 Hocaya sor (kt) kutuları kalkar: “kaynaklardan kontrol edilmeli” notları okura gösterilmez (kullanıcı kararı); hepsi data/kitap/serh ve git geçmişinde durur
 --dil <kitap…> : öteki kitaplarda yalnız dil düzeltmesi uygulanır (serh.py kitabı yeniden yazınca bir daha çalıştırılır)
 Dil      : tek/dil-<kitap>.txt içindeki “eski ⇒ yeni” satırları uygulanır"""
import json,re,sys,os,glob
KIT='emsile bina maksud izzi avamil birgivi acur izhar kafiye katr zuruf kavirab hnahv nmir serhmie munsaib mizan penc siga sarfmir'.split()
SORU,DY,ETK,MAD,TEM=5,2,4,5,3
HR=re.compile('[\u064b-\u065f\u0670\u0640]')
def kok(t):return {x[:5] for x in re.findall(r'\w+',HR.sub('',str(t)).lower()) if len(x)>2}
def benzer(a,b):a,b=kok(a),kok(b);return len(a&b)/max(1,min(len(a),len(b)))
dy=lambda s:set(s[1:-1])=={'Doğru','Yanlış'}
def sorular(S):
    if len(S)<=SORU and sum(map(dy,S))<=DY:return S
    P=lambda i:(3 if not dy(S[i]) else 1 if S[i][1]=='Yanlış' else 0)+(1 if S[i][-1] else 0)
    sec=[];n=0
    for i in sorted(range(len(S)),key=lambda i:(-P(i),i)):
        if len(sec)>=SORU:break
        if dy(S[i]) and n>=DY:continue
        if any(benzer(S[i][0],S[j][0])>.75 and (dy(S[i]) or dy(S[j]) or S[i][1]==S[j][1]) for j in sec):continue
        sec.append(i);n+=dy(S[i])
    for i in range(len(S)):   # üçten az kalmasın
        if len(sec)>=min(3,len(S)):break
        if i not in sec:sec.append(i)
    return [S[i] for i in sorted(sec)]
sorulu=lambda E:E['tip'] not in('bilgi','ornek','ara') and not(E['tip']=='ilal' and not any(str(x[2])[:1]=='?' for x in E['adimlar']))
def etkinlik(L,Z):
    A=[i for i,x in enumerate(L) if x and sorulu(x)]
    if len(A)<=ETK and not any(L[i]['tip']=='bosluk' and L[i].get('ar') for i in A):sec=set(A)
    else:
        ad=lambda x:re.sub(r'[\d ]+$','',x.get('baslik',''));sec=[];T=set();B=set()
        asil=[i for i in A if not(L[i]['tip']=='bosluk' and L[i].get('ar'))]
        for tur in range(3):   # önce her türden bir, sonra başka başlıklı, sonra kalanlar
            for i in asil:
                if len(sec)>=ETK:break
                if i in sec or tur==0 and L[i]['tip'] in T or tur==1 and ad(L[i]) in B:continue
                sec.append(i);T.add(L[i]['tip']);B.add(ad(L[i]))
        for i in A:
            if len(sec)>=min(2,len(A)):break
            if i not in sec:sec.append(i)
        sec=set(sec)
    R=[]
    for i,x in enumerate(L):
        if x and not sorulu(x):   # metni olmayan ünitede hatırlatma tek okuma parçasıdır, kalır; misal listesi kalır
            x=x if x['tip']=='ornek' or x['tip']=='bilgi' and not Z['o'] else None
        elif i not in sec:x=None
        elif x['tip'] in('sec','bosluk','acik') and len(x['maddeler'])>MAD:x={**x,'maddeler':x['maddeler'][:MAD]}
        R.append(x)
    return R
muz=lambda v:re.sub(r'\b([Mm])erfû\b(?![‘’\'])',r'\1erfû‘',re.sub(r'\b([Mm])uzâri(?![‘’\'])',r'\1uzâri‘',v))
def dil(k):
    """tek/dil-<kitap>.txt: her satır “eski ⇒ yeni”; metnin içindeki Türkçe cümle düzeltmesi. Daha önce uygulanmışsa atlanır, hiç bulunamazsa söylenir"""
    L=[]
    for y in sorted(glob.glob(f'tools/medreseler/tek/dil-{k}.txt')+glob.glob(f'tools/medreseler/tek/dil-{k}-[0-9]*.txt')):   # büyük kitap parça parça: dil-<kitap>-1.txt …
        for no,l in enumerate(open(y,encoding='utf8'),1):
            l=l.rstrip('\n')
            if not l.strip() or l[0]=='#':continue
            p=muz(l).split(' ⇒ ');assert len(p)==2 ,f'{y}:{no}: “eski ⇒ yeni” ister';L.append((*p,f'{os.path.basename(y)}:{no}'))
    return L
def degis(v,L,S):
    if isinstance(v,str):
        v=muz(v)   # muzâri‘ ile merfû‘ bütün kitaplarda bir yazılır
        for a,b,no in L:
            if b in v and a in b:S.add(no);continue
            if a in v:v=v.replace(a,b);S.add(no)
            elif b in v:S.add(no)
        return v
    if isinstance(v,list):return [degis(x,L,S) for x in v]
    if isinstance(v,dict):return {q:degis(x,L,S) for q,x in v.items()}
    return v
def kitap(k):
    DL=dil(k);S=set()
    y=f'data/medreseler/serh/{k}.json';Z=json.load(open(y,encoding='utf8'));a=[sum(len(z['s']) for z in Z),0,sum(len(z['al']) for z in Z)];b=0
    F=sorted(glob.glob(f'data/medreseler/serh/{k}-et-*.json'),key=lambda f:int(re.findall(r'(\d+)\.json',f)[0]));n=0
    yaz=lambda y,v:open(y,'w',encoding='utf8').write(json.dumps(v,ensure_ascii=False,separators=(',',':')))
    for f in F:
        E=json.load(open(f,encoding='utf8'));a[1]+=sum(bool(x) and sorulu(x) for u in E for x in u);E=[etkinlik(u,Z[n+i]) for i,u in enumerate(E)];n+=len(E);b+=sum(bool(x) and sorulu(x) for u in E for x in u);yaz(f,degis(E,DL,S))
    for z in Z:
        z['s']=sorular(z['s']);z['al']=z['al'][:TEM]
        for o in z['o']:o.pop('w',None)
    if re.search('boşluk doldurma',Z[0].get('kg','')):   # “Kitap hakkında” yazısı kalkan alıştırmaları saymasın
        C=re.split(r'(?<=\.) (?=[A-ZÇĞİÖŞÜ])',Z[0]['kg']);i=[bool(re.search('boşluk doldurma',c)) for c in C].index(True)
        if k=='emsile':C.insert(0,'Emsile’nin her bölümü ayrı bir ünitedir.');i+=1
        C[i]='Her ünitede metin, tercüme ve şerhten sonra birkaç alıştırma ve en çok beş soru bulunur.';Z[0]['kg']=' '.join(C)
    Z=degis(Z,DL,S)
    for z in Z:
        for o in z['o']:o.pop('kt',None)
    yaz(y,Z)
    Y=[(e,no) for e,_,no in DL if no not in S]
    for e,no in Y[:3]:print(f'  {no} bulunamadı: {e[:70]}')
    if len(Y)>3:print(f'  … bulunamayan toplam {len(Y)} satır (kalkan notlara ait olanlar ikinci çalıştırmada bulunmaz)')
    print(f"{k}: soru {a[0]}→{sum(len(z['s']) for z in Z)} · etkinlik {a[1]}→{b} · temrin {a[2]}→{sum(len(z['al']) for z in Z)}")
def yalnizdil(k):
    """öteki geniş şerhli kitaplar: yalnız dil-<kitap>*.txt uygulanır, soru ve alıştırmaya dokunulmaz; yenisi ∅ olan parça kalkar, boş kalan paragraf düşer"""
    DL=[(a,'' if b=='∅' else b,no) for a,b,no in dil(k)];S=set();y=f'data/medreseler/serh/{k}.json';Z=degis(json.load(open(y,encoding='utf8')),DL,S)
    for z in Z:
        for o in [z]+z['o']:
            for a in('g','oz','n','k','mh','ms','kd','dk'):
                if a in o:
                    o[a]=[re.sub(' {2,}',' ',x).strip() if isinstance(x,str) else x for x in o[a]];o[a]=[x for x in o[a] if x!='']
                    if not o[a] and a in('n','mh','ms','kd','dk'):del o[a]
    open(y,'w',encoding='utf8').write(json.dumps(Z,ensure_ascii=False,separators=(',',':')));print(k,'dil satırı',len(DL),'bulunamayan',[no for a,b,no in DL if no not in S][:5])
if __name__=='__main__':
    if sys.argv[1:2]==['--dil']:
        for k in sys.argv[2:]:yalnizdil(k)
        sys.exit()
    for k in sys.argv[1:] or KIT:kitap(k)
