"""Yazılan metni baskıların OCR'ıyla hizalar; hiçbir baskıda karşılığı bulunmayan kelimeleri ve baskılarda olup metinde olmayan öbekleri gösterir.
python3 cevhere-kars.py <kitap> <ünite> "tuh13|33-52" "uch|49-73" …"""
import sys,re,os,difflib,importlib.util
D=os.path.dirname(os.path.abspath(__file__));s=importlib.util.spec_from_file_location('a',D+'/cevhere-ara.py');A=importlib.util.module_from_spec(s);s.loader.exec_module(A)
k,n=sys.argv[1],int(sys.argv[2]);t=open(f'{D}/{k}.txt',encoding='utf8').read();m=re.search(rf'(?ms)^# {n}\. .*?\n(.*?)(?=^# \d+\. |\Z)',t);W=A.nz(m[1]).split()
yk=lambda a,b:a==b or difflib.SequenceMatcher(None,a,b).ratio()>=.6
ok=[0]*len(W);E=[]
for q in sys.argv[3:]:
    r,s=q.split('|');c,s=s.split('/') if '/' in s else ('1',s);x,y=(s.split('-')*2)[:2]
    B=[(w,p) for p in range(int(x),int(y)+1) for w in A.nz(A.ham(r).get((int(c),p),'')).split()];b=[w for w,_ in B]
    ek=[]
    for op,i,j,u,v in difflib.SequenceMatcher(None,W,b,autojunk=False).get_opcodes():
        if op=='equal':
            for z in range(i,j):ok[z]+=1
        else:
            for z in range(i,j):
                if any(yk(W[z],w) for w in b[max(0,u-1):v+1]) or (v>u and W[z] in ''.join(b[u:v])):ok[z]+=1
            f=[w for w in b[u:v] if len(w)>2 and not any(yk(w,g) for g in W[max(0,i-1):j+1])]
            if 2<=len(f) and v-u-(j-i)<40:ek.append((B[u][1],' '.join(W[max(0,i-3):i]),' '.join(b[u:v]),' '.join(W[i:j])))
    E.append((r,ek))
print('— HİÇBİR BASKIDA YOK');z=0
while z<len(W):
    if not ok[z]:
        y=z
        while y<len(W) and not ok[y]:y+=1
        print('…',' '.join(W[max(0,z-3):z]),'[[',' '.join(W[z:y]),']]',' '.join(W[y:y+2]));z=y
    z+=1
for r,ek in E:
    print('— BASKIDA FAZLA:',r)
    for p,o,b,w in ek:print(p,'|',o,'→',b,'| bizde:',w)
