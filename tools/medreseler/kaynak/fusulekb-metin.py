"""Fusûl-i Ekberî metnini harekeler (depo kökünden): python3 tools/medreseler/kaynak/fusulekb-metin.py
fusulekb-ham.txt → fusulekb.txt. Harekeli (Arapça) kelimeye dokunulmaz; harekesiz Farsça kelime önce fusulekb-soz.txt, sonra sarfmir-soz.txt'den harekelenir.
Yazımda ی ortada ي, sonda ى; ک ortada ك yazılır (görünüş aynıdır; ortak serh-kur.py yalnız Arap harflerini tanır).
"/" izafet esresi, "=" bâb rumuzu (harekesiz kalır)."""
import re,os
D=os.path.dirname(os.path.abspath(__file__))+'/';H=re.compile('[ً-ْٰ]');S={}
for f in('sarfmir-soz.txt','fusulekb-soz.txt'):
    for x in open(D+f,encoding='utf8').read().split():S[H.sub('',x)]=x
S.update({'و':'وَ','که':'کِه','را':'رَا','است':'اَسْتْ','ست':'سْتْ','مثل':'مِثْلْ'});E={}
def f(m):
    r,w,e=m[1],m[2],m[3]
    if r:return w
    if H.search(w):return w
    if w not in S:E[w]=E.get(w,0)+1;return w
    x=S[w]
    if e and x[-1]!='ِ':
        if x[-1]=='ْ':x=x[:-1]+'ِ'
        elif x[-1] in 'یو':x+='ِ'
        elif x[-1]=='ه':x+='ٔ'
        elif x[-1] in 'اٰ':x+='یِ'
    return x
O=[]
for l in open(D+'fusulekb-ham.txt',encoding='utf8'):
    l=l.rstrip('\n')
    O.append(l if l[:1]=='#' else re.sub(r'(=?)([\u0621-\u065f\u0670-\u06d3]+)(/?)',f,l))
open(D+'fusulekb.txt','w',encoding='utf8').write('# FUSÛL-İ EKBERÎ, Ali el-Ekber el-Hüseynî el-İlâhâbâdî (ö. 1090/1679): asıl metin, sayfa resminden gözle okundu; nüshalar ve farklar fusulekb-notlar.txt\n# Bu dosya fusulekb-ham.txt’ten fusulekb-metin.py ile kurulur; elle değiştirilmez.\n'+'\n'.join(O)+'\n')
T=open(D+'fusulekb.txt',encoding='utf8').read();N='[\u064b-\u065f\u0670]*[\u0621-\u064a\u066e-\u06d3]'
T=re.sub('ی(?='+N+')','ي',T).replace('ی','ى');T=re.sub('ک(?='+N+')','ك',T);open(D+'fusulekb.txt','w',encoding='utf8').write(T)
print('SÖZLÜKTE YOK:',' '.join(E) or 'yok')
