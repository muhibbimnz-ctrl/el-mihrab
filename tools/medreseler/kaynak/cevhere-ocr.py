"""ocr.py <anahtar> <cilt> <s1-s2>: makine okuması, PDF sayfası sayfası · ocr.py ara <anahtar> <regex>"""
import gzip,json,glob,sys,re
def yuk(k,c=1):
    T=sorted(glob.glob(f'/home/user/cevhere-kaynak/{k}/*searchtext.txt.gz'))
    if not T:
        t=open(glob.glob(f'/home/user/cevhere-kaynak/{k}/*_djvu.txt')[0],encoding='utf8').read().split('\f');return t
    f=T[c-1];t=gzip.open(f).read().decode('utf8');ix=json.load(gzip.open(f.replace('searchtext.txt','pageindex.json')));return [t[x[0]:x[1]] for x in ix]
if __name__=='__main__':
    if sys.argv[1]=='ara':
        k=sys.argv[2]
        for c in range(1,1+max(1,len(glob.glob(f'/home/user/cevhere-kaynak/{k}/*searchtext.txt.gz')))):
            for n,t in enumerate(yuk(k,c),1):
                for m in re.finditer(sys.argv[3],t):print(f'[{c}/{n}]',re.sub(r'\s+',' ',t[max(0,m.start()-60):m.end()+100]))
    else:
        a,b=(sys.argv[3].split('-')*2)[:2];S=yuk(sys.argv[1],int(sys.argv[2]))
        for n in range(int(a),int(b)+1):print(f'[[{n}]]',S[n-1])
