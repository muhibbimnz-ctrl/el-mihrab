"""Nüzhetü'n-nazar: ham <klasör>/m0-9.txt → serh/nuhbe0-9.txt (python3 tools/medreseler/nuhbe_kur.py <klasör>)
Asıl metin elle yazılmaz: 'P: 13-15' satırı kaynak/nuhbe.txt'in o sıradaki (0'dan başlayan) satırlarını p: olarak koyar.
Satır içi {{AK 137|ne alındı}} dipnotları [^n] + ky: olur (öbek içinde numaralanır)."""
import re,glob,sys
KIS={'AK':'Ali el-Kārî, Şerhu Şerhi Nuhbeti’l-fiker, s. ','MN':'Münâvî, el-Yevâkīt ve’d-dürer, ','ST':'Süyûtî, Tedrîbü’r-râvî, ','SH':'Sehâvî, Fethu’l-muğîs, ','KF':'Radıyyüddîn İbnü’l-Hanbelî, Kafvü’l-eser, s. ','SR':'Serahsî, el-Usûl, 1/','PZ':'Pezdevî, el-Usûl (Keşfü’l-esrâr ile), 2/'}
S=[l.rstrip('\n') for l in open('tools/medreseler/kaynak/nuhbe.txt',encoding='utf8') if l.strip() and l[0]!='#'];KUL=[]
for f in sorted(glob.glob(sys.argv[1]+'/m[0-9].txt')):
    O=['# NÜZHETÜ’N-NAZAR — nuhbe_kur.py ile üretildi. Nuhbe’nin sözü ( ) içindedir. Biçim: ../serh.py. Dayanaklar: kaynak/nuhbe-serh-notlar.txt'];ky=[]
    def bos():
        global ky
        if ky:
            i=max(j for j,l in enumerate(O) if l[:2] in('k:','kd','dk','or','hd','| ') or l[:3]=='tb:')
            O[i+1:i+1]=[f'ky: {a} | {b}' for a,b in ky];ky=[]
    for no,l in enumerate(open(f,encoding='utf8'),1):
        l=l.rstrip('\n')
        if not l.strip():continue
        if l.startswith(('##','oz:','P:')):bos()
        if l.startswith('P:'):
            for x in l[2:].split(','):
                a,_,b=x.strip().partition('-')
                for i in range(int(a),int(b or a)+1):KUL.append(i);O.append('p: '+S[i])
            continue
        def r(m):
            s,_,w=m[1].partition('|');a,_,b=s.strip().partition(' ');assert w.strip() and b,(f,no,l[:80]);t=(KIS[a]+b,w.strip())
            if t not in ky:ky.append(t)
            return f'[^{ky.index(t)+1}]'
        O.append(re.sub(r' ?\{\{(.+?)\}\}',r,l))
    bos();n=re.search(r'm(\d)\.txt',f)[1];open(f'tools/medreseler/serh/nuhbe{n}.txt','w',encoding='utf8').write('\n'.join(O)+'\n')
print('kullanılan',len(KUL),'/',len(S),'sıra',KUL==sorted(KUL),'tekrar',len(KUL)-len(set(KUL)),'eksik',[i for i in range((max(KUL) if KUL else 0)+1) if i not in KUL][:20])
