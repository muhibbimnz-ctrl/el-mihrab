"""katr alıştırmaları (serh/katr-et-N.json): i‘râb denetiminde bulunan yanlışları düzeltir; âyet ve hadis ibarelerini yerel nüshayla karşılaştırır.
CIKTI=<klasör>/data/medreseler ile deneme çıktısı; tekrar çalıştırılabilir."""
import json,re,os,unicodedata
CK=os.environ.get('CIKTI','data/medreseler');E='data/medreseler/serh/katr-et-%d.json'
SURE=re.findall(r"'([^']*)'",re.search(r'const SURE=\[(.*?)\]',open('medreseler.js',encoding='utf8').read())[1])
D=[(4,'إِنِّ','feth üzere','mukadder feth üzere'),(12,'لِسَانُ','kâne’nin ismi','kâne bâbının ismi'),(12,'رَطْبًا','kâne’nin haberi','kâne bâbının haberi'),(15,'كُمُ','damm üzere','sükûn üzere'),(28,'كَ','inne’nin ismi','inne bâbının ismi'),(28,'غَرِيبٌ','inne’nin haberi','inne bâbının haberi')]
AC=[(5,'«إِنَّمَا»: kâffe (ameli durduran) mâ','«إِنَّمَا»: «إِنَّ» ve onun amelini durduran (kâffe) «مَا»'),(12,'«تُمْ»: kâne’nin ismi','«تُمْ»: kâne bâbının ismi'),(12,'«إِخْوَانًا»: kâne’nin haberi','«إِخْوَانًا»: kâne bâbının haberi'),(18,'mahallen mecrûr (damm üzere) · «الصِّيَامُ»','mahallen mecrûr (sükûn üzere; damme geçiş içindir) · «الصِّيَامُ»'),(20,'mebnî (kesr üzere) · «ي»','mebnî (mukadder feth üzere) · «ي»')]
nz=lambda t:re.sub('[^ء-ي]','',re.sub('[أإآٱ]','ا',re.sub('[\u06d6-\u06ed]','',unicodedata.normalize('NFC',t))).replace('ى','ي').replace('ة','ه').replace('ؤ','و').replace('ئ','ي'))
HK={'Buhârî':'buhari','Müslim':'muslim','Tirmizî':'tirmizi','İbn Mâce':'ibnmace','Ebû Dâvûd':'ebudavud','Müsned-i Ahmed':'ahmed','Nesâî':'nesai'};HA=os.listdir('data/hadis/ara');HV={};say=[0,0,0]
def bak(u,s):
    for m in re.finditer(r'«﴿?([^«»﴿﴾]*)﴾?»\s*(?:\(([^()]*?) (\d+)(?:/(\d+))?\))',s):
        if m[4]:
            t={x['n']:x['t'] for x in json.load(open(f'data/q/quran-simple/{m[3]}.json',encoding='utf8'))['a']}[int(m[4])];say[0]+=1
            if nz(m[1]) not in nz(t):print('ÂYET',u,m[0])
        else:
            k=next((a[:-5] for a in HA if a[:-5]==HK.get(m[2]) or a[:-5].startswith({'Buhârî':'bukh','Tirmizî':'tirm','İbn Mâce':'ibnmaj','Ebû Dâvûd':'abud','Müsned-i Ahmed':'ahm','Nesâî':'nas'}.get(m[2],'~'))),None)
            if not k:print('HADİS KİTABI YOK',u,m[0]);continue
            if k not in HV:HV[k]=json.load(open(f'data/hadis/ara/{k}.json',encoding='utf8'))
            x=[y for y in HV[k] if str(y[0][-1] if isinstance(y[0],list) else y[0])==m[3]];say[1]+=1
            if not x or nz(m[1]) not in nz(x[0][1]):print('HADİS',u,m[0],'|',x[0][1][:160] if x else None)
bul=set();abul=set();os.makedirs(CK+'/serh',exist_ok=True)
for i in range(4):
    d=json.load(open(E%i,encoding='utf8'))
    for n,u in enumerate(d,i*10+1):
        for x in u:
            if not x:continue
            for a in('yon','baslik'):bak(n,x.get(a,''))
            for m in x.get('maddeler',[]):
                if 's' in m:bak(n,m['s']);m['s']=m['s'].replace('En’âm','En‘âm')
                if x['tip']=='acik':
                    for j,(a,b,c) in enumerate(AC):
                        if a==n and (b in m['c'] or c in m['c']):m['c']=m['c'].replace(b,c);abul.add(j)
                if x['tip']!='tahlil':continue
                if m['k']=='لنَّاسِ':m['k']='النَّاسِ'
                for j,(a,k,b,c) in enumerate(D):
                    if a!=n or m['k']!=k:continue
                    for w in m['alan']:
                        if w[1][w[2]] in(b,c):
                            if c in w[1] and w[1].index(c)!=w[2]:w[1][w[1].index(c)]=b
                            w[1][w[2]]=c;bul.add(j)
                    if c not in m['a']:m['a']=m['a'].replace(b,c)
                for w in m['alan']:
                    if len(set(w[1]))<len(w[1]):print('AYNI SEÇENEK',n,m['k'],w)
                    if w[1][w[2]] not in m['a']:print('CEVAP TUTMUYOR',n,m['k'],w,m['a'])
    y=json.dumps(d,ensure_ascii=False,separators=(',',':'))
    for b,c in [('Açık isme muzâf','Zâhir isme muzâf'),('Kırık çoğulla','Cem‘-i teksîrle'),('Atıf fâ’sı','Atıf fâsı')]:y=y.replace(b,c)
    open(f'{CK}/serh/katr-et-{i}.json','w',encoding='utf8').write(y)
print('âyet',say[0],'hadis',say[1],'düzeltme',len(bul),'/',len(D),len(abul),'/',len(AC))
