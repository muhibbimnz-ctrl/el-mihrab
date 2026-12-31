# python3 bk.py KUTU… : baskının (OCR) o hadise düşen yeri
import sys,re,json
sys.path.insert(0,'/home/user/mesarik-kaynak');a=sys.argv[1:];sys.argv=['x','1','0']
from fark import bas
for k in a:
    r=bas(int(k));print(k,r if not isinstance(r,tuple) else (round(r[0],2),r[1][:900]))
