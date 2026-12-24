"""Hadis lafzı arar (depo kökünden): python3 tools/medreseler/kaynak/hadis-ara.py "ibare" ...  Verideki metinde hemzeler sadedir (المومن، الغايط)."""
import json,re,sys,glob,os
def d(t):
    t=re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u0640]','',t);t=re.sub('[أإآٱ]','ا',t).replace('ى','ي').replace('ة','ه');return ' '.join(re.findall('[\u0621-\u064a]+',t))
H={}
for f in glob.glob('data/hadis/ara/*.json'):
    k=os.path.basename(f)[:-5]
    try:H[k]=[(x[0][-1] if isinstance(x[0],list) else x[0],d(x[1])) for x in json.load(open(f))]
    except Exception as e:pass
for q in sys.argv[1:]:
    print('##',q);n=0
    for k in ['bukhari','muslim','abudawud','tirmidhi','nasai','ibnmajah','malik']+[z for z in H if z not in('bukhari','muslim','abudawud','tirmidhi','nasai','ibnmajah','malik')]:
        if k not in H:continue
        m=[(a,t) for a,t in H[k] if ' '+d(q)+' ' in ' '+t+' ']
        if m and n<4:
            n+=1;a,t=m[0];i=t.find(d(q));print('  ',k,a,len(m),'…'+t[max(0,i-60):i+130])
