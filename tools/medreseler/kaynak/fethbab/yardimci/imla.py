#!/usr/bin/env python3
"""Aynı kelimenin farklı yazılışlarını tek yazıma indirir. Dipnotlara ([[…]]) ve m:/a:/h: Arapçasına dokunmaz.
Kullanım: python3 yardimci/imla.py [cilt]"""
import glob,re,sys
C=[('mâna','mânâ'),('Mâna','Mânâ'),('müslüman','Müslüman'),('Sahih’','Sahîh’'),('kefaret','kefâret'),('Kefaret','Kefâret'),
('yahudi','Yahudi'),('hıristiyan','Hıristiyan'),('ümmü veled','ümmüveled'),('mükâtep','mükâteb'),('bazan','bazen'),('Bazan','Bazen'),
('itibariyle','itibarıyla'),('helal','helâl'),('Helal','Helâl'),('ihtilâm','ihtilam'),('zevâl','zeval'),('ahlak','ahlâk'),
('Câfer','Ca‘fer'),('Hristiyan','Hıristiyan'),('bedevi','bedevî'),('İshak','İshâk'),('takva','takvâ'),('İbrâhim','İbrahim'),('İsmâil','İsmail'),('sünen sahip','Sünen sahip'),('Sagīr','sağīr'),('Kâdîhân','Kādîhân'),('temettu‘','temettû'),('ifrâd','ifrad'),('telâfi','telafi'),('(rahimehullah)','(r.h.)'),
('Ebû Hureyre','Ebû Hüreyre'),('Ebâ Hureyre','Ebâ Hüreyre'),('hasıl','hâsıl'),('Hasıl','Hâsıl'),('beytülmal','beytülmâl'),('b. Müseyyeb','b. el-Müseyyeb'),('Amr b. Âs','Amr b. el-Âs'),('Süleymân','Süleyman'),('Hinduvânî','Hindüvânî'),('Abdilazîz','Abdülazîz'),('müşkül','müşkil'),('El-Kāsım’dan','Kāsım’dan'),('El-Asmaî','Asmaî'),
('İbn Ebî ','İbn Ebû '),('Şureyh','Şüreyh'),('Mugîre','Mugīre'),('Abdurrahmân','Abdurrahman'),('İbrâhîm','İbrahim'),('Abbâs’','Abbas’'),('Abbâs ','Abbas '),('Abbâs,','Abbas,'),('b. Ebî ','b. Ebû '),('b. el-Hasen','b. Hasan'),('b. el-Hasan','b. Hasan'),('el-Hasen el-Basrî','Hasan-ı Basrî'),('El-Hasen el-Basrî','Hasan-ı Basrî'),
('b. Hattâb','b. el-Hattâb'),('izâfe','izafe'),('Abdirrahman','Abdurrahman'),('ardarda','art arda'),('zâhirürrivâye','zâhirü’r-rivâye'),('âhiru’r-rivâye','âhirü’r-rivâye'),
('Sadrülislâm','Sadrülislam'),('Şemsü’l-eimme','Şemsüleimme'),('Fahrülislâm','Fahrülislam'),('Şeyhülislâm','Şeyhülislam'),('Necmüddin','Necmeddin'),('Ebû Bekr ','Ebû Bekir '),('Tümürtâşî','Timurtâşî'),('Vikâye','Vikāye'),('Ebu’l-','Ebü’l-'),('mübtedadır','mübtedâdır'),('mübtedanın','mübtedânın'),('şâriin','Şâri‘in'),('Şâriin','Şâri‘in'),('iki Sahîh’te','Sahîhayn’da')]
# nisbe: isimsiz yalnız kullanımda başındaki ek atılır (es-Sevrî → Sevrî); isimle birlikte kalır (Süfyân es-Sevrî)
B='A-ZÇĞİÖŞÜÂÎÛĀĪŪ'
N='Hasen Hasan Sevrî Şa‘bî Zührî Nehaî Serahsî Müzenî Evzâî Kerhî Buhârî Tirmizî Kudûrî Tahâvî Halvânî Hassâf Hindüvânî Merginânî Pezdevî İsbîcâbî Kâsânî Attâbî Nesefî Zeylaî Beyhakī Bezzâr Hattâbî Râzî Cessâs Bakkālî Velvâlicî Timurtâşî Dahhâk Mugîre Cevherî Vâkıdî Taberî Taberânî Dârekutnî Nesâî Leys Kisâî Ferrâ Müberred Esmaî Zemahşerî Bâcî Kurtubî'.split()
NR=re.compile(r"(?:([^\s]+)( [“‘{(–]*)|(^|[“‘{(–]))[eE](?:l|s|ş|z|n|d|t|r)-("+'|'.join(N)+r")(?![\wâîûāīū])")
def nis(m):
    if m[1] and re.match('[“‘{(–]*['+B+']',m[1]) and re.search(r'[\wâîûāīū.]$',m[1]) and not (m[1][-1]=='.' and m[1][-2:]!='b.') and m[1] not in('Bu','Sonra','Fakat','Çünkü','İmam','Yine','Ancak','Hatta','Bunu'):return m[0]
    if m[1]=='b.':return m[0]
    return (m[1]+m[2] if m[1] else m[3])+('Hasan' if m[4]=='Hasen' else m[4])

n=0
for f in sorted(glob.glob('unite/%s-*.txt'%(sys.argv[1] if len(sys.argv)>1 else '*'))):
    s=open(f,encoding='utf8').read();o=[]
    for l in s.split('\n'):
        if re.match(r'm:|a:',l): o.append(l);continue
        p=re.split(r'(\[\[.*?\]\])',l)
        for i in range(0,len(p),2):
            for a,b in C:p[i]=p[i].replace(a,b)
            p[i]=NR.sub(nis,NR.sub(nis,p[i]))
            for a,b in(('Hasan’in','Hasan’ın'),('Hasan’de','Hasan’da'),('Hasan’e','Hasan’a'),('Hasan’i','Hasan’ı'),('art ardalık','art arda olma'),('art ardalığ','art arda oluş')):p[i]=p[i].replace(a,b)
        o.append(''.join(p))
    y='\n'.join(o)
    if y!=s:open(f,'w',encoding='utf8').write(y);n+=1
print(n,'ünite düzeltildi')
