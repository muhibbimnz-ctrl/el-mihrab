import re,difflib
def nz(w):
    w=re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u0640]','',w);w=re.sub('[أإآٱ]','ا',w).replace('ى','ي').replace('ة','ه').replace('ؤ','و').replace('ئ','ي');return ''.join(re.findall('[\u0621-\u064a]',w))
K='/home/claude/kay/'
a=open(K+'cemmet.txt',encoding='utf8').read().split('#META#Header#End#')[1]
b=open(K+'att2.txt',encoding='utf8').read().split('#META#Header#End#')[1].replace('\n~~',' ').replace('فارغة','')
def tok(t):
    R=[];pg=None;buf=[]
    for m in re.finditer(r'PageV(\d+)P(\d+)|[\u0621-\u065f\u0670]+',t):
        if m[1]:
            for x in buf:R.append((x,f'{int(m[1])}/{int(m[2])}'))
            buf=[]
        elif nz(m[0]):buf.append(m[0])
    return R+[(x,'son') for x in buf]
A=tok(a);B=tok(b);print(len(A),len(B))
P=[nz(x[0]) for x in A];Q=[nz(x[0]) for x in B]
# sayfa sayfa yerel karşılaştırma için bütün dizi
s=difflib.SequenceMatcher(None,P,Q,autojunk=False);n=0;o=[]
for t,i,j,c,d in s.get_opcodes():
    if t!='equal':
        n+=1;o.append(f"{A[min(i,len(A)-1)][1]} | {' '.join(P[max(0,i-3):i])} [ {' '.join(x[0] for x in A[i:j])} ] => [ {' '.join(x[0] for x in B[c:d])} ] {' '.join(P[j:j+2])}")
open('/home/claude/nusfark.txt','w').write('\n'.join(o));print(n)
