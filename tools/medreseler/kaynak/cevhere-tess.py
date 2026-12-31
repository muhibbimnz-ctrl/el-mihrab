"""tess.py <anahtar> <cilt|0> <s1-s2>: sayfaları tesseract ile okur → tess/<anahtar>-<cilt>-<PDF sayfası>.txt"""
import sys,glob,pymupdf,subprocess,os
from concurrent.futures import ThreadPoolExecutor
k,c,r=sys.argv[1:4];a,b=(r.split('-')*2)[:2];F=sorted(glob.glob(f'/home/user/cevhere-kaynak/{k}/*.pdf'));d=pymupdf.open(F[max(0,int(c)-1)]);os.environ['OMP_THREAD_LIMIT']='1'
def is_(x):
    p,png,o=x;subprocess.run(['tesseract','-',o,'-l','ara','--psm','6'],input=png,capture_output=True)
J=[]
for p in range(int(a),int(b)+1):
    o=f'/home/user/cevhere-kaynak/tess/{k}-{c}-{p}'
    if os.path.exists(o+'.txt'):continue
    q=d[p-1];z=1700/q.rect.width;J.append((p,q.get_pixmap(matrix=pymupdf.Matrix(z,z)).tobytes('png'),o))
with ThreadPoolExecutor(os.cpu_count()) as E:list(E.map(is_,J))
