"""Esas metni ünite ünite dizer: python3 tools/medreseler/kaynak/hikem-metin.py
hikem-esas.txt (numara|harekeli metin; M = mektuplar, N = münâcât) + hikem-baslik.txt (ünite|Arapça başlık|Türkçe başlık|metin numaraları) → hikem.txt. Metin yalnız hikem-esas.txt'de düzeltilir."""
import os
B=os.path.dirname(os.path.abspath(__file__))+'/'
T=dict(l.rstrip('\n').split('|',1) for l in open(B+'hikem-esas.txt',encoding='utf8') if l.strip() and l[0]!='#')
AR=str.maketrans('0123456789','٠١٢٣٤٥٦٧٨٩');KUL=[];C=[]
for l in open(B+'hikem-baslik.txt',encoding='utf8'):
    n,a,t,*m=l.rstrip('\n').split('|');m=m[0].split() if m else [n];C.append(f'# {n}. {t}')
    for x in m:
        KUL.append(x);no='('+x.translate(AR)+') ' if x.isdigit() else '('+x[1:].rstrip('ab').translate(AR)+') ' if x[0]=='N' and x[-1]!='b' else ''
        C.append(no+T[x])
assert KUL==list(T),set(T)^set(KUL)
open(B+'hikem.txt','w',encoding='utf8').write('\n'.join(C)+'\n');print(len(C)-len(KUL),'ünite',len(KUL),'parça')
