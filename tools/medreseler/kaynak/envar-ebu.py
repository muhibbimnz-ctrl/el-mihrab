"""Ebü'l-Hâc neşrinin (PDF metni, harfleri kısmen bozuk) sayfasını okur: envar-ebu.py 81-87 [aranan…]"""
import pickle,re,sys,os
d=pickle.load(open(os.environ.get('KAY','/home/user/envar-kaynak')+'/ebu-ham.pkl','rb'))
def sayfa(p):
    s=re.sub('ـ+','',''.join(x[4] for x in d[p-21][1]));return re.sub(r'\s+',' ',re.sub('[\u064b-\u0652]','',s))
a,b=(sys.argv[1].split('-')*2)[:2];q=sys.argv[2:]
for p in range(int(a),int(b)+1):
    s=sayfa(p)
    if not q:print(f'[{p}]',s)
    for k in q:
        for m in re.finditer(k,s):print(f'[{p}]',k,'→',s[max(0,m.start()-60):m.end()+160])
