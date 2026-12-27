"""el-Hidâye'nin sayfalarını düz (harekesiz) verir: python3 yardimci/hs.py cilt ilk son — dipnot ibaresi seçmek için"""
import sys,re,importlib.util
s=importlib.util.spec_from_file_location('a','/home/user/el-mihrab/tools/medreseler/kaynak/serh-ara.py');A=importlib.util.module_from_spec(s);s.loader.exec_module(A)
c,a,b=map(int,sys.argv[1:4]);t=open('/home/claude/kay/hid.txt',encoding='utf8').read()
P=re.split(r'PageV(\d+)P(\d+)',t);x=0
for i in range(0,len(P)-2,3):
    if int(P[i+1])==c and a<=int(P[i+2])<=b:print(f'[{c}/{int(P[i+2])}]',A.nz(re.sub(r'ms\d+','',P[i])).replace(' رحمه الله',' رح').replace('عليه الصلاه والسلام','عم').strip())
