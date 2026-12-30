"""el-Ferâidü'l-behiyye şerhlerini PDF'ten okur: KAY=<klasör> python3 kavaidf-ocr.py  (tesseract ara; $KAY/pdf/*.pdf → $KAY/mvh.txt, fvd.txt, srh.txt)
Sayfa numarası basılı sayfadır: mvh PDF-2, fvd PDF ile aynı (iki cilt), srh PDF-1. OCR metni yalnız arama içindir; dipnottan önce sayfanın görüntüsüne bakılır.
PDF'ler archive.org'dan: mvh a2353n · srh 20200720_20200720_0629 · fvd 11_20260306_202603 (metadata'daki d1 sunucusundan)."""
import subprocess,os,tempfile
from concurrent.futures import ThreadPoolExecutor
K=os.environ.get('KAY','/home/claude/kay')+'/'
def oku(a):
    f,p=a
    with tempfile.TemporaryDirectory() as d:
        subprocess.run(['pdftoppm','-r','300','-f',str(p),'-l',str(p),'-gray','-png','-singlefile',K+f'pdf/{f}.pdf',d+'/s'],check=True)
        return subprocess.run(['tesseract',d+'/s.png','-','-l','ara','--psm','6'],capture_output=True,text=True,env={**os.environ,'OMP_THREAD_LIMIT':'1'}).stdout
if __name__=='__main__':
    for k,L in(('mvh',[('mvh',1,-2)]),('fvd',[('fvd1',1,0),('fvd2',2,0)]),('srh',[('srh',1,-1)])):
        o=['#META#Header#End#']
        for f,c,e in L:
            n=int([x for x in subprocess.run(['pdfinfo',K+f'pdf/{f}.pdf'],capture_output=True,text=True).stdout.split('\n') if x.startswith('Pages')][0].split()[1])
            with ThreadPoolExecutor(4) as E:S=list(E.map(oku,[(f,p) for p in range(1,n+1)]))
            o+=['# '+t.strip().replace('\n','\n# ')+' PageV%02dP%03d'%(c,p+e) for p,t in enumerate(S,1) if p+e>0]
        open(K+k+'.txt','w',encoding='utf8').write('\n'.join(o)+'\n');print(k,'tamam',flush=True)
