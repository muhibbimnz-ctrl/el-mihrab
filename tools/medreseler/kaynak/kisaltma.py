"""serh/<dosya>.txt içindeki kısa kaynak adlarını açar: @M 121 | … → Muhammed Nevevî el-Câvî, Merâkı’l-ubûdiyye, s. 121 | …
Kullanım (depo kökünden): python3 tools/medreseler/kaynak/kisaltma.py bhidaye4"""
import re,sys
A={'M':'Muhammed Nevevî el-Câvî, Merâkı’l-ubûdiyye, s. %s','Mn':'Merâkı’l-ubûdiyye, s. %s, nâşirin dipnotu','MF':'Şürünbülâlî, Merâkı’l-felâh, s. %s','I':'Irâkī, el-Muğnî an hamli’l-esfâr, s. %s'}
for k in sys.argv[1:]:
    f=f'tools/medreseler/serh/{k}.txt';t=open(f,encoding='utf8').read()
    t,n=re.subn(r'@(Mn|MF|M|I) ([\d–]+)',lambda m:A[m[1]]%m[2],t);open(f,'w',encoding='utf8').write(t);print(k,n,'kaynak açıldı')
