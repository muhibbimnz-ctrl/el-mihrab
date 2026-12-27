"""Kaynak okuma: minhactalib-oku.py 'mug 1/114 1/118' 'thf 1/70 1/74 400' 'nih 1/60 1/64 400' …
4. sayı verilirse metnin her ayraçlı sözünden "(…)" sonraki şerh en çok o kadar harf okunur (kesilen yer …); ihtilaf bildiren cümleler (خلافا، المعتمد، الأوجه، وفاقا، ضعيف) yine de alınır.
nih'te hâşiyeler atılır (hâşiye için: nihH). Çıktı ekrana; metin depoya konmaz."""
import re,sys,os
D=os.environ.get('KAY','/home/claude/kay')+'/'
HON=re.compile(r" ?- ?(?:رحمه(?:م|ما)? الله(?: تعالى)?|رضي الله(?: تعالى)? عنه(?:م|ما|ا|ن)?|عليه (?:الصلاة و)?السلام|عز وجل|تعالى|سبحانه وتعالى) ?-|رحمه(?:م|ما)? الله(?: تعالى)?|رضي الله(?: تعالى)? عنه(?:م|ما|ا|ن)?")
def ham(k):
    t=open(D+k+'.txt',encoding='utf8').read().split('#META#Header#End#')[-1]
    return re.sub(r'ms\d+ ?','',re.sub(r'\n~~',' ',t))
def sayfalar(k):
    hs=k=='nihH';q=re.split(r'PageV(\d+)P(\d+)',ham('nih' if hs else k))
    for i in range(0,len(q)-1,3):
        x=q[i]
        if k=='nih':x=re.split(r'### \|+ \[حاشية',x)[0]
        if hs:x=x[len(re.split(r'### \|+ \[حاشية',x)[0]):]
        x=re.sub(r'<[^>]+>','',x);x=re.sub(r'- ?صلى الله عليه وسلم ?-|صلى الله عليه وسلم|- ?صلى الله عليه وآله وسلم ?-','ﷺ',x);x=HON.sub('',x)
        x=re.sub(r'### \|+ ?(?:AUTO)?','§',x);x=re.sub(r'^# ?','',x,flags=re.M);x=re.sub(r'(?: ?\. ?){6,}','',x)
        yield (int(q[i+1]),int(q[i+2])),re.sub(r' *\n\s*','\n',re.sub(r'[ \t]+',' ',x)).strip()
ONEM=re.compile(r'خلافا|المعتمد|معتمد|الأوجه|الاوجه|وفاقا|ضعيف|مردود|كما أفتى|أفتى به|والأقرب|والراجح|الصواب')
def kis(x,n):
    P=re.split(r'(?=\([^()]{2,}\))',x);o=[]
    for p in P:
        if len(p)<=n:o.append(p);continue
        c=p[:n];r=p[n:];S=[s for s in re.split(r'(?<=[.،؛:])\s',r) if ONEM.search(s)];o.append(c+'…'+(' «'+' / '.join(s[:260] for s in S[:4])+'» ' if S else ''))
    return ''.join(o)
if __name__=='__main__':
    for a in sys.argv[1:]:
        k,s,e,*n=a.split();s,e=[tuple(map(int,z.split('/'))) if '/' in z else (1,int(z)) for z in (s,e)];print('=====',k)
        for c,x in sayfalar(k):
            if s<=c<=e and x:print(f'[{c[0]}/{c[1]}]',kis(x,int(n[0])) if n else x)
