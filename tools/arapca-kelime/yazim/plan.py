import sys,re,json,glob
sys.path.insert(0,'/home/user/el-mihrab/tools/arapca-kelime')
from okunus import ciplak
w={}
for f in glob.glob('/home/user/el-mihrab/data/arapca-kelime/*-*.json'):
    d=json.load(open(f))
    for k in d['kelimeler']: w[ciplak(k['k'])]=d['id']
for l in open(sys.argv[1]):
    if ':' not in l: continue
    u,r=l.strip().split(':',1)
    ks=[x.strip() for x in r.split('،') if x.strip()];bad=[]
    for k in ks:
        c=ciplak(k)
        if c in w: bad.append(k+'('+w[c]+')')
        else: w[c]=u
    print(u,len(ks),'çakışan:',' '.join(bad))
