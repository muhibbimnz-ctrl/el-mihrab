import json,re,collections
B=json.load(open('data/medreseler/serh/bulug.json'));RA=str.maketrans('٠١٢٣٤٥٦٧٨٩','0123456789');C=[]
for b in B:
    sh=0
    for o in b['o']:
        if 'sh' in o:sh=1;continue
        if sh:print('metin şerhten sonra',b['t'])
        P=[x.split(' - ')[0].translate(RA) for x in o['p'] if re.match('[٠-٩]',x)];C+=P
        if P:
            m=re.match(r'\*\*(\d+)',o['t'])
            if not m or m[1]!=P[0].rstrip('بج'):print('numara',P,o['t'][:40])
    if b['s'] and any(len(set(q[1:5]))<4 for q in b['s']):print('şık',b['t'])
M=[l.split('|')[0] for l in open('tools/medreseler/kaynak/bulug.txt') if re.match(r'\d+[bc]?\|',l)];C=[c.replace('ب','b').replace('ج','c') for c in C]
last=max(int(re.match(r'\d+',c)[0]) for c in C)
print('ünite',len(B),'son',last,'eksik',[m for m in M if int(re.match(r'\d+',m)[0])<=last and m not in C],'çift',[c for c,n in collections.Counter(C).items() if n>1])
