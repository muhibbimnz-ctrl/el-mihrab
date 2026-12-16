# Kütüphane kaydını, PDF’i bağlı kitap rehberi kaydıyla eşleştirir (aynı eser, aynı müellif); kitap_pdf.py kullanır.
import json,unicodedata,re,sys
import os
K=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..')+'/'
def nz(s):
    s=unicodedata.normalize('NFD',str(s or ''));s=''.join(c for c in s if not unicodedata.combining(c) and not ('ً'<=c<='ْ') and c not in '’‘\'ʿʾ‘')
    s=s.lower().replace('ı','i');s=re.sub(r'^(el|er|es|et|en|ez|ed|eş|ec|et-)[-‑ ]','',s);s=re.sub(r'[^a-z0-9؀-ۿ]+',' ',s);return s.strip()
def arz(s):
    s=re.sub(r'[ً-ْٰـ]','',str(s or ''));s=s.replace('أ','ا').replace('إ','ا').replace('آ','ا').replace('ة','ه').replace('ى','ي');s=re.sub(r'\bال','',s);return re.sub(r'\s+',' ',s).strip()
def esle(PD):
    L=json.load(open(K+'data/ihtisas/liste.json'))
    out=[]
    for a in L:
        A=json.load(open(K+f'data/ihtisas/{a["id"]}.json'))
        reh=[]
        for s in A['basamaklar']+((A.get('usul') or {}).get('basamaklar') or []):
            reh+=s['kitaplar']
        lists=[('',A.get('kutuphane') or [])]
        if isinstance(A.get('usul'),dict) and A['usul'].get('kutuphane'): lists.append(('-usul',A['usul']['kutuphane']))
        for suf,KL in lists:
            for i,b in enumerate(KL):
                kid=f'kut:{a["id"]}{suf}:{i}'
                m=None
                for r in reh:
                    if r['id'] not in PD: continue
                    t1,t2=nz(b['tr']),nz(r['ad']); a1,a2=arz(b.get('ar')),arz(r.get('ar'))
                    tok=lambda z:set(w for w in nz(z).split() if len(w)>3)
                    if re.search(r'terc|çev\.|trc\.|tercüme',b['tr']+b['mu']): continue
                    ttl=(t1 and (t1==t2 or (len(t1)>10 and (t2.startswith(t1) or t1.startswith(t2))))) or (a1 and a1!='—' and len(a1)>5 and a1==a2)
                    if ttl and tok(b['mu'])&tok(r['mu']):
                        m=r['id'];break
                out.append(dict(id=kid,ilim=a['id'],c=b['c'],tr=b['tr'],ar=b.get('ar'),mu=b['mu'],v=b.get('v'),d=b.get('d',''),m=m))
    return {x['id']: x['m'] for x in out if x['m']}
