import cv2,numpy as np,potrace,json
U='/mnt/user-data/uploads/'
A={'ko':('a3f95212',148,588,278,720),'ay':('a3f95212',606,1480,842,1550),'ta':('a87ea2bb',566,256,884,338),'yk':('a87ea2bb',146,660,226,766),'tm':('a87ea2bb',252,626,364,680),
'kb':('fdaf9110',56,212,208,372),'du':('a3f95212',650,718,798,790),
'i1':('46b7208d',166,1098,262,1178),'i2':('46b7208d',168,1318,260,1410),'i3':('46b7208d',166,1545,262,1634)}
O={}
for k,(f,x0,y0,x1,y1) in A.items():
    im=cv2.imread(f'{U}{f}-image.jpg')[y0:y1,x0:x1];im=cv2.resize(im,None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC)
    lab=cv2.cvtColor(im,cv2.COLOR_BGR2LAB).astype(float)
    g=lab[...,0]
    if k in('ay','yk','tm','i1','i2','i3'): g=255-g
    g=cv2.GaussianBlur(g.astype('float32'),(0,0),1.5)
    bg=cv2.GaussianBlur(g,(0,0),60)
    if k in('ko','kb','du','ta'): g=g-np.minimum(bg,np.percentile(g,60))
    g=cv2.normalize(g,None,0,255,cv2.NORM_MINMAX).astype('uint8')
    t,m=cv2.threshold(g,0,255,cv2.THRESH_OTSU);t2={'ko':.92,'kb':.92,'yk':.8,'tm':.85}.get(k,1)
    m=(g>t*t2).astype('uint8')*255
    if k=='kb': m[4*70:, 4*68:]=0;m[:4*5]=0
    if k=='tm': m[:4*16]=np.where(np.abs(np.arange(m.shape[1])-m.shape[1]/2)<90,m[:4*16],0)
    if k=='yk':
        Y,X=np.mgrid[0:m.shape[0],0:m.shape[1]];m[(X/4)/56+(Y/4)/60<1.03]=0
    p=potrace.Bitmap(m==0).trace(turdsize=40,alphamax=1.1,opttolerance=.6)
    h,w=m.shape;s=.25;q=lambda c:f'{c.x*s:.1f} {c.y*s:.1f}'
    d=''
    for c in p:
        d+='M'+q(c.start_point)
        for e in c.segments: d+=('L'+q(e.c)+'L'+q(e.end_point)) if e.is_corner else 'C'+q(e.c1)+' '+q(e.c2)+' '+q(e.end_point)
        d+='Z'
    O[k]=[w*s,h*s,d];print(k,w*s,h*s,len(d))
json.dump(O,open('sus.json','w'))
h=''.join(f'<div style="display:inline-block;margin:10px;text-align:center"><svg width="{w*2}" height="{hh*2}" viewBox="0 0 {w} {hh}"><path fill="#c9a45c" fill-rule="evenodd" d="{d}"/></svg><br>{k}</div>' for k,(w,hh,d) in O.items())
open('b.html','w').write(f'<body style="background:#0f3d2c;color:#fff">{h}')
cv2.imwrite('rahle.png',cv2.resize(cv2.imread(U+'fdaf9110-image.jpg')[268:424,1160:1330],None,fx=2,fy=2))
