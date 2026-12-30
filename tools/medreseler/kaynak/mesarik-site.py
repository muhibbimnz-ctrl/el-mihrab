"""medreseler.js'e Meşârik ayarlarını işler: python3 tools/medreseler/kaynak/mesarik-site.py [girdi] [çıktı]   (boşsa medreseler.js'in kendisi)
Yalnız mesarik değişir: Oku ve Ezber adımı kalır; Alıştır, Sına, bitirme denemesi ve soru yazısı çıkmaz. Yayında son main'in medreseler.js'i üstünde çalıştırılır; bulunamayan yer olursa durur."""
import sys
g=sys.argv[1] if len(sys.argv)>1 else 'medreseler.js';c=sys.argv[2] if len(sys.argv)>2 else g
s=open(g,encoding='utf8').read()
if 'SORUSUZ' in s:sys.exit('zaten işlenmiş')
def d(a,b,n=1):
    global s
    if s.count(a)!=n:sys.exit(f'BULUNAMADI ({s.count(a)}): {a[:90]}')
    s=s.replace(a,b)
d("adimlar=k=>TEF[k]?","SORUSUZ=new Set(['mesarik']),adimlar=k=>SORUSUZ.has(k)?ADIM.filter(x=>'oe'.includes(x[0])):TEF[k]?")
d("/* KELSIZ: kelime","/* SORUSUZ: yalnız Oku ve Ezber, soru ve deneme yoktur · KELSIZ: kelime")
i=s.index("KELSIZ=new Set([");j=s.index("])",i);s=s[:j]+",'mesarik'"+s[j:]
i=s.index("const RUMUZLU=new Set([");j=s.index("])",i);s=s[:j]+",'mesarik'"+s[j:]
d("SERH[k]&&!TEF[k]?{h:'#deneme-'","SERH[k]&&!TEF[k]&&!SORUSUZ.has(k)?{h:'#deneme-'")
d(":n?`#s-${k}-${n-1}`:''",":n?`#${S[S.length-1][0]}-${k}-${n-1}`:''")
d("+u.s+' soru'}</small>","+(SORUSUZ.has(k)?'':u.s+' soru')}</small>")
d("</a>`}).join('')}</div>${TEF[k]?'':`<div class=\"dg\"><a href=\"#deneme-","</a>`}).join('')}</div>${TEF[k]||SORUSUZ.has(k)?'':`<div class=\"dg\"><a href=\"#deneme-")
d("if(!SERH[k]||TEF[k])return kitap(k);","if(!SERH[k]||TEF[k]||SORUSUZ.has(k))return kitap(k);")
d("mt?okuyucu(p[0],","mt?okuyucu(SORUSUZ.has(p[1])&&'wsa'.includes(p[0])?'o':p[0],")
d("önce oku, sonra ezberle, sonra kendini sına.`","önce oku, sonra ezberle${SORUSUZ.has(p.k)?'':', sonra kendini sına'}.`")
d("<a href=\"#s-${p.k}-${s}\">Sına</a>`}","${SORUSUZ.has(p.k)?'':`<a href=\"#s-${p.k}-${s}\">Sına</a>`}`}")
# şerhi olmayan hadisin de dipnotları görünür
d("${!o.k?'':`<div class=\"bsr\">${k==='erbain'&&o.sh?'':etk('s',ad('s','Şerh'))}${o.k.filter(","${!o.k&&!(SORUSUZ.has(k)&&o.ky)?'':`<div class=\"bsr\">${k==='erbain'&&o.sh||!o.k?'':etk('s',ad('s','Şerh'))}${(o.k||[]).filter(")
d("(o.k.filter(x=>izahSon(o,x)))","((o.k||[]).filter(x=>izahSon(o,x)))")
d("(IST?['t','k','mh'","(IST||SORUSUZ.has(k)?['t','k','mh'")
d("k==='tarikat'?x!==RMZ.k:","k==='mesarik'?[RMZ.m,RMZ.t,RMZ.s,RMZ.ky].includes(x):k==='tarikat'?x!==RMZ.k:")
d("${k==='minhactalib'?'Hareke,","${k==='mesarik'?'Hadislerin Arapçası ve tercümesi, Atûfî’nin Keşfü’l-Meşârik’i üzerindeki tahkik ve tercüme çalışmamızdan alındı. Şerh, bu eserden kısaltıldı.':k==='minhactalib'?'Hareke,")
open(c,'w',encoding='utf8').write(s);print('işlendi',c)
