"""Meşâriku'l-envâr ünite planı: bâb ve fasıl başlangıçları (kutu no) → mesarik-plan.txt. KAY=<kaynak klasörü> python3 tools/medreseler/kaynak/mesarik-plan.py"""
import json,os,math
H=json.load(open(os.environ.get('KAY','/home/user/mesarik-kaynak')+'/js/H.json'))
B=['','Birinci|الْأَوَّلُ','İkinci|الثَّانِي','Üçüncü|الثَّالِثُ','Dördüncü|الرَّابِعُ','Beşinci|الْخَامِسُ','Altıncı|السَّادِسُ','Yedinci|السَّابِعُ','Sekizinci|الثَّامِنُ','Dokuzuncu|التَّاسِعُ','Onuncu|الْعَاشِرُ','On birinci|الْحَادِيَ عَشَرَ','On ikinci|الثَّانِيَ عَشَرَ']
F=[l.split('|') for l in '''1|1|«مَنْ» ile başlayan hadisler|«مَنِ» الْمَوْصُولَةُ وَالشَّرْطِيَّةُ
1|189|Soru bildiren «مَنْ» ile başlayan hadisler|«مَنِ» الِاسْتِفْهَامِيَّةُ
2|197|«إِنَّ» ile başlayan hadisler|«إِنَّ»
2|417|«إِنِّي» ve «إِنَّا» ile başlayan hadisler|«إِنِّي» وَ«إِنَّا»
2|454|«إِنَّ»nin öbür zamirlerle geldiği hadisler|«إِنَّهُ» وَ«إِنَّكَ» وَأَخَوَاتُهُمَا
2|496|«إِنَّمَا» ile başlayan hadisler|«إِنَّمَا»
3|523|«لَا» ile başlayan hadisler|«لَا»
4|733|«إِذَا» ile başlayan hadisler|«إِذَا»
5|879|Nefiy bildiren «مَا» ile başlayan hadisler|«مَا» النَّافِيَةُ
5|942|«مَا»nın öbür nevileri|«مَا» الِاسْتِفْهَامِيَّةُ وَالْخَبَرِيَّةُ وَالْمَوْصُولَةُ
5|967|Erkeklere «يَا» ile hitap edilen hadisler|«يَا» مَعَ أَسْمَاءِ الرِّجَالِ وَكُنَاهُمْ
5|1021|Topluluklara ve kadınlara «يَا» ile hitap edilen hadisler|«يَا» مَعَ الْمُضَافِ وَأَسْمَاءِ النِّسَاءِ
6|1072|«لَيْسَ», «نِعْمَ», «بِئْسَ», «بَيْنَا» ve lânet hadisleri|«لَيْسَ» وَ«نِعْمَ» وَ«بِئْسَ» وَ«بَيْنَا» وَاللَّعْنُ
6|1120|«لَوْ», «لَوْلَا» ve şart bildiren «إِنْ» ile başlayan hadisler|«لَوْ» وَ«لَوْلَا» وَ«إِنِ» الشَّرْطِيَّةُ
6|1181|«خَيْرُ», ism-i tafdîl ve «كُلُّ» ile başlayan hadisler|«خَيْرُ» وَأَفْعَلُ التَّفْضِيلِ وَ«كُلُّ»
6|1224|«قَدْ» ve «لَقَدْ» ile başlayan hadisler|«قَدْ» وَ«لَقَدْ»
7|1251|Elif lâmlı mübtedâ ile başlayan hadisler|الْمُبْتَدَأُ الْمُعَرَّفُ بِاللَّامِ
7|1358|«أَيُّ» ve soru hemzesi ile başlayan hadisler|«أَيُّ» وَهَمْزَةُ الِاسْتِفْهَامِ
7|1392|«أَلَا», «أَلَمْ», «أَلَيْسَ» ve «أَمَا» ile başlayan hadisler|«أَلَا» وَ«أَلَمْ» وَ«أَلَيْسَ» وَ«أَمَا»
7|1441|«مَثَلُ», «إِيَّاكُمْ», «أَنَا» ve isim fiillerle başlayan hadisler|«مَثَلُ» وَ«إِيَّاكُمْ» وَ«أَنَا» وَأَسْمَاءُ الْأَفْعَالِ
7|1478|Lâm, «لَمْ», «لَنْ», «لَمَّا» ve «أَمَّا» ile başlayan hadisler|اللَّامُ وَ«لَمْ» وَ«لَنْ» وَ«لَمَّا» وَ«أَمَّا»
8|1511|Sayı ve yemin ile başlayan hadisler|الْعَدَدُ وَالْقَسَمُ
8|1552|Muzâri fiil ile başlayan hadisler|الْفِعْلُ الْمُضَارِعُ
8|1634|Fâili zikredilmeyen muzâri fiil ile başlayan hadisler|الْمُضَارِعُ الْمَجْهُولُ
9|1653|Mâzi fiil ile başlayan hadisler|الْفِعْلُ الْمَاضِي
9|1726|Fâili zikredilmeyen mâzi fiil ile başlayan hadisler|الْمَاضِي الْمَجْهُولُ
9|1752|Mâzi fiilin mütekellim sîgası ile başlayan hadisler|الْمَاضِي لِلْمُتَكَلِّمِ
9|1777|«هَلْ» ile başlayan hadisler|«هَلْ»
9|1794|Emir fiili ile başlayan hadisler|فِعْلُ الْأَمْرِ
10|1982|Te’kid lâmı ile başlayan hadisler|لَامُ التَّوْكِيدِ
10|2004|Çeşitli nevilerden hadisler|أَنْوَاعٌ شَتَّى
11|2151|Kudsî hadisler|الْأَحَادِيثُ الْقُدْسِيَّةُ
12|2178|Dualar|جَوَامِعُ الْأَدْعِيَةِ'''.split('\n')]
TOP=150   # sahibinin sözü: 150 ünite, ünitede 10-15 hadis
ag=lambda i:len(H[i-1][3].split())+45   # Arapça kelime + hadis başına sabit (hadis sayısı üniteler arasında yakın kalsın)
U=[];say=lambda n:str(n).translate(str.maketrans('0123456789','٠١٢٣٤٥٦٧٨٩'))
AR=[(int(x[1]),int(F[j+1][1])-1 if j+1<len(F) else len(H)) for j,x in enumerate(F)];AG=[sum(ag(i) for i in range(a,z+1)) for a,z in AR];N=[1]*len(F)
while sum(N)<TOP:q=max(range(len(F)),key=lambda q:AG[q]/(N[q]+.5));N[q]+=1   # sıradaki ünite, en yüklü fasla verilir
for j,(b,a,t,r) in enumerate(F):
    a,z=AR[j];W=[ag(i) for i in range(a,z+1)];S=AG[j];n=N[j]
    k=a;c=0
    for p in range(1,n+1):
        s=k
        while k<=z and (p==n or c+W[k-a]/2<S*p/n):c+=W[k-a];k+=1
        U.append((int(b),s,k-1,t+(f' ({p})' if n>1 else ''),r+(f' ({say(p)})' if n>1 else '')))
o='# bâb | ilk–son kutu | Türkçe başlık | Arapça başlık   (mesarik-plan.py ile çıkarıldı)\n'+'\n'.join(f'{b} | {s}-{k} | {B[b].split("|")[0]} bâb: {t} | الْبَابُ {B[b].split("|")[1]}: {r}' for b,s,k,t,r in U)+'\n'
open('tools/medreseler/kaynak/mesarik-plan.txt','w',encoding='utf8').write(o)
print(len(U),'ünite',[k-s+1 for _,s,k,_,_ in U],[sum(ag(i)-45 for i in range(s,k+1)) for _,s,k,_,_ in U])
