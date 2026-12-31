"""cevhere, ithafmurid ve tuhfemurid'i siteye tanıtır (yalnız “Oku”, rumuzlu düzen; iki şerh iki renk). Yayında ve denemede çalıştırılır; tekrar çalıştırılabilir: python3 tools/medreseler/kaynak/cevhere-site.py"""
import re
f='medreseler.js';s=open(f,encoding='utf8').read();U=['cevhere','ithafmurid','tuhfemurid'];IK=U[1:]
def d(a,b,n=1):
    global s
    if b in s and b!=a:return
    assert s.count(a)==n,(s.count(a),a);s=s.replace(a,b)
def kume(ad,L):   # new Set([...]) kümesine kitap ekler
    global s
    m=re.search(ad+r'=new Set\(\[([^\]]*)\]',s);x=m[1]
    for k in L:
        if f"'{k}'" not in x:x+=f",'{k}'"
    s=s[:m.start(1)]+x+s[m.end(1):]
for ad in('KELSIZ','SORUSUZ','YALNIZOKU','RUMUZLU'):kume(ad,U)
kume('IKR',IK)
s=s.replace("['cem','isarat','envar'].includes(k)","['cem','isarat','envar','ithafmurid','tuhfemurid'].includes(k)")
d("${RZ&&k!=='menar'?`<p class=\"rza\">","${RZ&&!['menar','cevhere','ithafmurid','tuhfemurid'].includes(k)?`<p class=\"rza\">")   # yalnız rumuzlar; Metin, Tercüme, Şerh adları yazılmaz
d('<p class="by ar" lang="${L}" data-x="${i++}">${b.map(','<p class="by ar${b[0][0]===\'(\'?\' nb\':\'\'}" lang="${L}" data-x="${i++}">${b.map(')   # şerhte ( ) içindeki beyit Lekānî'nindir
open(f,'w',encoding='utf8').write(s)
f='medreseler-veri.js';s=open(f,encoding='utf8').read()
d("tuhfemurid:['Tuhfetü’l-mürîd'","ithafmurid:['İthâfü’l-mürîd','إتحاف المريد بجوهرة التوحيد','Abdüsselâm el-Lekānî','1078/1668','akaid','Cevheretü’t-tevhîd’in nâzımın oğlu tarafından yazılmış şerhi.'],\ntuhfemurid:['Tuhfetü’l-mürîd'")
d("tahavi cevhere tuhfemurid berahin","tahavi cevhere ithafmurid tuhfemurid berahin")
open(f,'w',encoding='utf8').write(s)
