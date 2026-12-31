# Bidâyetü'l-müctehid PDF'i: mesarik-pdf.py'nin (sorusuz kitap) düzenini değiştirmeden kullanır; yalnız künye, "Mezhep notu" adı ve cilt yazısı ayrıdır.
# kullanım: CHROME=/opt/pw-browsers/chromium python3 tools/medreseler/kaynak/bidaye-pdf.py <cilt>   (depo kökünden; ciltler: bidaye-unite/ciltler.txt)
import os,sys
p=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','mesarik-pdf.py');s=open(p,encoding='utf8').read();c=sys.argv[1]
def d(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:60]);s=s.replace(a,b)
s=s.replace("'mesarik'","'bidaye'")
d("Tahkik ve tercüme bizim çalışmamızdır; şerh, Atûfî’nin Keşfü’l-Meşârik’inden kısaltıldı.","Tercüme ve şerh el-Mihrâb’da hazırlandı. Âyetler mushaftan alındı; şerhin ve dipnotların kaynakları her öbeğin altındadır.")
d("('kd','Kaide ve istisna')","('kd','Mezhep notu')")
d("""f'<div class="q {t}{" rk"*RZ}"><b class="h">{ad_(t,b)}</b>'""","""f'<div class="q {t}{" rk"*(RZ and t!="kd")}{" mzn"*(t=="kd")}"><b class="h">{b if t=="kd" else ad_(t,b)}</b>'""")
d("<p>Harekeli metin, tercüme ve şerh</p>",f"<p>Harekeli metin, tercüme ve şerh</p><p>{c}. cilt</p>")
d("css+='.ozt","css+='.q.mzn{background:none;padding:0 0 0 31pt;margin:0 0 6pt}.q.mzn b.h{font:700 9pt/1.5 Sa;margin-bottom:1pt}.q.mzn p{orphans:3;widows:2}.ic a{gap:10pt}.ic a .ar{flex:none;max-width:50%}'\ncss+='.ozt")
sys.argv=[p,'bidaye','Bidâyetü’l-müctehid','بداية المجتهد ونهاية المقتصد','İbn Rüşd (ö. 595/1198)',c];__file__=p
exec(compile(s,p,'exec'))
