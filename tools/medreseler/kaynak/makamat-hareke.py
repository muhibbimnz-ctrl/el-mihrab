# hareke düzeltmesi: python3 makamat-hareke.py MAKAME < satırlar  "34 kelime kelime" | "132 eski>yeni" (harf düzeltmesi; duzelt'e yazılır) | "138-142 SİL"
import re,sys
B=__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/';n=int(sys.argv[1])
H='\u064b-\u0652\u0670';LT='\u0621-\u063a\u0641-\u064a\u0671'
hm=lambda c:'ا' if c in 'أإآٱا' else c
ba=lambda w:''.join(hm(c) for c in w if re.match(f'[{LT}]',c))
L=open(B+'makamat-metin.txt',encoding='utf8').read().split('\n');HL=open(B+'makamat-ham.txt',encoding='utf8').read().split('\n')
ix={l.split(']')[0][1:]:i for i,l in enumerate(L) if l};hx={l.split('|')[0][1:]:i for i,l in enumerate(HL) if l};dz=[];ok=0;sil=[]
for l in sys.stdin.read().split('\n'):
    if not l.strip():continue
    a,*ws=l.split()
    if ws==['SİL']:
        x,y=map(int,(a+'-'+a).split('-')[:2])
        for j in range(x,y+1):
            k=f'{n}.{j}';dz.append(f"{HL[hx[k]].split('|')[1]}|{HL[hx[k]].split('] ',1)[1]}||mükerrer dizilmiş; çıkarıldı");sil.append((ix[k],hx[k]))
        continue
    k=f'{n}.{a}'
    if k not in ix:print('YOK',k);continue
    if ws[0][0]=='=':   # '35 =satırın tamamı' (mısra sınırı, noktalama)
        y=l.split('=',1)[1].strip()
        zor=y[0]=='=';y=y.lstrip('= ')
        if zor:h=HL[hx[k]];dz.append(f"{h.split('|')[1]}|{h.split('] ',1)[1]}|{y}|Şerîşî");HL[hx[k]]=h.split('] ',1)[0]+'] '+y.strip('{}')   # '35 ==satır': harf de değişir
        elif ba(y)!=ba(L[ix[k]].split('] ',1)[1]):print('HARF AYRI',k);continue
        L[ix[k]]=f'[{k}] {y}';ok+=1;continue
    for w in ws:
        t=L[ix[k]]
        if '>' in w:
            e,y=w.split('>');e=ba(e.replace('_',''));pat=e
        else:y=w;pat=ba(w)
        y,_,s=y.partition('#');s=int(s or 1)
        M=[m for m in re.finditer(f'[{LT}{H}]+',t) if ba(m[0])==pat]
        if len(M)<s:print('BULUNAMADI',k,w);continue
        m=M[s-1];L[ix[k]]=t[:m.start()]+y.replace('_',' ')+t[m.end():];ok+=1
        if '>' in w and ba(y.replace('_',''))!=pat:
            h=HL[hx[k]];M=[m for m in re.finditer(f'[{LT}{H}]+',h) if ba(m[0])==pat];m=M[s-1]
            HL[hx[k]]=h[:m.start()]+y.replace('_',' ')+h[m.end():];dz.append(f"{h.split('|')[1]}|{m[0]}|{y.replace('_',' ')}|Şerîşî")
for i,_ in sil:L[i]=None
for _,i in sil:HL[i]=None
open(B+'makamat-metin.txt','w',encoding='utf8').write('\n'.join(l for l in L if l is not None));open(B+'makamat-ham.txt','w',encoding='utf8').write('\n'.join(l for l in HL if l is not None))
if dz:open(B+'makamat-duzelt.txt','a',encoding='utf8').write('\n'.join(dz)+'\n')
print('düzeldi',ok,'harf',len(dz))
