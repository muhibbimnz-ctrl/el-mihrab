"""g.py kaynak ilk son regex [ön] [arka]; harekesiz, normalize çevre"""
import sys,re,importlib.util
sys.path.insert(0,'/home/claude/el-mihrab/tools/medreseler/kaynak')
sp=importlib.util.spec_from_file_location('p','/home/claude/el-mihrab/tools/medreseler/kaynak/ihtiyar-paket.py');P=importlib.util.module_from_spec(sp);sp.loader.exec_module(P)
for a in sys.argv[1:]:
    z=a.split('|',2);k,s,e=z[0].split();rx=z[1];w=(z[2].split() if len(z)>2 else ['120','350']);print('=====',a)
    for c,x in P.oku(k,s,e):
        n=re.sub('[أإآ]','ا',x).replace('ى','ي').replace('ة','ه');last=-1
        for m in re.finditer(rx.replace('/','|'),n):
            if m.start()<last:continue
            last=m.end()+int(w[1]);print(f'[{c[0]}/{c[1]}] …{x[max(0,m.start()-int(w[0])):last]}…')
