"""Safvet Dirâsesi Türkçe tefsirini derler (depo kökünden): python3 tools/medreseler/kaynak/safvet/kur.py
unite/SSS*.txt → data/safvet-tr/<sûre>.json ve data/safvet-tr/liste.json (yalnız YAYIN.txt'de yazılı sûreler listeye girer)
Biçim (her satır bir paragraf):
 # 78                      sûre
 g: Giriş paragrafı … [[ksf 4/683|sayfadaki Arapça ibare]]
 @1-5 | öbek konusu        öbek başı
 n: Nüzûl (yalnız sahih rivayet varsa)  · l: kelime | açıklama  · t: Tefsir  · b: Belâgat  · f: Fâide
Âyet mushaftan (data/q/quran-uthmani), meal data/q/tr.yazir'dan gelir; elle yazılmaz.
Her dipnot ibaresi kaynağın o sayfasında aranır; bulunan dogrulanan.json'a yazılır, kaynaklar inmemişse ona bakılır.
Hadis kitapları numara ile: [[bhr 4474|ibare]]"""
import json,re,sys,os,glob
D='tools/medreseler/kaynak/safvet/';sys.path.insert(0,D);import ara
AD={'tbr':'Taberî, Câmiu’l-beyân','ksf':'Zemahşerî, el-Keşşâf','raz':'Râzî, Mefâtîhu’l-gayb','krt':'Kurtubî, el-Câmi‘','byz':'Beyzâvî, Envârü’t-tenzîl','ebs':'Ebüssuûd, İrşâdü’l-akli’s-selîm','kes':'İbn Kesîr, Tefsîr','bhm':'Ebû Hayyân, el-Bahrü’l-muhît','nes':'Nesefî, Medârikü’t-tenzîl','ati':'İbn Atıyye, el-Muharrerü’l-vecîz','drm':'Semîn el-Halebî, ed-Dürrü’l-masûn','ces':'Cessâs, Ahkâmü’l-Kur’ân','rag':'Râgıb, el-Müfredât','vah':'Vâhidî, Esbâbü’n-nüzûl','lub':'Süyûtî, Lübâbü’n-nukûl','nsr':'İbnü’l-Cezerî, en-Neşr','hid':'Mergīnânî, el-Hidâye','nasb':'Zeylaî, Nasbü’r-râye','zky':'Zeylaî, Tahrîcü ehâdîsi’l-Keşşâf','fth':'İbn Hacer, Fethu’l-bârî','bhr':'Buhârî, Sahîh','msl':'Müslim, Sahîh','trm':'Tirmizî, Sünen','ebd':'Ebû Dâvûd, Sünen','mac':'İbn Mâce, Sünen'}
TEK={'rag','vah','lub'};HAD=set(ara.HNO);TEF={'tbr','ksf','raz','krt','byz','ebs','kes','bhm','nes','ati','drm','ces'}
SN=[7,286,200,176,120,165,206,75,129,109,123,111,43,52,99,128,111,110,98,135,112,78,118,64,77,227,93,88,69,60,34,30,73,54,45,83,182,88,75,85,54,53,89,59,37,35,38,29,18,45,60,49,62,55,78,96,29,22,24,13,14,11,11,18,12,12,30,52,52,44,28,28,20,56,40,31,50,40,46,42,29,19,36,25,22,17,19,26,30,20,15,21,11,8,8,19,5,8,8,11,11,8,3,9,5,4,7,3,6,3,5,4,5,6]
HATA=[];OB=D+'dogrulanan.json';OK=set(json.load(open(OB,encoding='utf8'))) if os.path.exists(OB) else set();KUL=set()
def dip(q,yer):
    r,_,ib=q.partition('|');k,_,p=r.strip().partition(' ')
    if k not in AD:HATA.append(f'{yer} KAYNAK? {q}');return '?',k
    KUL.add(q)
    if q not in OK:
        z=ara.dz(ib)
        if len(z)<8:HATA.append(f'{yer} İBARE KISA {q}')
        elif not os.path.exists(ara.D+k+'.txt'):HATA.append(f'{yer} DOĞRULANMADI {q}')
        elif k in HAD:
            x=ara.had(k).get(int(p));HATA.append(f'{yer} HADİS YOK {q}') if x is None else OK.add(q) if z in ara.dz(x) else HATA.append(f'{yer} İBARE YOK {q}')
        else:
            Y=ara.yukle(k);a=tuple(map(int,p.split('/')))
            if a not in Y:HATA.append(f'{yer} SAYFA YOK {q}')
            elif z in ara.dz(Y[a]):OK.add(q)
            else:HATA.append(f'{yer} İBARE YOK {q} → {[f"{x}/{y}" for x,y in Y if abs(x-a[0])<2 and abs(y-a[1])<6 and z in ara.dz(Y[(x,y)])][:5]}')
    return f'{AD[k]}, '+(f'nr. {p}' if k in HAD else f's. {p.split("/")[1]}' if k in TEK else p),k
YASAK=[(r'[!?]',"ünlem veya soru"),(r'\b(sen|senin|sana|seni|sizi|siz|sizin)\b(?=[^"“”]*(?:$|["“]))','hitap'),(r'—','uzun çizgi')]
def oku(f):
    U=None;c=None
    for no,l in enumerate(open(f,encoding='utf8'),1):
        l=l.strip()
        if not l or l[0]==';':continue
        y=f'{os.path.basename(f)}:{no}'
        if l[0]=='#':U={'s':int(l[1:]),'g':[],'d':[],'o':[]};sy=[0];continue
        m=re.match(r'@(\d+)(?:-(\d+))? \| (.+)$',l)
        if m:c={'n':int(m[1]),'m':int(m[2] or m[1]),'t':m[3].replace("'",'’'),'nu':[],'lu':[],'te':[],'be':[],'fa':[],'d':[]};U['o'].append(c);c['_k']=set();sy=[0];continue
        k,t=l[:2],l[3:]
        H=U if k=='g:' else c;assert H is not None and k in('g:','n:','l:','t:','b:','f:'),y
        if k!='g:' and '[[' not in t:HATA.append(y+' DİPNOTSUZ')
        if k=='g:' and '[[' not in t:HATA.append(y+' DİPNOTSUZ GİRİŞ')
        dz=re.sub(r'\[\[.+?\]\]','',t);dt=re.sub(r'[“"][^”"]*[”"]','',dz)
        for r,ad in YASAK:
            if re.search(r,dt,re.I):HATA.append(f'{y} {ad}: {re.search(r,dt,re.I)[0]}')
        for cu in re.split(r'(?<=[.;:]) ',dz):
            if len(cu.split())>38:HATA.append(f'{y} UZUN CÜMLE ({len(cu.split())}): {cu[:60]}')
        def f2(m):
            sy[0]+=1;a,kk=dip(m[1],y);H['d'].append([sy[0],a]);k!='g:' and c['_k'].add(kk);return f'[^{sy[0]}]'
        t=re.sub(r'\s*\[\[(.+?)\]\]',f2,t).replace("'",'’')
        if '[[' in t or ']]' in t:HATA.append(y+' dipnot biçimi')
        if k=='l:':
            a,_,b=t.partition(' | ');assert b,y;c['lu'].append([a.strip().replace('\u06df',''),b.strip()])
        else:H[{'g:':'g','n:':'nu','t:':'te','b:':'be','f:':'fa'}[k]].append(t)
    return U
U={}
for f in sorted(glob.glob(D+'unite/*.txt')):
    u=oku(f);s=u['s']
    if s in U:U[s]['o']+=u['o']
    else:U[s]=u
os.makedirs('data/safvet-tr',exist_ok=True);ds=kel=ay=ob=0;tam=[]
for s,u in sorted(U.items()):
    b=1
    for o in u['o']:
        if o['n']!=b:HATA.append(f'{s}:{o["n"]} sıra bozuk, beklenen {b}')
        b=o['m']+1;K=o.pop('_k')
        if len(K&TEF)<2:HATA.append(f'{s}:{o["n"]} TEK TEFSİR {K}')
        if not o['te']:HATA.append(f'{s}:{o["n"]} TEFSİR YOK')
        for z in('nu','lu','be','fa'):
            if not o[z]:del o[z]
        ds+=len(o['d']);ob+=1
    if b!=SN[s-1]+1:HATA.append(f'{s} sûre {b-1}. âyette bitti (son {SN[s-1]})')
    else:tam.append(s)
    ds+=len(u['d']);ay+=b-1;kel+=len(re.sub(r'\[\^\d+\]','',' '.join(u['g']+[x if isinstance(x,str) else x[1] for o in u['o'] for z in('nu','lu','te','be','fa') for x in o.get(z,[])])).split())
    json.dump(u,open(f'data/safvet-tr/{s}.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
yf=D+'YAYIN.txt';PD={}   # YAYIN.txt: her satır "1 78-114 | mihrab-1" (yayındaki sûreler | PDF cildi)
for l in (open(yf,encoding='utf8') if os.path.exists(yf) else []):
    if not l.strip() or l[0]==';':continue
    a,b=l.strip().split(' | ')[:2]
    for x in a.split():
        i,_,j=x.partition('-')
        for n in range(int(i),int(j or i)+1):PD[n]=b
Y=sorted(PD)
for s in Y:
    if s not in tam:HATA.append(f'YAYIN.txt: {s}. sûre tamam değil')
import hashlib
v=hashlib.sha1(b''.join(open(f'data/safvet-tr/{s}.json','rb').read() for s in Y if s in tam)).hexdigest()[:8]
json.dump({'v':v,'s':[s for s in Y if s in tam],'p':{str(s):PD[s] for s in Y if PD[s]}},open('data/safvet-tr/liste.json','w',encoding='utf8'),separators=(',',':'))
json.dump(sorted(OK&KUL),open(OB,'w',encoding='utf8'),ensure_ascii=False,indent=0)
print(len(U),'sûre',ay,'âyet',ob,'öbek',ds,'dipnot',kel,'kelime · yayında',len(Y),'· hata',len(HATA))
for h in HATA:print(' ',h)
sys.exit(1 if HATA else 0)
