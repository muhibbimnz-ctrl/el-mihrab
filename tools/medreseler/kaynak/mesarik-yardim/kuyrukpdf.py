# okuyucu cildinin LibreOffice'te basılmayan son kısmı: verilen hadisten itibaren kesip ayrı basar
import re,zipfile,subprocess,sys,os
K='/home/user/mesarik-kaynak/kpdf/'
for c,ara,s in ((3,'fülân ve fülânın, üzerinde ol',628),):
    z=zipfile.ZipFile(K+f'c{c}.docx');x=z.read('word/document.xml').decode()
    b=x.index('<w:body>')+8;body=x[b:]
    # üst düzey öbekler
    parca=[];i=0
    while i<len(body):
        m=re.match(r'<w:(p|tbl|sectPr)[ >/]',body[i:])
        if not m:break
        t=m[1];d=0
        for q in re.finditer(rf'<w:{t}(?: [^>]*?)?(/?)>|</w:{t}>',body[i:]):
            if q[0].startswith('</'):d-=1
            elif not q[1]:d+=1
            if d==0:j=i+q.end();break
        parca.append(body[i:j]);i=j
    tx=[re.sub('<[^>]+>|[\u200e\u200f]','',p) for p in parca]
    f=[k for k,t in enumerate(tx) if ara in t]
    print(c,len(parca),f)
    k=f[-1]
    if not parca[k].startswith('<w:tbl'):
        k=max(j for j in range(k) if parca[j].startswith('<w:tbl'))
    y=x[:b]+''.join(parca[k:])+'</w:body></w:document>'
    y=re.sub(r'w:fmt="decimal" w:start="1"',f'w:fmt="decimal" w:start="{s}"',y)
    o=f'{K}s{c}.docx'
    with zipfile.ZipFile(o,'w',zipfile.ZIP_DEFLATED) as w:
        for n in z.namelist():w.writestr(n,y if n=='word/document.xml' else z.read(n))
    subprocess.run(['soffice','--headless','--convert-to','pdf','--outdir',K,o],capture_output=True)
    subprocess.run(['pdftotext','-layout',f'{K}s{c}.pdf',f'{K}s{c}.t'])
    T=open(f'{K}s{c}.t').read().split('\f');print(c,len(T),[re.findall(r'^\s*\S.{0,60}',p)[:1] for p in T[:2]],repr(T[-2][-200:]))
