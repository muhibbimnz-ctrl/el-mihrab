# kars.py 1-049,1-050 : paragraf başlarını karşılaştırır (Arapça ilk/son kelimeler ~ tercüme ilk/son kelimeler)
import sys,json,glob,os
U=sorted(os.path.basename(f)[:-4] for f in glob.glob(os.path.dirname(os.path.abspath(__file__))+'/../unite/*.txt'))
for u in sys.argv[1].split(','):
    print('==',u)
    for o in json.load(open(f'/home/claude/el-mihrab/data/medreseler/serh/fethbab/{U.index(u)}.json'))['o']:
        for c,t in zip(o['c'],o['t']):
            a=' '.join(x[1] for x in c).split();t=t.split();print(' '.join(a[:3]),'…',' '.join(a[-2:]),'~',' '.join(t[:4]),'…',' '.join(t[-3:]),len(a),len(t))
