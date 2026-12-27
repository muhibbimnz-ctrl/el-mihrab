"""Şâmile 1066 (harekeli, Halebî 1356) ile OpenITI JK009404 (DKİ 1426) kelime farkı: KAY=… ihtiyar-fark.py [cilt…] → KAY/nusha-<cilt>.txt (Halebî sayfasıyla)"""
import re,sys,os,subprocess
KAY=os.environ.get('KAY','/home/claude/kay')
def nz(t):t=re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u0640]','',t);t=re.sub('[أإآٱ]','ا',t).replace('ى','ي').replace('ة','ه').replace('ﷺ','');return re.findall('[\u0621-\u064a]+',t)
J=open(KAY+'/jk.txt',encoding='utf8').read().split('#META#Header#End#')[-1]
J=re.sub(r'ms\d+','',re.sub(r'\n~~',' ',J));J=re.sub(r'\[ [^\]&]*: ?[\d ,،-]+\]','',J);q=re.split(r'PageV(\d+)P(\d+)',J);JC={}
for i in range(0,len(q)-1,3):JC.setdefault(int(q[i+1]),[]).extend(nz(q[i]))
AT={'صلي الله عليه وسلم','رضي الله عنه','رضي الله عنهما','رضي الله عنها','رضي الله عنهم','رحمه الله','تعالي','عليه الصلاه والسلام','رحمهما الله','رحمه الله تعالي'}
for c in map(int,sys.argv[1:] or range(1,6)):
    W=[];Y=[];y=''
    for l in open(f'tools/medreseler/kaynak/ihtiyar-metin/{c}.txt',encoding='utf8'):
        if l[:4]=='# s ':y=l[4:].strip()
        elif l[0]!='#':
            for w in nz(re.sub('⁅.*?⁆|‹.*?›','',l)):W.append(w);Y.append(y)
    a,b=f'{KAY}/_a',f'{KAY}/_b';open(a,'w').write('\n'.join(W)+'\n');open(b,'w').write('\n'.join(JC[c])+'\n')
    d=subprocess.run(['diff','-d',a,b],capture_output=True,text=True).stdout;out=[];h=None
    for l in d.split('\n'):
        m=re.match(r'(\d+)(?:,(\d+))?([acd])(\d+)(?:,(\d+))?$',l)
        if m:h=[int(m[1]),[],[]];out.append(h)
        elif l[:2]=='< ':h[1].append(l[2:])
        elif l[:2]=='> ':h[2].append(l[2:])
    n=0
    with open(f'{KAY}/nusha-{c}.txt','w') as f:
        for i,x,z in out:
            x,z=' '.join(x),' '.join(z)
            if x in AT|{''} and z in AT|{''} or x.replace(' ','')==z.replace(' ',''):continue
            n+=1;f.write(f"{Y[min(i,len(Y))-1]} …{' '.join(W[max(0,i-5):i-1 if x else i])} [{x}] → jk [{z}]\n")
    print(c,'cüz: fark',n,'· Şâmile',len(W),'jk',len(JC[c]))
