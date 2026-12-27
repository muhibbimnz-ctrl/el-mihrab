"""red.txt sayfasının üst metni (Dürr) dahil ham, harekesiz: dur.py ilk son [regex]"""
import re,sys
t=open('/home/claude/kay/red.txt',encoding='utf8').read().split('#META#Header#End#')[-1];t=re.sub(r'ms\d+ ?','',re.sub(r'\n~~',' ',t));q=re.split(r'PageV(\d+)P(\d+)',t)
a,b=[tuple(map(int,x.split('/'))) for x in sys.argv[1:3]];n=int(sys.argv[3]) if len(sys.argv)>3 else 900
for i in range(0,len(q)-1,3):
    c=(int(q[i+1]),int(q[i+2]))
    if a<=c<=b:
        x=re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u0640]','',q[i]);x=re.split(r'matn-hr">\s*</span>',x)
        if len(x)>1:print(f'[{c[0]}/{c[1]}]',re.sub(r'\s+',' ',re.sub('<[^>]+>|# ','',x[0]))[:n])
        else:print(f'[{c[0]}/{c[1]}] (Dürr yok)')
