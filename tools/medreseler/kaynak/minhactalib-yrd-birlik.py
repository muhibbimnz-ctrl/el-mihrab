import re,glob
W="A-Za-zÇĞİÖŞÜçğıöşüâîûÂÎÛāīū"
R=[ # (kök regex, yeni)
(r'mescidd(?=[ei])','mescitt'),(r'mescidl','mescitl'),(r'mescid(?![\w‘-])','mescit'),
(r'mukîm','mukim'),(r'rek‘at','rekât'),(r'nâfile','nafile'),(r'helal','helâl'),(r'kerâhet','kerahet'),
(r'teşrik','teşrîk'),(r'şâban','şaban'),(r'ashâb','ashab'),(r'abbâs','abbas'),(r'zevâl','zeval'),
(r'itikâf','i‘tikâf'),(r'terâvih','teravih'),(r'zaferan','za‘feran'),(r'taharet','tahâret'),
(r'necaset','necâset'),(r'taziye','tâziye'),(r'cariye','câriye'),(r'buluğ','bulûğ'),(r'râvî','râvi'),
(r'şehâdet','şehadet'),(r'ilah(?![\w])','ilâh'),(r'yabanî','yabani'),(r'ihtilâm','ihtilam'),(r'ihyâ','ihya'),
(r'ishâk','ishak'),(r'ibrahim','ibrâhim'),(r'beyhaki','beyhakī'),(r'bulkînî','bulkīnî'),(r'tahkik','tahkīk'),
(r'fitre','fıtre'),(r'dahil','dâhil'),(r'meşru','meşrû'),(r'caiz','câiz'),(r'sahîh(?![\w-])','sahih'),
(r'zahirine','zâhirine'),(r'velî(?=[\w])','veli'),(r'tarîk','tarik'),(r'hilâl(?!l)','hilal'),(r'hacet','hâcet'),
(r'mana(?=(sı|yı|da|\b))','mânâ'),(r'mâna(?=[a-zı])','mânâ'),(r'eda(?=(\b|yı|sı|ya))','edâ'),
(r'kaza(?=(\b|sı|yı|ya|da|nın|dır|dan))','kazâ'),(r'nadir','nâdir'),(r'cumhur','cumhûr'),(r'harâm(?=î)','harâm'),
(r'müstehab(?!\w)','müstehap'),(r'bâbı','babı'),(r'aksa(?!\w)','aksâ'),(r'akik(?!\w)','akīk'),(r'vakkas','vakkās'),
]
def ayni(m,y):
    s=m.group(0)
    if s[:1].isupper():
        return {'i':'İ','ı':'I'}.get(y[0],y[0].upper())+y[1:]
    return y
import collections
C=collections.Counter()
RR=[(re.compile(r'(?<!['+W+r'])'+a.replace(a[0],'['+a[0]+{'i':'İ','ı':'I'}.get(a[0],a[0].upper())+']',1)),b,a) for a,b in R]
def d(t):
    for r,b,a in RR:
        def f(m):
            C[(m.group(0),b)]+=1;return ayni(m,b)
        t=r.sub(f,t)
    return t
for f in sorted(glob.glob('minhactalib-unite/[0-9][0-9][0-9].txt')):
    L=open(f).read().split('\n');o=[]
    for l in L:
        if l.startswith('p:'):o.append(l);continue
        if l.startswith('N '):
            x=l.split(' | ')
            if len(x)>1:x[1]=d(x[1])
            o.append(' | '.join(x));continue
        P=re.split(r'(\[\[.*?\]\])',l)
        o.append(''.join(s if s.startswith('[[') else d(s) for s in P))
    y='\n'.join(o)
    if y!='\n'.join(L):open(f,'w').write(y)
for k,v in C.most_common():
  if k[0].lower()!=k[1]:print(v,k)
