"""Ünitenin yazılırken lazım olan malzemesi: python3 envar-getir.py <ünite> <m|k> [Keşf aralığı]
m: ham metin + iki neşir farkı · k: Kamerü'l-akmâr sayfaları (Nûr'un sayfa aralığı) · n 1/36-44: Nesefî Keşfü'l-esrâr"""
import re,sys,os,subprocess
B=os.path.dirname(os.path.abspath(__file__));KAY=os.environ.setdefault('KAY','/home/user/envar-kaynak');n=int(sys.argv[1]);w=sys.argv[2]
P=[l.split('|')[0].strip() for l in open(B+'/envar-plan.txt',encoding='utf8') if l.strip() and l[0]!='#'];a=P[n-1];b=P[n] if n<len(P) else a
c,s=a.split('/');c2,s2=b.split('/')
if w=='m':
    q=re.split(r'(?m)^# (?=\d+\. )',open(B+'/envar.txt',encoding='utf8').read())[1:];print(q[n-1])
    for l in open(KAY+'/fark.txt',encoding='utf8'):
        m=re.match(r'(\d+)/(\d+) ',l)
        if m and m[1]==c and int(s)<=int(m[2])<=(int(s2) if c2==c else 999) and 'رضي الله' not in l and '⟨آية⟩' not in l:print(re.sub(r'\[عليه الصلاة والسلام\] ⇒ \[\]','~',l.strip())[:260])
elif w=='n':print(subprocess.run([sys.executable,B+'/envar-ara.py','nes|s '+sys.argv[3]],capture_output=True,text=True).stdout)
