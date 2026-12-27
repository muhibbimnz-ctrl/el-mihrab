import re,glob,sys
a=int(sys.argv[1]) if len(sys.argv)>1 else 1
for f in sorted(glob.glob('/home/user/el-mihrab/tools/medreseler/kaynak/meani-unite/*.txt')):
    m=re.search(r'(\d+)\.txt',f)
    if not m or int(m[1])<a: continue
    for b in re.split(r'(?m)^(?=bs:)',open(f).read())[1:]:
        if not re.search(r'(?m)^k:',b): print(m[1],b[:120])
