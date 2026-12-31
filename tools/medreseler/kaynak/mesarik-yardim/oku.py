# python3 oku.py ILK SON [azami] : kutu + şerhi + dipnotları
import json,re,sys
a,b=int(sys.argv[1]),int(sys.argv[2]);mx=int(sys.argv[3]) if len(sys.argv)>3 else 10**9
n=0
for c in range(1,6):
    d=json.load(open(f'/home/user/mesarik-kaynak/js/c{c}.json'));FN=d['fn'];ac=0;w=0
    for x in d['r']:
        if x[1]=='Fihristler':break
        if x[0]=='TBL' and x[1][0][0]=='HadisArapca':
            n+=1;w=0
            if a<=n<=b:print(f'\n#### {n} [cilt {c}]',' '.join('[%s: %s]'%(k,FN[k]) for k in re.findall(r'\[\[(\d+)\]\]',x[1][0][1])))
            continue
        if a<=n<=b and x[0]!='TBL':
            t=x[1];w+=len(t.split())
            if w<=mx:print('·',re.sub(r'\[\[(\d+)\]\]',lambda m:'{%s}'%FN[m[1]] if len(FN[m[1]])<90 else '{…}',t))
        elif a<=n<=b:print('  |',x[1])
