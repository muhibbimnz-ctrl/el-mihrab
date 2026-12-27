"""Metnin bir ibaresi hangi kaynağın hangi sayfasında: minhactalib-bul.py 'ibare' [kaynaklar…]   (harekesiz arar). Başlık dizini: minhactalib-bul.py -d mug [süzgeç]"""
import sys,re,os,importlib.util
H=os.path.dirname(os.path.abspath(__file__))
s=importlib.util.spec_from_file_location('a',H+'/serh-ara.py');A=importlib.util.module_from_spec(s);s.loader.exec_module(A)
if sys.argv[1]=='-d':
    t=open(A.D+sys.argv[2]+'.txt',encoding='utf8').read().split('#META#Header#End#')[-1];q=re.split(r'PageV(\d+)P(\d+)',re.sub(r'\n~~',' ',t));f=sys.argv[3] if len(sys.argv)>3 else ''
    o=[]
    for i in range(0,len(q)-1,3):
        for h in re.findall(r'### \|+ (.*)',q[i]):
            h=re.sub(r'AUTO|[\[\]]','',h).strip()
            if 'حاشية ال' in h or f not in h:continue
            o.append(f"{h[:60]} {int(q[i+1])}/{int(q[i+2])}")
    print(' · '.join(o))
else:
    q=A.nz(sys.argv[1])
    for k in (sys.argv[2:] or 'mug thf nih mhl kly ncm ucl rvz dkk tdl tlh'.split()):
        try:S=A.yukle(k)
        except Exception as e:continue
        r=[A.ad(c) for c in S if q in S[c]]
        print(k,' '.join(r[:12]) or '—')
