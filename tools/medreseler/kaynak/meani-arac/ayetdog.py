import unicodedata,re,json,glob,sys
def nz(w):
    w=re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u0640\u06d6-\u06ed\ufeff]','',w);return re.sub('[أإآٱ]','ا',w).replace('ى','ي')
Q={}
for s in range(1,115):
    for y in json.load(open(f'/home/user/el-mihrab/data/q/quran-simple/{s}.json',encoding='utf8'))['a']:Q[(s,y['n'] if 'n' in y else y.get('a'))]=y['t']
T=' '.join(' '.join(nz(w) for w in t.split() if nz(w)) for t in Q.values())
F=' '.join(t for t in Q.values());
def H(x):
    x=unicodedata.normalize('NFC',re.sub('[\u06d6-\u06ed\ufeff\u0670\u0652،؛…]','',x)).replace('ٱ','ا').replace('آ','آ')
    x=re.sub('ا[\u064e\u0650\u064f](?=.)','ا',x);x=re.sub(r'\bال(?=[^\u064b-\u0651])','ال',x);x=re.sub('ل\u0651',lambda m:'ل',x)
    x=re.sub('\u0651','',x);x=re.sub('[\u064b-\u0650](?=\\s|$)','',x)
    return re.sub(r'\s+',' ',x).strip()
F=H(F)
AD=['Fâtiha','Bakara','Âl-i İmrân','Nisâ','Mâide','En‘âm','A‘râf','Enfâl','Tevbe','Yûnus','Hûd','Yûsuf','Ra‘d','İbrâhîm','Hicr','Nahl','İsrâ','Kehf','Meryem','Tâhâ','Enbiyâ','Hac','Mü’minûn','Nûr','Furkān','Şuarâ','Neml','Kasas','Ankebût','Rûm','Lokmân','Secde','Ahzâb','Sebe’','Fâtır','Yâsîn','Sâffât','Sâd','Zümer','Mü’min','Fussılet','Şûrâ','Zuhruf','Duhân','Câsiye','Ahkāf','Muhammed','Fetih','Hucurât','Kāf','Zâriyât','Tûr','Necm','Kamer','Rahmân','Vâkıa','Hadîd','Mücâdele','Haşr','Mümtehine','Saff','Cum‘a','Münâfikūn','Tegābün','Talâk','Tahrîm','Mülk','Kalem','Hâkka','Meâric','Nûh','Cin','Müzzemmil','Müddessir','Kıyâme','İnsân','Mürselât','Nebe’','Nâziât','Abese','Tekvîr','İnfitâr','Mutaffifîn','İnşikāk','Burûc','Târık','A‘lâ','Gâşiye','Fecr','Beled','Şems','Leyl','Duhâ','İnşirâh','Tîn','Alak','Kadir','Beyyine','Zilzâl','Âdiyât','Kāria','Tekâsür','Asr','Hümeze','Fîl','Kureyş','Mâûn','Kevser','Kâfirûn','Nasr','Tebbet','İhlâs','Felak','Nâs']
import unicodedata
k=lambda s:re.sub('[^a-z]','',''.join(c for c in unicodedata.normalize('NFD',s.replace('ı','i')) if not unicodedata.combining(c)).lower())
SU={k(a):i+1 for i,a in enumerate(AD)}
b=int(sys.argv[1]) if len(sys.argv)>1 else 0
tan=0;say=0
for f in sorted(glob.glob('/home/user/el-mihrab/tools/medreseler/kaynak/meani-unite/*.txt')):
    n=int(re.findall(r'(\d+)\.txt',f)[0])
    if n<b:continue
    t=open(f,encoding='utf8').read()
    for m in re.finditer(r'﴿([^﴾]*)﴾(?:\s*\(([^()\d]+?)\s+(\d+)(?:[-–](\d+))?\))?',t):
        x=' '.join(nz(w) for w in re.findall('[\u0621-\u065f\u0670]+',m[1]) if nz(w));say+=1
        if x not in T:print(n,'YOK',m[1][:80]);continue
        h=H(m[1]) if b else ''
        if 0:h=re.sub(r'\s+',' ',re.sub('[\u06d6-\u06ed\u0670،؛]','',m[1])).strip()
        if b and h not in F:print(n,'hareke?',h[:70])
        if m[2]:
            s=SU.get(k(m[2]));tan+=1
            if not s:print(n,'SÛRE?',m[2]);continue
            r=range(int(m[3]),int(m[4] or m[3])+1);u=' '.join(' '.join(nz(w) for w in Q.get((s,i),'').split() if nz(w)) for i in list(r)+[r[-1]+1])
            if x not in u:print(n,'YER YANLIŞ',m[2],m[3],m[1][:60])
print(say,'âyet',tan,'yerli')
