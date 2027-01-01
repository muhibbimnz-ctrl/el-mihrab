"""Elle okunup yazılan esas metni (fevzkebir.txt # N) iki baskının makine okumasıyla karşılaştırır; ikisinde de bulunmayan kelime ekrana yazılır, sayfa resmine bakılır.
Kullanım: python3 -I fevzkebir-karsi.py N ocr1.txt:başsatır-sonsatır [ocr2.txt:…]"""
import re,sys,difflib,os
B=os.path.dirname(os.path.abspath(__file__))+'/'
def nz(t):t=re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u0640]','',t);t=re.sub('[أإآٱ]','ا',t).replace('ى','ي').replace('ی','ي').replace('ے','ي').replace('ة','ه').replace('ک','ك').replace('ہ','ه').replace('ھ','ه').replace('ؤ','و').replace('ئ','ي');return re.findall('[\u0621-\u064a]+',t)
N=sys.argv[1];s=open(B+'fevzkebir.txt',encoding='utf8').read();t=nz(re.search(r'(?ms)^# '+N+r'\. [^\n]*\n(.*?)(?=^# \d|\Z)',s)[1])
V=[]
for a in sys.argv[2:]:
    f,r=a.rsplit(':',1);x,y=map(int,r.split('-'));o=nz('\n'.join(open(f,encoding='utf8').read().split('\n')[x-1:y]))
    R={}
    for op,i,j,p,q in difflib.SequenceMatcher(None,t,o,autojunk=False).get_opcodes():
        for n in range(i,j):   # kelime, karşısındaki makine okumasında harfçe en yakın kelimeye (bitişik yazılanlarda parçasına) benzetilir
            if op=='equal':R[n]=(1,t[n]);continue
            A=o[max(0,p-1):q+1];J=''.join(A);e=max((difflib.SequenceMatcher(None,t[n],w).ratio(),w) for w in A+['']);b=difflib.SequenceMatcher(None,t[n],J,autojunk=False).find_longest_match(0,len(t[n]),0,len(J)).size/len(t[n])
            R[n]=max(e,(b*.95,J[:40]))
        if op=='insert' and q-p>2:print('METİNDE YOK, makinede var:',t[i-1],'[',' '.join(o[p:q]),']')
    V.append(R)
print(len(t),'kelime')
for i,w in enumerate(t):
    e=max(v[i] for v in V)
    if e[0]<.6:print('…',' '.join(t[max(0,i-2):i]),'[',w,']',' '.join(t[i+1:i+3]),'~',e[1])
