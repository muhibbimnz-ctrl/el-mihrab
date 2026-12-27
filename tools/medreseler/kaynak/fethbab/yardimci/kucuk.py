# sayfa.sh'ten sonra: kucuk.py klasör ilk → kalan sayfaların sık dizilmiş görüntüsü (düzen bakışı) + çok boş sayfaların listesi
import sys,glob;from PIL import Image
d,a=sys.argv[1],int(sys.argv[2]);F=sorted(glob.glob(d+'/p-*.jpg'))[a-1:];w,h=150,212;C,R=16,8;bos=[]
for s in range(0,len(F),C*R):
    S=Image.new('L',(C*(w+3),R*(h+3)),90)
    for i,f in enumerate(F[s:s+C*R]):
        I=Image.open(f);W,H=I.size;m=I.crop((0,int(H*.07),W,int(H*.93))).point(lambda v:255 if v<150 else 0).getbbox()
        if m is None or m[3]<H*.2:bos.append(f[-7:-4])
        S.paste(I.resize((w,h)),((i%C)*(w+3),(i//C)*(h+3)))
    S.save(f'{d}/k{s//(C*R)}.jpg',quality=75)
print(len(F),'çok boş:',bos)
