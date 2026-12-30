"""Meşâriku'l-envâr metnini kurar: KAY=<kaynak klasörü> python3 tools/medreseler/kaynak/mesarik-metin.py
Girdi: KAY/js/H.json (Keşfü'l-Meşârik okuyucu dosyalarındaki hadis kutuları: cilt, bâb, altbaşlık, Arapça, Türkçe, …), KAY/js/kes.json (sayfaları), mesarik-notlar.txt (düzeltmeler), mesarik-kuyruk.txt (hadislerin kutuda eksik kalan devamı), mesarik-plan.txt (üniteler), mesarik-numara.txt, mesarik-baski.txt.
Çıktı: kaynak/mesarik.txt. Her hadis:  @no | kutu | rumuz | başlık (râvi) | keşf cilt/sayfa | baskı no | baskı sayfası | Buhârî | Müslim   sonra A satırı (Arapça), T satırı (Türkçe); uzun hadiste A/T çifti birden çoktur.
mesarik-notlar.txt satırı:  kutu | A, T, B (başlık) | eski | yeni | sebep   ·  kutu | SİL | | | sebep  ·  kutu | EKLE | rumuz ## başlık ## Arapça ## Türkçe ## keşf yeri ## baskı no ## baskı s. | | sebep (kutudan sonra)  ·  kutu | BÖL | Arapçada bölünen yerden önceki söz | Türkçede önceki söz | sebep  ·  kutu | NOT | … (metin değişmez)"""
import json,re,os,sys,unicodedata
from mesarik_yazim import yazim
N=lambda x:unicodedata.normalize('NFC',x)   # hareke sırası bir olsun (şedde ile kesre)
R=os.environ.get('KAY','/home/user/mesarik-kaynak')+'/js/';B='tools/medreseler/kaynak/mesarik'
H=json.load(open(R+'H.json'));KS=json.load(open(R+'kes.json'));ER=0
def hata(*x):
    global ER;ER+=1;print(*x)
oku=lambda f:[l.rstrip('\n') for l in open(f,encoding='utf8') if l.strip() and l[0]!='#'] if os.path.exists(f) else []
D={}
for l in oku(B+'-notlar.txt'):
    p=[N(x).strip() for x in l.split(' | ')]
    if len(p)<5:sys.exit('not satırı eksik: '+l[:90])
    D.setdefault(int(p[0]),[]).append(p[1:])
def duz(x):   # dipnottaki kitap adını tek yazıma getirir
    q=x.split('; ',1)
    if len(q)<2 or not q[0].isdigit():return x
    r=q[1]
    for e,y in (('cihâd ve siyer','Cihâd'),('mesâcid ve mevâzıu’s-salât','Mesâcid'),('el-Cennetü ve sıfatü naîmihâ ve ehlihâ','el-Cenne ve sıfatü na‘îmihâ ve ehlihâ'),('Şurût','Şürût'),('Şerike','Şirket'),('îmân','Îmân'),('ikrâh','İkrâh')):
        if r.startswith(e):r=y+r[len(e):]
    if r[:3] not in ('el-','es-'):r=r[0].upper()+r[1:]
    return q[0]+'; '+r
NO={int(l.split('|')[0]):[x.strip() for x in l.split('|')[1:]] for l in oku(B+'-numara.txt')}
NO={k:[duz(x) for x in v] for k,v in NO.items()}
BS={int(l.split('|')[0]):[x.strip() for x in l.split('|')[1:]] for l in oku(B+'-baski.txt')}
KY={int(l.split('|')[0]):[N(x.strip()) for x in l.split('|')[1:]] for l in oku(B+'-kuyruk.txt')}
for l in oku(B+'-bol.txt'):
    p=[N(x).strip() for x in l.split(' | ')];D.setdefault(int(p[0]),[]).append(['BÖL',p[1],p[2]])
PL=[[x.strip() for x in l.split('|')] for l in oku(B+'-plan.txt')]
def temiz(h):
    a,t=N(h[3]),h[4].replace('anhümâdan','anhümâ’dan');rm=h[6]
    a=re.sub(r'\[\[\d+\]\]','',a);t=re.sub(r'\[\[\d+\]\]','',t)
    a=re.sub(r'^\(?\s*[قخم]\s+','',a.strip());a=re.sub(r'\s*\(ت\. [^)]*\)','',a);a=re.sub(r'(?<=﴾)\s*[(\[][^()\[\]﴿﴾]{1,22}\s[٠-٩]+/[٠-٩-]+[)\]]','',a)   # âyet yeri tercümede vardır
   
    a=a.replace('ويروى','وَيُرْوَى')
    a=re.sub(r'(?:[،,.]?\s*الحديث[،,.]*)+\s*$','',a)
    a=re.sub(r'[،,]?\s*الحديث\.?\s*$','',a);a=re.sub(r'\)\s*([،؟!]?)\s*$',lambda m:m[1] if m[1] in '؟!' else '',a) if a.count(')')>a.count('(') else a
    a=re.sub(r'[،,.]?\s*الحديث(?=[،,.]?\s|$)[،,.]?','،',a) if re.search(r'\sالحديث(\s|$|[،,.])',a) else a
    a=re.sub('[،,]+$','',a);a=a.replace('»)','»') if a.count(')')>a.count('(') else a;a=re.sub(r'\)$','',a) if a.count(')')>a.count('(') else a
    a=re.sub(r'\s+',' ',a).strip();a=re.sub('»([؟!])$',r'\1»',a)
    t=re.sub(r'^\([قخم]\)\s*','',t.strip());bt=t;t=re.sub(r'\s*\((?:ö|v)\. [^)]*\)','',t);t=re.sub(r'\s*\((?:H|h)adisin devamı vardır\.?\)\.?','',t);t=re.sub(r'\s+',' ',t).strip()
    # başlık: râvi, ilk geçtiği yerde ölüm yılıyla
    b=re.split(r': “|:\s*«|“',bt)[0];b=re.sub(r' (şöyle demiştir|dedi ki)$','',b);b=re.sub(r'\s*radıyallahu (?:Teâlâ )?an\w+(?:’dan)? ve (?:\([قخم]\) )?(?=.*radıyallahu)',' ve ',b);b=re.sub(r'\s*radıyallahu (?:Teâlâ )?anh(ümâ|ümâdan|â|üm|um)?(’[dt][ae]n)?\.?.*$','',b);b=re.sub(r'(’[dt][ae]n)( \((?:ö)\. [^)]*\))?$',lambda m:m[2] or '',b).strip()
    b=re.sub(r'’[dt][ae]n( \(ö\. )',r'\1',b)
    # tercümenin içinde kalan Arapça asıllar (karşısında Arapçası vardır) ve iç içe çift tırnak
    t=re.sub(r'(?:«[^»]*»|﴿[^﴾]*﴾)[,;]?\s*(?=“)','',t);d=0;q=''
    for c in t:
        if c=='“':d+=1;q+='“' if d==1 else '‘'
        elif c=='”' and d:q+='”' if d==1 else '’';d-=1
        else:q+=c
    return a,q if not d else t,b
say=0;o=['# Meşâriku’l-envâri’n-nebeviyye: hadislerin harekeli metni ve tercümesi. mesarik-metin.py çıkarır, elle değiştirilmez.'];KON=[]
for n,(bb,ar,tt,ta) in enumerate(PL,1):
    o.append(f'# {n}. {yazim(tt)} | {ta}');i,j=map(int,ar.split('-'))
    for k in range(i,j+1):
        h=H[k-1];d=D.get(k,[]);a,t,b=temiz(h);sil=False;bol=[];rm=h[6]
        for y,e,ye,*sb in d:
            if y=='A':
                if a.count(e)!=1:hata('A ESKİ',k,a.count(e),e[:60])
                a=a.replace(e,ye)
            elif y=='T':
                if t.count(e)!=1:hata('T ESKİ',k,t.count(e),e[:60])
                t=t.replace(e,ye)
            elif y=='B' and e=='*':b=ye
            elif y=='B':
                if b.count(e)!=1:hata('B ESKİ',k,b)
                b=b.replace(e,ye)
            elif y=='R':rm=ye
            elif y=='SİL':sil=True
            elif y=='BÖL':bol.append((e,ye))
        if k in KY:a=a.rstrip(' .،')+('. ' if a.rstrip()[-1] not in '؟!' else ' ')+KY[k][0].rstrip(' .')+('' if KY[k][0][-1] in '؟!' else '.');t=(t.rstrip()+' '+KY[k][1]).strip()
        EK=[('',rm,b,a,t,f'{h[0]}/{KS[k-1]}',BS.get(k,['','']))] if not sil else []
        for y,e,*_ in d:
            if y=='EKLE':q=[x.strip() for x in e.split('##')];EK.append(('+',q[0],q[1],q[2],q[3],q[4],q[5:7]))
        for w,rm,b,a,t,kf,bs in EK:
            say+=1;A,T=[a],[t]
            for e,ye in (bol if not w else []):
                x=A[-1].find(e);y=T[-1].find(ye)
                if x<0 or y<0:hata('BÖL',k,x,y,e[:40]);continue
                x+=len(e);y+=len(ye);A[-1:]=[A[-1][:x].strip(),A[-1][x:].strip()];T[-1:]=[T[-1][:y].strip(),T[-1][y:].strip()]
            nm=NO.get(k,['-','-']) if not w else NO.get(-k,['-','-'])
            o.append(f'@{say} | {k}{w} | {rm} | {yazim(b)} | {kf} | {bs[0]} | {bs[1]} | {nm[0]} | {nm[1]}');KON.append((k,b,a,t))
            for x,y in zip(A,T):o+=['A '+x,'T '+yazim(re.sub(r' \((?!(?:خ|م|ق)\))[\u0600-\u06ff ]+\)','',y))]   # tercümenin içindeki harekesiz asıllar: Arapçası karşısındadır
open(B+'.txt','w',encoding='utf8').write('\n'.join(o)+'\n')
print(len(PL),'ünite',say,'hadis · hata',ER)
if '--bak' in sys.argv:   # kalıp dışı kalanlar
    for k,b,a,t in KON:
        s=[]
        if re.search(r'[()\[\]]|الحديث',a):s.append('A')
        if not re.search(r'^[^«]{3,90}: «.*»$',a):s.append('Akalıp')
        if a.count('«')!=a.count('»') or t.count('“')!=t.count('”'):s.append('tırnak')
        if re.search(r'devamı|\(',t):s.append('T')
        if len(b)>45 or not b or 'radıyallahu' in b:s.append('B')
        if s:print(k,s,'|',b[:60],'|',a[:70],'…',a[-40:],'|',t[-50:])
