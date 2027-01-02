cd /home/user/el-mihrab; python3 - <<'P'
import re
t=open('/root/n/sk/ham3.txt',encoding='utf8').read().strip();t=re.sub('([\u064b-\u0650\u0652])\u0651','\u0651\\1',t);t=re.sub(r' - ',' – ',t).replace(' -،',' –،').replace('،–',' –')
open('tools/medreseler/kaynak/sakaid-ham.txt','w',encoding='utf8').write(t+'\n')
t=re.sub('ا?لله(?=[َُِ])',lambda m:m[0],t)
t=re.sub('(?<=[\u0621-\u064a\u064b-\u0652 («﴿\n])الله([َُِ])',r'اللَّه\1',t).replace('الْمَسْؤلُ','الْمَسْؤُولُ')
open('tools/medreseler/kaynak/sakaid-ham.txt','w',encoding='utf8').write(t+'\n')
import os
m=open('tools/medreseler/kaynak/sakaid-metin.txt',encoding='utf8').read().strip().split('\n') if os.path.exists('tools/medreseler/kaynak/sakaid-metin.txt') else []
Z=lambda x:re.sub('(?<=[\u0621-\u064a\u064b-\u0652 («﴿\n])الله([َُِ])',r'اللَّه\1',x)
L=[Z(x) for x in m]+[l for l in t.split('\n') if l.strip()]
open('tools/medreseler/kaynak/sakaid.txt','w',encoding='utf8').write('# Şerhu’l-Akāid, harekeli tam metin: Dâbhel baskısı, Karaçi baskısıyla karşılaştırılmış; ( ) içi Nesefî’nin metni\n'+'\n'.join(f'[{i}] {l}' for i,l in enumerate(L,1))+'\n')
P
CIKTI=/root/n/cik/data/medreseler python3 -W ignore tools/medreseler/kaynak/telhis-kur.py sakaid --ara
