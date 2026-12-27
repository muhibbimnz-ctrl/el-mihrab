import json,re,sys
def nz(t):
    t=re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u0640]','',t);t=re.sub('[أإآٱ]','ا',t).replace('ى','ي').replace('ة','ه');return ' '.join(re.findall('[\u0621-\u064a]+',t))
C={}
for a in sys.argv[1:]:
    k,q=a.split('|');q=nz(q);n=0
    for K in k.split(','):
        if K not in C:C[K]=[(str(x[0] if not isinstance(x[0],list) else x[0][-1]),nz(x[1])) for x in json.load(open(f'/home/claude/el-mihrab/data/hadis/ara/{K}.json',encoding='utf8'))]
        n=0
        for i,z in C[K]:
            m=re.search(q,z)
            if m and n<3:n+=1;print(K,i,'|',z[max(0,m.start()-150):m.end()+150])
