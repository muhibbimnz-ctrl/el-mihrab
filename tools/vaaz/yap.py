# Vaaz üretici: tools/vaaz/v*.py içindeki verilerden data/vaaz/<id>.html ve data/vaaz/liste.json üretir.
# Kullanım: python3 tools/vaaz/yap.py
import json, os, sys, importlib.util, html as H
KOK = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(KOK, 'data', 'vaaz')

HAMD_AR = 'الْحَمْدُ لِلّٰهِ رَبِّ الْعَالَمِينَ، وَالصَّلَاةُ وَالسَّلَامُ عَلَى سَيِّدِنَا مُحَمَّدٍ وَعَلَى آلِهِ وَصَحْبِهِ أَجْمَعِينَ. أَمَّا بَعْدُ:'
HAMD_TR = 'Hamd, âlemlerin Rabbi Allah’a mahsustur. Salât ve selâm Efendimiz Muhammed’e, âline ve bütün ashâbına olsun.'
SON_AR = 'وَصَلَّى اللّٰهُ عَلَى سَيِّدِنَا مُحَمَّدٍ وَعَلَى آلِهِ وَصَحْبِهِ وَسَلَّمَ، وَالْحَمْدُ لِلّٰهِ رَبِّ الْعَالَمِينَ.'

def e(s): return H.escape(s, quote=False)
def ar(s, c='ar'): return f'<p class="{c}">{e(s)}</p>'
def mt(s): return f'<p class="mt">{e(s)}</p>'
def ky(s): return f'<p class="ky">{e(s)}</p>' if s else ''
def p(s, bas=None): return f'<p>{"<b>"+e(bas)+"</b> " if bas else ""}{e(s)}</p>'

def ayet(a):
    t = ar('﴿' + a['ar'] + '﴾', 'ar ayet') + mt('“' + a['meal'] + '”') + ky(a['ref'])
    t += p(a['tefsir'], 'Tefsir.') + ky(a.get('tky', ''))
    return t

def hadis(h, n):
    t = f'<h3>{["Birinci","İkinci","Üçüncü","Dördüncü","Beşinci","Altıncı"][n]} Hadis</h3>'
    t += ar(h['ar']) + mt(h['meal']) + ky(h['ref'])
    bas = 'Sebeb-i vürûd ve şerh.' if h.get('sebeb') else 'Şerh.'
    t += p(h['serh'], bas) + ky(h.get('sky', ''))
    return t

def vaaz(v, sira):
    o = [f'<header class="vz-bas"><div class="vz-et">Vaaz · {sira}</div><h1>{e(v["b"])}</h1></header>']
    o.append('<section class="vz-giris">' + ar(HAMD_AR) + mt(HAMD_TR) + p(v['giris'], 'Muhterem Müminler!')
             + f'<p class="vz-ozet"><b>Bu vaazda:</b> {e(v["konu"])}</p></section>')
    o.append('<h2>Birinci Bölüm</h2><h3>Âyet-i Kerîme</h3>' + ayet(v['a1']))
    for i, h in enumerate(v['h1']): o.append(hadis(h, i))
    if v.get('soz'):
        o.append('<h3>Selefin Sözleri</h3>')
        for s in v['soz']: o.append(ar(s[0]) + mt(s[1]) + ky(s[2]))
    if v.get('menkibe'):
        m = v['menkibe']
        o.append(f'<h3>Menkıbe: {e(m[0])}</h3>' + ''.join(p(x) for x in m[1].split('\n')) + ky(m[2]))
    if v.get('fa'):
        f = v['fa']
        o.append(f'<h3>{e(f["bas"])}</h3><div class="fa">' + ''.join(f'<p>{e(a)}<br>{e(b)}</p>' for a, b in f['beyit']) + '</div>'
                 + f'<p class="mt">{"<br>".join(e(x) for x in f["tr"])}</p>' + ky(f['ky']) + p(f['aciklama'], 'Açıklama.'))
    o.append('<h2>İkinci Bölüm</h2><h3>Âyet-i Kerîme</h3>' + ayet(v['a2']))
    for i, h in enumerate(v['h2']): o.append(hadis(h, i + len(v['h1'])))
    if v.get('fikih'):
        o.append(f'<h2>{e(v["fikih_bas"])}</h2>' + ''.join(p(x) for x in v['fikih']))
    o.append('<h2>Özet</h2><p><b>Aziz Kardeşlerim!</b> Bugün öğrendiklerimizi toparlayalım:</p><ul>'
             + ''.join(f'<li>{e(x)}</li>' for x in v['ozet']) + '</ul>')
    d = v['dua']
    o.append('<h2>Kapanış Duası</h2>' + ar(d[0]) + mt('“' + d[1] + '”') + ky(d[2]) + ar(SON_AR)
             + mt('Allah, Efendimiz Muhammed’e, âline ve ashâbına salât ve selâm eylesin. Hamd, âlemlerin Rabbi Allah’a mahsustur.'))
    return '\n'.join(o)

def yukle():
    L = []
    d = os.path.dirname(os.path.abspath(__file__))
    for fn in sorted(os.listdir(d)):
        if fn.startswith('v') and fn.endswith('.py'):
            sp = importlib.util.spec_from_file_location(fn[:-3], os.path.join(d, fn))
            m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
            L += m.V
    return L

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    liste = [dict(id='dua', b='Dua: Kulun Rabbine Açılan Kapı', ozet='Allah dua edene yakındır; hiçbir dua karşılıksız kalmaz. Acelecilik, ümitsizlik ve haram lokma duanın önündeki perdelerdir.',
                  etiket=['dua', 'duâ', 'niyaz', 'yakarış', 'münacat'])]
    for i, v in enumerate(yukle(), start=2):
        with open(os.path.join(OUT, v['id'] + '.html'), 'w', encoding='utf-8') as f: f.write(vaaz(v, i))
        liste.append(dict(id=v['id'], b=v['b'], ozet=v['ozet_kisa'], etiket=v['etiket']))
    with open(os.path.join(OUT, 'liste.json'), 'w', encoding='utf-8') as f:
        json.dump(dict(vaazlar=liste), f, ensure_ascii=False, indent=1)
    print(len(liste), 'vaaz')
