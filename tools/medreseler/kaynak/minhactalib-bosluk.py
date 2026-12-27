# yarıdan çok boş sayfalar (ünite sonu sayfası hariç)
import subprocess,re,sys
t=subprocess.run(['pdftotext','-bbox-layout','/home/user/el-mihrab/data/medreseler/pdf/minhactalib.pdf','-'],capture_output=True,text=True).stdout
P=t.split('<page ')[1:]
def y(p):
    v=[float(m) for m in re.findall(r'<block [^>]*yMax="([\d.]+)"',p)]
    v=[a for a in v if a<560];return max(v or [0])
n=0
for i in range(len(P)-1):
    a=y(P[i]);nx=re.sub('<[^>]+>',' ','<'+P[i+1]);nx=' '.join(nx.split())
    if a<300 and not re.match(r'\D{0,6}\d+\.\s',nx): n+=1;print(i+1,int(a),nx[:60])
print(n,len(P))
