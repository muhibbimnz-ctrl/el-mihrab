# İhtisas kitap rehberindeki her kitabın uygulama içinde açılacak PDF'ini yazar: data/ihtisas/kitap-pdf.json
#   python3 tools/ihtisas/kitap_pdf.py
# Kaynaklar (Aralık 2026'da tek tek açılıp doğrulandı: başlık, müellif, dil, PDF biçimi, dosya listesi):
#   - IslamHouse (d1.islamhouse.com): yalnız Arapça (/data/ar/) dosyalar; uygulama doğrudan indirir (CORS açık).
#   - archive.org: kaynak/kitap_ia.json (kitap id -> archive.org kimliği, dosya adları ve KB). archive.org PDF'lerine
#     tarayıcıdan doğrudan erişilemediği için uygulama bunları /api/pdf (functions/api/pdf.js) üzerinden alır.
# Telifli modern Türkçe/Batı eserleri konmadı (Google Play kuralı). Bulunamayanlar listede yoktur; uygulama "PDF yok" der.
import json, os, re
B = os.path.dirname(os.path.abspath(__file__)); K = os.path.join(B, '..', '..')
IHB = 'https://d1.islamhouse.com/data/ar/ih_books/'

def ih(*dosyalar):
    """(etiket, yol, MB) -> IslamHouse"""
    return dict(k='ih', c=[[e, (y if y.startswith('http') else IHB + y), int(round(mb * 1024))] for e, y, mb in dosyalar])

def seri(sablon, olcu, etiket='{n}. cilt', bas=1):
    return [(etiket.format(n=i + bas), sablon.format(n=i + bas), mb) for i, mb in enumerate(olcu)]

IH = {
 'akaid2': ih(('', 'single_010/ar-alaqidah-altahaweah.pdf', .35)),
 'akaid7': ih(('', 'single_010/ar-alaqidah-alwasetiyaa.pdf', .79)),
 'akaid10': ih(('el-İbâne', 'single_010/ar_alebanah.pdf', 20.9)),
 'belagat9': ih(*seri('chain_01/Alfeyyat_Ibn_Malek/Ibn_Akil/ar_0{n}_Shrh_Alfeyyat_Ibn_Malek_Ibn_Akil.pdf', [8.3, 6, 6.4, 6.3])),
 'belagat11': ih(('Kitap', 'parts/Rhetoric_clear/ar_Rhetoric_clear_01.pdf', 11.3), ('Delîl (alıştırma cevapları)', 'parts/Rhetoric_clear/ar_Rhetoric_clear_02.pdf', 6.1)),
 'dinler15': ih(*seri('chain_01/Aljawab_Alsahih/ar_0{n}_Aljawab_Alsahih_liman_bdl_din_Almasih.pdf', [7.5, 7.3, 7.6, 7.9, 7.2, 7.8])),
 'dinler16': ih(*seri('chain/Ezhar_Alhq/ar_ezhar_alhq_0{n}.pdf', [12.2, 11.7, 10.9, 12.9])),
 'fikih15': ih(('el-Umde', 'single-03/ar-eumdat-alfiqh.pdf', 2.49)),
 'usul13': ih(('', 'single2/ar_rsalh_shafi.pdf', 20.7)),
 'usul22': ih(('Muhakkik mukaddimesi', 'chain/ar_mofaqat_shatibi/muafkat1p.pdf', 1.9), *seri('chain/ar_mofaqat_shatibi/muafkat{n}.pdf', [9.6, 9, 9.6, 8, 7.2])),
 'hadis1': ih(('', 'parts/Forty_Nawawi_Hadith/ar_Forty_Nawawi_Hadith_Dar_Alsalam.pdf', .57)),
 'hadis2': ih(('', 'single_01/ar_Riyad_usSaliheen.pdf', 11.2)),
 'hadis3': ih(('', 'single_01/ar_Bulugh_Almaram.pdf', 10.1)),
 'hadis8': ih(('', 'single_01/ar_Sahih_AlBukhari.pdf', 37.2)),
 'hadis9': ih(('', 'single_01/ar_Sahih_Muslim.pdf', 46.4)),
 'hadis10': ih(('', 'single_01/ar_Sunan_Abi_Dawud.pdf', 24.2)),
 'hadis11': ih(('', 'single_01/ar_Sunan_Altirmidhi.pdf', 25.2)),
 'hadis12': ih(('', 'single_01/ar_Sunan_Alnasaai.pdf', 24.7)),
 'hadis13': ih(('', 'single_01/ar_Sunan_Ibn_Majah.pdf', 17.7)),
 'hadis4': ih(('', 'https://d1.islamhouse.com/data/ar/ih_articles/single2/ar-matn-albyqoniah.pdf', .48)),
 'hadis5': ih(('Nuhbetü’l-fiker (metin)', 'single_010/ar-2829022-nukbat-ppp.pdf', 3.02), ('Nüzhetü’n-nazar (şerh)', 'single_010/ar-nozaht-alnazar.pdf', 1.01)),
 'islamtarihi6': ih(*seri('chain/ar_sirt_ibn_hisham/ar_ibn-hisham_0{n}.pdf', [12.6, 14.1, 12.2, 11.4])),
 'islamtarihi9': ih(*seri('single-03/ar-Zaad-Almaad{n}.pdf', [12.62, 7.44, 13.42, 9.16, 8.44, 7.3])),
 'islamtarihi21': ih(*[(f'{i}. cilt' if i < 19 else f'en-Nihâye ({i - 18})', f'chain_01/Beginning_and_End/ar_{i:02d}_Beginning_and_The_End.pdf', mb) for i, mb in enumerate(
     [10.4, 10.2, 9.1, 9.1, 8.5, 9.5, 10.8, 11.6, 11.2, 9.7, 11.3, 10.8, 8.9, 12, 11.8, 11.3, 11.3, 11.1, 8.4, 6.9], 1)]),
 'mezhepler26': ih(('', 'single8/ar_The_Devil_Deception.pdf', 17.6)),
 'tefsir1': ih(('', 'single_010/ar-2832698-ppp-muqaddimat-tafseer.pdf', 2.14)),
 'tefsir4': ih(('', 'single_01/ar_Alitkan_fi_Aloum_Alquran.pdf', 44.4)),
 'tefsir10': ih(*[(f'{i}. cilt', f'chain_01/Tafsir_Ibn_Katheer/ar_{i:02d}_Tafsir_Ibn_Katheer.pdf', mb) for i, mb in enumerate(
     [13.5, 11.6, 10.4, 8.7, 9.2, 11.2, 10.6, 10.2, 9.9, 11.5, 8.3, 8.3, 12.3, 10.9], 1)]),
 'tefsir22': ih(('', 'single5/ar_matan_alshatbiah.pdf', 29.8)),
 'tefsir23': ih(('', 'single_010/ar_elnashr_fe_elqaraat_el3ashr.pdf', 20.4)),
}

# archive.org kitaplarında cilt adları (dosya sırasıyla); verilmeyenlerde "1. cilt, 2. cilt…"
ETIKET = {
 'hadis14': ['Mukaddime (Hedyü’s-sârî)'] + [f'{i}. cilt' for i in range(1, 14)],
 'islamtarihi7': ['Mukaddime', 'Metin'],
 'fikih4': ['1–2. cüz', '3–5. cüz'],
 'belagat19': ['1–2. cüz', '3–4. cüz'],
 'islamtarihi28': [f'{c}. cilt, {k}. kısım' for c in range(1, 5) for k in range(1, 4)],
 'hadis25': ['1. cilt', '2. cilt', '3. cilt', '4. cilt', '5. cilt'],
 'tefsir26': ['1. cilt', '2. cilt', '3. cilt'],
}
NOT = {
 'akaid3': 'Bed’ü’l-emâlî, Nuhbetü’l-leâlî şerhi içinde (kaside şerhle birlikte).',
 'akaid13': 'Şerhu’l-Mevâkıf (metin şerhle birlikte).', 'akaid19': 'el-Mevâkıf, Cürcânî’nin şerhi içinde; birinci mevkıf 1. ciltte.',
 'akaid16': 'Kitâbü’t-Tevhîd’in tamamı; bilgi bahsi kitabın başındadır.', 'akaid24': 'Saîd Fûde neşri (Mesâilü’l-ihtilâf).',
 'belagat1': 'Mecmûatü’s-sarf içinde (Emsile, Binâ, Maksûd, İzzî bir arada).', 'belagat2': 'Mecmûatü’s-sarf içinde.',
 'belagat4': 'Şurûhu’l-Avâmil içinde (Birgivî’nin metni şerhleriyle).', 'belagat6': 'Kâfiye ile Şâfiye bir arada.',
 'belagat8': 'Şerhu Katri’n-nedâ (metin şerhle birlikte).', 'belagat9': 'Şerhu İbn Akîl (Elfiyye beyitleri şerhle birlikte).',
 'belagat31': 'Osmanlıca baskı (1905).', 'dinler10': '1914 Emîriyye baskısı.', 'dinler11': 'Câhiz’in Selâsü resâil’i içinde (1926 baskısı).',
 'dinler27': 'İngilizce çevirisi: The Idea of the Holy (1924).', 'dinler28': 'İngilizce çevirisi: The Elementary Forms of the Religious Life (1915).',
 'fikih8': 'Leknevî hâşiyesiyle.', 'usul8': 'Te’sîsü’n-nazar; sonunda Kerhî’nin usûl risâlesi.', 'usul12': 'et-Tahrîr, İbn Emîru Hâc’ın et-Takrîr ve’t-tahbîr şerhi içinde.',
 'usul24': 'Osmanlıca resmî baskı (1884).', 'islamtarihi29': 'Âşıkpaşazâde Tarihi.', 'mezhepler15': '1936 İstanbul baskısı.',
 'mezhepler25': 'Yalnız Mu‘tezile tabakaları bölümü (Bâbu zikri’l-Mu‘tezile).', 'tefsir2': 'İki cilt.', 'sanatlar2': 'İngilizce (1928).', 'sanatlar5': 'Fransızca (1908).', 'sanatlar1': 'Fransızca (1907).', 'sanatlar6': 'İngilizce (1912).',
 'sanatlar12': 'eş-Şifâ’nın mûsiki kısmı (Kahire 1956).', 'islamtarihi23': 'İki cüz.', 'fikih15': 'Yalnız el-Umde.', 'akaid10': 'Yalnız el-İbâne.',
}

# Ciltleri archive.org'da ayrı kayıtlarda duran kitaplar: [etiket, dosya, KB, archive.org kimliği]
COKLU = {
 'sanatlar1': [['I. cilt: Mimari (Saladin)', 'manueldartmusulm01migeuoft.pdf', 41317, 'manueldartmusulm01migeuoft'],
               ['II. cilt: Diğer sanatlar (Migeon)', 'manueldartmusulm02migeuoft.pdf', 41136, 'manueldartmusulm02migeuoft']],
 'sanatlar6': [['I. cilt (metin)', 'gri_33125007047463.pdf', 10784, 'gri_33125007047463'],
               ['II. cilt (levhalar)', 'miniaturepainti2mart.pdf', 40075, 'miniaturepainti2mart']],
}

SIRA = {'الأول': 1, 'الثاني': 2, 'الثالث': 3, 'الرابع': 4, 'الخامس': 5, 'السادس': 6, 'السابع': 7, 'الثامن': 8}
def etiketler(adlar):
    """Dosya adlarından okura gösterilecek cilt adları: '1. cilt', '3. cilt (ek)', 'Mukaddime'…
    Cilt numarası, adlar arasında değişen ilk sayı grubundan alınır (ör. '01_152451' → 1)."""
    if len(adlar) == 1: return ['']
    B = [re.sub(r'\.pdf$', '', a, flags=re.I).split('/')[-1] for a in adlar]
    G = [list(re.finditer(r'\d+', b)) for b in B]
    j = next((j for j in range(max(map(len, G))) if len({g[j].group() if len(g) > j else None for g in G}) > 1), None)
    r = []
    for b, g in zip(B, G):
        if 'مقدمة' in b or 'المقدمه' in b:
            r.append('Mukaddime' + (f' {int(g[-1].group())}' if 'جلد' in b and g else '')); continue
        o = next((n for w, n in SIRA.items() if w in b), None)
        if o: r.append(f'{o}. cilt'); continue
        if j is None or len(g) <= j: r.append(f'{len(r) + 1}. kısım'); continue
        m = g[j]; n = int(m.group()); kuy = b[m.end():]
        m2 = re.match(r'\s*-\s*(\d+)', kuy)
        e = f'{n}–{int(m2.group(1))}. cilt' if m2 else (f'{n}. cilt' if n else 'Giriş')
        if re.match(r'p\b|p$', kuy): e += ' (ek)'
        elif re.fullmatch(r'_\d{1,2}', kuy) or re.match(r'\s*-\s*ب', kuy): e += ' (2. kısım)'
        elif re.match(r'\s*-\s*أ', kuy): e += ' (1. kısım)'
        r.append(e)
    return r

def yap():
    I = json.load(open(os.path.join(B, 'kaynak', 'kitap_ia.json')))
    out = {}
    for kid, ia in I['MAP'].items():
        F = I['FL'][ia]; E = ETIKET.get(kid)
        c = [[(E[i] if E else (f'{i + 1}. cilt' if len(F) > 1 else '')), f, kb] for i, (f, kb) in enumerate(F)]
        out[kid] = dict(k='ia', ia=ia, c=c)
    for kid, c in COKLU.items():
        assert kid not in out, kid
        out[kid] = dict(k='ia', ia=c[0][3], c=c)
    for kid, v in IH.items():
        assert kid not in out, kid
        out[kid] = dict(v)
    for kid, n in NOT.items():
        if kid in out: out[kid]['n'] = n
    # Kütüphane sekmesi kitapları: anahtar kut:<ilim>:<sıra> (usûl kütüphanesi kut:<ilim>-usul:<sıra>), kaynak: kut_kaynak.py
    import kut_kaynak as KK
    for kid, v in KK.KUT.items():
        assert kid not in out, kid
        if v.startswith('ih:'):
            F = KK.IH[v[3:]]; out[kid] = dict(k='ih', c=[[e, u, kb] for e, (u, kb) in zip(etiketler([u.rsplit('/', 1)[1] for u, _ in F]), F)])
        else:
            ids = v.split('|'); F = [(f, kb, i) for i in ids for f, kb in KK.IA[i]]
            E = etiketler([f for f, _, _ in F]) if len(ids) == 1 else [f'{n + 1}. cilt' for n in range(len(F))]
            out[kid] = dict(k='ia', ia=ids[0], c=[[e, f, kb] + ([i] if len(ids) > 1 else []) for e, (f, kb, i) in zip(E, F)])
        L = KK.ETIKET.get(v)
        if L:
            assert len(L) == len(out[kid]['c']), kid
            for c, e in zip(out[kid]['c'], L): c[0] = e
        if kid in KK.KNOT: out[kid]['n'] = KK.KNOT[kid]
    # Kitap rehberindeki bir kitapla aynı olan kütüphane kayıtları o kaydın PDF'ini gösterir: {"r": rehber kimliği}
    from kut_esle import esle
    for kid, r in esle(out).items():
        if kid not in out: out[kid] = dict(r=r)
    kaynak = {
     'ih': 'IslamHouse (islamhouse.com) — ücretsiz dağıtılan Arapça baskılar',
     'ia': 'Internet Archive (archive.org) — klasik eserlerin açık erişimli taranmış baskıları',
    }
    json.dump(dict(kaynak=kaynak, k=out), open(os.path.join(K, 'data', 'ihtisas', 'kitap-pdf.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
    return out

if __name__ == '__main__':
    o = yap(); print(len(o), 'kitap bağlandı')
