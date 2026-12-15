#!/usr/bin/env python3
"""YouTube sesli kitap rafını kurar.
Girdi: tarayıcıda toplanan oynatma listeleri (JSON: [{id, ad, kanal, kurl, v:[[videoId, başlık, saniye]]}])
Çıktı: data/sesli/youtube.json (katalog) ve data/sesli/yt/<liste>.json (bölümler; kitap açılınca okunur)
Kullanım: python3 tools/sesli/yt_kur.py <ham.json> <repo>
"""
import json, re, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from yt_meta import M

ham, repo = sys.argv[1], sys.argv[2]
# liste başlığından düzgün çıkmayan Arapça/Farsça adlar
AD = {'PLWzzF688g_niAOdymoWp0k8L1HuKjcM4S':'مسند الإمام أحمد','PLWzzF688g_niBTBr1n2jXjF4Xzd36edNy':'سنن الدارمي',
 'PLWzzF688g_ngvs4jMDEfXN5Ut7Cj6QruL':'تهذيب سيرة ابن هشام','PLBOng7CIGmTqivHjHloEvxK9wb0kRaUbW':'تحفة الأنوار في نظم شمائل المختار',
 'PLwATx8yAxrL4VCGxXiO6TKKqfJjfSOOHH':'مقدمة ابن خلدون','PLBOng7CIGmTrslKdMtVx8Y02mrxRlVzs4':'التفسير والمفسرون',
 'PLWzzF688g_nhKuD6wOwQIxayLlDq_VN5L':'الروض المربع','PLBOng7CIGmTqo5mXwTjf6AEJ0HcufVcuC':'كتاب الصلاة',
 'PLNvXy9bR59R9kwHSDHDzO0svOZlSWSOjs':'الرسالة','PLBOng7CIGmToILBpt3_W1hmUe-t39Tfcn':'الكوكب الساطع نظم جمع الجوامع',
 'PLk44dUp36v3VEsheja_9GMZJ5J-jPuhVQ':'الاعتقاد','PLbbQeV1NR8-WOXUP3eyf6r2wV_R5wHvUc':'رسائل الإمام الغزالي',
 'PLlaVAVoP1AnI6kpGmzhGndrBjgwQEMYB4':'بحر الدموع','PLlaVAVoP1AnIB6jplmEvFDUdSGEIhweEL':'التذكرة في الوعظ',
 'PLlaVAVoP1AnK9m0HnIuON-kEXG9bTpN64':'التوابين','PLbbQeV1NR8-WLMShhTqyQBCUM72sZS-0W':'تهذيب الأخلاق',
 'PLbbQeV1NR8-Xb0v-awk1-13hscjv_VEhT':'الإشارات الإلهية','PLbbQeV1NR8-XZpZd1-ryWK8cvMKk-Uyvd':'مختارات من الشعر العربي',
 'PLbbQeV1NR8-XaCCXDOIo-RQm4GR_SBEPG':'مختارات من التراث العربي والإسلامي','PLlaVAVoP1AnI_YyjlaiqtaL2MFxE2glVm':'بداية الهداية',
 'PLY0ULVb-n8fRx2w22RPMvIdmzfG4K9S0J':'مثنوی معنوی — دفتر اول','PLnxoy70whE7pMESveF6qvUABQfnG3PDDC':'بوستان سعدی',
 'PLBOng7CIGmTo_gV414jcaDRFDHicItacf':'ملتقى الأبحر','PLBOng7CIGmTrLstqY10abnhNfX6ZHK3b2':'منهاج الطالبين وعمدة المفتين',
 'PLBOng7CIGmTr-_sOn6oVmdUhb1XbPcREJ':'الفروسية المحمدية','PLBOng7CIGmTq4Ng34aYDYGLNaTfAoRz9-':'إعلام الموقعين عن رب العالمين',
 'PLBOng7CIGmToK0cLICa3fL9fv6APERFxw':'صفة الصفوة'}
L = {x['id']: x for x in json.load(open(ham, encoding='utf-8'))}

def ar_temiz(s):
    s = re.sub(r'\s*(بصوت|بقراءة|قراءة الشيخ|للشيخ|للإمام|للحافظ|لابن|لشيخ الإسلام|للقاضي|للعلامة|لأبي|للسيد|لأبو)\b.*$', '', s)
    s = re.sub(r'^(قراءة صوتية (لكتاب|كتاب|لمتن)\s*:?\s*|الكتاب (الصوتي|المسموع)\s*\|\s*|كتاب مسموع\s*\|?\s*|كتاب\s+)', '', s)
    s = re.sub(r'\s*(كاملا|كاملاً|\(.*?\)|مسموع|-\s*عبد الرحمن.*)$', '', s).strip(' |-–')
    return s or None

def sayi(t):
    m = re.search(r'(\d+)\s*/\s*\d+', t) or re.search(r'(?:المجلس|الحلقة|الدرس|Bölüm|bölüm|Cilt)\s*(\d+)', t) or re.search(r'(\d+)', t)
    return int(m.group(1)) if m else None

os.makedirs(os.path.join(repo, 'data/sesli/yt'), exist_ok=True)
out, eksik = [], []
for pid, (raf, tr, y, dil) in M.items():
    x = L.get(pid)
    if not x or not x.get('v'):
        eksik.append(pid); continue
    V = [v for v in x['v'] if v[1] and not re.search(r'\[(Private|Deleted|Gizli|Silinmiş)', v[1], re.I)]
    a, b = sayi(V[0][1]), sayi(V[-1][1])
    if len(V) > 2 and a is not None and b is not None and a > b:
        V.reverse()
    if pid in AD:
        t = AD[pid]
    elif dil == 'ar':
        t = ar_temiz(x['ad']) or x['ad']
    elif dil == 'fa':
        t = re.sub(r'\s*[-–(].*$', '', x['ad']).strip() or x['ad']
    else:
        t, tr = tr, ''
    # bütün bölümlerde aynı olan baş kısmı (kitap adı) at
    T = [v[1].strip() for v in V]
    if len(T) > 2:
        on = os.path.commonprefix(T)
        m = max(on.rfind(' - '), on.rfind(' | '), on.rfind(' || '), on.rfind('| '))
        if m > 3:
            kes = m + 3 if on[m:m+3] in (' - ', ' | ') else m + 2
            T = [t[kes:].strip(' -|') or t for t in T]
    for v, t2 in zip(V, T): v[1] = t2
    json.dump([[v[0], v[1].strip(), v[2]] for v in V], open(os.path.join(repo, 'data/sesli/yt', pid + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    out.append({'yt': pid, 'r': raf, 't': t, 'tr': tr, 'y': y, 'dil': dil,
                'kanal': x.get('kanal', '').strip(), 'kurl': x.get('kurl', ''), 'n': len(V), 'sn': sum(v[2] for v in V)})

json.dump({'not': 'YouTube oynatma listeleri; ses uygulama içindeki YouTube oynatıcısından çalınır. Kaynak kanallar ? penceresinde listelenir.',
           'kitaplar': out}, open(os.path.join(repo, 'data/sesli/youtube.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print(len(out), 'kitap,', sum(k['n'] for k in out), 'bölüm; eksik:', eksik)
for k in out:
    print(k['r'], '|', k['t'], '|', k['tr'], '|', k['n'])
