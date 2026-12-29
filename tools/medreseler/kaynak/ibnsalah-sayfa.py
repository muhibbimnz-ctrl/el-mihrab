# sy.py "nuk 1/324-340" "ira 35-38" [sınır] : ham sayfalar
import re,os,sys
import importlib;sys.path.insert(0,'tools/medreseler/kaynak')
A=importlib.import_module('ibnsalah-ara')
import textwrap
for q in sys.argv[1:]:
    k,p=q.split();v,r=p.split('/') if '/' in p else ('1',p);a,b=(r.split('-')+[r])[:2]
    t=open(f"{os.environ["KAY"]}/{k}.txt",encoding='utf8').read().split('#META#Header#End#')[-1];t=A.numara(t);t=re.sub(r'ms\d+','',t).replace('\n~~',' ');P=re.split(r'PageV(\d+)P(\d+)',t)
    print('##',q)
    for i in range(0,len(P)-1,3):
        if int(P[i+1])==int(v) and int(a)<=int(P[i+2])<=int(b):
            s=re.sub(r'\s+',' ',re.sub(r'/ ?\([^)]{1,8}\)|\((أ|ب|د|ع|ي|ر) ?/? ?\d+(/?[أب])?\)|[|#]| - (صلى الله عليه وسلم|رضي الله عنهم?ا?) -','',re.sub(r"<[^>]*>|(\. ){4,}|\[تدريب الراوي\]","",P[i]).replace('صلى الله عليه وسلم','ﷺ').replace('رضي الله تعالى عنه','ر').replace('رضي الله عنه','ر')));print('\n'.join(textwrap.wrap(f'[{P[i+2].lstrip("0")}] '+s,1400)))
