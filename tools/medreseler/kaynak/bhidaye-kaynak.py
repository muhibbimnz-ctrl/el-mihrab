"""Bidâyetü'l-hidâye'nin karşılaştırma metnini kurar: Şâmile 12718 (depodaki ilk harekesiz metin) + dizgi düzeltmeleri.
Kullanım (depo kökünden): python3 tools/medreseler/kaynak/bhidaye-kaynak.py
Çıktı: kaynak/bhidaye.txt ve kaynak/bhidaye-duzeltmeler.txt. Her düzeltme bir kere eşleşmelidir; eşleşmezse durur."""
import json,re,subprocess
K='tools/medreseler/kaynak/'
E=json.loads(subprocess.run(['git','show','b9f7a36:data/medreseler/metin/bhidaye.json'],capture_output=True,check=True).stdout)
P=[p for b in E for p in b[1]];t='\n'.join(P)
GENEL=[('الحمدلله','الحمد لله')]
D=[l.rstrip('\n').split(' => ') for l in open(K+'bhidaye-duzeltme.txt',encoding='utf8') if l.strip() and l[0]!='#']
for a,b in GENEL:t=t.replace(a,b)
for x in D:
    assert len(x)==3,x
    a,b=x[0].replace('\\n','\n'),x[1].replace('\\n','\n');b='' if b=='∅' else b
    assert t.count(a)==1,(t.count(a),a);t=t.replace(a,b)
open(K+'bhidaye.txt','w',encoding='utf8').write('# Bidâyetü’l-hidâye (Gazzâlî). Karşılaştırma metni: Mektebetü’ş-Şâmile 12718; dizgi hataları Merâkı’l-ubûdiyye (Dâru’l-Besâir) ile düzeltildi.\n# Düzeltmelerin tamamı ve sebepleri: bhidaye-duzeltme.txt · kuran: bhidaye-kaynak.py\n'+t+'\n')
print(len(t.split()),'kelime;',len(D),'düzeltme')
