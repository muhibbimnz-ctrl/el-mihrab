import urllib.request,re,sys,os,time
from concurrent.futures import ThreadPoolExecutor
def al(b,p,dn=5):
    y=f'/home/user/bidaye-kaynak/b{b}/{p}.html'
    if os.path.exists(y) and os.path.getsize(y)>500: return open(y,encoding='utf8').read()
    for i in range(dn):
        try:
            t=urllib.request.urlopen(urllib.request.Request(f'https://shamela.ws/book/{b}/{p}',headers={'User-Agent':'Mozilla/5.0'}),timeout=40).read().decode('utf8')
            os.makedirs(os.path.dirname(y),exist_ok=True); open(y,'w',encoding='utf8').write(t); return t
        except Exception as e:
            h=e; time.sleep(2*(i+1))
    print('HATA',b,p,h); return ''
if __name__=='__main__':
    b,i,j=map(int,sys.argv[1:4])
    with ThreadPoolExecutor(4) as x: list(x.map(lambda p:al(b,p),range(i,j+1)))
