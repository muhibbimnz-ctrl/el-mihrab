"""Kullanılan rumuzlardan üç kitabın kaynak.json ve 00.txt dosyasını yazar (bu klasörden: python3 cevhere-kj.py). 00.txt’de yalnız sondaki rumuz tablosu yenilenir; mukaddime elle yazılır."""
import json,re,glob
ALL=json.load(open('cevhere-rumuz.json'));AD={'cevhere':'CEVHERETÜ’T-TEVHÎD','ithafmurid':'İTHÂFÜ’L-MÜRÎD','tuhfemurid':'TUHFETÜ’L-MÜRÎD'}
import os
for k in AD:
    if not os.path.exists(k+'-unite/01.txt'):continue
    a=dict(ALL)
    if k=='cevhere':a['uch']=["بج","Bâcûrî, Tuhfetü’l-mürîd (Üchûrî takrîrâtıyla)",1]
    u=set(re.findall(r'\[\[(\w+) ',''.join(open(f).read() for f in glob.glob(k+'-unite/[0-9]*.txt'))));d={'ad':AD[k],'basi':12,'kaynak':{x:v for x,v in a.items() if x in u}}
    open(k+'-unite/kaynak.json','w').write(json.dumps(d,ensure_ascii=False,indent=1).replace('[\n   ','[').replace(',\n   ',', ').replace('\n  ]',']'))
    y=k+'-unite/00.txt';b='mk: # Dipnotlarda kullanılan eserler\n';m=open(y,encoding='utf8').read().split(b)[0]   # yalnız rumuz tablosu yenilenir, mukaddimeye dokunulmaz
    open(y,'w',encoding='utf8').write(m+b+'mt: Dipnotlardaki rumuzlar\n| Rumuz | Eser |\n'+''.join(f'| {v[0]} | {v[1]} |\n' for v in d['kaynak'].values()))
