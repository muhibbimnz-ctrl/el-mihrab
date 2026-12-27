import glob,re,sys
from collections import Counter,defaultdict
C=Counter();W=defaultdict(set)
tr=str.maketrans("âîûāīūÂÎÛĀĪŪ","aiuaiuAIUAIU")
for f in sorted(glob.glob('*.txt')):
    for l in open(f):
        if l.startswith(('N ','p:','or:')):continue
        l=re.sub(r'\[\[.*?\]\]','',l)
        for w in re.findall(r"[A-Za-zÇĞİÖŞÜçğıöşüâîûāīūÂÎÛĀĪŪ‘’\-]+",l):
            w=w.split("’")[0] if len(w.split("’")[0])>2 else w
            w=w.replace('İ','i').replace('I','ı').lower().strip('‘’-') if not w.endswith('‘') else w.replace('İ','i').replace('I','ı').lower().lstrip('‘’')
            if len(w)<3:continue
            C[w]+=1;W[w].add(f[:-4])
G=defaultdict(dict)
for w,c in C.items():G[re.sub("[‘’-]","",w.translate(tr))][w]=c
o=sorted([(sum(d.values()),d) for d in G.values() if len(d)>1],key=lambda x:-x[0]);print(len(o))
for n,d in o:print(' | '.join(f'{w} {c}'+(f"({','.join(sorted(W[w])[:3])})" if c<4 else '') for w,c in sorted(d.items(),key=lambda x:-x[1])))
