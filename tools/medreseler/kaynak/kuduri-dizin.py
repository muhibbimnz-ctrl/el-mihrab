"""Kaynaklarda kitap ve bâb başlıklarının sayfaları: kuduri-dizin.py cev hid | kuduri-dizin.py A 'başlık başı' 'başlık sonu' (A nüshasının metni)"""
import re,sys
if sys.argv[1]=='A':
    t=open('/home/claude/kay/kud.txt',encoding='utf8').read().split('#META#Header#End#')[-1]
    t=re.sub(r'ms\d+ ?|PageV\d+P\d+','',re.sub(r'\n~~',' ',t));i=t.find(sys.argv[2]);j=t.find(sys.argv[3],i+9) if len(sys.argv)>3 else len(t)
    print(re.sub(r'\n+(# )?','\n',t[i:j]));sys.exit()
for k in sys.argv[1:]:
    t=open(f'/home/claude/kay/{k}.txt',encoding='utf8').read().split('#META#Header#End#')[-1];o=[]
    q=re.split(r'PageV(\d+)P(\d+)',t)
    for i in range(0,len(q)-1,3):
        for h in re.findall(r'### \|+ (.*)',q[i]):o.append(f"{h.replace('AUTO','').replace('[','').replace(']','').strip()[:45]} {q[i+1].lstrip('0')}/{q[i+2].lstrip('0')}")
    print('=='+k,' · '.join(o))
