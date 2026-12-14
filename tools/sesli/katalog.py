#!/usr/bin/env python3
"""el-Mihrâb · Sesli Kitaplık kataloğu
IslamHouse'un resmî, herkese açık API'sinden (api3.islamhouse.com) Arapça sesli kitapları ve
mütûn okumalarını toplar; ses dosyaları ve varsa kitabın PDF'i IslamHouse sunucusunda kalır,
uygulama yalnız bağlantı verir. Çıktı: data/sesli/katalog.json
Çalıştırma: python3 tools/sesli/katalog.py   (GitHub Actions: .github/workflows/sesli.yml)"""
import json, re, sys, time, os, urllib.request
from concurrent.futures import ThreadPoolExecutor

KEY = 'paV29H2gm56kvLPy'
B = f'https://api3.islamhouse.com/v3/{KEY}/main/'
OUT = os.path.join(os.path.dirname(__file__), '..', '..', 'data', 'sesli', 'katalog.json')

# (IslamHouse kategori source_id, raf kodu, Türkçe raf adı)
RAFLAR = [
    (81795,  'kitap',  'Sesli Kitaplar'),
    (278241, 'akaid',  'Akaid'),
    (296381, 'hadis',  'Hadis ve Sünnet'),
    (729179, 'fikih',  'Fıkıh'),
    (729178, 'usul',   'Usûl-i Fıkıh'),
    (729177, 'nahiv',  'Nahiv'),
    (729176, 'tecvid', 'Tecvid ve Kırâat'),
    (729175, 'tefsir', 'Tefsir'),
    (192529, 'mutun',  'Diğer Mütûn'),
]
SERH = re.compile(r'^\s*(شرح|التقريرات|التعليق|تعليق|حواشي|حاشية|دروس|درس|مقامات|منارات|أسهل طريقة|دورة|مجالس|تقريب|توضيح|فوائد)')

def get(u, tekrar=4):
    for i in range(tekrar):
        try:
            r = urllib.request.Request(u, headers={'User-Agent': 'el-Mihrab katalog (github.com/muhibbimnz-ctrl/el-mihrab)'})
            with urllib.request.urlopen(r, timeout=60) as f:
                return json.loads(f.read().decode('utf-8'))
        except Exception as x:
            if i == tekrar - 1:
                print('HATA', u, x, file=sys.stderr); return None
            time.sleep(2 + 3 * i)

def liste(d):
    if d is None: return []
    d = d.get('data', []) if isinstance(d, dict) else d
    return list(d.values()) if isinstance(d, dict) else (d or [])

def sayfalar(sablon):
    ilk = get(sablon.format(p=1))
    if not ilk: return []
    n = int((ilk.get('links') or {}).get('pages_number') or 1)
    out = liste(ilk)
    with ThreadPoolExecutor(6) as ex:
        for d in ex.map(lambda p: get(sablon.format(p=p)), range(2, n + 1)):
            out += liste(d)
    return out

HAREKE = re.compile('[ً-ْٰـ]')
def norm(s):
    s = HAREKE.sub('', s or '')
    s = re.sub(r'\[[^\]]*\]|\([^)]*\)', ' ', s)
    s = re.sub(r'قراءة صوتية|كتاب صوتي|مسموع|كتاب|متن', ' ', s)
    s = re.sub('[أإآ]', 'ا', s).replace('ة', 'ه').replace('ى', 'ي')
    s = re.sub(r'[^ء-ي ]', ' ', s)
    return re.sub(r'\s+', ' ', s).strip()

def bayt(s):
    m = re.match(r'([\d.]+)\s*(KB|MB|GB)', s or '', re.I)
    if not m: return 0
    return int(float(m.group(1)) * {'KB': 1024, 'MB': 1048576, 'GB': 1073741824}[m.group(2).upper()])

def main():
    kitaplar = {}
    for sid, kod, ad in RAFLAR:
        L = sayfalar(B + f'get-category-items/{sid}/audios/ar/ar/{{p}}/50/json')
        print(ad, len(L))
        for x in L:
            mp3 = [a for a in x.get('attachments') or [] if (a.get('extension_type') or '').upper() == 'MP3']
            if not mp3: continue
            k = kitaplar.get(x['id'])
            if k:
                if kod not in k['r']: k['r'].append(kod)
                continue
            pdf = next((a for a in x.get('attachments') or [] if (a.get('extension_type') or '').upper() == 'PDF'), None)
            kitaplar[x['id']] = {
                'id': x['id'], 't': (x.get('title') or '').strip(), 'd': (x.get('description') or '').strip(),
                'y': [p.get('title') for p in x.get('prepared_by') or [] if p.get('title')],
                'r': [kod], 'serh': bool(SERH.match(x.get('title') or '')),
                'o': {'exceptional': 4, 'critical': 3, 'high': 2, 'normal': 1}.get(x.get('importance_level'), 0),
                'z': x.get('add_date') or 0,
                'p': [{'d': (a.get('description') or '').strip(), 'u': a['url'], 's': bayt(a.get('size'))} for a in sorted(mp3, key=lambda a: a.get('order') or 0)],
                'pdf': {'u': pdf['url'], 's': bayt(pdf.get('size'))} if pdf else None,
            }
    # Seriler: "عطر المجالس [ قراءة صوتية ] [ 61 ] ..." gibi ayrı ayrı yüklenmiş meclisler tek kitapta toplanır
    SERI = re.compile(r'^(.*?\S)\s*\[\s*(\d+)\s*\]\s*(.*)$')
    gr = {}
    for k in kitaplar.values():
        m = SERI.match(k['t'])
        if m: gr.setdefault(m.group(1), []).append((int(m.group(2)), m.group(3).strip(' -'), k))
    for taban, L in gr.items():
        if len(L) < 2: continue
        L.sort(key=lambda x: x[0])
        ana = L[0][2]
        yeni = dict(ana)
        yeni['t'] = taban.strip()
        yeni['p'] = []
        yeni['r'] = []
        for n, ad, k in L:
            for i, pr in enumerate(k['p']):
                yeni['p'].append({'d': (f'{n}. ' + (ad or pr['d'])) if len(k['p']) == 1 else f"{n}. {ad} — {pr['d']}", 'u': pr['u'], 's': pr['s']})
            for r in k['r']:
                if r not in yeni['r']: yeni['r'].append(r)
            yeni['pdf'] = yeni['pdf'] or k['pdf']
            yeni['o'] = max(yeni['o'], k['o']); yeni['z'] = max(yeni['z'], k['z'])
            del kitaplar[k['id']]
        yeni['d'] = ana['d']
        kitaplar[yeni['id']] = yeni
    if not kitaplar:
        print('Hiç kitap gelmedi; eski katalog korunuyor.'); sys.exit(1)
    # PDF'i olmayanlar: aynı adlı Arapça kitabın PDF'i (IslamHouse kitaplar bölümü)
    eksik = [k for k in kitaplar.values() if not k['pdf']]
    if eksik:
        K = sayfalar(B + 'books/ar/ar/{p}/50/json'); print('kitap listesi', len(K))
        M = {}
        for b in K:
            pdf = next((a for a in b.get('attachments') or [] if (a.get('extension_type') or '').upper() == 'PDF'), None)
            n = norm(b.get('title'))
            if pdf and len(n) >= 4 and n not in M:
                M[n] = {'u': pdf['url'], 's': bayt(pdf.get('size')), 'b': b['id']}
        for k in eksik:
            n = norm(k['t'])
            if len(n) >= 4 and n in M: k['pdf'] = M[n]
    for k in kitaplar.values():
        k['t'] = re.sub(r'\s*\[\s*(كتاب صوتي|قراءة صوتية)\s*\]', '', k['t']).strip() or k['t']
    L = sorted(kitaplar.values(), key=lambda k: (k['serh'], -k['o'], -k['z']))
    out = {'guncelleme': time.strftime('%Y-%m-%d'), 'kaynak': 'IslamHouse.com (api3.islamhouse.com)',
           'raflar': [[k, a] for _, k, a in RAFLAR], 'kitaplar': L}
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, 'w', encoding='utf-8') as f:
        json.dump(out, f, ensure_ascii=False, separators=(',', ':'))
    print('toplam', len(L), 'metinli', sum(1 for k in L if k['pdf']), 'şerh', sum(1 for k in L if k['serh']))

if __name__ == '__main__':
    main()
