"""envar ve menar'ı medreseler.js'e tanıtır (yalnız “Oku”, rumuzlu düzen, envar iki renk). Yayında ve denemede çalıştırılır; tekrar çalıştırılabilir: python3 tools/medreseler/kaynak/envar-site.py"""
f='medreseler.js';s=open(f,encoding='utf8').read()
def d(a,b,n=1):
    global s
    if b in s:return
    assert s.count(a)==n,(s.count(a),a);s=s.replace(a,b)
d("'mesarik','bidaye']),SORUSUZ=new Set(['mesarik','bidaye']),TEKADIM=k=>!!TEF[k]||k==='bidaye',adimlar=k=>k==='bidaye'?","'mesarik','bidaye','envar','menar']),SORUSUZ=new Set(['mesarik','bidaye','envar','menar']),YALNIZOKU=new Set(['bidaye','envar','menar']),TEKADIM=k=>!!TEF[k]||YALNIZOKU.has(k),adimlar=k=>YALNIZOKU.has(k)?")
d("'mesarik','bidaye']),RMZ=","'mesarik','bidaye','envar','menar']),RMZ=")
d("'cem','isarat']);","'cem','isarat','envar']);")
s=s.replace("['cem','isarat'].includes(k)","['cem','isarat','envar'].includes(k)")
d("x=>k==='mesarik'||k==='bidaye'?[","x=>k==='envar'?[RMZ.m,RMZ.t,RMZ.s,RMZ.ms,RMZ.dk,RMZ.hd,RMZ.ky].includes(x):k==='mesarik'||k==='bidaye'?[")
d("p.k==='bidaye'?'':', sonra ezberle'","YALNIZOKU.has(p.k)?'':', sonra ezberle'")
d("(p[1]==='bidaye'?'wsae'","(YALNIZOKU.has(p[1])?'wsae'")
d('${RZ?`<p class="rza">','${RZ&&k!==\'menar\'?`<p class="rza">')   # sahibinin sözü: Menâr'da yalnız rumuzlar; Metin, Tercüme, Şerh adları yazılmaz
open(f,'w',encoding='utf8').write(s)
