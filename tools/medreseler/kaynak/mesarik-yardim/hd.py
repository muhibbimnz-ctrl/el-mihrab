# python3 hd.py b853 m1253 … | -a "arapça söz" : sitedeki hadisin metni (depo kökünden)
import json,re,sys
nz=lambda t:re.sub('[أإآٱ]','ا',re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u0640]','',t)).replace('ى','ي').replace('ة','ه').replace('ؤ','و').replace('ئ','ي')
TX={k[0]:{(x[0][-1] if isinstance(x[0],list) else x[0]):nz(x[1]) for x in json.load(open(f'data/hadis/ara/{k}.json'))} for k in('bukhari','muslim')}
KB={x['k'][0]:x['b'] for x in json.load(open('data/hadis/kutub.json')) if x['k'] in('bukhari','muslim')}
kt=lambda k,n:next((b[1] for b in KB[k] if b[2]<=n<=b[3]),'?')
a=sys.argv[1:]
while a:
    x=a.pop(0)
    if x=='-a':
        q=nz(a.pop(0));print('>>',q)
        for k in TX:
            r=[n for n,t in TX[k].items() if q in t]
            print(' ',k,len(r),*[f'\n    {n} {kt(k,n)}: …'+TX[k][n][max(0,TX[k][n].find(q)-130):TX[k][n].find(q)+90] for n in r[:5]])
    else:print(x,kt(x[0],int(x[1:])),'|',TX[x[0]].get(int(x[1:]),'yok')[-330:])
