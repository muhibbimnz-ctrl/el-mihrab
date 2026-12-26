import os
import json,os,re,collections
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../')
S=json.load(open('son.json'))
def kisaH(x):
    h=0
    for c in x:
        h=(h*31+ord(c))&0xFFFFFFFF
    return h   # JS: (h|0)>>>0 ile aynı
ON='https://d1.islamhouse.com/data/'
YENI=6; Z0=1797897600
G=[];B=[{} for _ in range(64)]
for k in S:
    e=dict(id=k['id'],t=k['t'],y=k['y'],yz=k['yz'],r=k['r'],serh=k['serh'],o=k['o'],n=k['n'],sb=k['sb'],d=k['d'])
    if k['pdf']: e['pdf']=[k['pdf']['u'],round(k['pdf']['s']/1024)]
    if len(k['ids'])>1: e['ids']=k['ids']
    G.append(e)
    ds=[p['d'] for p in k['p']]
    if len(ds)>1 and len(set(ds))==1:
        for i,p in enumerate(k['p']): p['d']='%d. bölüm'%(i+1)
    for i,p in enumerate(k['p']):
        if not p['d'] or p['d']=='null': p['d']='%d. bölüm'%(i+1)
    B[kisaH(str(k['id']))%64][str(k['id'])]=[[p['d'],p['u'][len(ON):] if p['u'].startswith(ON) else p['u'],p['s']] for p in k['p']]
os.makedirs(R+'data/sesli/ihb',exist_ok=True)
for i,b in enumerate(B): json.dump(b,open(R+'data/sesli/ihb/%d.json'%i,'w'),ensure_ascii=False,separators=(',',':'))
json.dump({'aciklama':"29. tur (26 Aralık 2026): IslamHouse'un bütün Arapça ses kayıtlarından seçilen kitap okumaları ve şerh dersleri. Muhammed b. Abdülvehhâb'ın kitapları ve şerhleri yoktur. tools/sesli/ih-genis ile üretilir; bölümler data/sesli/ihb/<0-63>.json içindedir.",'yeni':YENI,'kitaplar':G},open(R+'data/sesli/ih-genis.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(G), os.path.getsize(R+'data/sesli/ih-genis.json'), sum(os.path.getsize(R+'data/sesli/ihb/%d.json'%i) for i in range(64)), max(os.path.getsize(R+'data/sesli/ihb/%d.json'%i) for i in range(64)))
