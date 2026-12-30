"""Meşârik hadislerinin sitedeki Buhârî/Müslim numarası (depo kökünden): KAY=<kaynak klasörü> python3 tools/medreseler/kaynak/mesarik-numara.py ILK SON [ayrıntı]
Kutu numarasıyla çalışır; data/hadis/ara/bukhari.json ve muslim.json'da lafız örtüşmesi, râvi ve Keşfü'l-Meşârik dipnotundaki kitap adına göre en uygun hadisi seçer.
Çıktı mesarik-numara.txt satırıdır: kutu | b no örtüşme yer | m no örtüşme yer. '?' gözle bakılacak demektir."""
import json,re,sys,os
from collections import defaultdict
from difflib import SequenceMatcher as SM
R=os.environ.get('KAY','/home/user/mesarik-kaynak')+'/js/'
H=json.load(open(R+'H.json'));FN={c:json.load(open(f'{R}c{c}.json'))['fn'] for c in range(1,6)}
def nz(t):
    t=re.sub(r'\[\[\d+\]\]','',t);t=re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u0640]','',t);t=re.sub('[أإآٱ]','ا',t).replace('ى','ي').replace('ة','ه').replace('ؤ','و').replace('ئ','ي')
    return re.findall('[\u0621-\u064a]+',t)
KB={x['k']:x['b'] for x in json.load(open('data/hadis/kutub.json')) if x['k'] in('bukhari','muslim')};D={}
for k in KB:
    L=[];ix=defaultdict(set)
    for x in json.load(open(f'data/hadis/ara/{k}.json')):
        w=nz(x[1]);L.append((x[0][-1] if isinstance(x[0],list) else x[0],w))
        for a,b in zip(w,w[1:]):ix[a,b].add(len(L)-1)
    D[k]=(L,ix)
kit=lambda k,n:next((b[1].split(' (')[0] for b in KB[k] if b[2]<=n<=b[3]),'?')
sd=lambda s:re.sub('[^a-z]','',s.lower().translate(str.maketrans('âîûçğıöşüāīūḳ','aiucgiosuaiuk')))
def bul(q,rv,kb,k,m=6):
    L,ix=D[k];s=defaultdict(float)
    for bg in set(zip(q,q[1:])):
        c=ix.get(bg,())
        for i in c:s[i]+=1/(1+len(c)/200)
    r=[]
    for i in sorted(s,key=lambda i:-s[i])[:40]:
        w=L[i][1];ms=SM(None,q,w,autojunk=False).get_matching_blocks();c=sum(b.size for b in ms)/len(q);j=' '.join(w);ra=bool(rv) and rv in j;kt=kit(k,L[i][0]);ka=bool(kb) and (sd(kb)[:6] in sd(kt) or sd(kt)[:6] in sd(kb))
        r.append((round(c+.12*ra+.15*ka,3),max(b.size for b in ms),L[i][0],round(c,2),'r' if ra else '-','k' if ka else '-',kt))
    r.sort(key=lambda x:(-x[0],-x[1],x[2]));return r[:m]
if __name__=='__main__':
    a,b=map(int,sys.argv[1:3]);AY=len(sys.argv)>3
    for n in range(a,b+1):
        h=H[n-1];q=nz(' '.join(re.findall('«(.*?)»',h[3])) or h[3]);bas=nz(re.split('«|:',re.sub(r'\(ت\..*?\)','',h[3]))[0]);bas=[w for w in bas if w not in('ق','خ','م')]
        i=next((j for j,w in enumerate(bas) if w=='رضي'),len(bas));rv=' '.join(bas[:i][:3]);rv=re.sub('^ابو ','',rv);rv=re.sub('^ابن ','ابن ',rv)
        y=' '.join(FN[h[0]][x] for x in re.findall(r'\[\[(\d+)\]\]',h[3]) if 'Buhârî' in FN[h[0]][x] or 'Müslim' in FN[h[0]][x]);S=[]
        for ad,k in(('Buhârî','bukhari'),('Müslim','muslim')):
            if not({'Buhârî':'قخ','Müslim':'قم'}[ad].find(h[6])>=0 or f'{ad}, ' in y):S.append('-');continue
            m=re.search(ad+r', ([^;]*?), (\d+)',y);yer=f'{m[1]} {m[2]}' if m else '';r=bul(q,rv,m[1] if m else '',k)
            if AY:print('   ',k[0],r)
            c=r[0] if r else None;S.append(f'{c[2]} {c[3]}{"" if c[3]>=.8 and c[4]=="r" and c[5]=="k" else " ?"} {yer}' if c else 'YOK')
        print(n,'|',h[6],rv,'|',' | '.join(S),'|',re.sub(r'(Buhârî|Müslim), [^;]*?, \d+[;.]?','',y).strip()[:120] if AY else '')
