import re,json,glob,collections,sys
N=lambda w:re.sub('([\u064b-\u0650\u0652])\u0651','\u0651\\1',w)
def kel(t):
    t=re.sub('[\u0653\u06d6-\u06ed\u200c-\u200f\ufeff]','',t).replace('ٱ','ا').replace('ـ','')
    return [N(w) for w in re.findall('[\u0621-\u0652\u0670]+',t)]
S=lambda w:re.sub('[\u064b-\u0652\u0670]','',w)
def kok(w):  # son harekeyi, zamir öncesi değil
    w=re.sub('\u064e(?=ا)','',w);w=re.sub('\u0650(?=ي([^\u064b-\u0652]|$))','',w);w=re.sub('\u064f(?=و([^\u064b-\u0652]|$))','',w);w=w.replace('\u0670','').replace('\u0652','')
    w=re.sub('^ا[\u064e\u0650\u064f]','ا',w)
    return re.sub('[\u064b-\u0650]$','',re.sub('[\u064b]ا$','ا',w))
L=collections.defaultdict(collections.Counter)
for f in glob.glob('/home/user/el-mihrab/data/medreseler/metin/*.json'):
    if 'sakaid' in f:continue
    try:t=open(f,encoding='utf8').read()
    except:continue
    for w in kel(t):
        if len(re.findall('[\u064b-\u0652]',w))>=len(S(w))//2:L[S(w)][kok(w)]+=1
for s in range(1,115):
    for x in json.load(open(f'/home/user/el-mihrab/data/q/quran-simple/{s}.json'))['a']:
        for w in kel(x['t']):L[S(w)][kok(w)]+=1
t=open('/root/n/sk/ham3.txt').read();t=re.sub('﴿.*?﴾',' ',t,flags=re.S)
W=t.split();O=collections.defaultdict(list);yok=0
for i,w in enumerate(W):
    for k in kel(w):
        s=S(k);r=kok(k)
        if s in L:
            if r not in L[s] and sum(L[s].values())>=2:O[(k,r)].append(i)
        else:yok+=1
print(len(W),len(O),yok)
with open('/root/n/sk/lint.txt','w') as f:
    for (k,r),I in O.items():
        i=I[0];f.write(f"{k} [{len(I)}] ⟵ {' / '.join(x for x,_ in L[S(k)].most_common(3))} · {' '.join(W[max(0,i-3):i+4])}\n")
