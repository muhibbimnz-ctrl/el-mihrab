"""Kaynakları tek düzene getirir: $KAY/pk/<anahtar>.pkl = {(cilt, sayfa): harekesiz metin}. KAY=/home/user/envar-kaynak"""
import re,pickle,gzip,json,glob,os,html
K=os.environ.get('KAY','/home/user/envar-kaynak')+'/';os.makedirs(K+'pk',exist_ok=True)
def nz(t):t=re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u0640\u200c-\u200f]','',t);t=re.sub('[أإآٱ]','ا',t).replace('ى','ي').replace('ی','ي').replace('ک','ك').replace('ة','ه').replace('ۃ','ه').replace('ہ','ه').replace('ﷺ','');return ' '.join(re.findall('[\u0621-\u064a]+',t))
def yaz(k,S,H=None):pickle.dump({a:nz(t) for a,t in S.items()},open(K+f'pk/{k}.pkl','wb'));pickle.dump(H or S,open(K+f'pk/{k}.ham.pkl','wb'));print(k,len(S))
for k in('ser','kes','kez','tlv','cas','bah','hid','nasb'):   # OpenITI
    t=open(K+f'acik/{k}.txt',encoding='utf8').read().split('#META#Header#End#')[-1];t=re.sub(r'ms\d+','',re.sub(r'\n~~',' ',t));q=re.split(r'PageV(\d+)P(\d+)',t);S={}
    for i in range(0,len(q)-1,3):a=(int(q[i+1]),int(q[i+2]));S[a]=S.get(a,'')+' '+q[i]
    yaz(k,S)
R,_=pickle.load(open(K+'sam.pkl','rb'))   # Nesefî, Keşfü'l-esrâr (sayfanın üstü)
S={}
for i,c,p,t in R[3:]:S[(int(c),int(p))]=S.get((int(c),int(p)),'')+t[0]
yaz('nes',S)
def ocr(k,ff,off=0):   # taramalar: PDF sayfası = basılı sayfa + off
    S={}
    for c,f in enumerate(ff,1):
        f=glob.glob(K+f)[0];t=gzip.open(f).read().decode('utf8');ix=json.load(gzip.open(f.replace('searchtext.txt','pageindex.json')))
        for n,x in enumerate(ix,1):S[(c,n-off)]=t[x[0]:x[1]]
    yaz(k,S)
ocr('kam',['kamer/*searchtext.txt.gz']);ocr('bus',['busra/*1بشری_hocr_searchtext.txt.gz','busra/*2 بشری_hocr_searchtext.txt.gz']);ocr('tah',['uc/*(١)_hocr_searchtext.txt.gz','uc/*(٢)_hocr_searchtext.txt.gz'])
S={}
for f in glob.glob(K+'b124365/*.html'):
    t=open(f,encoding='utf8').read();m=re.search(r'<title>ص(\d+)',t);g=re.search(r'<div class="nass"[^>]*>(.*?)</div>\s*(?:<div id="appended|<div class="load-more|</article)',t,re.S)
    if m and g:S[(1,int(m[1]))]=S.get((1,int(m[1])),'')+html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'<a [^>]*btn_tag.*?</a>','',g[1],flags=re.S)))
yaz('hul',S)
