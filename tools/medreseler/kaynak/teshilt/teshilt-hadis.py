"""Sitenin hadis metinlerinde arama (numaralı): teshilt-hadis.py "bukhari|ibare.*ibare|adet" …   kitap * ise altı kitap, Ahmed, Muvatta ve Hâkim"""
import json,sys,re,os
def nz(t):t=re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u0640]','',t);t=re.sub('[أإآٱ]','ا',t).replace('ى','ي').replace('ة','ه').replace('ئ','ي').replace('ؤ','و').replace('ء','');return ' '.join(re.findall('[\u0621-\u064a]+',t))
V={}
def yuk(k):
    if k not in V:V[k]={str(x[0][-1] if isinstance(x[0],list) else x[0]):nz(x[1]) for x in json.load(open(f'data/hadis/ara/{k}.json',encoding='utf8')) if len(x)>1 and isinstance(x[1],str)}
    return V[k]
if __name__=='__main__':
    for q in sys.argv[1:]:
        k,r,n=(q.split('|')+['3'])[:3];r=nz(r.replace('.*',' ءءء ')) if 0 else '.*'.join(nz(p) for p in r.split('.*'))
        for b in 'bukhari muslim abudawud tirmidhi nasai ibnmajah malik ahmed mustedrek'.split() if k=='*' else [k]:
            i=0
            for no,t in yuk(b).items():
                m=re.search(r,t)
                if m:
                    print(b,no,t[max(0,m.start()-60):m.end()+110]);i+=1
                    if i>=int(n):break
