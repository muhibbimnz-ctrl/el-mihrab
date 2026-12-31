"""Hadis arar: python3 cevhere-hadis.py "ibare" ["ibare2" …]  → sitedeki hadis kitaplarında (data/hadis/ara) geçen ilk yerleri, çevresiyle yazar. İbare harekesiz yazılır."""
import json,re,sys,glob,os
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../data/hadis/ara/')
def n(t):t=re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u0640]','',t);t=re.sub('[أإآٱ]','ا',t).replace('ى','ي').replace('ة','ه').replace('ؤ','و').replace('ئ','ي');return ' '.join(re.findall('[\u0621-\u064a]+',t))
S=['bukhari','muslim','abudawud','tirmidhi','nasai','ibnmajah','malik','ahmed','darimi','darekutni','beyhaki','mustedrek','ibnhuzeyme','ibnebiseybe','taberanikebir']
H={k:[(x[0][-1] if isinstance(x[0],list) else x[0],n(x[1])) for x in json.load(open(D+k+'.json',encoding='utf8'))] for k in S if os.path.exists(D+k+'.json')}
for q in sys.argv[1:]:
    q=n(q);c=0;print('==',q)
    for k in H:
        for a,t in H[k]:
            i=(' '+t+' ').find(' '+q+' ')
            if i>=0:print('  ',k,a,'|',t[max(0,i-60):i+len(q)+110]);c+=1;break
    if not c:print('   YOK')
