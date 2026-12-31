"""Kaynak PDF ve makine okumalarını archive.org’dan indirir. Çalışma yeri /home/user/cevhere-kaynak; önce her kimlik için: curl https://archive.org/metadata/<kimlik> > meta/<kimlik>.json"""
import json,os,urllib.parse,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
A={'tuh13':'TuhfatulMuriid','tuh28':'20200928_20200928_0134','tuh22':'20220920_20220920_1727','tuh63':'aqidah-11463','uch':'20250206_20250206_2041','tuhh':'tuhfat-murid-halabi','ithm':'ithafMoridJawhara','ithu':'ithafalmuridlija00unse','emt':'20230401_20230401_1012','emh':'haimjtwhid','em56':'aqidah-11556','hid':'sadekamine507_gmail_201903','mel':'20261002_20261002_0831','sen':'20230122_20230122_0923_mktbhazzaen','til':'hachia-to7fat_morid'}
S={'20220920_20220920_1727':'ia801401','sadekamine507_gmail_201903':'ia800501'}
J=[]
for k,i in A.items():
    d=json.load(open(f'meta/{i}.json'));h=S.get(i,d['server'].split('.')[0]);os.makedirs(k,exist_ok=True)
    P=[f['name'] for f in d['files']]
    for n in P:
        if n.endswith(('_hocr_searchtext.txt.gz','_hocr_pageindex.json.gz')) or n.endswith('.pdf') and not n.endswith('_text.pdf') or k=='tuh13' and n.endswith('_djvu.txt'):
            J.append((k,n,f"https://{h}.us.archive.org{d['dir']}/{urllib.parse.quote(n)}"))
def al(j):
    k,n,u=j;y=f'{k}/{n}'
    r=subprocess.run(['curl','-sS','-f','-L','--retry','4','--retry-delay','5','-C','-','-o',y,u],capture_output=True,text=True)
    print(k,n,r.returncode,os.path.getsize(y) if os.path.exists(y) else 0,r.stderr[-200:],flush=True)
with ThreadPoolExecutor(6) as x:list(x.map(al,sorted(J,key=lambda j:j[1].endswith('.pdf'))))
