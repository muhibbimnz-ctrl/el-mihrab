# hızlı çoklu arama: argümanlar ibare
import json,sys,re,os
D='data/hadis/ara/'   # depo kökünden çalıştırılır
K=['bukhari','muslim','abudawud','tirmidhi','nasai','ibnmajah','ahmed','malik']
n=lambda t:re.sub('[أإآٱ]','ا',t).replace('ى','ي').replace('ة','ه').replace('ؤ','و')
B={}
for k in K:
    try:B[k]=[(x[0],n(x[1])) for x in json.load(open(D+k+'.json',encoding='utf8'))]
    except Exception as e:print(k,e)
for q in sys.argv[1:]:
    q=n(q);print('##',q)
    for k in K:
        h=[(a,t) for a,t in B.get(k,[]) if q in t]
        if h:
            a,t=h[0];i=t.index(q);print('  ',k,a,len(h),t[max(0,i-90):i+len(q)+110])
