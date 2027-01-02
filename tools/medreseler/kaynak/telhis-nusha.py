"""telhis.txt'yi iki nüsha ile karşılaştırır: TMU (Mektebetü'l-Medîne, Karaçi; .bok'tan b.csv) ve sitenin eski metni. Farklar telhis-notlar.txt'ye elle işlenir."""
import csv,re,json,difflib,subprocess,sys
csv.field_size_limit(10**9)
def nz(t):
    t=re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u0640\u06d6-\u06ed]','',t);t=re.sub('[أإآٱ]','ا',t).replace('ى','ي').replace('ة','ه').replace('ؤ','و').replace('ئ','ي').replace('ﷺ','');return re.findall('[\u0621-\u064a]+',t)
R=[r for r in csv.DictReader(open('/root/n/tmu/t_x/b.csv',encoding='utf8')) if r['Part']=='1']
B=[]
for r in R:
    m=r['nass'].split('•---')[0];m=re.sub(r'\[[^\]]*\d*[^\]]*\]','',m)
    B+=[(w,r['page']) for w in nz(m)]
T=[];
for l in open('tools/medreseler/kaynak/telhis.txt',encoding='utf8'):
    if l[0]=='[':
        n=l[1:l.index(']')];T+=[(w,n) for w in nz(l[l.index(']'):])]
n=0
a=[w for w,_ in B];b=[w for w,_ in T]
for o,i,j,r,s in difflib.SequenceMatcher(None,a,b,False).get_opcodes():
    if o!='equal' and ''.join(a[i:j])!=''.join(b[r:s]):
        n+=1;print(f'[{T[min(r,len(T)-1)][1]}] s{B[min(i,len(B)-1)][1]} {" ".join(b[max(0,r-2):r])} | TMU: {" ".join(a[i:j]) or "—"} | bizde: {" ".join(b[r:s]) or "—"}')
print(len(a),len(b),n)
