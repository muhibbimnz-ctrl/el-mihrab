# Vaaz üretici: tools/vaaz/v*.py içindeki verilerden data/vaaz/<id>.html ve data/vaaz/liste.json üretir.
# Kullanım: python3 tools/vaaz/yap.py
import json, os, sys, hashlib, importlib.util, html as H
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dagit import dagit
KOK = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(KOK, 'data', 'vaaz')

HAMD_AR = 'الْحَمْدُ لِلّٰهِ رَبِّ الْعَالَمِينَ، وَالصَّلَاةُ وَالسَّلَامُ عَلَى سَيِّدِنَا مُحَمَّدٍ وَعَلَى آلِهِ وَصَحْبِهِ أَجْمَعِينَ. أَمَّا بَعْدُ:'
HAMD_TR = 'Hamd, âlemlerin Rabbi Allah’a mahsustur. Salât ve selâm Efendimiz Muhammed’e, âline ve bütün ashâbına olsun.'
SON_AR = 'وَصَلَّى اللّٰهُ عَلَى سَيِّدِنَا مُحَمَّدٍ وَعَلَى آلِهِ وَصَحْبِهِ وَسَلَّمَ، وَالْحَمْدُ لِلّٰهِ رَبِّ الْعَالَمِينَ.'

MUBAREK = {'uc-aylar', 'ramazan', 'kurban', 'cuma', 'hac'}   # kandil ve mübarek gün/gece listesinde de gösterilenler
def e(s): return H.escape(s, quote=False)
def ar(s, c='ar'): return f'<p class="{c}">{e(s)}</p>'
def mt(s): return f'<p class="mt">{e(s)}</p>'
def ky(s): return f'<p class="ky">{e(s)}</p>' if s else ''
def p(s, bas=None): return f'<p>{"<b>"+e(bas)+"</b> " if bas else ""}{e(s)}</p>'

def hitap(x):
    n = (x.get('nasihat') or x.get('hitap') or '').strip()
    if not n:
        raise SystemExit(f'HATA: nasihat paragrafı boş -> {x.get("ref", "?")}')
    return f'<p class="vz-ozet">{e(n)}</p>'

def cikarim(x):
    return ''.join(f'<p class="vz-ders"><b>Çıkarım:</b> {e(d)} <i>({e(k)})</i></p>' for d, k in x.get('ders', []))

def gecis(x):
    return f'<p>{e(x["gecis"])}</p>' if x.get('gecis') else ''

def ayet(a):
    t = gecis(a) + ar('﴿' + a['ar'] + '﴾', 'ar ayet') + mt('“' + a['meal'] + '”') + ky(a['ref'])
    t += p(a['tefsir'], 'Tefsir.') + ky(a.get('tky', ''))
    return t + hitap(a) + cikarim(a)

def hadis(h, n):
    t = f'<h3>{["Birinci","İkinci","Üçüncü","Dördüncü","Beşinci","Altıncı"][n]} Hadis</h3>'
    t += gecis(h) + ar(h['ar']) + mt(h['meal']) + ky(h['ref'])
    bas = 'Sebeb-i vürûd ve şerh.' if h.get('sebeb') else 'Şerh.'
    if h.get('serh'): t += p(h['serh'], bas) + ky(h.get('sky', ''))
    return t + hitap(h) + cikarim(h)

def beyitler(f, sinif='fa'):
    t = f'<h3>{e(f["bas"])}</h3><div class="{sinif}">' + ''.join(f'<p>{e(a)}<br>{e(b)}</p>' for a, b in f['beyit']) + '</div>'
    t += f'<p class="mt">{"<br>".join(e(x) for x in f["tr"])}</p>' + ky(f['ky'])
    return t + (p(f['aciklama'], 'Açıklama.') if f.get('aciklama') else '')

def dersler(L):
    return ('<h2>Âyet ve Hadislerden Çıkarılan Dersler</h2><ol>'
            + ''.join(f'<li>{e(x)} <i>({e(d)})</i></li>' for x, d in L) + '</ol>')

def nasil(n):
    t = f'<h2>{e(n["bas"])}</h2>' + (p(n['giris']) if n.get('giris') else '')
    t += '<ol>' + ''.join(f'<li>{e(x)}</li>' for x in n['adim']) + '</ol>' + ky(n.get('ky', ''))
    return t

def kisalt(v, k):
    for yol, yeni in k.items():
        *ust, son = yol.split('.')
        d = v
        for a in ust: d = d[int(a)] if a.isdigit() else d[a]
        if yeni is None: d.pop(son, None) if isinstance(d, dict) else None
        else: d[int(son) if son.isdigit() else son] = yeni

def vaaz(v, sira):
    ust = f'Ramazan Vaazları · {v["gun"]}. gün' if v.get('grup') == 'ramazan' else f'Vaaz · {sira}'
    o = [f'<header class="vz-bas"><div class="vz-et">{e(ust)}</div><h1>{e(v["b"])}</h1></header>']
    hm = v.get('hamd', (HAMD_AR, HAMD_TR))
    o.append('<section class="vz-giris">' + ar(hm[0]) + mt(hm[1]) + ''.join(p(x, 'Muhterem Müminler!' if i == 0 else None) for i, x in enumerate(v['giris'].split('\n')))
             + f'<p class="vz-ozet"><b>Bu vaazda:</b> {e(v["konu"])}</p></section>')
    o.append('<h2>Birinci Bölüm</h2><h3>Âyet-i Kerîme</h3>' + ayet(v['a1']))
    for i, h in enumerate(v['h1']): o.append(hadis(h, i))
    if v.get('soz'):
        o.append('<h3>Selefin Sözleri</h3>')
        for s in v['soz']: o.append(ar(s[0]) + mt(s[1]) + ky(s[2]))
    if v.get('menkibe'):
        m = v['menkibe']
        o.append(f'<h3>Menkıbe: {e(m[0])}</h3>' + ''.join(p(x) for x in m[1].split('\n')) + ky(m[2]))
    if v.get('siir'): o.append(beyitler(v['siir']))
    if v.get('fa'): o.append(beyitler(v['fa']))
    o.append('<h2>İkinci Bölüm</h2><h3>Âyet-i Kerîme</h3>' + ayet(v['a2']))
    for i, h in enumerate(v['h2']): o.append(hadis(h, i + len(v['h1'])))
    if v.get('dersler'): o.append(dersler(v['dersler']))   # dagit() sonrası boş kalır; çıkarımlar metinlerin altındadır
    if v.get('fikih'):
        o.append(f'<h2>{e(v["fikih_bas"])}</h2>' + ''.join(p(x) for x in v['fikih']))
    if v.get('nasil'): o.append(nasil(v['nasil']))
    o.append('<h2>Özet</h2><p><b>Aziz Kardeşlerim!</b> Bugün öğrendiklerimizi toparlayalım:</p><ul>'
             + ''.join(f'<li>{e(x)}</li>' for x in v['ozet']) + '</ul>')
    d = v['dua']
    o.append('<h2>Kapanış Duası</h2>' + ar(d[0]) + mt('“' + d[1] + '”') + ky(d[2]) + ar(SON_AR)
             + mt('Allah, Efendimiz Muhammed’e, âline ve ashâbına salât ve selâm eylesin. Hamd, âlemlerin Rabbi Allah’a mahsustur.'))
    return '\n'.join(o)

def yukle():
    L = []
    d = os.path.dirname(os.path.abspath(__file__))
    for fn in sorted(os.listdir(d), key=lambda f: (len(f), f)):
        if fn.startswith('v') and fn[1:-3].isdigit() and fn.endswith('.py'):
            sp = importlib.util.spec_from_file_location(fn[:-3], os.path.join(d, fn))
            m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
            L += m.V
    try:
        from ek import EK
    except ImportError:
        EK = {}
    try:
        from ders import DERS, EK2
    except ImportError:
        DERS, EK2 = {}, {}
    try:
        from gecis import GE
    except ImportError:
        GE = {}
    for v in L:
        g = GE.get(v['id'])
        if g:
            for k, t in zip([v['a1']] + v['h1'] + [v['a2']] + v['h2'], g): k['gecis'] = t
        x = dict(EK.get(v['id'], {}))
        kisalt(v, x.pop('kisalt', {}))
        v.update(x)
        for k, y in EK2.get(v['id'], {}).items():
            v[k] = (v.get(k) or []) + y if k == 'soz' else y
        if v['id'] in DERS: v['dersler'] = DERS[v['id']]
        if not 5 <= len(v.get('dersler') or []) <= 8:
            print('UYARI: dersler 5-8 madde değil ->', v['id'])
        dagit(v)
    return L

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    liste = []
    for i, v in enumerate(yukle(), start=1):
        h = vaaz(v, i)
        with open(os.path.join(OUT, v['id'] + '.html'), 'w', encoding='utf-8') as f: f.write(h)
        liste.append(dict(id=v['id'], b=v['b'], ozet=v['ozet_kisa'], etiket=v['etiket'], g=('ramazan' if v.get('grup') == 'ramazan' else 'gece' if v.get('grup') == 'gece' or v['id'] in MUBAREK else ''), s=hashlib.md5(h.encode()).hexdigest()[:8]))
    with open(os.path.join(OUT, 'liste.json'), 'w', encoding='utf-8') as f:
        json.dump(dict(vaazlar=liste), f, ensure_ascii=False, indent=1)
    print(len(liste), 'vaaz')
