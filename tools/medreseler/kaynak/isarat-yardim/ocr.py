# ocr.py <anahtar> [ilk son]: $KAY/pdf/<k>.pdf -> $KAY/<k>o.txt (PDF sayfasıyla)
import sys,fitz,subprocess,os
from concurrent.futures import ThreadPoolExecutor
k=sys.argv[1];D='/home/claude/kay/';f=D+'pdf/'+k+'.pdf';n=len(fitz.open(f));o=D+'ocr/'+k+'/';os.makedirs(o,exist_ok=True)
def g(i):
    t=o+f'{i:04d}'
    if os.path.exists(t+'.txt'):return
    d=fitz.open(f);d[i-1].get_pixmap(dpi=int(os.environ.get('DPI','200')),colorspace=fitz.csGRAY).save(t+'.png');subprocess.run(['tesseract',t+'.png',t,'-l','ara','--psm','4'],capture_output=True,env=dict(os.environ,OMP_THREAD_LIMIT='1'));os.remove(t+'.png')
a,b=(int(sys.argv[2]),int(sys.argv[3])) if len(sys.argv)>3 else (1,n)
with ThreadPoolExecutor(max(1,(os.cpu_count() or 2)-1)) as E:list(E.map(g,range(a,min(b,n)+1)))
s='';
for x in sorted(os.listdir(o)):
    if x.endswith('.txt'):s+='# '+open(o+x).read().replace('\n',' ')+' PageV01P%s\n'%x[:4]
open(D+k+'o.txt','w').write('#META#Header#End#\n'+s);print(k,'bitti')
