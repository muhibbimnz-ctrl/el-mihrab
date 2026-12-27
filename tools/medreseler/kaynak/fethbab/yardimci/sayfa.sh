# kullanım: sayfa.sh cilt  → /tmp/gN/sXX.jpg
d=/tmp/g$1; mkdir -p $d; cd $d; pdftoppm -r 50 -gray -jpeg ${KOK:-/home/claude/el-mihrab}/data/medreseler/pdf/fethbab-$1.pdf p
python3 - $d <<'P'
import sys,glob;from PIL import Image
d=sys.argv[1];F=sorted(glob.glob(d+'/p-*.jpg'));w,h=Image.open(F[0]).size;C,R=8,4
for s in range(0,len(F),32):
    S=Image.new('L',(C*(w+4),R*(h+4)),90)
    for i,f in enumerate(F[s:s+32]):S.paste(Image.open(f),((i%C)*(w+4),(i//C)*(h+4)))
    S.save(f'{d}/s{s//32:02d}.jpg',quality=70)
print(len(F))
P
