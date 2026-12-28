# Yalnız bu kitap: pdf_serh.py'yi değiştirmeden çalıştırır; sorusuz ünitede (997) boş "Sorular" ve "Cevaplar" başlığını basmaz.
# kullanım: KAY=… CHROME=… python tools/medreseler/kaynak/minhactalib-pdf.py <cilt>   (depo kökünden)
import os,sys
p=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','pdf_serh.py');s=open(p,encoding='utf8').read()
for a,b in[("""h.append('<h3>Sorular</h3><ol>'+''.join(sr)+'</ol></section>')""","""h.append(('<h3>Sorular</h3><ol>'+''.join(sr)+'</ol>' if sr else '')+'</section>')"""),
    ("""+'<p><b>Sorular:</b> '+', '.join(f'{j+1}-{x[-1]}' for j,x in enumerate(z['s']))+'</p>' for i,z in enumerate(Z))""","""+('<p><b>Sorular:</b> '+', '.join(f'{j+1}-{x[-1]}' for j,x in enumerate(z['s']))+'</p>' if z['s'] else '') for i,z in enumerate(Z) if z['s'] or z['al'] or z.get('cv'))""")]:
    assert s.count(a)==1,a[:40];s=s.replace(a,b)
sys.argv=[p,'minhactalib','Minhâcü’t-tâlibîn','منهاج الطالبين','İmam Nevevî (ö. 676/1277)',sys.argv[1]];__file__=p
exec(compile(s,p,'exec'))
