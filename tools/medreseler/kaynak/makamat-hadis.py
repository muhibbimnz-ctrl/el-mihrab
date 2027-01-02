"""Hadis metninde harekesiz arama: makamat-hadis.py 'ibare' [kitap…]"""
import json,re,sys,glob,os
N=lambda t:re.sub('[أإآٱ]','ا',re.sub('[\u064b-\u0652\u0670]','',t)).replace('ى','ي');h=N(sys.argv[1]);B=os.path.dirname(os.path.abspath(__file__))+'/../../../data/hadis/ara/'
for f in sorted(glob.glob(B+'*.json')):
    k=os.path.basename(f)[:-5]
    if sys.argv[2:] and k not in sys.argv[2:]:continue
    c=0
    for x in json.load(open(f,encoding='utf8')):
        t=N(x[1]);i=t.find(h)
        if i>=0 and c<3:c+=1;print(k,x[0],t[max(0,i-60):i+120])
