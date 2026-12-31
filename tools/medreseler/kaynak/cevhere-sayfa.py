"""Ünite dosyasındaki [[emt ?|…|ibare]] dipnotlarının sayfasını kaynaktan bulup yazar; bulunamayanı söyler: python3 cevhere-sayfa.py <kitap> <ünite>"""
import re,sys,importlib.util,os
D=os.path.dirname(os.path.abspath(__file__));s=importlib.util.spec_from_file_location('a',D+'/cevhere-ara.py');A=importlib.util.module_from_spec(s);s.loader.exec_module(A)
kat=lambda x:' '.join(w for w in x.replace('ؤ','و').replace('ئ','ي').split() if len(w)>1)
f=f'{D}/{sys.argv[1]}-unite/{int(sys.argv[2]):02d}.txt';t=open(f,encoding='utf8').read();TEK={'emt','em2','em56','ithm','hid','mel','sen','uch','til','tuh13','tuh63','mug','ezk','gaz'}
def ara(m):
    k,p,not_,an=m.groups();a=kat(A.nz(an));B={x:kat(y) for x,y in A.yukle(k).items()};L=[x for x in B if a in B[x]]
    if p!='?':
        c=tuple(map(int,p.split('/'))) if '/' in p else None
        if [x for x in L if (x==c if c else x[1]==int(p))]:return m[0]
        w=a.split();b=B.get(c or next((x for x in B if x[1]==int(p)),None),'')
        print('YOK',k,p,'|',a,'| sayfalar',L[:5],'| yakın:',*[b[max(0,b.find(q)-50):b.find(q)+90] for q in w if len(q)>4 and q in b][:3],sep='\n   ');return m[0]
    if len(L)!=1:
        w=a.split();y=[(x,B[x][max(0,B[x].find(' '.join(w[i:i+2]))-40):][:130]) for i in range(len(w)-1) for x in B if ' '.join(w[i:i+2]) in B[x]][:4]
        print('BELİRSİZ' if L else 'BULUNAMADI',k,'|',a,'|',L[:8],y if not L else '')
        if not L:return m[0]
    c=L[0];return f'[[{k} {c[1] if k in TEK else "%d/%d"%c}|{not_}|{an}]]'
t=re.sub(r'\[\[(\w+) (\?|[\d/]+)\|([^|\]]*)\|([^|\]]*)\]\]',ara,t);open(f,'w',encoding='utf8').write(t)
