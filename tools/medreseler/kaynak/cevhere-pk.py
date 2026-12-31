"""Cevhere kaynaklarının arama dosyalarını kurar: $KAY/pk/<anahtar>.pkl ve .ham.pkl, {(cilt, BASILI sayfa): metin}. em2 = Emîr hâşiyesinin 2. cildi. Makine okuması yalnız dipnot ibaresini bulmak içindir; asıl metin resimden okunur.
Her sayfada arşivin okuması ile tesseract okuması birlikte durur. Tillovî'nin el yazısı notları makineyle okunmaz: kaynak/cevhere-til.txt'e resimden elle yazılır."""
import sys,glob,os,pickle,re,importlib.util
R=os.environ.get('KAY','/home/user/cevhere-kaynak');sys.path.insert(0,R+'/scripts');H=os.path.dirname(os.path.abspath(__file__))
import ocr
s=importlib.util.spec_from_file_location('a',H+'/cevhere-ara.py');A=importlib.util.module_from_spec(s);s.loader.exec_module(A)
# anahtar: (cilt sayısı, basılı − PDF farkı)
HID=lambda n:n+(0 if n<7 else 8 if n<38 else 9 if n<181 else 10 if n<282 else 11 if n<453 else 12)   # Hidâye'de basılı sayfa: boş sayfalar atlandığı için fark değişir
UCH=lambda n:n+(5 if n<255 else 6)   # Üchûrî baskısında basılı 260 boştur, taramada yoktur
F={'emt':(1,-1),'em2':(1,-1),'em56':(1,0),'ithm':(1,0),'hid':(1,HID),'mel':(1,0),'sen':(1,21),'uch':(1,UCH),'tuh13':(1,-1),'tuh63':(1,0)}
os.makedirs(R+'/pk',exist_ok=True)
def yaz(k,D):
    pickle.dump(D,open(f'{R}/pk/{k}.ham.pkl','wb'));pickle.dump({a:A.nz(b) for a,b in D.items()},open(f'{R}/pk/{k}.pkl','wb'));print(k,len(D))
for k,(c,f) in F.items():
    D={};f=f if callable(f) else (lambda n,s=f:n+s)
    try:
        for n,t in enumerate(ocr.yuk('emt',2) if k=='em2' else ocr.yuk(k),1):D[(1,f(n))]=t
    except Exception as e:print(k,'arşiv okuması yok',type(e).__name__)
    for p in glob.glob(f'{R}/tess/emt-2-*.txt' if k=='em2' else f'{R}/tess/{k}-[01]-*.txt'):
        n=f(int(p.rsplit('-',1)[1][:-4]));D[(1,n)]=D.get((1,n),'')+'\n'+open(p,encoding='utf8').read()
    yaz(k,D)
D={}
for l in open(H+'/cevhere-til.txt',encoding='utf8'):
    if m:=re.match(r'(\d+): (.*)',l):D[(1,int(m[1]))]=D.get((1,int(m[1])),'')+' '+m[2]
yaz('til',D)
# Şâmile'den açılıp okunan sayfalar: kaynak/cevhere-samila.txt
S={}
for l in open(H+'/cevhere-samila.txt',encoding='utf8'):
    if m:=re.match(r'(\w+) (\d+)/(\d+): (.*)',l):S.setdefault(m[1],{})[(int(m[2]),int(m[3]))]=m[4]
for k,D in S.items():yaz(k,D)
