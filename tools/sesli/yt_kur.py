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
AD = {
 'PLTymg9WNM4oG6CoW5x3Jw5uul2Bf48os_':'الموطأ',
 'PLTymg9WNM4oGb7U33Kvn7kXsL2WMKshXp':'سنن الترمذي',
 'PLBMOXDNU0V13KBb3GVbwX2HvudMCgPHMB':'النبذة الكافية في أصول الدين',
 'PLWb46SkdSbavxOVooLG5dqaAgd7OKkYRe':'أدب الدنيا والدين',
 'PL9Ke6kfIbQ-kq6-dlS_w-EYATbgtevagE':'ميزان العمل',
 'PLPtNU9YqUuxQZqe-D1hqkb245WE7S3_es':'منهاج العابدين إلى جنة رب العالمين',
 'PL9Ke6kfIbQ-lgO0DM9gzhC5CjXp0qCE2t':'المنقذ من الضلال',
 'PLVbOuuhknjRihRi2nt3kVKFXLlVo99KnU':'تلبيس إبليس',
 'PL3Mj5P3DdTL83qt9Lw_Zilmj0HAYr-tpJ':'أخبار الحمقى والمغفلين',
 'PLBOng7CIGmTplVCZ6VdscuZLnOq6BOglV':'الداء والدواء',
 'PLVFjcWkeY7bBsYbUjV59w_3p6mqG_u2_i':'حادي الأرواح إلى بلاد الأفراح',
 'PLZ4CI9E5uhpzRjZPEv5w4WlhNqPeG1mfs':'أدب الكاتب',
 'PL5u9gQWZk0GxGn6RnYhEt9emO2IqW5WV0':'رسائل الجاحظ',
 'PLBOng7CIGmTodenT3HeYBLeT1aB1t_mDa':'تفسير الجلالين',
 'PLBOng7CIGmTp2_OO0uEjntwT9jODTFhdk':'جامع البيان عن تأويل آي القرآن',
 'PLBOng7CIGmTqID6RpXwxuoeWW2DtlQMwD':'عمدة الأحكام',
 'PLUNfO9SX-2UF4sKBt_EdUwGjqN66roFJM':'صحيح البخاري',
 'PLk44dUp36v3XOhqz-TKFy7397IbrQ0iei':'مختصر القدوري',
 'PLQtPEQcFOMBad06ZSOr5joNBegGeOqBZP':'المختار للفتوى',
 'PLnM9KH0hFvecgzCGP5lbexrNjjReQ6UCq':'عجائب الآثار في التراجم والأخبار',
 'PLBOng7CIGmTq6mqGS6kvPal9WirIvp6eX':'زاد المعاد في هدي خير العباد',
 'PLBOng7CIGmTpG3NZaah9frSM5Gxud_15v':'طريق الهجرتين وباب السعادتين',
 'PLBOng7CIGmTpjrcDsJLio0P3QdxosnYVu':'الأذكار',
 'PLsXI4lGGSQ2WH2u6a0RrYm8U9cp5BAVVr':'التبيان في آداب حملة القرآن',
 'PL1vjzgMwtyW4VVHL0KbKIWW1lFafIjwHR':'مقدمة المجموع شرح المهذب',
 'PL1jlYHqHiwBHvOq2_h9b9Rr6yF_HLm_4Y':'مصیبت\u200cنامه',
 'PL1jlYHqHiwBEC-pQLNnyggpcPiQFNLLSR':'الهی\u200cنامه',
 'PLBOng7CIGmTrkVHqXByTnHWVaZPtoflDM':'زاد المستقنع في اختصار المقنع','PLWzzF688g_niAOdymoWp0k8L1HuKjcM4S':'مسند الإمام أحمد','PLWzzF688g_niBTBr1n2jXjF4Xzd36edNy':'سنن الدارمي',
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
 'PLBOng7CIGmToK0cLICa3fL9fv6APERFxw':'صفة الصفوة',
 'PLFBd1qlnXdtl-uL1cVTDdB3DkhlmNteKs':'سير أعلام النبلاء','PLFBd1qlnXdtmcxowmLkY_TCBV12Rlz1o4':'دلائل الإعجاز','PLFBd1qlnXdtkU7QS1Sc8-n1rge6Rc8VU7':'بداية المجتهد ونهاية المقتصد',
 'PLFBd1qlnXdtn0tMg2PQHIMcO7BJP797QS':'التذكرة بأحوال الموتى وأمور الآخرة','PLFBd1qlnXdtn5HNSteyT-i1pKN90tJsm9':'جواهر الأدب','PLFBd1qlnXdtkQHNukvxOfyx3xakomieG2':'فتح الباري — كيف كان بدء الوحي',
 'PLzNewq_4vfDjtc5F8YWtdXLmUK462YscK':'العزلة','PLzNewq_4vfDg3E0VZkcGTqXjuaeg86O8s':'رحلة ابن جبير','PLzNewq_4vfDgu0hn8OzGvCWOIkCraYGLh':'الطب الروحاني',
 'PLzNewq_4vfDhD8dGtdHs73qQSx5B6fAQe':'تسهيل النظر وتعجيل الظفر','PLzNewq_4vfDjLmoYYjK8_9Sq-jnGEQwnf':'الهوامل والشوامل','PLzNewq_4vfDi37Udv9EH4AVewTiT4zBtf':'طوق الحمامة',
 'PLzNewq_4vfDhQQ8Oms0cQRIWb7dT6k41q':'المكافأة وحسن العقبى','PLzNewq_4vfDgAUXkw2Lwg1moYuDp5mpqm':'العقد الفريد','PLzNewq_4vfDh7gshLUgMbslTGt_ENOxXM':'آداب المؤاكلة',
 'PLzNewq_4vfDiCKeuyHl15AK7cgzAaZHtL':'الرحلة الورثيلانية','PLyQJn2lI4gjPfs4XYLxkfHdPOU4m6BZ38':'مروج الذهب ومعادن الجوهر — الجزء الأول','PLyQJn2lI4gjN5Ez0ko8hhvT88lOT2DYSc':'مروج الذهب ومعادن الجوهر — الجزء الثاني',
 'PLyQJn2lI4gjOeEFYmj77B8104wEYoY2-9':'تحفة النظار في غرائب الأمصار','PLyQJn2lI4gjNuakvkytzwPP_omkCWXsTu':'آثار البلاد وأخبار العباد','PLyQJn2lI4gjOIfnfDRsOtfJfbTpnWDJZz':'عجائب المخلوقات وغرائب الموجودات',
 'PLyQJn2lI4gjOvvXStgAKOLC_tCgoajZnp':'هواتف الجنان','PLyQJn2lI4gjOKYt4QB6DayuY8HlaumGl6':'رحلة السيرافي','PLyQJn2lI4gjMGbAgLBsFOk37RKJzshSFU':'تحفة الألباب ونخبة الإعجاب',
 'PLKpkWh3ZAKTf7Hq3vxNBde-GCBkFruD_t':'الكبائر','PLKpkWh3ZAKTcOehqqHaq7COE2oPCoDV3r':'الفصول في سيرة الرسول','PLKpkWh3ZAKTcGJPFKPEo-tgg-MkAgo7iX':'الفرقان بين أولياء الرحمن وأولياء الشيطان',
 'PLifFQTPKUPUblt0FB_mdlFO3uUb_B2Dwc':'مختصر منهاج القاصدين','PLYh0SJhKwDYWKkcRud82Ize7oT3H0WNgo':'مقامات الحريري','PLYh0SJhKwDYWfJBvyKHm3_WE-4Y1keyiY':'البصائر والذخائر — المقدمات',
 'PLpksBTxBQ1DMtsQ7KpJaLGDgfJkmZOoNC':'السيرة النبوية لابن هشام — الجزء الأول','PLpksBTxBQ1DMA7RKJ8u3xJTWncxPumfn8':'السيرة النبوية لابن هشام — الجزء الثاني','PLVVOZNuI82V3zBWiQDjMOPN69nM7wtm7O':'البيان والتبيين — الجزء الأول',
 'PLKRCTbflShD0djeBkaVIFIGsyx_Z0GmPf':'تنبيه الغافلين','PLGd0DKnjuIdnIoWKlUm0W8n6gWrV5G0yc':'قصص الأنبياء','PLpVb9YV6shLvaMdgUNL9X4kqh0TFf8GRx':'لقط المرجان في أحكام الجان',
 'PLGCiLOFiN_OBYULm4XYwsMI2511VB8wnj':'شاهنامه فردوسی','PLNmBnq5VF0up9xJ2j-PMhhGX8Y_AMr9Wx':'دیوان حافظ','PLmxc_NtHXUy9VNJnaxR94tx68DVgVYN41':'منطق‌الطیر','PLa3h3dKrIqpsE655PE8Vq7L89zbsLZ9Cq':'تذکرةالاولیاء','PLUiH34A38PHzvAnuumcDdPBeluyfSodSb':'قابوس‌نامه'}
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
    V = [v for v in x['v'] if v[1] and not re.search(r'\[(Private|Deleted|Gizli|Silinmiş)|هام جدا|إعلان', v[1], re.I)]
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
