"""Şâmile 1141 sayfalarından metin deposunu kurar (depo kökünden): KAY=<klasör> python3 tools/medreseler/kaynak/fethbab/metin-kur.py
$KAY/sm/NNNN.json (shamela_open çıktısı) → metin-<cilt>.txt:  @@1/35 sayfa · %% en-Nukāye metni · öbür satırlar şerh.
Dipnot rakamları ve nokta dizileri atılır; metin-duzelt.txt'deki düzeltmeler uygulanır (sayfa|eski|yeni|sebep). Depo elle değiştirilmez."""
import json,glob,os,re,unicodedata
N=lambda t:unicodedata.normalize("NFC",t)
D='tools/medreseler/kaynak/fethbab/';K=os.environ.get('KAY','/home/claude/kay')
DZ={}
for l in open(D+'metin-duzelt.txt',encoding='utf8'):
    if l.strip() and l[0]!='#':
        s,a,b,*_=[x.replace('\\n','\n') for x in l.rstrip('\n').split('|')];DZ.setdefault(s,[]).append((N(a),N(b)))
# sitedeki sayım hatası: kelime sonundaki "ئ/ء" "اء" yazılmış (يُجْزِاء → يُجْزِئ, الوَطْاء → الوَطْء); harekeyle, harekesizde kelime listesiyle düzeltilir
h_='[\u064b-\u0652\u0670]*'
hr_=lambda w:h_.join(w)+h_
def HM(t):
    t=re.sub('الله'+'ا([\u064b-\u0650])',r'الله\1',t) # sitede bozuk yazılmış: اللهاِ
    t=re.sub('(?<!شِر)(?<!شَر)([\u0650]\u0651?|\u0651\u0650)اء(?!['+'ء-ي])',r'\1ئ',t)
    t=re.sub('\u0652اء(?![ء-ي])','\u0652ء',t)
    t=re.sub('((?<![ء-ي\u064b-\u0652])(?:[وفبكل]'+h_+'){0,3}(?:ا'+h_+'ل'+h_+')?'+hr_('وط')+')اء(?![ء-ي])',r'\1ء',t)
    t=re.sub('((?<![ء-ي\u064b-\u0652])(?:[وف]'+h_+')?'+hr_('بر')+')اء(?=[\u064b-\u0652]*(?: [^ا]| ا[^ل]| الأ|[\n،.(]))',r'\1ئ',t)
    t=re.sub('('+'|'.join(map(hr_,['تج'+'ز','يج'+'ز','خاط','واط','ندر','هان','قار','يبتد','شاط']))+')اء(?![ء-ي])',r'\1ئ',t)
    for a,b in (('الشِّرِئُ','الشِّرَاءُ'),('وِطَءٌ','وِطَاءٌ'),('لو وطء','لو وطئ'),('إن وطء','إن وطئ'),('أعتق أو وطء','أعتق أو وطئ'),('أو وطء صغيرةً','أو وطئ صغيرةً')):t=t.replace(N(a),N(b))
    return t
AR=str.maketrans('٠١٢٣٤٥٦٧٨٩','0123456789');C={}
for f in sorted(glob.glob(K+'/sm/*.json')):
    s=json.load(open(f,encoding='utf8'));m=re.search(r'\(([٠-٩]+)/ ([٠-٩]+)\)\]',s['citation']['markdown']);y=f"{m[1].translate(AR)}/{m[2].translate(AR)}"
    t=N(s["text"])
    for a,b in DZ.pop(y,[]):
        if a not in t:print('DÜZELTME YERİ YOK',y,a)
        t=t.replace(a,b)
    t=re.sub(r'\s*\(\s*[٠-٩\d]+\s*\)','',t);t=re.sub(r'\.(\s?\.){4,}','',t)
    t=re.sub(r'\s*\n\s*(?=[،؛])','',t)  # virgülle başlayan satır öncekinin devamıdır
    t=HM(t)
    if t.startswith('===\n'):t=t[4:]  # metin bölümü boş sayfa: ayraç başta kalır
    mt,_,sr=t.partition('\n===\n') if '\n===' in t else ('','',t)
    C.setdefault(y.split('/')[0],[]).append('\n'.join(['@@'+y]+['%% '+l.strip() for l in mt.split('\n') if l.strip()]+[l.strip() for l in sr.replace('\n*\n','\n').split('\n') if l.strip()]))
for c,L in C.items():open(f'{D}metin-{c}.txt','w',encoding='utf8').write('\n'.join(L)+'\n');print('cilt',c,len(L),'sayfa')
if DZ:print('KULLANILMAYAN DÜZELTME',DZ)
# kitabın kendi sayfaları dipnotta [[feb c/s|ibare]] ile gösterilir: $KAY/feb.txt her kuruluşta yenilenir
L=[]
for f in sorted(glob.glob(D+'metin-[0-9].txt')):
    for l in open(f,encoding='utf8'):
        if l[:2]=='@@':L.append(['',*map(int,l[2:].split('/'))])
        elif l[0]!='%':L[-1][0]+=l
open(K+'/feb.txt','w',encoding='utf8').write('#META#Header#End#\n'+'\n'.join(f'{t}\nPageV{c:02d}P{s:03d}' for t,c,s in L)+'\n')
if os.path.exists(K+'/feb.ara.pkl'):os.remove(K+'/feb.ara.pkl')
