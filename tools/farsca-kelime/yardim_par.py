"""par.py unite N <<< 'fa|tr' : hikâyede N. paragraftan sonra ekler"""
import sys
p='/home/claude/el-mihrab/tools/farsca-kelime/kaynak/%s.txt'%sys.argv[1];L=open(p).read().split('\n')
i=[j for j,l in enumerate(L) if l.startswith('#H')][0]
L[i+int(sys.argv[2])+1:i+int(sys.argv[2])+1]=sys.stdin.read().strip().split('\n');open(p,'w').write('\n'.join(L))
