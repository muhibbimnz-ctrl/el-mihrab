import re,glob,collections
C=collections.Counter()
W=r'A-Za-zÇĞİÖŞÜçğıöşüâîûÂÎÛāīū'
S=[('rükûya','rükûa'),('rükûyu','rükûu'),('rükûsuna','rükûuna'),('rükûsuna','rükûuna'),('rükûsu','rükûu'),('Haremeyn','Harameyn'),('Gazâlî','Gazzâlî'),('Begavî','Beğavî'),('Abdüsselâm','Abdisselâm'),
('müslüman','Müslüman'),('yahudi','Yahudi'),('hıristiyan','Hıristiyan'),('Kur’ân','Kur’an'),('farz-ı ayın','farz-ı ayn'),('kāmet','kamet'),('el-Üm’','el-Ümm’'),('tevbe','tövbe'),('Tevbe’','Tövbe’'),('Allahım','Allah’ım'),('Safranla','Za‘feranla'),('safran','za‘feran')]
low=['Ramazan','Zilhicce','Zilkade','Şevval','Arefe','Zemzem','Muharrem','Recep','Şaban']
def d(t):
    parts=re.split(r'(\[\[.*?\]\])',t)
    for i,x in enumerate(parts):
        if x.startswith('[['):continue
        for a,b in S:
            n=x.count(a)
            if n:C[a]+=n;x=x.replace(a,b)
        for a in low:
            r=re.compile(r'(?<=[a-zçğıöşüâîûīāū’”),;0-9] )'+a+r'(?!['+W+r'])')
            x,n=r.subn(a.lower().replace('i̇','i'),x);C[a]+=n
        parts[i]=x
    return ''.join(parts)
for f in sorted(glob.glob('minhactalib-unite/[0-9][0-9][0-9].txt')):
    if f.endswith('000.txt'):continue
    o=[]
    for l in open(f).read().split('\n'):
        if l.startswith('p:'):pass
        elif l.startswith('N ') or l.startswith('hd:'):
            x=l.split(' | ')
            k=1 if l.startswith('N ') else 2
            if len(x)>k:x[k]=d(x[k])
            l=' | '.join(x)
        elif l.startswith('or:'):
            x=l.split(' | ')
            if len(x)>2:x[2]=d(x[2])
            l=' | '.join(x)
        else:l=d(l)
        o.append(l)
    open(f,'w').write('\n'.join(o))
print(C)
