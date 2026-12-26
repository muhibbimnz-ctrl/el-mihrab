"""Fusûl-i Ekberî ünitelerindeki çekim tablolarını motordan doldurur (depo kökünden): python3 tools/medreseler/kaynak/fusulekb-cekim.py
Ünite dosyasında `CK: tip | kök | anahtarlar | başlık` satırı cekim.py çıktısıyla `tb:` tablosuna çevrilir; `CM: başlık | tip kök; tip kök …` satırı bâbların kısa çekimini (mâzî, muzâri‘, masdar, fâil, meçhûller, mef‘ûl, emir) dizer. Elle çekim yazılmaz."""
import sys,os,re,glob
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(D,'..'));import cekim
def ilk(o,k,i=0):
    v=o.get(k)
    if not v:return '—'
    if isinstance(v,str):return v
    x=v[i];return x if isinstance(x,str) else x[1]
for f in sorted(glob.glob(D+'/fusulekb-unite/[0-9][0-9].txt')):
    O=[];d=0
    for l in open(f,encoding='utf8').read().split('\n'):
        if l[:4]=='CK: ':
            t,k,a,b=[x.strip() for x in l[4:].split('|')];O.append('tb: '+b);d=1
            for r in cekim.tablo(t,k,a):O.append('| '+' | '.join(str(x) for x in r)+' |')
        elif l[:4]=='CM: ':
            b,q=[x.strip() for x in l[4:].split('|')];O+=['tb: '+b,'| Bâb | Mâzî | Muzâri‘ | Masdar | Fâil | Mâzî meçhûl | Muzâri‘ meçhûl | Mef‘ûl | Emir |'];d=1
            for x in q.split(';'):
                t,k,*ad=x.split();o=cekim.cek(t,k);O.append('| '+' | '.join([' '.join(ad) or t]+[ilk(o,z) for z in('mazi','muz','masdar','fail','maziM','muzM','meful','emr')])+' |')
        else:O.append(l)
    if d:open(f,'w',encoding='utf8').write('\n'.join(O))
