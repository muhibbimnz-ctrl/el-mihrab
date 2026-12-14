# Ünite betiklerinin ortak yardımcıları ve denetimi
import json,os,re,glob
K=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
def C(s): return [[*x.split("|"),""] for x in s.strip().split("\n")]
def D(s): return [[k,a,o,""] for k,a,o in (x.split("|") for x in s.strip().split("\n"))]
def P(s): return [[a,"",b] for a,b in (x.split("|") for x in s.strip().split("\n"))]
def Q(s): return [dict(s=a,tr=b,c=list(c),d=0) for a,b,*c in (x.split("|") for x in s.strip().split("\n"))]
def bosluk(s): return [dict(s=a,c=[b,c,d],d=0,tr=e) for a,b,c,d,e in (x.split("|") for x in s.strip().split("\n"))]
def secim(s): return [dict(c=[a,b],d=0,neden=n,tr=t) for a,b,n,t in (x.split("|") for x in s.strip().split("\n"))]
def esle(s): return [x.split("|") for x in s.strip().split("\n")]
def kur(s): return [dict(tr=t,parca=a.split(),sahte=b.split()) for t,a,b in (x.split("|") for x in s.strip().split("\n"))]
def kelime(s):
    L=[]
    for x in s.strip().split("\n"):
        k,ok,tr,t,tn,tnt,o,oo,b=x.split("|")
        L.append(dict(k=k,ok=ok,tr=tr,t=t,kok="Türkçe",tanim=tn,tanimTr=tnt,ornek=o,ornekOk=oo,ornekTr="",bicim=b.split()))
    return L
def yaz(U):
    h=U["hikaye"]["paragraflar"];kel=U["kelimeler"];uid=U["id"]
    tok=set(re.findall(r"[\u0621-\u064A\u0671-\u06D3\u200c]+"," ".join(p[0] for p in h)))
    eksik=[k["k"] for k in kel if not set(k["bicim"])&tok]
    assert not eksik,(uid,"hikâyede yok",eksik)
    assert len(kel)==20 and len({k["k"] for k in kel})==20,(uid,len(kel))
    for f in glob.glob(os.path.join(K,"data/osmanlica-ders/a1-*.json")):
        x=json.load(open(f,encoding="utf-8"))
        if x["id"]<uid:
            t={k["k"] for k in x["kelimeler"]}&{k["k"] for k in kel}
            assert not t,(uid,"önceki ünitede var",t)
    say=[(c[0],c[1]) for c in U["giris"]["cumleler"]+U["gramer"]["ornekler"]]+[(s[1],s[2]) for d in U["diyaloglar"] for s in d["satirlar"]]+[(p[0],p[2]) for p in U["okuma"]["paragraflar"]+h]
    for a,b in say: assert len(a.split())==len(b.split()),(uid,"okunuş sayısı",a,b)
    for q in U["bosluk"]: assert q["s"].count("___")==1 and len(set(q["c"]))==3,(uid,q)
    json.dump(U,open(os.path.join(K,"data/osmanlica-ders",uid+".json"),"w",encoding="utf-8"),ensure_ascii=False,separators=(",",":"))
    print(uid,"hikâye kelime:",sum(len(p[0].split()) for p in h))
