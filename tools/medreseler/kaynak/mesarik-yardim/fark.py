# fark.py ILK SON: kutunun Arapçası ile Meşârik baskısının OCR metni; baskıdaki fazlalık (devam, sebep sözü) ve belirgin farklar
import json,re,sys
from difflib import SequenceMatcher as SM
R='/home/user/mesarik-kaynak/'
H=json.load(open(R+'js/H.json'));m=json.load(open(R+'ia/mes.json'));bs={}
for l in open('/home/user/el-mihrab/tools/medreseler/kaynak/mesarik-baski.txt'):
    q=l.split(' | ')
    if q[0].isdigit():bs[int(q[0])]=q[2].strip()
MT={};cur=None
for l in open('/home/user/el-mihrab/tools/medreseler/kaynak/mesarik.txt'):
    if l[0]=='@':cur=int(l[1:].split('|')[1].strip().rstrip('+'));MT.setdefault(cur,'')
    elif l[:2]=='A ':MT[cur]+=l[2:]
nz=lambda t:re.findall('[\u0621-\u064a]+',re.sub('[أإآٱ]','ا',re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u0640]','',t)).replace('ى','ي').replace('ة','ه').replace('ؤ','و').replace('ئ','ي'))
ben=lambda a,b:a==b or len(a)>2 and len(b)>2 and SM(None,a,b).ratio()>.66
def govde(p):   # sayfanın dipnotsuz kısmı
    L=m[p].split('\n');out=[]
    for l in L:
        if re.match(r'^[\W_]*[()\[]?[)(]?[\d٠-٩؟]{1,2}[)(]',l) or re.match(r'^\(؟\)|^\)[١-٩\d؟]\(|^[()][\d٠-٩]*[()]?\s*(قلت|في \()',l):break
        out.append(l)
    return ' '.join(out)
def hz(w,q):
    s=SM(None,w,q,autojunk=False);return s
def bas(n):
    p=bs[n]
    if p=='-':return None
    p=int(p);t=govde(p)+' '+(govde(p+1) if p+1<len(m) else '');raw=re.split(r'(?=\((?:ق|خ|م|3ق|ف)\))',t);q=nz(re.sub(r'.*?:','',MT[n],count=1))
    best=(0,'')
    for x in raw:
        w=nz(x);c=len(set(q)&set(w))/max(1,len(set(q)))
        if c>best[0]:best=(c,x)
    return best
if __name__=='__main__':
    for n in range(int(sys.argv[1]),int(sys.argv[2])+1):
        b=bas(n)
        if not b or b[0]<.35:print(n,'BASKI?',bs[n],(b or ('',''))[1][:160]);continue
        x=re.sub(r'\[[خم][^\]]*\]?|&quot;|\d{2,}','',b[1]);a=nz(re.sub(r'.*?:','',MT[n],count=1));w=nz(re.sub(r'^.*?:','',x,count=1));kul=[False]*len(a);son=[]
        i=0;yok=[]
        for y in w:
            k=next((j for j in range(len(a)) if not kul[j] and abs(j-i)<14 and ben(a[j],y)),None)
            if k is None:yok.append(y);son.append('*'+y)
            else:kul[k]=True;i=k;son.append(y)
        ek=[a[j] for j in range(len(a)) if not kul[j]]
        if len(yok)>1 or ek:print(n,'· kutuda fazla:',' '.join(ek) or '-','· BASKI:',' '.join(son)[:700])
