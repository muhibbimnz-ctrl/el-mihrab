"""Binâ › Bâblar cetveli (medrese tertibi) → data/kitap/bina_cetvel.json
Çalıştır: cd tools/calisma && python3 bina_cetvel.py
Vezin, mevzûn (misal) ve ziyade harfleri Binâ matnından (data/kitap/bina.json) alınmıştır;
paragraf künyesi her bâbda «ref» alanındadır. Kısa muhtelife motorlardan (medrese.js Emsile motoru,
sarf.py) üretilir."""
import json, os
from ortak import motor
import sarf

D = os.path.dirname(os.path.abspath(__file__))
K = json.load(open(os.path.join(D, '../../data/kitap/bina.json'), encoding='utf8'))

def mh_mucerred(kok, bab, masdar, lazim):
    m = motor([(kok, bab)])[(kok, bab)]
    s = {x['key']: x for x in m['liste']}
    g = lambda k, si=None: (s[k]['rows'][0] if si is None else next(r for r in s[k]['rows'] if r['si'] == si))['f']
    out = [['mâzî', g('mazi')], ['muzâri‘', g('muz')], ['masdar', masdar], ['ism-i fâil', g('fail')]]
    if bab == 6: out[3] = ['sıfat-ı müşebbehe', 'حَسَنٌ' if kok == 'حسن' else g('fail')]   # tab‘î bâbda vasıf sıfat-ı müşebbehe ile gelir
    if not lazim: out.append(['ism-i mef‘ûl', g('meful')])
    out += [['emr-i hâzır', g('emr', 7)], ['nehy-i hâzır', g('nehy', 7)]]
    return out

def mh_mezid(bk, kok):
    if bk in sarf.NAKIS:
        b = sarf.NAKIS[bk]; c = sarf.cekN(bk, kok); em = dict(c['emr'])[7]
        nehy = 'لَا تَ' + em[2:] if bk == 'islenka' else 'لَا تُ' + em if bk == 'selka' else 'لَا تَ' + em
        out = [['mâzî', c['mazi'][0][1]], ['muzâri‘', c['muz'][0][1]], ['masdar', ' / '.join(c['masdar'])], ['ism-i fâil', c['fail']]]
        return out + [['emr-i hâzır', em], ['nehy-i hâzır', nehy]], b['lazim']
    b = sarf.B[bk]; c = sarf.cek2(bk, kok)
    out = [['mâzî', c['mazi'][0][1]], ['muzâri‘', c['muz'][0][1]], ['masdar', ' / '.join(c['masdar'])], ['ism-i fâil', c['fail']]]
    if c.get('meful'): out.append(['ism-i mef‘ûl', c['meful']])
    out += [['emr-i hâzır', dict(c['emr'])[7]], ['nehy-i hâzır', dict(c['nehy'])[7]]]
    return out, b['lazim']

ASL3, ASL4 = 'فَعَلَ (sülâsî mücerred)', 'فَعْلَلَ (rubâî mücerred, دَحْرَجَ)'
# (anahtar, mevzûn kökü, ziyade harfleri — matndaki «alâmet»ten, matn künyesi)
SULASI_MEZID = [
 ('bir harf ziyadeli', [('ifal', 'كرم', 'Başta hemze', '1.1'), ('tefil', 'فرح', 'Fâ ile ayn arasında ayn cinsinden bir harf (ayn şeddeli olur)', '1.2'),
                        ('mufaale', 'قتل', 'Fâ ile ayn arasında elif', '1.3')]),
 ('iki harf ziyadeli', [('infial', 'كسر', 'Başta hemze ve nûn', '1.5'), ('iftial', 'جمع', 'Başta hemze; fâ ile ayn arasında tâ', '1.6'),
                        ('ifilal', 'حمر', 'Başta hemze; sonda lâm cinsinden bir harf', '1.7'), ('tefaul', 'كلم', 'Başta tâ; fâ ile ayn arasında ayn cinsinden bir harf', '1.8'),
                        ('tefaaul', 'بعد', 'Başta tâ; fâ ile ayn arasında elif', '1.9')]),
 ('üç harf ziyadeli', [('istifal', 'خرج', 'Başta hemze, sîn ve tâ', '1.11'), ('ifiial', 'عشب', 'Başta hemze; ayn ile lâm arasında vâv ve ayn cinsinden bir harf', '1.12'),
                       ('ifivval', 'جلذ', 'Başta hemze; ayn ile lâm arasında iki vâv', '1.13'), ('ifilal2', 'حمر', 'Başta hemze; ayn ile lâm arasında elif; sonda lâm cinsinden bir harf', '1.14')]),
]
RUBAI_MEZID = [('tefalul', 'دحرج', 'Başta tâ', '3.0'), ('ifinlal', 'حرجم', 'Başta hemze; ayn ile birinci lâm arasında nûn', '3.1'),
               ('ifillal', 'قشعر', 'Başta hemze; sonda ikinci lâm cinsinden bir harf', '3.2')]
MULHAK = [
 ('Mülhak bi-dahrece (rubâî mücerrede mülhak)', 'فَعْلَلَ — دَحْرَجَ', [
   ('fevale', 'حقل', 'Fâ ile ayn arasında vâv', '2.2'), ('feyale', 'بطر', 'Fâ ile ayn arasında yâ', '2.3'), ('favele', 'جهر', 'Ayn ile lâm arasında vâv', '2.4'),
   ('fayele', 'عثر', 'Ayn ile lâm arasında yâ', '2.5'), ('celbebe', 'جلب', 'Sonda lâm cinsinden bir harf', '2.6'), ('selka', 'سلق', 'Sonda yâ', '2.7')]),
 ('Mülhak bi-tedahrece (rubâî mezîde mülhak)', 'تَفَعْلَلَ — تَدَحْرَجَ', [
   ('tecelbebe', 'جلب', 'Başta tâ; sonda lâm cinsinden bir harf', '3.3'), ('tefevul', 'جرب', 'Başta tâ; fâ ile ayn arasında vâv', '3.4'),
   ('tefeyul', 'شطن', 'Başta tâ; fâ ile ayn arasında yâ', '3.5'), ('tefavul', 'رهك', 'Başta tâ; ayn ile lâm arasında vâv', '3.6'), ('teselka', 'سلق', 'Başta tâ; sonda yâ', '3.7')]),
 ('Mülhak bi-ihrancema (rubâî mezîde mülhak)', 'اِفْعَنْلَلَ — اِحْرَنْجَمَ', [
   ('ifinlal2', 'قعس', 'Başta hemze; ayn ile lâm arasında nûn; sonda lâm cinsinden bir harf', '3.9'), ('islenka', 'سلق', 'Başta hemze; ayn ile lâm arasında nûn; sonda yâ', '3.10')]),
]
def ad_ar(bk): return (sarf.NAKIS.get(bk) or sarf.B[bk])['ad'], (sarf.NAKIS.get(bk) or sarf.B[bk])['ar']
def mezid(bk, kok, ziy, ref, asl, ilhak=None):
    ad, ar = ad_ar(bk); mh, lz = mh_mezid(bk, kok)
    e = {"ad": ad, "vezin": ar, "misal": ' '.join(x[1] for x in mh[:3]), "asl": asl, "ziyade": ziy, "lazim": lz, "mh": mh, "ref": ref}
    if ilhak: e["ilhak"] = ilhak
    return e

G = []
MUC = [('1. bâb: Nasara', 'نصر', 1, 'نَصْرًا', 'فَعَلَ يَفْعُلُ', '0.1'), ('2. bâb: Daraba', 'ضرب', 2, 'ضَرْبًا', 'فَعَلَ يَفْعِلُ', '0.3'),
       ('3. bâb: Fetaha', 'فتح', 3, 'فَتْحًا', 'فَعَلَ يَفْعَلُ', '0.4'), ('4. bâb: Alime', 'علم', 4, 'عِلْمًا', 'فَعِلَ يَفْعَلُ', '0.5'),
       ('5. bâb: Hasune (kerume)', 'حسن', 6, 'حُسْنًا', 'فَعُلَ يَفْعُلُ', '0.6'), ('6. bâb: Hasibe', 'حسب', 5, 'حِسْبَانًا', 'فَعِلَ يَفْعِلُ', '0.7')]
G.append({"ad": "Sülâsî mücerred — altı bâb", "ar": "الثلاثي المجرد", "not": "Bütün harfleri asıl, ziyadesiz. Sıra Binâ matnındaki gibidir (5. bâb حَسُنَ, 6. bâb حَسِبَ).",
          "babs": [{"ad": a, "vezin": v, "misal": ' '.join(x[1] for x in mh_mucerred(k, b, m, b == 6)[:3]), "asl": "Asıl bâb", "ziyade": "Yok", "lazim": b == 6,
                    "mh": mh_mucerred(k, b, m, b == 6), "ref": r} for a, k, b, m, v, r in MUC]})
G.append({"ad": "Rubâî mücerred", "ar": "الرباعي المجرد", "not": "Dört harfi de asıl; tek bâb.", "babs": [dict(mezid('falele', 'دحرج', 'Yok', '2.0', 'Asıl bâb'), ad='Fa‘lele (rubâî mücerred)')]})
for alt, L in SULASI_MEZID:
    G.append({"ad": f"Sülâsî mezîd — {alt}", "ar": "الثلاثي المزيد فيه", "not": "Aslı sülâsî mücerreddir (فَعَلَ); ziyade harfleri matndaki alâmete göre gösterildi.",
              "babs": [mezid(bk, k, z, r, ASL3) for bk, k, z, r in L]})
G.append({"ad": "Rubâî mezîd", "ar": "الرباعي المزيد فيه", "not": "Aslı rubâî mücerreddir (فَعْلَلَ).", "babs": [mezid(bk, k, z, r, ASL4) for bk, k, z, r in RUBAI_MEZID]})
for ad, asl, L in MULHAK:
    G.append({"ad": ad, "ar": "الملحقات", "mulhak": True,
              "not": f"İlhâk edildiği bâb: {asl}. Ziyade, kelimeyi o bâbın veznine uydurmak içindir; asıl bâbın bütün çekimini alır. " + ("Tâ, ilhâk için değil mutâvaat içindir; ilhâk tâdan başka ziyadeyle olur (matn 3.8)." if 'tedahrece' in ad else ''),
              "babs": [mezid(bk, k, z, r, 'Sülâsî kök (3 asıl harf)', asl) for bk, k, z, r in L]})

json.dump({"baslik": "Bâblar cetveli (medrese tertibi)", "gruplar": G}, open(os.path.join(D, '../../data/kitap/bina_cetvel.json'), 'w', encoding='utf8'), ensure_ascii=False, separators=(',', ':'))
print('bina_cetvel:', sum(len(g['babs']) for g in G), 'bâb,', len(G), 'grup')
