import json,re,unicodedata
NF=lambda x: unicodedata.normalize('NFC',x)
import os
HERE=os.path.dirname(os.path.abspath(__file__))
R=os.path.join(HERE,'..','..','data')+'/'
def load(fn):
    d={}
    for line in open(fn,encoding='utf-8'):
        line=line.rstrip('\n')
        if not line.strip(): continue
        p=line.split('\t'); d[NF(p[0])]=p[1:]
    return d
NG={}; [NG.update(load(os.path.join(HERE,f))) for f in ['g_pn.txt','g_n1.txt','g_n2.txt','g_n3.txt']]
for k,v in NG.items():
    if '|' in v[0]: a,b=v[0].split('|',1); NG[k]=[a,b]
PNALT={NF(k):v for k,v in {'مالِك':'sahip, mâlik','صالِح':'salih','مُسْلِم':'müslüman','مَدِينَة':'şehir','جَنَّة':'bahçe, cennet','سِلْم':'barış','مَسِيح':'Mesih','قُرْءان':'Kur\'ân, okuma','عاد':'Âd','إِسْلام':'İslâm'}.items()}
FRONT={'Rab','Rabb','kalp','kalb','hal','saat','hayal','kemal','celal','ihtimal','ilham','idrak','harf','hakikat','alâmet'}
STEMCASE={'rızık ver':'dat','ver':'dat','yardım et':'dat','vahyet':'dat','emret':'dat','haber ver':'dat','karşılık ver':'dat','izin ver':'dat','zulmet':'dat','dokun':'dat','uy':'dat','itaat et':'dat','ulaş':'dat','seslen':'dat','merhamet et':'dat','azap et':'dat','kork':'abl','sığın':'dat','bak':'dat','iman et':'dat','inan':'dat','öğret':'dat','göster':'dat','yaklaş':'dat','isyan et':'dat','nimet ver':'dat','vaat et':'dat','tattır':'dat','müjdele':'acc','sor':'dat','gel':'dat','isabet et':'dat','kesin inan':'dat','lânet et':'dat','şükret':'dat','ikram et':'dat','yemin et':'dat','gönder':'dat','tövbe et':'dat','kulluk et':'dat','secde et':'dat','yönel':'dat','güven':'dat','tevekkül et':'dat','şefaat et':'dat','fayda ver':'dat','zarar ver':'dat','iyilik et':'dat','kötülük et':'dat','cevap ver':'dat','razı ol':'abl','sabret':'dat'}
VG={}; [VG.update(load(os.path.join(HERE,f))) for f in ['g_v1.txt','g_v2.txt','g_v3.txt']]
# ---------------- Turkish morphology ----------------
TV='aeıioöuüâîû'
def lastv(s):
    if s.split(' ')[-1] in FRONT: return 'e'
    for c in reversed(s):
        if c in TV: return {'â':'a','î':'i','û':'u'}.get(c,c)
    return 'e'
I4=lambda v:{'a':'ı','ı':'ı','e':'i','i':'i','o':'u','u':'u','ö':'ü','ü':'ü'}[v]
A2=lambda v:'a' if v in 'aıou' else 'e'
def suf(stem,t):
    """t: template with I (4-way), A (2-way), D (d/t), C (c/ç), y? buffer handled with ( ) e.g. '(y)I'"""
    cur=stem
    front=stem.split(' ')[-1] in FRONT; addv=False
    i=0
    while i<len(t):
        ch=t[i]
        if t.startswith('(y)',i):
            if cur[-1] in TV: cur+='y'
            i+=3; continue
        if t.startswith('(s)',i):
            if cur[-1] in TV: cur+='s'
            i+=3; continue
        if t.startswith('(n)',i):
            if cur[-1] in TV: cur+='n'
            i+=3; continue
        if t.startswith('(I)',i):
            if cur[-1] not in TV: cur+=I4('e' if front and not addv else lastv(cur)); addv=True
            i+=3; continue
        lv='e' if front and not addv else lastv(cur)
        if ch=='I': add=I4(lv)
        elif ch=='A': add=A2(lv)
        elif ch=='D': add='t' if cur[-1] in 'çfhkpsşt' else 'd'
        elif ch=='C': add='ç' if cur[-1] in 'çfhkpsşt' else 'c'
        else: add=ch
        if add in TV and cur and cur[-1] not in TV:
            # softening
            w=cur.split(' ')[-1]
            if re.search(r'(^|\s)et$',cur) or re.search(r'(^|\s)git$',cur): cur=cur[:-1]+'d'
            elif cur.endswith(('cak','cek')): cur=cur[:-1]+'ğ'
        if add in TV: addv=True
        cur+=add; i+=1
    return cur
IR1={'al','bil','bul','dur','gel','gör','kal','ol','öl','san','var','ver','vur','de','ye'}
def nsyl(w): return sum(1 for c in w if c in TV)
def aor(st):
    w=st.split(' ')[-1]
    if w in('de','ye'): return st[:-1]+w[-1]+'r' if False else st+'r'
    if st[-1] in TV: return st+'r'
    if w=='et': return st[:-1]+'der'
    if w=='git': return st[:-1]+'der'
    if nsyl(w)>1 or w in IR1: return suf(st,'Ir')
    return suf(st,'Ar')
def passive(st):
    w=st.split(' ')[-1]; pre=st[:len(st)-len(w)]
    if w=='et': return pre+'edil'
    if w=='de': return pre+'denil'
    if w=='ye': return pre+'yenil'
    if w=='ol': return pre+'olun'
    if w[-1] in TV: return st+'n'
    if w[-1]=='l': return suf(st,'In')
    return suf(st,'Il')
PK={'1S':0,'2MS':1,'2FS':1,'3MS':2,'3FS':2,'1P':3,'2MP':4,'2FP':4,'2D':4,'3MP':5,'3FP':5,'3D':5,'3MD':5,'3FD':5}
def conj(st,kind,per):
    k=PK.get(per,2)
    if kind=='past': return suf(st,'DI'+['m','n','','k','nIz','lAr'][k])
    if kind=='aor':
        a=aor(st); return suf(a,['Im','sIn','','Iz','sInIz','lAr'][k])
    if kind=='fut':
        w=st.split(' ')[-1]
        base=st
        if w=='de': base=st[:-2]+'di'
        if w=='ye': base=st[:-2]+'yi'
        f=suf(base,'(y)AcAk'); 
        e=['Im','sIn','','Iz','sInIz','lAr'][k]
        if e and e[0]=='I': f=f[:-1]+'ğ'
        return suf(f,e)
    if kind=='imp':
        if k==1: return st
        if k==4: return suf(st,'(y)In')
        if k==2: return suf(st,'sIn')
        if k==5: return suf(st,'sInlAr')
        if k==0: return suf(st,'(y)AyIm')
        if k==3: return suf(st,'(y)AlIm')
    return st
# pronouns
PR={'3S':['o','onun','onu','ona','onda','ondan','onunla'],'3P':['onlar','onların','onları','onlara','onlarda','onlardan','onlarla'],
'3D':['o ikisi','ikisinin','ikisini','ikisine','ikisinde','ikisinden','ikisiyle'],'2S':['sen','senin','seni','sana','sende','senden','seninle'],
'2P':['siz','sizin','sizi','size','sizde','sizden','sizinle'],'2D':['siz ikiniz','ikinizin','ikinizi','ikinize','ikinizde','ikinizden','ikinizle'],
'1S':['ben','benim','beni','bana','bende','benden','benimle'],'1P':['biz','bizim','bizi','bize','bizde','bizden','bizimle']}
def pk(per):
    p=per[0]; rest=per[1:]
    if 'D' in rest: n='D'
    elif 'P' in rest: n='P'
    else: n='S'
    if p=='1' and n=='D': n='P'
    return p+n
CASE={'nom':0,'gen':1,'acc':2,'dat':3,'loc':4,'abl':5,'ins':6}
def pron(per,case): return PR[pk(per)][CASE[case]]
POSS={'1S':'(I)m','2S':'(I)n','3S':'(s)I','1P':'(I)mIz','2P':'(I)nIz','3P':'lArI','3D':'lArI','2D':'(I)nIz'}
def soften(w):
    if nsyl(w)>1:
        if w.endswith('p'): return w[:-1]+'b'
        if w.endswith('ç'): return w[:-1]+'c'
        if w.endswith('k') and not w.endswith(('ak','ek')) or w.endswith(('cak','cek')): return w[:-1]+'ğ'
    return w
DROP={'isim':'ism','ilim':'ilm','emir':'emr','akıl':'akl','şehir':'şehr','ömür':'ömr','sabır':'sabr','kabir':'kabr','nehir':'nehr','zikir':'zikr','fikir':'fikr','şükür':'şükr','küfür':'küfr','hüküm':'hükm','nefis':'nefs','ecir':'ecr','cisim':'cism','kısım':'kısm','vakit':'vakt','zulüm':'zulm','ağız':'ağz','oğul':'oğl','burun':'burn','gönül':'gönl','alın':'aln','boyun':'boyn','karın':'karn','kalp':'kalb','Rab':'Rabb','hak':'hakk','zan':'zann','sır':'sırr','his':'hiss','af':'aff','had':'hadd','kitap':'kitab','kavim':'kavm','fecir':'fecr','asır':'asr','izin':'izn','şirk':'şirk','ahit':'ahd','vahiy':'vahy','nesil':'nesl','fasıl':'fasl','fıkıh':'fıkh','sulh':'sulh','kibir':'kibr','hamd':'hamd','metin':'metn','kayıt':'kayd','kasıt':'kasd','keşif':'keşf'}
def dstem(noun):
    ws=noun.split(' '); w=ws[-1]
    if w in DROP: ws[-1]=DROP[w]
    return ' '.join(ws)
def poss(noun,per,plural=False):
    key=pk(per)
    if noun.endswith(('lar','ler')) and not plural:
        if key in('3P','3S','3D'): return suf(noun,'I')
        return suf(noun,POSS[key].replace('(I)','I'))
    if plural:
        n=suf(noun,'lAr')
        if key in('3P','3S','3D'): return suf(n,'I')
        return suf(n,POSS[key].replace('(I)','I'))
    t=POSS[key]
    if key in('3P','3D'): return suf(noun,'lArI')
    d=dstem(noun)
    base=d if d!=noun else (noun if noun[-1] in TV else soften(noun))
    return suf(base,t)
PART={'مِن':'-den','لا':'değil','فِي':'içinde','إِنّ':'şüphesiz','عَلَى':'üzerine','إِلَى':'-e','إِن':'eğer','إِلّا':'ancak','أَن':'ki','عَن':'-den','قَد':'muhakkak','أَنّ':'ki','لَم':'(olumsuz)','ثُمّ':'sonra','أَو':'veya','لَو':'eğer','حَتَّى':'-e kadar','أَم':'yoksa','لَعَلّ':'umulur ki','بَل':'bilakis','لَن':'asla','هَل':'mi?','لَوْلا':'olmasaydı','لٰكِن':'fakat','لٰكِنّ':'fakat','أَمّا':'-e gelince','سَوْف':'yakında','أَلا':'dikkat edin','كَلّا':'hayır','كَأَنّ':'sanki','إِذًا':'o takdirde','إِمّا':'ya','بَلَى':'evet','لَيْت':'keşke','كَي':'için','كَأَنْ':'sanki','إِي':'evet','ل':'için'}
PCASE={'مِن':'abl','عَن':'abl','فِي':'loc','إِلَى':'dat','عَلَى':'gen+üzerine','ل':'dat','ب':'ins','حَتَّى':'dat','لَعَلّ':'nom','إِنّ':'nom','أَنّ':'nom','لٰكِنّ':'nom','كَأَنّ':'nom','لَيْت':'nom','ك':'gen+gibi'}
PART={NF(k):v for k,v in PART.items()}
PCASE={NF(k):v for k,v in PCASE.items()}
NEGTAG={'NEG':'değil','REL':'şey ki','INTG':'ne?','COND':'her ne','SUB':'-dığı','EXP':'başka','PREV':'','SUP':'','AMD':'fakat'}
FIXED0={'لَيْسَ':'değil','بِئْسَ':'ne kötü','نِعْمَ':'ne güzel','عَسَى':'umulur ki','كادَ':'neredeyse','لاتَ':'değil','كانَ':None}
FIXED={NF(k):v for k,v in FIXED0.items()}
def demo(sk):
    if sk.startswith('هؤ') or sk.startswith('هَٰٓؤ') : return 'bunlar'
    if sk in('أولئك','أولئكم','أولٰئك') or 'ولئ' in sk: return 'onlar'
    if sk.startswith('ه'): return 'bu'
    if 'لك' in sk or sk.startswith('تل') or sk.startswith('ذل'): return 'o'
    return 'bu'
def seginfo(seg):
    f={}
    for p in seg[2].split('|'):
        if not p: continue
        if ':' in p: k,v=p.split(':',1); f[k]=v
        else: f[p]=True
    return f
PER=re.compile(r'^[123][MF]?[SDP]$')
def perof(f):
    for k in list(f):
        if PER.match(k): return k
    return None
SK=lambda w: re.sub('[^ء-يٱ]','',w)
def first(g): return g.split(',')[0].strip()
NEGC={'1S':'m','2MS':'zsIn','2FS':'zsIn','3MS':'z','3FS':'z','1P':'yIz','2MP':'zsInIz','2FP':'zsInIz','2D':'zsInIz','3MP':'zlAr','3FP':'zlAr','3D':'zlAr','3MD':'zlAr','3FD':'zlAr'}
def conjneg(st,kind,per):
    k=PK.get(per,2)
    if kind=='past': return suf(st,'mAdI'+['m','n','','k','nIz','lAr'][k])
    if kind=='aor':
        e=NEGC.get(per,'z')
        if per=='1S': return suf(st,'mAm')
        if per=='1P': return suf(st,'mAyIz')
        return suf(st,'mA'+e)
    if kind=='fut': return suf(st,'mAyAcAk'+['Im','sIn','','Iz','sInIz','lAr'][k]).replace('kI','ğI').replace('kı','ğı').replace('ki','ği')
    if kind=='imp':
        return suf(st,['mAyAyIm','mA','mAsIn','mAyAlIm','mAyIn','mAsInlAr'][k])
    return st
LOCP={'قَبْل':('abl','önce'),'بَعْد':('abl','sonra'),'عِند':('gen','katında'),'فَوْق':('gen','üstünde'),'تَحْت':('gen','altında'),'بَيْن':('gen','arasında'),'خَلْف':('gen','arkasında'),'دُون':('abl','başka'),'لَدَى':('gen','yanında'),'لَدُن':('gen','katından'),'مَع':('ins',''),'حَوْل':('gen','çevresinde'),'وَراء':('gen','arkasında'),'أَمام':('gen','önünde'),'قِبَل':('gen','tarafında'),'تِلْقاء':('gen','tarafına'),'غَيْر':('abl','başka'),'مِثْل':('gen','benzeri'),'كُلّ':('gen','hepsi'),'بَعْض':('gen','bazısı'),'جَمِيع':('gen','hepsi')}
LOCP={NF(k):v for k,v in LOCP.items()}
MACOMBO={'مِن':'şeyden','عَن':'şeyden','فِي':'şeyde','إِلَى':'şeye','عَلَى':'şey üzerine','ل':'şey için'}
MACOMBO={NF(k):v for k,v in MACOMBO.items()}
def addcase(core,c):
    if not core: return core
    if c=='ins':
        if core[:1].isupper() and ' ' not in core: return core+"'"+suf(core,'(y)lA')[len(core):]
        return suf(core,'(y)lA')
    if c=='dat': return core+' için'
    if c=='gen': return core+' gibi'
    return core
def word_meaning(w,prev=None,head=False,dep=False):
    pre=[]; post=[]; core=''; lemma=None
    segs=[(seg,seginfo(seg)) for seg in w]
    stem=None; sufs=[]; prefs=[]; extra=[]
    for seg,f in segs:
        if 'PREF' in f: prefs.append((seg,f))
        elif stem is None and 'SUFF' not in f: stem=(seg,f)
        elif 'SUFF' in f or 'PRON' in f and 'LEM' not in f: sufs.append((seg,f))
        else: extra.append((seg,f))
    if stem is None:
        if prefs: stem=prefs.pop()
        else: return '',None
    seg,f=stem
    lem=NF(f['LEM']) if f.get('LEM') else None; lemma=lem
    fut=emph=q=voc=att=lamimp=lamprp=False
    for s2,f2 in prefs:
        L=NF(f2.get('LEM',''))
        if L=='و': pre.append('andolsun' if 'P' in f2 else 've')
        elif L=='ف': pre.append({'RSLT':'o hâlde','CAUS':'böylece','SUP':'artık'}.get(next((k for k in f2 if k in('RSLT','CAUS','SUP')),''),'ve'))
        elif L=='ب': post.append('ins')
        elif L=='ل':
            if 'EMPH' in f2: pre.append('elbette')
            elif 'IMPV' in f2: lamimp=True
            elif 'PRP' in f2: lamprp=True
            else: post.append('dat')
        elif L=='ك': post.append('gen')
        elif L=='س': fut=True
        elif L=='أ': q=True
        elif L=='ي': voc=True
        elif L=='ه': att=True
        elif L=='ت': pre.append('andolsun')
    subj=None; objs=[]
    vper=perof(f)
    for s2,f2 in sufs:
        if 'EMPH' in f2: emph=True; continue
        if 'PRON' in f2:
            p=perof(f2)
            if seg[1]=='V' and subj is None and p==vper and not objs: subj=p
            elif p: objs.append(p)
    plem=prev or ''
    if seg[1]=='V':
        g=VG.get(lem)
        if lem in FIXED and FIXED[lem]: core=FIXED[lem]
        else:
            st=first(g[0]) if g else ''
            if lem==NF('كانَ'): st='ol'
            pas='PASS' in f
            if pas and st:
                st = g[1] if g and len(g)>1 and g[1] not in('-','') else passive(st)
            per=vper or '3MS'
            neg = plem in (NF('لَم'),NF('لَمّا')) and 'IMPF' in f or plem==NF('لا') or plem==NF('لَن') or plem==NF('ما')
            if not st: core=''
            elif 'IMPV' in f or lamimp: core=(conjneg if neg else conj)(st,'imp',per)
            elif plem==NF('لا') and 'IMPF' in f and f.get('MOOD')=='JUS' and per[0]=='2': core=conjneg(st,'imp',per)
            elif plem in (NF('لَم'),NF('لَمّا')) and 'IMPF' in f: core=conjneg(st,'past',per)
            elif plem==NF('لَن'): core=conjneg(st,'fut',per)
            elif 'PERF' in f: core=(conjneg if neg else conj)(st,'past',per)
            elif fut: core=(conjneg if neg else conj)(st,'fut',per)
            else: core=(conjneg if neg else conj)(st,'aor',per)
            if objs and st:
                c=STEMCASE.get(st,'acc') if not pas else 'acc'
                core=' '.join(pron(p,c) for p in objs)+' '+core
        if emph: core='mutlaka '+core
        if lamprp: core=core+' diye'
        post=[x for x in post if x!='dat'] if lamprp else post
    elif 'PRON' in f and lem in (None,):
        p=vper or '3MS'
        core=pron(p,'nom')
        if post:
            c=post[0]; post=[]
            core={'ins':pron(p,'ins'),'dat':pron(p,'dat'),'gen':pron(p,'gen')+' gibi'}[c]
    elif lem==NF('إِيّا'):
        p=vper or (objs[0] if objs else '3MS'); core='yalnız '+pron(p,'acc')
    elif 'INL' in f:
        core='hurûf-ı mukattaa'
    elif seg[1]=='P':
        base=PART.get(lem)
        if lem==NF('إِذا') and 'SUR' in f: base='bir de ne görsün'
        if lem==NF('ما') and 'SUP' in f: base='(pekiştirme)'
        if lem==NF('نَعَم'): base='evet'
        if base is None:
            base=NEGTAG.get(next((k for k in f if k in NEGTAG),''),'') or ''
        core=base
        if extra and NF(extra[0][1].get('LEM',''))==NF('ما') and lem in MACOMBO: core=MACOMBO[lem]
        if objs:
            c=PCASE.get(lem,'nom'); ps=[]
            for p in objs:
                if c=='gen+üzerine': ps.append(pron(p,'gen')+' üzerine')
                elif c in CASE: ps.append(pron(p,c))
            if c=='nom': core=base+' '+' '.join(ps)
            else: core=' '.join(ps)
    else:
        if f.get('DEM') or lem==NF('ذا'): core=demo(SK(''.join(x[0] for x in w)))
        elif lem==NF('الَّذِي'):
            num=next((k for k in f if k in('MS','MP','FS','FP','MD','FD','P')),'MS')
            core={'MS':'o ki','FS':'o ki','MP':'o kimseler ki','FP':'o kadınlar ki','MD':'o ikisi ki','FD':'o ikisi ki'}.get(num,'o ki')
        elif lem==NF('مَن'): core={'REL':'kim ki','COND':'kim','INTG':'kim?'}.get(next((k for k in f if k in('REL','COND','INTG')),'REL'))
        elif lem==NF('ما'):
            core={'REL':'şey','NEG':'değil','INTG':'ne?','COND':'her ne','SUB':'-dığı','EXP':'ne kadar'}.get(next((k for k in f if k in('REL','NEG','INTG','COND','SUB','EXP')),'REL'),'şey')
            if 'ins' in post: core='şeye'; post=[x for x in post if x!='ins']
        elif lem==NF('أَيّ'):
            core='hangi' if not voc else ''
        else:
            if 'PN' not in f and lem in PNALT: g=[PNALT[lem]]
            else: g=NG.get(lem) or NPLUS.get(lem)
            core=first(g[0]) if g else ''
            sstem=g[1] if g and len(g)>1 else None
            if lem==NF('آخِر') and ('F' in f or 'FS' in f): core='âhiret'; sstem=None
            num=next((k for k in f if k in('MP','FP','P','MD','FD','D')),None)
            plural = num in('MP','FP','P') and 'ADJ' not in f and 'PN' not in f and lem not in NOPL and not core.endswith(('ler','lar'))
            dual = num in('MD','FD','D') and 'ADJ' not in f
            if objs and core and lem in LOCP:
                c,word=LOCP[lem]
                core=(pron(objs[0],c)+' '+word).strip(); objs=[]
            elif objs and core:
                k3=pk(objs[0])
                core=poss(core if (plural or k3 in('3P','3D')) else (sstem or core),objs[0],plural); objs=[]
            elif head and core:
                core=poss(core if plural else (sstem or core),'3MS',plural)
            elif plural and core: core=suf(core,'lAr')
            if dual and core: core='iki '+core
            if dep and core and ' ' not in core:
                core=(core+"'"+suf(core,'(n)In')[len(core):]) if core[:1].isupper() else suf(dstem(core) if core[-1] not in TV else core,'(n)In')
    for c in post: core=addcase(core,c)
    if voc: core=('ey '+core).strip()
    if att: core='işte '+core
    if q: core=core+' mi?'
    if pre: core=' '.join(pre)+' '+core
    return re.sub(r'\s+',' ',core).strip(), lemma
NPLUS={NF(k):[v] for k,v in {'عَصا':'asa','أَوْفَى':'daha çok vefa eden','أَحْصَى':'daha iyi hesap eden','عَلَى':'üzerinize'}.items()}
NOPL={NF(x) for x in ['ناس','نِساء','آباء','رِجال','أَصْحاب','إِخْوَة','أَهْواء','أَلْباب','آلاء','أَرْحام','أَفْواه','حُدُود','جُلُود','عِظام','ثِياب','صُحُف','زُبُر','أَساطِير','خَزائِن','مَنافِع']}
LG={NF(k):v for k,v in {'ما':'şey ki; ne; değil','الَّذِي':'o ki (ism-i mevsûl)','ذا':'bu, şu (ism-i işaret)','مَن':'kim; kim ki','أَيّ':'hangi; ey','إِيّا':'yalnız (zamir dayanağı)','هُنا':'burada','ل':'için, -e','إِذا':'-dığı zaman; ansızın','نَعَم':'evet'}.items()}
def lemma_gloss(lem,f=None):
    lem=NF(lem)
    if lem in LG: return LG[lem]
    if f is not None and 'PN' not in f and lem in PNALT: return PNALT[lem]
    g=NG.get(lem) or VG.get(lem)
    if not g: return PART.get(lem,'')
    if lem in VG:
        st=first(g[0]); 
        if lem in FIXED and FIXED[lem]: return FIXED[lem]
        return st+('mek' if A2(lastv(st))=='e' else 'mak')
    return g[0]
NOHEAD={NF(x) for x in ['كُلّ','بَعْض','غَيْر','ذُو','أَيّ','سُبْحان','مِثْل','أَكْثَر','جَمِيع','كِلا','كِلْتا']}
def stemf(w):
    st=None; hasdet=False; haspron=False
    for seg in w:
        f=seginfo(seg)
        if 'PREF' in f:
            if 'DET' in f: hasdet=True
            continue
        if st is None and 'SUFF' not in f: st=(seg,f)
        elif 'PRON' in f: haspron=True
    return st,hasdet,haspron
def is_head(w):
    st,hasdet,haspron=stemf(w)
    if not st: return False
    seg,f=st
    if seg[1]!='N' or hasdet or haspron or 'INDEF' in f: return False
    for t in ('PN','ADJ','PRON','DEM','REL','T','LOC','NV','INL'):
        if t in f: return False
    if NF(f.get('LEM','')) in NOHEAD or NF(f.get('LEM','')) in LOCP: return False
    return True
def is_gen(w):
    st,hasdet,haspron=stemf(w)
    if not st: return False
    seg,f=st
    return seg[1]=='N' and 'GEN' in f and 'ADJ' not in f and 'PRON' not in f
def verse_meanings(ay):
    out=[]; prev=None
    H=[is_head(w) and i+1<len(ay) and is_gen(ay[i+1]) for i,w in enumerate(ay)]
    for i,w in enumerate(ay):
        m,l=word_meaning(w,prev,H[i],i>0 and H[i-1]); out.append((m,l))
        # previous lemma for negation: last non-prefix seg lemma
        prev=None
        for seg in w:
            f=seginfo(seg)
            if 'PREF' not in f and f.get('LEM'):
                L=NF(f['LEM'])
                prev=L if (L not in (NF('ما'),NF('لا')) or 'NEG' in f or 'PRO' in f) else None
    return out
if __name__=='__main__':
    m=json.load(open(R+'morph/1.json'))
    for ay in m['a']:
        print(' | '.join(x[0] for x in verse_meanings(ay)))
    m=json.load(open(R+'morph/2.json'))
    for ay in m['a'][:12]:
        print(' | '.join(x[0] for x in verse_meanings(ay)))
    m=json.load(open(R+'morph/112.json'))
    for ay in m['a']:
        print(' | '.join(x[0] for x in verse_meanings(ay)))
