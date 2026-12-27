# paragraf kayması: Arapça/Türkçe uzunluk oranı bozuk paragraflar (kay.py [ilk son])
import json,re,sys
D='/home/user/el-mihrab/data/medreseler/serh/fethbab/'
a,b=(int(x) for x in (sys.argv[1:]+[0,999])[:2])
import os
for i in range(a,b+1):
    if not os.path.exists(D+f'{i}.json'):continue
    for k,o in enumerate(json.load(open(D+f'{i}.json'))['o']):
        for j,(c,t) in enumerate(zip(o['c'],o['t'])):
            x=' '.join(y[1] for y in c);A=max(1,len(re.sub('[\u064b-\u0652\u0670]','',x)));r=len(t)/A
            if (A>60 and not .72<r<2.1) or (A<=60 and not .5<r<3.2):print(i,k,j,A,round(r,2),x[:45],'|',t[:45])
