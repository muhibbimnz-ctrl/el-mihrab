"""el-Muallakāt: Zevzenî şerhinin ham metni (OpenITI Shamela0011253) → siir-ham.txt: `[kaside.beyit|sayfa] söz` satırları.
Kullanım: python3 tools/medreseler/kaynak/siir-ham.py <zvz.txt>. Nâşirin hâl tercümeleri, dipnot rakamları, vezin ve sûre köşeli ayraçları alınmaz."""
import re,sys
t=open(sys.argv[1],encoding='utf8').read().split('#META#Header#End#')[1]
t=re.sub(r'\n~~',' ',t);t=re.sub(r'\bms\d+\b','',t);P=[];
for l in t.split('\n'):
    for p in re.split(r'(PageV\d+P\d+)',l):
        if m:=re.match(r'PageV\d+P(\d+)',p):
            for x in P[::-1]:
                if x[0] is None:x[0]=int(m[1])
                else:break
        elif p.strip(' #~'):P.append([None,re.sub(r'\s+',' ',p.strip())])
AD=['امرئ القيس','طرفة','زهير','لبيد','عمرو بن كلثوم','عنترة','الحارث'];O=[];ks=-1;n=None;mu=False
def tem(l):
    l=re.sub(r'\[[^\]]*\]','',l.strip('# '));l=re.sub(r'[0-9٠-٩]+','',l);l=re.sub(r'\s+',' ',re.sub(r'(:\s*)+$',':',l)).strip();return '' if re.fullmatch(r'[\s:.]*',l) else l
for s,l in P:
    if l.startswith('###'):
        if 'مدخل' in l and ks<0 and not O:mu=True
        elif re.search(r'\| معلقة',l) and 'وشعره' not in l:
            ks=next(i for i,a in enumerate(AD) if a in l)+1;n=0;mu=False
        elif re.match(r'### \| \d+ ?-',l) and n is not None:n+=1
        else:mu=False;n=None
    elif mu:
        if x:=tem(l):O.append(f'[0.0|{s}] {x}')
    elif n:
        if ks==1 and l.strip('# ').startswith('كميت يزل'):n=54   # nüshada 54'ün başlığı düşmüş
        if x:=tem(l):O.append(f'[{ks}.{n}|{s}] {x}')
open('tools/medreseler/kaynak/siir-ham.txt','w',encoding='utf8').write('\n'.join(O)+'\n');print(len(O),'satır',sum(len(x.split())-1 for x in O),'kelime')
