# Öncüllü şıkları kanonik sıraya koyar, sıralama sorularının şıklarını karıştırır (dengele'den önce)
import json,sys,re,random
K=['Yalnız I','Yalnız II','Yalnız III','Yalnız IV','I ve II','I ve III','I ve IV','II ve III','II ve IV','III ve IV','I, II ve III','I, II ve IV','I, III ve IV','II, III ve IV','I, II, III ve IV']
for f in sys.argv[1:]:
    d=json.load(open(f));r=random.Random(d['id']+'s')
    for q in d['sorular']:
        c=q['c'];RM=['I','II','III','IV','V']
        if sorted(c,key=lambda x:RM.index(x) if x in RM else 9)==RM:
            o=sorted(range(5),key=lambda i:RM.index(c[i]))
        elif all(re.match(r'^(Yalnız|I|II|III|IV)\b',x) for x in c) and all(x in K for x in c):
            o=sorted(range(5),key=lambda i:K.index(c[i]))
        elif re.search(r'sıralan|sırasıyla',q['s']):
            o=list(range(5));r.shuffle(o)
        else: continue
        dd=q['d'];q['c']=[c[i] for i in o];q['ac']=[q['ac'][i] for i in o];q['d']=o.index(dd)
    json.dump(d,open(f,'w',newline='\n'),ensure_ascii=False,indent=1)
    import collections;print(f.split('/')[-1],collections.Counter('ABCDE'[q['d']] for q in d['sorular']))
