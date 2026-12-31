"""Hareke yoklaması: nahvin kesin olduğu yerlerde ters duran harekeleri listeler (hüküm değil, bakılacak yer). python3 envar-arac/hareke.py"""
import re,glob,collections
D='\u064b-\u0652\u0670'
TA='\u064b';UO='[\u064e\u064f]';
C=collections.Counter();ONCE=set()
def say(t,u,x):
    if (t,x) in ONCE:return
    ONCE.add((t,x));C[t]+=1;print(t,u,x)
cer='مِنْ مِنَ عَنْ عَنِ إِلَى عَلَى فِي حَتَّى'.split()
for f in sorted(glob.glob('tools/medreseler/kaynak/envar-unite/*.txt')):
    u=f[-7:-4].strip('/')
    for l in open(f,encoding='utf8'):
        if l[:3]!='p: ':continue
        W=re.sub('[،؛:.؟!()«»﴿﴾\\[\\]"“”…-]',' \\g<0> ',l[3:]).split()
        for i,w in enumerate(W):
            n=W[i+1] if i+1<len(W) else ''
            b=re.sub(f'[{D}]','',w)
            if not re.search('[\u0621-\u064a]',w):continue
            # harekesiz harf (medd harfleri ve lâm-ı tarif dışında)
            for m in re.finditer(f'([\u0621-\u064a])(?![{D}])',w):
                c=m[1];r=w[m.end():]
                if c in 'اىآ' or (c in 'وي' and m.start()>0) or (c=='ل' and re.match(f'^([{D}وفبك]*)ا?ل$',w[:m.end()])) or not r.strip():continue
                say('HAREKESİZ',u,w);break
            if re.search('[\u0621-\u064a]$',w) and w[-1] not in 'اىيوآ' :say('SONU BOŞ',u,w)
            if re.search('^(وَ|فَ|بِ|كَ)?ال',w) and re.search('[\u064b-\u064d]$|\u064bا$',w):say('LÂMLI TENVİN',u,w)
            if w in('فِي','مِنْ','مِنَ','عَنْ','عَنِ','إِلَى','عَلَى','بِلَا','بِغَيْرِ','غَيْرِ') and re.search('[\u064e\u064f\u064c]$|\u064bا$',n) and re.match('ال',n):say('CERDEN SONRA',u,w+' '+n)
            if re.match('^(بِ|لِ)ال|^لِل',w) and re.search(f'{UO}$',w):say('BİTİŞİK CER',u,w)
            if re.search('\u0652$',w) and re.match('ال|ٱ',n) and not n.startswith('الل') :say('SÜKÛN+ELLÂM',u,w+' '+n)
            if w in('لَمْ','وَلَمْ','فَلَمْ') and re.search('\u064f$',n):say('LEM+DAMME',u,w+' '+n)
            if w in('لَنْ','أَنْ','كَيْ','لِأَنْ','بِأَنْ') and re.match('[يتن]',n) and re.search('\u064f$|ونَ$',n):say('EN+DAMME',u,w+' '+n)
            if w in('إِنَّ','أَنَّ','لِأَنَّ','بِأَنَّ','فَإِنَّ','كَأَنَّ','لَكِنَّ','وَلَكِنَّ','وَأَنَّ','وَإِنَّ') and re.match('ال',n) and re.search('[\u064f\u0650]$',n) and not n.endswith('اتِ') and not n.endswith('ينِ') :say('ENNE+',u,w+' '+n)
print(C)
