#!/usr/bin/env python3
"""Aynı kelimenin farklı yazılışlarını tek yazıma indirir. Dipnotlara ([[…]]) ve m:/a:/h: Arapçasına dokunmaz.
Kullanım: python3 yardimci/imla.py [cilt]"""
import glob,re,sys
C=[('mâna','mânâ'),('Mâna','Mânâ'),('müslüman','Müslüman'),('Sahih’','Sahîh’'),('kefaret','kefâret'),('Kefaret','Kefâret'),
('yahudi','Yahudi'),('hıristiyan','Hıristiyan'),('ümmü veled','ümmüveled'),('mükâtep','mükâteb'),('bazan','bazen'),('Bazan','Bazen'),
('itibariyle','itibarıyla'),('helal','helâl'),('Helal','Helâl'),('ihtilâm','ihtilam'),('zevâl','zeval'),('ahlak','ahlâk'),
('Câfer','Ca‘fer'),('Hristiyan','Hıristiyan'),('bedevi','bedevî'),('İshak','İshâk'),('takva','takvâ'),('İbrâhim','İbrahim'),('İsmâil','İsmail'),('sünen sahip','Sünen sahip'),('Sagīr','sağīr'),('Kâdîhân','Kādîhân'),('temettu‘','temettû'),('ifrâd','ifrad'),('telâfi','telafi'),('(rahimehullah)','(r.h.)')]
n=0
for f in sorted(glob.glob('unite/%s-*.txt'%(sys.argv[1] if len(sys.argv)>1 else '*'))):
    s=open(f,encoding='utf8').read();o=[]
    for l in s.split('\n'):
        if re.match(r'm:|a:',l): o.append(l);continue
        p=re.split(r'(\[\[.*?\]\])',l)
        for i in range(0,len(p),2):
            for a,b in C:p[i]=p[i].replace(a,b)
        o.append(''.join(p))
    y='\n'.join(o)
    if y!=s:open(f,'w',encoding='utf8').write(y);n+=1
print(n,'ünite düzeltildi')
