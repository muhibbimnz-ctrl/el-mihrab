"""Aynı kelimenin kitap boyunca tek yazımla geçmesi: yazim(metin). Yalnız harf ve kesme işareti birleştirilir, kelime değiştirilmez.
mesarik-metin.py (tercüme) ve mesarik-kur.py (şerh, özet) kullanır; düzeltme satırlarındaki “eski” söz bu işten önceki hâldir."""
import re
_B=lambda s:re.compile(r"(?<![\w’])(?<!\w‘)"+s)
D=[(_B(a),b) for a,b in (
 ('Allahım','Allah’ım'),('Resul','Resûl'),('resul','resûl'),('Resûlü(?=n[eüd])','Resûlü’'),('tevbe','tövbe'),('Tevbe(?= (?:Allah|et|kap|ed)|[sy])','Tövbe'),
 ('Mesih','Mesîh'),('mescid(?=$|[^\\w])','mescit'),('Mescid(?=$|[^\\w-])','Mescit'),('mescidd','mescitt'),('Mescidd','Mescitt'),
 ('İsrâiloğulları(?=n)','İsrâiloğulları’'),('Âdem oğl','Âdemoğl'),('âdemoğ','Âdemoğ'),('keffâret','kefaret'),('Keffâret','Kefaret'),('Salih(?= bir)','Sâlih'),('vadi','vâdi'),('bihamdihî','bi-hamdihî'),
 ('müslüman','Müslüman'),('yahudi','Yahudi'),('hıristiyan','Hıristiyan'),
 ('c[âa]hiliyye','Câhiliye'),('câhiliye','Câhiliye'),('Câhiliyye','Câhiliye'),('Câhiliye(?=[dy]e)','Câhiliye’'),
 ('keffaret','keffâret'),('silah','silâh'),('Silah','Silâh'),('eda(?= |$|[.,])','edâ'),('nida','nidâ'),('Nida','Nidâ'),('ilân','ilan'),
 ('nail','nâil'),('münâcat','münâcât'),('tehlîl','tehlil'),('tevil','te’vil'),('taun','tâun'),('Taun','Tâun'),('Kâbe','Kâ‘be'),
 ('ihtilam','ihtilâm'),('Arş’','arş'),('talakla','talâkla'),('şanı(?= )','şânı'),('vadiye(?= )','vâdiye'),('ilaç','ilâç'),
 ('Sübhânallah[iî]','Sübhânallâhi'),('sübhânallah[iî]','sübhânallâhi'),('Allâhü ekber','Allahü ekber'),('anhın','anh’ın'),
 ('emirliğ','emîrliğ'),('emirlik','emîrlik'),('Emirlik','Emîrlik'),('Emirlerinden','Emîrlerinden'),('Ensârîye','Ensârî’ye'),('hacet','hâcet'),('Fetvâ','Fetva'),('zira(?=$|[^\\w])','zirâ'),('tenzihen','tenzîhen'),
 ('îmand','îmând'),('Îman(?= |$|[.,])','Îmân'),('îman(?= |$|[.,])','îmân'),('Îmanın','Îmânın'),('kameti?(?= )','kāmet'),('Şehâdet','Şehadet'),('ezân','ezan'),('Ezân','Ezan'),('Vedâ haccı','Vedâ haccı'),('Veda haccı','Vedâ haccı'),
 ('tebâreke ve teâlâ','Tebâreke ve Teâlâ'),('Said b\\.','Saîd b.'),('biatini','biatını'),('biatten','biattan'),('biatine','biatına'),('b\\. Üşeym','b. Eşyem'),('bey‘at','biat'),('Bey‘at','Biat'),('deccâl(?=$|[^\\wl])','Deccâl'),('kaza(?= |$|[.,;])','kazâ'),('Kaza(?= |$|[.,;])','Kazâ'),('rüşdden','rüştten'),
 ('b\\. Ebû(?= )','b. Ebî'),('bint Ebû(?= )','bint Ebî'),('b\\. el-Husay(?=[bn])','b. Husay'),('Seleme b\\. Ekva','Seleme b. el-Ekva'),('b\\. el-Mugaffel','b. Mugaffel'),('Ebû Katâde Hâris','Ebû Katâde el-Hâris'),
 ('Ebû Saîd b\\. Muallâ','Ebû Saîd b. el-Muallâ'),('b\\. es-Sâmit','b. Sâmit'),('b\\. Surad','b. Sured'),('Rubeyyi','Rübeyyi'),('el-Müseyyeb b\\. Hazn','Müseyyeb b. Hazn'),('eş-Şerîd b\\.','Şerîd b.'),
 ('şehid(?=$|[^\\w’]|ler|lik|ken)','şehit'),('Şehid(?=$|[^\\w’]|ler|lik|ken)','Şehit'),('Sagānî','Sâgānî'),('İlaç','İlâç'),('ilac','ilâc'),('İlac','İlâc'),('Îman$','Îmân'),('Îman(?=[”,.;])','Îmân'),
 ('el-Müstevrid','Müstevrid'),('Câriye','Cariye'),('câriye','cariye'))]
_L=re.compile(r"(?:(?<=[\w,;)] )|(?<=[^.?!…][’”] ))(Ensar|Muhacir)(’?)(?=\w*)")
def yazim(s):
    s=re.sub(r'illallah\b','illallâh',s)
    s=re.sub(r"(?<![\w’])kamet(i?)(?= )",r'kāmet\1',s)
    for a,b in D:
        if b!='kāmet':s=a.sub(b,s)
    s=_L.sub(lambda m:m[1].lower(),s)                       # cümle içinde: ensar, muhacir
    return re.sub(r"(?<![\w])Ensar’(?=\w)",'Ensar',s)       # cümle başında da kesmesiz
