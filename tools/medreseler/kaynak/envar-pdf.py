# Nûru'l-envâr ve Menâr PDF'i: cem-pdf.py'nin (iki renkli) düzenini değiştirmeden kullanır; yalnız kapak yazısı ayrıdır, soru ve cevap bölümü yoktur.
# kullanım (depo kökünden): CHROME=/opt/pw-browsers/chromium python3 tools/medreseler/kaynak/envar-pdf.py <envar|menar> [cilt]   (ciltler: <kitap>-unite/ciltler.txt)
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
A={'envar':('Nûru’l-envâr','نُورُ الْأَنْوَارِ فِي شَرْحِ الْمَنَارِ','Molla Cîven (ö. 1130/1718)'),'menar':('Menârü’l-envâr','مَنَارُ الْأَنْوَارِ','Ebü’l-Berekât en-Nesefî (ö. 710/1310)')}[K]
d('<section style="page-break-after:always"><h2 style="margin-bottom:12pt">','<section style="page-break-after:always;font-size:'+('10.2pt;line-height:1.48' if K=='envar' else '9.9pt;line-height:1.4')+'"><h2 style="margin-bottom:8pt">')   # mukaddimenin son satırı tek başına yeni sayfaya düşmesin
d('style="margin-top:14pt"','style="margin-top:5pt"')
sys.argv=[p,K,*A,*c];__file__=p
exec(compile(s,p,'exec'))
