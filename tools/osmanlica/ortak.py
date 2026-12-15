# Ünite betiklerinin ortak yardımcıları ve denetimi.
# Satır biçimleri (| ile ayrılır):
#   C  cümle      : osmanlıca | okunuş | türkçe(isteğe bağlı)
#   D  diyalog    : kişi | osmanlıca | okunuş | türkçe(isteğe bağlı)
#   P  paragraf   : osmanlıca | okunuş | türkçe(isteğe bağlı)
#   Q  soru       : osmanlıca soru | okunuş | doğru şık | şık | şık
#   bosluk        : ___ li cümle | doğru | yanlış | yanlış | tam cümlenin okunuşu
#   secim         : doğru | yanlış | neden | soru (TR)
#   kelime        : yazılış|okunuş|anlam|tür|köken|tanım(osm)|tanım okunuşu|örnek|örnek okunuşu|örnek TR|biçimler
import json,os,re,glob
K=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
O=os.path.join(K,"data/osmanlica-ders")
def _s(s): return [x.split("|") for x in s.strip().split("\n") if x.strip()]
def _t(x,n): return [*x,*[""]*(n-len(x))][:n]
def C(s): return [_t(x,3) for x in _s(s)]
def D(s): return [_t(x,4) for x in _s(s)]
def P(s): return [[a,c,b] for a,b,c in (_t(x,3) for x in _s(s))]
def Q(s): return [dict(s=a,tr=b,c=c,d=0) for a,b,*c in _s(s)]
def bosluk(s): return [dict(s=a,c=[b,c,d],d=0,tr=e) for a,b,c,d,e in _s(s)]
def secim(s): return [dict(c=[a,b],d=0,neden=n,tr=t) for a,b,n,t in _s(s)]
def esle(s): return _s(s)
def kur(s): return [dict(tr=t,parca=a.split(),sahte=b.split()) for t,a,b in _s(s)]
def kelime(s):
    L=[]
    for x in _s(s):
        k,ok,tr,t,kok,tn,tno,o,oo,ot,b=x
        L.append(dict(k=k,ok=ok,tr=tr,t=t,kok=kok,tanim=tn,tanimTr=tno,ornek=o,ornekOk=oo,ornekTr=ot,bicim=b.split()))
    return L
# ---- tanık denetimi: yazımlar gerçek Osmanlıca metinlerde geçiyor mu? (kaynak/tanik.json)
_T=None
def nz(w):
    w=re.sub(r'[ً-ٰٟـ‌‍\s«».,:;!?؟،()\-]','',w)
    return w.translate(str.maketrans({'ي':'ی','ى':'ی','ک':'ك','گ':'ك','ڭ':'ك','ۀ':'ه','ة':'ه','أ':'ا','إ':'ا','ٱ':'ا'}))
EK=sorted("""لریمزك لرینك لریندن لرینه لرینی لرنده لرندن لریمز لریڭز لردن لره لری لرك لرده لرله لر
سنده سندن سنه سنی سنك سیله سی نده ندن نه نی نك ده دن دی دم دك دق دیلر دیم دیك دیكز
مشدی مشدر مش یورم یورسك یورز یورلر یوردی یورسڭز یور هجك هجق جك جق جغم جغز ملی مه لی مز مسی مق مك
یم یز سك سز م ك ی ه ن در دیر لی لو لق لك جی جه سز ایله یله ایچون می مو دن""".split(),key=len,reverse=True)
def tanikli(w):
    global _T
    if _T is None: _T=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"kaynak/tanik.json"),encoding="utf-8"))["bicim"]
    w=nz(w)
    if len(w)<2 or w in _T: return True
    for _ in range(3):
        for e in EK:
            if w.endswith(e) and len(w)-len(e)>=2 and w[:-len(e)] in _T: return True
        e=next((e for e in EK if w.endswith(e) and len(w)-len(e)>=2),None)
        if not e: break
        w=w[:-len(e)]
    return False
AR=r"[ء-يٱ-ۓڭ‌]+"
def yaz(U,v=1):
    uid=U["id"];h=U["hikaye"]["paragraflar"];kel=U["kelimeler"]
    # Arap ي/ى/ک yerine Osmanlıca ی/ك
    s=json.dumps(U,ensure_ascii=False).translate(str.maketrans({'ي':'ی','ى':'ی','ک':'ك'}));U=json.loads(s)
    h=U["hikaye"]["paragraflar"];kel=U["kelimeler"]
    tok=set(re.findall(AR," ".join(p[0] for p in h)))
    eksik=[k["k"] for k in kel if not set(k["bicim"]+[k["k"]])&tok]
    assert not eksik,(uid,"hikâyede geçmeyen kelime",eksik)
    assert len(kel)==20 and len({k["k"] for k in kel})==20,(uid,"20 kelime olmalı",len(kel))
    for f in glob.glob(os.path.join(O,"u-*.json")):
        x=json.load(open(f,encoding="utf-8"))
        if x["id"]<uid:
            t={k["k"] for k in x["kelimeler"]}&{k["k"] for k in kel}
            assert not t,(uid,"önceki ünitede var",t)
    say=[(c[0],c[1]) for c in U["giris"]["cumleler"]+U["gramer"]["ornekler"]]+[(s[1],s[2]) for d in U["diyaloglar"] for s in d["satirlar"]]+[(p[0],p[2]) for p in U["okuma"]["paragraflar"]+h]
    bad=[(a,b) for a,b in say if len(a.split())!=len(b.split())]
    for a,b in bad: print("SAYI:",uid,"|",a,"|",b)
    assert not bad,(uid,"okunuş kelime sayısı tutmuyor",len(bad))
    for q in U["bosluk"]: assert q["s"].count("___")==1 and len(set(q["c"]))==3,(uid,q)
    for k in ("bosluk","secim"): assert len(U[k])>=8,(uid,k)
    assert len(U["esle"])>=6 and len(U["kur"])>=4 and len(U["okuma"]["sorular"])>=5 and len(U["hikaye"]["sorular"])>=7,(uid,"alıştırma sayısı")
    # tanıksız yazımlar raporu
    yanlis=set();dogru=set()
    for q in U["secim"]: yanlis|=set(re.findall(AR,q["c"][1]));dogru|=set(re.findall(AR,q["c"][0]))
    for q in U["bosluk"]: yanlis|=set(re.findall(AR," ".join(q["c"][1:])))
    U2=json.loads(s)
    for q in U2["secim"]: q["c"]=q["c"][:1]
    for q in U2["bosluk"]: q["c"]=q["c"][:1]
    tum=set(re.findall(AR,json.dumps(U2,ensure_ascii=False)))
    yok=sorted(w for w in tum if not tanikli(w))
    os.makedirs(os.path.join(os.path.dirname(os.path.abspath(__file__)),"kontrol"),exist_ok=True)
    open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"kontrol",uid+".txt"),"w",encoding="utf-8").write("\n".join(yok)+"\n")
    json.dump(U,open(os.path.join(O,uid+".json"),"w",encoding="utf-8"),ensure_ascii=False,separators=(",",":"))
    n=sum(len(p[0].split()) for p in h)
    print(uid,"hikâye:",n,"kelime · yazım:",len(tum),"· tanıksız:",len(yok))
