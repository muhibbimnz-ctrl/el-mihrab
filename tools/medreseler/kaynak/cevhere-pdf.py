# Cevhere, İthâf ve Tuhfe PDF'i: cem-pdf.py'nin (iki renkli) düzenini değiştirmeden kullanır; yalnız kapak yazısı ayrıdır, soru ve cevap bölümü yoktur. envar-pdf.py'den uyarlandı.
# kullanım (depo kökünden): CHROME=/opt/pw-browsers/chromium python3 tools/medreseler/kaynak/cevhere-pdf.py <cevhere|ithafmurid|tuhfemurid> [cilt]   (ciltler: <kitap>-unite/ciltler.txt)
import os,sys
p=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','cem-pdf.py');s=open(p,encoding='utf8').read();K=sys.argv[1];c=sys.argv[2:3]
def d(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:60]);s=s.replace(a,b)
s=s.replace("'cem'",f"'{K}'")
d("<p>Harekeli metin, tercüme, geniş şerh, temrinler ve sorular</p>","<p>Harekeli metin, tercüme ve izah</p>"+(f"<p>{c[0]}. cilt</p>" if c else ''))
d("h.append('<h3>Sorular</h3><ol>'+''.join(sr)+'</ol></section>')","h.append('</section>')")
i=s.index("h.append('<section class=\"b cv\"><h2>Cevaplar</h2>'");j=s.index('\n',i);s=s[:i]+'pass'+s[j:]
d("Hareke, tercüme ve şerh","Hareke, tercüme ve izah")
d('<div class="by ar"><span>{a}</span><span>{b}</span></div>','<div class="by ar{" nb" if a[0]=="(" else ""}"><span>{a}</span><span>{b}</span></div>',2)   # şerhte ( ) içindeki beyit Lekānî'nindir, nazım renginde basılır
d('.tk td:last-child{white-space:nowrap}','.tk td:last-child{white-space:normal}')   # mukaddimede “Yanında geçen akaid kitabı” sütunu uzundur
A={'cevhere':('Cevheretü’t-tevhîd','جَوْهَرَةُ التَّوْحِيدِ','İbrâhîm el-Lekānî (ö. 1041/1631)'),'ithafmurid':('İthâfü’l-mürîd','إِتْحَافُ الْمُرِيدِ بِجَوْهَرَةِ التَّوْحِيدِ','Abdüsselâm el-Lekānî (ö. 1078/1668)'),'tuhfemurid':('Tuhfetü’l-mürîd','تُحْفَةُ الْمُرِيدِ عَلَى جَوْهَرَةِ التَّوْحِيدِ','İbrâhîm el-Bâcûrî (ö. 1277/1860)')}[K]
sys.argv=[p,K,*A,*c];__file__=p
exec(compile(s,p,'exec'))
