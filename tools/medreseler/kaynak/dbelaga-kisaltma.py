"""serh/dbelagaN.txt içindeki kısa kaynak adlarını açar: @H 20 | … → Muhammed Yâsîn el-Fâdânî, Hüsnü’s-sıyâga, s. 20 | …
Kullanım (depo kökünden): python3 tools/medreseler/kaynak/dbelaga-kisaltma.py"""
import re,glob
A={'Hn':'Hüsnü’s-sıyâga, s. %s, nâşirin dipnotu','H':'Muhammed Yâsîn el-Fâdânî, Hüsnü’s-sıyâga, s. %s','Bd':'Dürûsü’l-belâga (Bulak 1321/1903), s. %s, müelliflerin kendi dipnotu','B':'Dürûsü’l-belâga (Bulak 1321/1903), s. %s','IZ':'Hatîb el-Kazvînî, el-Îzâh, %s','TLn':'Hatîb el-Kazvînî, Telhîsü’l-Miftâh (el-Etval baskısında), %s, nâşirin dipnotu','TL':'Hatîb el-Kazvînî, Telhîsü’l-Miftâh (el-Etval baskısında), %s','CV':'Ahmed el-Hâşimî, Cevâhirü’l-belâga, s. %s'}
for f in sorted(glob.glob('tools/medreseler/serh/dbelaga[0-9].txt')):
    t=open(f,encoding='utf8').read()
    t,n=re.subn(r'@(Hn|H|Bd|B|IZ|CV|TLn|TL) ([\d–/]+)',lambda m:A[m[1]]%m[2],t);open(f,'w',encoding='utf8').write(t);print(f,n,'kaynak açıldı')
