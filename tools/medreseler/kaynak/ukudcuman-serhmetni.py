"""Süyûtî'nin şerhinin harekesiz esas metnini hazırlamaya yardım eder: tahkikin sayfa metninden beyitleri, sayfa ve satır işaretlerini, harekeyi çıkarır.
Kullanış (depo kökünden): python3 tools/medreseler/kaynak/ukudcuman-serhmetni.py <ham metin dosyası>  → ekrana yazar. Ham metinde `T|acz|…|sadr` satırı beyit cetvelidir; nazmın beyitleri düşer, şahitler {sadr ~ acz} olur.
Sonra ELLE: @@AYET@@ yerleri Mürşidî baskısının kenarındaki şerhten doldurulur, D listelerindeki gibi açık dizgi hataları düzeltilir, ukudcuman-serhmetni.txt'ye `# <ünite>.` başlığıyla konur, düzeltme ukudcuman-notlar.txt'ye yazılır. Süzgeç nâzımın beytine benzeyen şahidi de düşürebilir (15. beyitteki جفوني böyle düştü); baskıyla karşılaştırılır."""
import re,sys
def duz(t):
    t=re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u0640\u200c-\u200f]','',t);return t
def sade(raw,nazm):
    O=[]
    for l in raw.split('\n'):
        l=duz(l).strip()
        if re.fullmatch(r'[\d/ ]*',l):continue
        if l.startswith('T|'):
            p=[re.sub(r'\d+/\d+|[./]','',x).strip() for x in l[2:].split('|')];a,b=p[0],p[2] if len(p)>2 else ''
            if any(w in l for w in ['وقلت:']):O.append('وقلت:');continue
            k=re.sub(r'[^ء-ي]','',b)[:9]
            if any(k and k in re.sub(r'[^ء-ي]','',n) for n in nazm):continue
            O.append('{'+b+' ~ '+a+'}');continue
        l=re.sub(r'(?<!\d)\d+/\d+(?!\d)','',l);l=re.sub(r'(?<= )/|/(?= )','',l).replace('[','').replace(']','');O.append(re.sub(' +',' ',l).strip())
    return O
def uret(raw,nazm,D,A):
    t='\n'.join(sade(raw,nazm))
    for a in A:t=t.replace('@@AYET@@',a,1)
    for a,b in D:
        assert t.count(a)==1,(t.count(a),a);t=t.replace(a,b)
    return re.sub(' +',' ',t)
NZ=[duz(l) for l in open('tools/medreseler/kaynak/ukudcuman.txt',encoding='utf8')]
if __name__=='__main__':print(uret(open(sys.argv[1],encoding='utf8').read(),NZ,[],[]))
