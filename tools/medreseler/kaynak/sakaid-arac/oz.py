import re,sys
a,b=int(sys.argv[1]),int(sys.argv[2])
t=re.sub('﴿.*?﴾','﴿﴾',open('/root/n/sk/ham3.txt').read(),flags=re.S)
def k(w):
    M=list(re.finditer('[\u0621-\u064a]([\u064b-\u0652\u0670]*)',w))
    if not M:return w
    o=w[:M[0].start()];n=len(M);e=n-1
    if M[e][0][0] in 'اى' and n>1:e-=1
    if n>3 and M[n-1][0][0] in 'هاكم' and re.search('(ه|ها|هم|هما|ك|كم|نا)$',re.sub('[^\u0621-\u064a]','',w)):
        e={'ه':n-2,'ك':n-2}.get(M[n-1][0][0],n-3)
        if re.search('هما$',re.sub('[^\u0621-\u064a]','',w)):e=n-4
    for i,m in enumerate(M):
        c=m[0][0];h=m[0][1:]
        if i>=e-0 and i in(e,n-1) :o+=c+h.replace('\u0652','')
        else:o+=c+('\u064f' if i==0 and '\u064f' in h else '')
    return o+w[M[-1].end():]
W=t.split();print(len(W));print(' '.join(k(w) for w in W[a:b]))
