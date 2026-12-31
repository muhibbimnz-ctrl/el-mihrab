"""Kullanılan rumuzlardan üç kitabın kaynak.json ve 00.txt dosyasını yazar (bu klasörden: python3 cevhere-kj.py). DİKKAT: 00.txt geçici mukaddimedir; asıl mukaddime yazılınca bu dosya bir daha çalıştırılmaz."""
import json,re,glob
ALL=json.load(open('cevhere-rumuz.json'));AD={'cevhere':'CEVHERETÜ’T-TEVHÎD','ithafmurid':'İTHÂFÜ’L-MÜRÎD','tuhfemurid':'TUHFETÜ’L-MÜRÎD'}
import os
for k in AD:
    if not os.path.exists(k+'-unite/01.txt'):continue
    a=dict(ALL)
    if k=='cevhere':a['uch']=["بج","Bâcûrî, Tuhfetü’l-mürîd (Üchûrî takrîrâtıyla)",1]
    u=set(re.findall(r'\[\[(\w+) ',''.join(open(f).read() for f in glob.glob(k+'-unite/[0-9]*.txt'))));d={'ad':AD[k],'basi':12,'kaynak':{x:v for x,v in a.items() if x in u}}
    open(k+'-unite/kaynak.json','w').write(json.dumps(d,ensure_ascii=False,indent=1).replace('[\n   ','[').replace(',\n   ',', ').replace('\n  ]',']'))
    open(k+'-unite/00.txt','w').write('mk: Bu sayfa kitabın ilk ünitesini göstermek içindir. Kitabın mukaddimesi üniteler bitince yazılacaktır.\nmk: # Dipnotlarda kullanılan eserler\nmt: Dipnotlardaki rumuzlar\n| Rumuz | Eser |\n'+''.join(f'| {v[0]} | {v[1]} |\n' for v in d['kaynak'].values()))
