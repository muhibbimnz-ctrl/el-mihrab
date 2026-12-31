# Şâmile (nur-ham.txt) ile Ebü'l-Hâc (ebu-ham.pkl) kelime kelime: harf sırası dizgide bozuk olduğundan kelime, harfleri sıralanarak karşılaştırılır
import re,pickle,difflib,sys
s=open('nur-ham.txt').read();pg='';A=[]
ms=lambda w:''.join(sorted(re.sub('[ئؤ]','ء',re.sub('[أإآٱ]','ا',w).replace('ى','ي').replace('ة','ه')).replace('ء','')))
dia=re.compile('[\u0610-\u061a\u064b-\u065f\u0670\u0640\u06d6-\u06ed\u200c-\u200f\u202a-\u202e]')
ed=lambda t:re.sub(r'صل[ىي] الله عليه وسلم|عليهم? السلام|رحمه الله( تعال[ىي])?|رض[ىي] الله عنه[ما]*|رحمهم الله|تعال[ىي]','',t)
for m in re.finditer(r'⟦([^⟧]+)⟧|([^⟦]+)',s):
    if m[1]:pg=m[1];continue
    t=ed(dia.sub('',m[2]));A+=[(ms(w),w,pg) for w in re.findall('[\u0621-\u064a]+',t)]
B=[]
for p,L in pickle.load(open('ebu-ham.pkl','rb')):
    G={}
    for y,x,b,z,t,q in L:
        if z<15 or z>17:continue
        k=next((k for k in G if abs(k-b)<7),b);G.setdefault(k,[]).append((x,t,q))
    for k in sorted(G):
        for x,t,q in sorted(G[k]):
            if q:B.append(('آ','⟨آية⟩',p));continue
            t=re.sub(r' ?([\u064b-\u0652]) ?(?=[\u0621-\u064a])',r'\1',t);t=dia.sub('',t)
            t=re.sub('تعاىل|تعالى','',t)
            B+=[(ms(w),w,p) for w in re.findall('[\u0621-\u064a]+',t)]
print(len(A),len(B))
a=[x[0] for x in A];b=[x[0] for x in B]
# parçalı eşleme: hızlı
O=difflib.SequenceMatcher(None,a,b,autojunk=False)
R=[]
for o,i,j,x,y in O.get_opcodes():
    if o=='equal':continue
    P=''.join(sorted(''.join(a[i:j])));Q=''.join(sorted(''.join(b[x:y])))
    if P==Q:continue
    def g(L):   # dizginin düşürdüğü harfler iki tarafta da atılır
        o=''
        for w in L:
            w=re.sub('[أإآٱ]','ا',w).replace('ى','ي').replace('ة','ه')
            o+=''.join(w)
        return ''.join(sorted(re.sub('[رصيبنءئؤهتال]','',o))),len(o)
    p1,n1=g([w[1] for w in A[i:j]]);q1,n2=g([w[1] for w in B[x:y]])
    ay=any(w[0]=='آ' for w in B[x:y])
    if not ay and p1==q1 and abs(n1-n2)<=max(1,n1//12):continue
    R.append((A[min(i,len(A)-1)][2],B[min(x,len(B)-1)][2],' '.join(w[1] for w in A[max(0,i-3):i]),' '.join(w[1] for w in A[i:j]),' '.join(w[1] for w in B[x:y]),' '.join(w[1] for w in A[j:j+2]),i))
pickle.dump((A,B,R,O.get_matching_blocks()),open('fark.pkl','wb'))
print(len(R),'fark; uzun',sum(len(r[3].split())>5 or len(r[4].split())>5 for r in R))
open('fark.txt','w').write('\n'.join(f'{r[0]} | s.{r[1]} | …{r[2]} [{r[3]}] ⇒ [{r[4]}] {r[5]}' for r in R))
