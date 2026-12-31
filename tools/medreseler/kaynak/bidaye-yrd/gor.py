# gor.py U : ünitenin tercümesi, t satırları numaralı; var olan notlar
import sys,re
for u in sys.argv[1:]:
    n=0;k=0
    print('=====',u)
    for l in open(f'/home/user/el-mihrab/tools/medreseler/kaynak/bidaye-unite/{u}.txt',encoding='utf8'):
        l=l.rstrip()
        if l[:2]=='t:':n+=1;print(n,l[2:].replace('¶ ','').replace('sallallâhu aleyhi ve sellem','sav').replace('aleyhissalâtü vesselâm','as').strip())
        elif l[:2] in('k:','kd'):k+=1;print(f'  <k{k} {l.split(":")[0]}>',re.sub(r'\[\[(\S+ \S+?)\|.*?\]\]',r'[\1]',l.split(':',1)[1]))
        elif l[:3]=='bs:':print('##',l[4:])
        elif l[:2]=='##':print(l)
