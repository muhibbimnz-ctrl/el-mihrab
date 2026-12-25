"""Kırk Hadis için yazılmış okuyucu: erbain-oku.py KEY 24-30,44 → o sayfaların harekesiz metni (dak, cam …)"""
import sys,re,importlib.util
s=importlib.util.spec_from_file_location('o','tools/medreseler/kaynak/bulug-oku.py');O=importlib.util.module_from_spec(s);s.loader.exec_module(O)
S={}
for v,p,x in O.yukle(sys.argv[1]):S[p]=S.get(p,'')+' '+O.temiz(x)
H=re.compile('[\u064b-\u0652\u0640]')
for a in sys.argv[2].split(','):
    a,_,b=a.partition('-')
    for p in range(int(a),int(b or a)+1):
        if p in S:print(f'[{p}]',re.sub(r'\s+',' ',H.sub('',S[p])).strip()[:int(sys.argv[3]) if len(sys.argv)>3 else 1500])
