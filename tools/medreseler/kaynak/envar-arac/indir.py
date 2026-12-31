import urllib.request,sys,os,time
from concurrent.futures import ThreadPoolExecutor
def al(b,p):
    y=f'/home/user/envar-kaynak/b{b}/{p}.html'
    if os.path.exists(y) and os.path.getsize(y)>500:return
    for i in range(4):
        try:
            t=urllib.request.urlopen(urllib.request.Request(f'https://shamela.ws/book/{b}/{p}',headers={'User-Agent':'Mozilla/5.0'}),timeout=30).read().decode('utf8')
            os.makedirs(os.path.dirname(y),exist_ok=True);open(y,'w',encoding='utf8').write(t);return
        except urllib.error.HTTPError as e:
            if e.code==404:return
            time.sleep(2*(i+1))
        except Exception:time.sleep(2*(i+1))
    print('HATA',b,p)
b,i,j=map(int,sys.argv[1:4])
with ThreadPoolExecutor(4) as x:list(x.map(lambda p:al(b,p),range(i,j+1)))
