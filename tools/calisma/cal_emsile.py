"""Emsile çalışma kitabı: her bölüm ayrı ünite + geniş Pekiştirme + genel deneme.
Çalıştır: cd tools/calisma && python3 cal_emsile.py   (şerh önce: python3 serh.py emsile serh_emsile*.txt)"""
import json, random
from ortak import *

SR = json.load(open('../../data/kitap/serh/emsile.json', encoding='utf8'))
L = 'L'
KOK = [  # kök, bâb, mânâ, lâzım mı
 ('كتب',1,'yazmak',0),('قتل',1,'öldürmek',0),('شكر',1,'şükretmek',0),('ذكر',1,'anmak',0),('عبد',1,'ibadet etmek',0),('رزق',1,'rızık vermek',0),
 ('طلب',1,'istemek',0),('ترك',1,'bırakmak',0),('خلق',1,'yaratmak',0),('حشر',1,'toplamak',0),('درس',1,'ders okumak',0),('دخل',1,'girmek',L),('خرج',1,'çıkmak',L),
 ('قعد',1,'oturmak',L),('سجد',1,'secde etmek',L),('سكن',1,'sükûn bulmak',L),
 ('غفر',2,'bağışlamak',0),('ظلم',2,'zulmetmek',0),('عرف',2,'tanımak',0),('حمل',2,'taşımak',0),('غسل',2,'yıkamak',0),('كسب',2,'kazanmak',0),('سرق',2,'çalmak',0),
 ('حبس',2,'hapsetmek',0),('صرف',2,'çevirmek',0),('كشف',2,'açmak, gidermek',0),('غلب',2,'yenmek',0),('ملك',2,'sahip olmak',0),('جلس',2,'oturmak',L),('نزل',2,'inmek',L),
 ('صبر',2,'sabretmek',L),('رجع',2,'dönmek',L),
 ('جمع',3,'toplamak',0),('منع',3,'engellemek',0),('نفع',3,'fayda vermek',0),('قطع',3,'kesmek',0),('رفع',3,'yükseltmek',0),('جعل',3,'kılmak',0),('ذبح',3,'boğazlamak',0),
 ('شرح',3,'açmak',0),('صنع',3,'yapmak',0),('بعث',3,'göndermek',0),('زرع',3,'ekmek',0),('لعن',3,'lanetlemek',0),('ذهب',3,'gitmek',L),('خشع',3,'huşû duymak',L),
 ('سمع',4,'işitmek',0),('شرب',4,'içmek',0),('عمل',4,'yapmak',0),('حفظ',4,'korumak',0),('رحم',4,'merhamet etmek',0),('ركب',4,'binmek',0),('شهد',4,'şahit olmak',0),
 ('لبس',4,'giymek',0),('فهم',4,'anlamak',0),('حمد',4,'övmek',0),('كره',4,'hoşlanmamak',0),('فرح',4,'sevinmek',L),('ضحك',4,'gülmek',L),('حزن',4,'üzülmek',L),('لبث',4,'kalmak',L),
 ('نعم',5,'bolluk içinde olmak',L),
 ('شرف',6,'şerefli olmak',L),('حسن',6,'güzel olmak',L),('صغر',6,'küçük olmak',L),('قرب',6,'yakın olmak',L),('بعد',6,'uzak olmak',L),('عظم',6,'büyük olmak',L),('كثر',6,'çok olmak',L),('صعب',6,'zor olmak',L),('سهل',6,'kolay olmak',L)]
MODEL = {'نصر': (1, 'yardım etmek'), 'ضرب': (2, 'vurmak'), 'فتح': (3, 'açmak'), 'علم': (4, 'bilmek'), 'حسب': (5, 'sanmak'), 'كرم': (6, 'kerîm olmak')}
motor([(k, b) for k, b, *_ in KOK] + [(k, v[0]) for k, v in MODEL.items()])
MANA = {k: m for k, b, m, l in KOK}; MANA.update({k: v[1] for k, v in MODEL.items()})
BABI = {k: b for k, b, *_ in KOK}; BABI.update({k: v[0] for k, v in MODEL.items()})
LAZIM = {k for k, b, m, l in KOK if l} | {'كرم'}
PASSIF = {'maziM', 'maziMN', 'muzM', 'muzMN', 'lanM', 'lamM', 'emrGM', 'nehyM', 'meful'}
ISIM = {'fail', 'meful', 'zaman', 'alet', 'tafdil', 'teaccub'}
def mazi1(k): return sec(k, BABI[k], 'mazi')['rows'][0]['f']
def muz1(k): return sec(k, BABI[k], 'muz')['rows'][0]['f']
def cift(k): return mazi1(k) + ' ' + muz1(k)

def kk(w):  # kelimenin sarf bilgisi
    seg, t = Q.fiil(w); return seg, t or {}
def qf(asp='IMPF', mood=None, pas=False, onc=None, onk=None, emph=False):
    def f(w):
        seg, t = kk(w)
        if any('1S' in s[2] and 'SUFF' in s[2] and s[1] == 'N' for s in w[5][1:]): return False
        if not seg or t.get(asp) is not True or t.get('VF') != '1' or not sound(t.get('ROOT')) or not t.get('BAB', '?').isdigit(): return False
        if mood and t.get('MOOD') != mood: return False
        if bool(t.get('PASS')) != pas: return False
        if onc and not onceki(w, onc[0], onc[1]): return False
        if not onc and w[6] and any(s[1] == 'P' and ('NEG' in s[2] or 'PRO' in s[2]) for s in w[6]): return False
        if onk and not onek(w, onk): return False
        if not onk and onek(w, 'ل') and 'IMPV|PREF' in json.dumps(w[5], ensure_ascii=False): return False
        if emph != ek_var(w, 'EMPH|SUFF'): return False
        return [k for k in KISI if k in t] and KISI[[k for k in KISI if k in t][0]] is not None
    return f
def isim_lem(lemler):
    def f(w): return any(s[1] == 'N' and any(re.search('LEM:' + l + r'(\||$)', s[2]) for l in lemler) for s in w[5])
    return f
def pcpl(tag):
    def f(w): return any(s[1] == 'N' and s[2].startswith(tag) and re.search(r'VF:1(\||$)', s[2]) and sound(dict((x.split(':', 1) + [1])[:2] for x in s[2].split('|')).get('ROOT')) for s in w[5])
    return f
def siga_of(w):
    seg, t = kk(w); ks = [k for k in KISI if k in t]
    if not ks: return None
    si = KISI[ks[0]]
    if t.get('IMPF') and si in (4, 7): return None  # تَفْعَلُ: iki sîgaya ortak
    return si
def root_of(w):
    for s in w[5]:
        m = re.search(r'ROOT:(\S+?)(\||$)', s[2])
        if m: return m.group(1)
    return ''
def bab_of(w):
    seg, t = kk(w); b = t.get('BAB', '?'); return int(b) if b.isdigit() else None

Z = ('mazi',)
B = {  # anahtar: (grup, kısa ad, hedefler, doğru-yanlış, Kur’an şartı, işaret)
 'mazi': ('Mâzî', 'Mâzî', ['Mâzînin on dört sîgasını ekleriyle çekmek', 'Fâil zamirini (elif, vâv, nûn, tâ, nâ) göstermek', 'Bâbı mâzînin ayn harekesinden tanımak'],
   [('«نَصَرَتْ» kelimesindeki «ت» fâil zamiridir.', 0, 'Tâ-i te’nîs-i sâkinedir; zamir değildir. Fâil zamiri gizlidir («هِيَ»).'),
    ('«نَصَرْنَ» sükûn üzerine mebnîdir.', 1, 'Harekeli nûn-ı niswe bitiştiği için son harf sâkin oldu.'),
    ('«عَلِمَ» fiilinin ayn harekesi kesre olduğu için alime veya hasibe bâbındandır.', 1, 'Mâzîsi «فَعِلَ» olanlar: alime (يَفْعَلُ) ve hasibe (يَفْعِلُ).')],
   qf('PERF'), 'PERF'),
 'maziN': ('Mâzî', 'Mâzî menfî', ['«مَا nâfiye»nin amel etmediğini görmek', '«مَا» ile «لَمْ» farkını söylemek', 'Olumsuz mâzîyi tanımak'],
   [('«مَا» mâzînin sonunu değiştirir.', 0, '«مَا nâfiye» amel etmez; fiil yine mebnîdir.'),
    ('«مَا نَصَرَ» ile «لَمْ يَنْصُرْ» ikisi de geçmişi olumsuzlar.', 1, 'Biri mâzî + مَا, diğeri muzâri‘ + لَمْ.'),
    ('Mâzî «لَا» ile ancak dua veya tekrar hâlinde olumsuzlanır.', 1, '«فَلَا صَدَّقَ وَلَا صَلَّى» (Kıyâme 31).')],
   qf('PERF', onc=('ما', 'NEG')), 'PERF'),
 'maziM': ('Mâzî', 'Mâzî meçhûl', ['Mâzîden meçhûl yapmak', 'Meçhûlün yalnız müteaddî fiilden geldiğini bilmek', 'Nâib-i fâili tanımak'],
   [('Meçhûl mâzîde ilk harf dammeli, sondan önceki harf kesrelidir.', 1, '«نَصَرَ ← نُصِرَ».'),
    ('«كَرُمَ» fiilinden «كُرِمَ» meçhûlü yapılır.', 0, 'Kerume bâbı lâzımdır; harf-i cersiz meçhûl gelmez.'),
    ('Meçhûl fiilde fâilin yerine geçen kelimeye nâib-i fâil denir.', 1, '«نُصِرَ عَمْرٌو»da «عَمْرٌو» nâib-i fâildir.')],
   qf('PERF', pas=True), 'PERF'),
 'maziMN': ('Mâzî', 'Mâzî menfî meçhûl', ['Meçhûl ve olumsuzu birlikte yapmak', 'Sîgayı hem kip hem şahısla söylemek', 'Ma‘lûm-meçhûl, müsbet-menfî dörtlüsünü kurmak'],
   [('«مَا نُصِرَ» “yardım etmedi” demektir.', 0, '“Yardım edilmedi”: meçhûldür.'),
    ('«مَا نُصِرُوا» sîgasında elif-i fârika yazılır.', 1, 'Cem‘ vâvından sonra.'),
    ('Mâzî menfî meçhûlün ekleri ma‘lûmdan farklıdır.', 0, 'Ekler aynıdır; yalnız kökün harekeleri değişir.')],
   qf('PERF', pas=True, onc=('ما', 'NEG')), 'PERF'),
 'muz': ('Muzâri‘', 'Muzâri‘', ['Muzâraat harflerini (أنيت) yerinde kullanmak', 'Merfû alâmetini (damme / nûn) söylemek', 'Muzâri‘nin ayn harekesinden bâbı bulmak'],
   [('Muzâri‘de cem‘-i müennes nûnu, merfû alâmetidir.', 0, 'Nûn-ı niswe zamirdir; fiil sükûn üzerine mebnîdir.'),
    ('«يُكْرِمُ» fiilinde muzâraat harfi dammelidir, çünkü mâzîsi dört harflidir.', 1, '«أَكْرَمَ» dört harflidir.'),
    ('«تَنْصُرُ» lafzı iki sîgada kullanılır.', 1, 'Müfred müennes gâibe ve müfred müzekker muhâtab.')],
   qf(mood='IND'), 'IMPF'),
 'muzN': ('Muzâri‘', 'Muzâri‘ menfî', ['«لَا nâfiye» ile olumsuz muzâri‘ yapmak', 'Nefy ile nehyi ayırmak', 'Ef‘âl-i hamsenin nûnunu korumak'],
   [('«لَا تَنْصُرُونَ» bir yasaktır.', 0, 'Nûn düşmediği için merfûdur; “yardım etmiyorsunuz” (nefy).'),
    ('«لَا nâfiye» muzâri‘yi cezmeder.', 0, 'Amel etmez.'),
    ('«لَا تَنْصُرْنَ» hem nefy hem nehiy olabilir.', 1, 'Nûn-ı niswe ile fiil mebnîdir.')],
   qf(mood='IND', onc=('لا', 'NEG')), 'IMPF'),
 'muzM': ('Muzâri‘', 'Muzâri‘ meçhûl', ['Muzâri‘den meçhûl yapmak', 'Ma‘lûm-meçhûl farkını harekeden görmek', 'Mezîdde meçhûlü tanımak'],
   [('Meçhûl muzâri‘de sondan önceki harf fethalıdır.', 1, '«يُنْصَرُ».'),
    ('«يَعْلَمُ» ile «يُعْلَمُ» arasındaki fark yalnız muzâraat harfindedir.', 1, 'Alime bâbında ayn zaten fethalı.'),
    ('Meçhûl muzâri‘ mebnîdir.', 0, 'Ma‘lûm gibi mu‘rebdir.')],
   qf(mood='IND', pas=True), 'IMPF'),
 'muzMN': ('Muzâri‘', 'Muzâri‘ menfî meçhûl', ['«لَا» + meçhûl muzâri‘ kurmak', 'Kur’an’daki «لَا يُنْصَرُونَ» tipini tanımak', 'Dört yüzü («يَضْرِبُ، يُضْرَبُ، لَا يَضْرِبُ، لَا يُضْرَبُ») çekmek'],
   [('«لَا يُنْصَرُونَ» “yardım edilmezler” demektir.', 1, 'Meçhûl, menfî, cem‘-i müzekker gâib.'),
    ('«لَا يُظْلَمُونَ» sîgasında nûn cezm yüzünden düşmelidir.', 0, '«لَا nâfiye» cezmetmez.'),
    ('Lâzım fiilin olumsuz meçhûlü harf-i cerle yapılır.', 1, '«لَا يُذْهَبُ بِهِ».')],
   qf(mood='IND', pas=True, onc=('لا', 'NEG')), 'IMPF'),
 'lan': ('Nasb ve cezm', 'Len ile nasb', ['«لَنْ» ile muzâri‘yi nasbetmek', 'Nasbte nûnun düşüşünü göstermek', '«لَنْ»nin mânâsını söylemek'],
   [('«لَنْ يَنْصُرُوا» sîgasında nûn düşmüştür.', 1, 'Nasb alâmeti.'),
    ('«لَنْ يَنْصُرْنَ» sîgasında da nûn düşer.', 0, 'Nûn-ı niswe zamirdir; düşmez.'),
    ('«لَنْ» muzâri‘yi geçmişe çevirir.', 0, 'Geleceğe tahsis eder; geçmişe çeviren «لَمْ»dir.')],
   qf(mood='SUBJ', onc=('لَن', 'NEG')), 'IMPF'),
 'lanM': ('Nasb ve cezm', 'Len meçhûl', ['«لَنْ» + meçhûl kurmak', 'Nasb alâmetlerini meçhûlde göstermek', 'Üç işlemi sırayla yapmak'],
   [('«لَنْ يُنْصَرَ» “asla yardım edilmeyecek” demektir.', 1, 'Meçhûl, mansûb.'),
    ('«لَنْ تُقْبَلَ» fiilinde sondaki fetha nasb alâmetidir.', 1, 'Âl-i İmrân 90.'),
    ('«لَنْ تُنْصَرِينَ» doğru bir şekildir.', 0, 'Nûn düşer: «لَنْ تُنْصَرِي».')],
   qf(mood='SUBJ', pas=True, onc=('لَن', 'NEG')), 'IMPF'),
 'lam': ('Nasb ve cezm', 'Cahd (lem)', ['«لَمْ» ile muzâri‘yi cezmetmek', 'Cezm alâmetlerini (sükûn, nûnun ve illet harfinin düşmesi) söylemek', '«لَمْ» ile «لَمَّا» farkını bilmek'],
   [('«لَمْ يَنْصُرْ» “yardım etmeyecek” demektir.', 0, '«لَمْ» geçmişe çevirir: “yardım etmedi”.'),
    ('«لَمْ يَدْعُ» fiilinde cezm alâmeti vâvın düşmesidir.', 1, 'Nâkıs fiil.'),
    ('Emsile’deki “cahd” ile nahivdeki “lâm-ı cuhûd” aynı şeydir.', 0, 'Cahd «لَمْ»nin adıdır; lâm-ı cuhûd olumsuz «كَانَ»dan sonraki lâmdır.')],
   qf(mood='JUS', onc=('لَم', 'NEG')), 'IMPF'),
 'lamM': ('Nasb ve cezm', 'Cahd meçhûl', ['«لَمْ» + meçhûl kurmak', '«لَمْ يَلِدْ وَلَمْ يُولَدْ» âyetini tahlil etmek', 'Misâlde meçhûlde vâvın geri gelişini görmek'],
   [('«لَمْ يُولَدْ» meçhûl cahddır.', 1, 'İhlâs 3.'),
    ('«لَمْ يُنْصَرْنَ» sîgasında nûn cezm yüzünden düşmelidir.', 0, 'Nûn-ı niswe düşmez.'),
    ('«يُولَدُ» kelimesinde vâv, ma‘lûmdaki «يَلِدُ»de düşmüş vâvın geri gelmesidir.', 1, 'Misâl-i vâvî.')],
   qf(mood='JUS', pas=True, onc=('لَم', 'NEG')), 'IMPF'),
 'emrG': ('Emir ve nehiy', 'Emr-i gâib', ['Lâm-ı emr ile emir yapmak', 'Lâmın harekesini (kesre / sükûn) söylemek', 'Emr-i gâibin sîgalarını sınırlamak'],
   [('Lâm-ı emr «فَ» veya «وَ»den sonra çoğunlukla sâkin okunur.', 1, '«فَلْيَنْظُرْ».'),
    ('Emr-i gâib on dört sîganın hepsinde kullanılır.', 0, 'Gâib (6) ve mütekellim (2) sîgalarında; muhâtab emr-i hâzırla yapılır.'),
    ('«لِيَنْصُرُوا» sîgasında nûn cezm yüzünden düşmüştür.', 1, 'Lâm-ı emr cezmeder.')],
   qf(mood='JUS', onk='ل'), 'IMPF'),
 'emrGM': ('Emir ve nehiy', 'Emr-i meçhûl', ['Meçhûl emir yapmak', 'Meçhûlde muhâtab sîgalarının da lâmla yapıldığını görmek', 'Ma‘lûm-meçhûl emri karşılaştırmak'],
   [('Emr-i meçhûlde muhâtab sîgaları da lâmla yapılır.', 1, '«لِتُنْصَرْ».'),
    ('«لِيُنْصَرْ» “yardım etsin” demektir.', 0, '“Yardım edilsin”.'),
    ('Emr-i meçhûl Kur’an’da çok sık geçer.', 0, 'Nadirdir.')],
   qf(mood='JUS', pas=True, onk='ل'), 'IMPF'),
 'nehy': ('Emir ve nehiy', 'Nehiy', ['Lâ-yı nâhiye ile yasak bildirmek', 'Nefy-nehiy farkını göstermek', 'Nehyin dua mânâsını tanımak'],
   [('«لَا تَنْصُرُوا» bir yasaktır.', 1, 'Nûn düştü → meczûm → nehiy.'),
    ('Nehiy yalnız muhâtab sîgalarında olur.', 0, 'On dört sîganın hepsinde olur.'),
    ('«رَبَّنَا لَا تُزِغْ قُلُوبَنَا» âyetinde nehiy dua anlamındadır.', 1, 'Alttan üste.')],
   qf(mood='JUS', onc=('لا', 'PRO')), 'IMPF'),
 'nehyM': ('Emir ve nehiy', 'Nehiy meçhûl', ['Meçhûl nehiy kurmak', 'Üç cezm kalıbını edatından ayırmak', 'Meçhûl nehyin Türkçesini vermek'],
   [('«لَا تُنْصَرْ» “yardım edilme” demektir.', 1, 'Meçhûl nehiy.'),
    ('«لَمْ يُنْصَرْ، لِيُنْصَرْ، لَا يُنْصَرْ» lafızca yalnız edatlarıyla ayrılır.', 1, 'Üçü de meçhûl ve meczûm.'),
    ('Meçhûl nehiy yalnız altı sîgadır.', 0, 'On dört sîga.')],
   qf(mood='JUS', pas=True, onc=('لا', 'PRO')), 'IMPF'),
 'emr': ('Emir ve nehiy', 'Emr-i hâzır', ['Muzâri‘den emr-i hâzır yapmak', 'Vasl hemzesinin harekesini bulmak', 'Hemzesiz gelen emirleri («خُذْ، كُلْ، مُرْ») bilmek'],
   [('«تَفْتَحُ»dan emir «اُفْتُحْ» olur.', 0, 'Ayn fethalı → hemze kesreli: «اِفْتَحْ».'),
    ('Emr-i hâzırın altı sîgası vardır.', 1, 'Muhâtab ve muhâtaba sîgaları.'),
    ('Vasl hemzesi kelime ortasında okunmaz.', 1, '«وَاعْلَمُوا».')],
   lambda w: (kk(w)[1] or {}).get('IMPV') is True and kk(w)[1].get('VF') == '1' and sound(kk(w)[1].get('ROOT')) and not ek_var(w, 'EMPH|SUFF') and (kk(w)[1].get('BAB') or '?').isdigit(), 'IMPV'),
 'tekS': ('Te’kîd nûnu', 'Nûn-ı sakîle', ['Muzâri‘ye nûn-ı te’kîd-i sakîle eklemek', 'Ef‘âl-i hamsede düşen harfleri söylemek', 'Kasem lâmını tanımak'],
   [('«لَيَنْصُرُنَّ» sîgasında cem‘ vâvı düşmüştür.', 1, 'İki sâkin birleşti; damme vâvı gösterir.'),
    ('Tesniyede te’kîd nûnu fethalıdır.', 0, 'Kesrelidir: «لَيَنْصُرَانِّ».'),
    ('Cem‘-i müennesle te’kîd nûnu arasına elif-i fâsıla girer.', 1, '«لَيَنْصُرْنَانِّ».')],
   qf(emph=True), 'IMPF'),
 'tekH': ('Te’kîd nûnu', 'Nûn-ı hafîfe', ['Hafîfenin girdiği sekiz sîgayı saymak', 'Vakıfta elife dönüşünü görmek', 'Kur’an’daki iki örneği tanımak'],
   [('Hafîfe tesniyeye girmez.', 1, 'İki sâkin yan yana gelirdi.'),
    ('«لَنَسْفَعًا» kelimesindeki tenvin, hafîfenin elifle yazılmasıdır.', 1, 'Alak 15.'),
    ('Hafîfe on dört sîganın hepsine girer.', 0, 'Sekiz sîgaya.')],
   lambda w: any('EMPH|SUFF' in s[2] and s[0] in ('ا', 'نْ') for s in w[5]), 'IMPF'),
 'emrT': ('Te’kîd nûnu', 'Te’kîdli emir', ['Emr-i hâzıra te’kîd nûnu eklemek', 'Altı sîgayı te’kîdli çekmek', 'Nehiy + te’kîd örneklerini tanımak'],
   [('«اُنْصُرُنَّ» cem‘-i müzekker muhâtab sîgasıdır.', 1, 'Vâv düştü, damme kaldı.'),
    ('Te’kîd nûnu emre vâcip olarak girer.', 0, 'Caiz olarak girer; emir bir taleptir.'),
    ('«اُنْصُرْنَانِّ» cem‘-i müennes muhâtaba sîgasıdır.', 1, 'Elif-i fâsıla girdi.')],
   lambda w: (kk(w)[1] or {}).get('IMPV') is True and ek_var(w, 'EMPH|SUFF'), 'IMPV'),
 'fail': ('Fiilden türeyen isimler', 'İsm-i fâil', ['Sülâsî ve mezîdden ism-i fâil yapmak', 'Altı şekli çekmek', 'İsm-i fâilin amelini ve sıfat-ı müşebbeheyi tanımak'],
   [('Sülâsîden ism-i fâil «فَاعِلٌ» veznindedir.', 1, '«نَاصِرٌ».'),
    ('«مُكْرَمٌ» ism-i fâildir.', 0, 'Sondan önceki harf fethalı → ism-i mef‘ûl. Fâil «مُكْرِمٌ».'),
    ('«كَرِيمٌ» sıfat-ı müşebbehedir.', 1, 'Kerume bâbı, sürekli sıfat.')],
   pcpl('ACT_PCPL'), 'N'),
 'meful': ('Fiilden türeyen isimler', 'İsm-i mef‘ûl', ['«مَفْعُولٌ» veznini ve mezîdden yapılışı bilmek', 'Lâzım fiilden harf-i cerle ism-i mef‘ûl kurmak', 'Fâil–mef‘ûl farkını mezîdde görmek'],
   [('«الْمَغْضُوبِ عَلَيْهِمْ» lâzım fiilden harf-i cerle yapılmış ism-i mef‘ûldür.', 1, 'Fâtiha 7.'),
    ('Mezîdde ism-i mef‘ûl, muzâri‘ meçhûlden yapılır.', 1, '«يُكْرَمُ ← مُكْرَمٌ».'),
    ('«مَقُولٌ» kelimesinin aslı «مَقْوُولٌ»dür.', 1, 'Ecvef i‘lâli.')],
   pcpl('PASS_PCPL'), 'N'),
 'zaman': ('Fiilden türeyen isimler', 'İsm-i zaman ve mekân', ['«مَفْعَلٌ / مَفْعِلٌ» seçimini muzâri‘den yapmak', 'Şâz kelimeleri («مَسْجِدٌ» gibi) bilmek', 'Masdar-ı mîmî ile ayırmak'],
   [('«يَجْلِسُ» fiilinden mekân ismi «مَجْلَسٌ» olur.', 0, 'Ayn kesreli → «مَجْلِسٌ».'),
    ('«مَسْجِدٌ» kıyasa uygundur.', 0, 'Şâzdır; kıyas «مَسْجَدٌ».'),
    ('Misâl-i vâvîde kalıp daima «مَفْعِلٌ»dir.', 1, '«مَوْعِدٌ».')],
   isim_lem(['مَسْجِد', 'مَسْكَن', 'مَشْرِق', 'مَغْرِب', 'مَقْعَد', 'مَجْمَع', 'مَطْلَع', 'مَرْصَد', 'مَعْزِل', 'مَرْقَد', 'مَشْرَب', 'مَخْرَج']), 'N'),
 'alet': ('Fiilden türeyen isimler', 'İsm-i âlet', ['Üç kalıbı saymak', 'Mîmin kesresiyle mekân isminden ayırmak', 'Âlet ismini cem‘lemek'],
   [('İsm-i âlette mîm fethalıdır.', 0, 'Kesrelidir; fethalı olan mekân ismidir.'),
    ('«مِفْتَاحٌ»ın cem‘i «مَفَاتِيحُ»dir.', 1, '«مِفْعَالٌ ← مَفَاعِيلُ».'),
    ('«مُنْخُلٌ» şâz bir âlet ismidir.', 1, 'Mîmi dammeli işitilmiştir.')],
   None, 'N'),
 'tafdil': ('Fiilden türeyen isimler', 'İsm-i tafdîl', ['«أَفْعَلُ – فُعْلَى» kalıbını bilmek', 'Üç kullanılışta uyumu yapmak', 'Şartları taşımayan fiilde «أَشَدُّ» ile tafdîl kurmak'],
   [('«مِنْ» ile kullanılan tafdîl daima müfred müzekkerdir.', 1, '«أَحَبُّ إِلَى أَبِينَا مِنَّا».'),
    ('«خَيْرٌ» kelimesinin aslı «أَخْيَرُ»dur.', 1, 'Hemze düşmüştür.'),
    ('«أَحْمَرُ» ism-i tafdîldir.', 0, 'Renk bildirir; sıfat-ı müşebbehedir.')],
   isim_lem(['أَكْثَر', 'أَعْلَم', 'أَحْسَن', 'أَكْبَر', 'أَقْرَب', 'أَظْلَم', 'أَطْهَر', 'أَرْحَم', 'أَخْسَر', 'أَعْظَم', 'أَصْدَق', 'أَسْرَع', 'أَصْغَر', 'أَحْكَم', 'أَضْعَف', 'أَكْرَم', 'أَحْرَص', 'أَقْدَم', 'أَفْصَح']), 'N'),
 'teaccub': ('Fiilden türeyen isimler', 'Fiil-i teaccüb', ['İki teaccüb kalıbını kurmak', 'Teaccüb edilenin i‘râbını söylemek', 'Şartsız fiilde «مَا أَشَدَّ» ile teaccüb yapmak'],
   [('Teaccüb fiilleri câmiddir.', 1, 'Çekilmez.'),
    ('«أَسْمِعْ بِهِمْ» âyetinde «هِمْ» Basra görüşüne göre fâildir.', 1, '«بِ» zâid.'),
    ('«مَا أَحْسَنَ رَجُلًا» doğru bir teaccübdür.', 0, 'Teaccüb edilen marife veya belirli olmalıdır.')],
   None, 'N'),
}
AYET_EL = {  # motorun bulamadığı bölümler için elle seçilmiş Kur’an örnekleri: kelime, anlam, künye, sîga/şekil
 'alet': [('مِصْبَاحٌ', 'kandil', 'Nûr 24/35', 'مِفْعَالٌ — müfred'), ('مَفَاتِحُ', 'anahtarlar, hazineler', 'En‘âm 6/59', 'Cem‘ (مَفَاعِلُ)'), ('الْمِيزَانَ', 'terazi', 'Rahmân 55/7', 'مِفْعَالٌ — müfred'), ('مِرْفَقًا', 'yararlanılacak şey', 'Kehf 18/16', 'مِفْعَلٌ — müfred')],
 'teaccub': [('مَا أَكْفَرَهُ', 'ne kadar nankör!', 'Abese 80/17', 'مَا أَفْعَلَهُ'), ('فَمَا أَصْبَرَهُمْ', 'ne kadar dayanıklılar!', 'Bakara 2/175', 'مَا أَفْعَلَهُ'), ('أَسْمِعْ بِهِمْ', 'ne iyi işitecekler!', 'Meryem 19/38', 'أَفْعِلْ بِهِ'), ('أَبْصِرْ بِهِ', 'ne iyi görür!', 'Kehf 18/26', 'أَفْعِلْ بِهِ')],
 'tekH': [('لَنَسْفَعًا', 'mutlaka sürükleriz', 'Alak 96/15', 'Nefs-i mütekellim ma‘a’l-gayr'), ('وَلَيَكُونًا', 'mutlaka olacak', 'Yûsuf 12/32', 'Müfred müzekker gâib')],
}
SIRA = ['mazi', 'maziN', 'maziM', 'maziMN', 'muz', 'muzN', 'muzM', 'muzMN', 'lan', 'lanM', 'lam', 'lamM', 'emrG', 'emrGM', 'nehy', 'nehyM', 'emr', 'tekS', 'tekH', 'emrT', 'fail', 'meful', 'zaman', 'alet', 'tafdil', 'teaccub']
TR = {k: sec('نصر', 1, k)['tr'] for k in SIRA}

def ayet_bul(key, n, atla=()):
    """Kur’an örnekleri: [(kelime, anlam, künye, sîga/şekil adı, kök, bâb)]"""
    if key in AYET_EL:
        L_ = [(a, b, c, d, '', None) for a, b, c, d in AYET_EL[key]]
        if atla == 'ikinci': return L_[(len(L_) + 1) // 2:] if len(L_) > 2 else []
        return L_[:(len(L_) + 1) // 2] if len(L_) > 2 else L_
    kos = B[key][4]
    if not kos: return []
    out = []
    for w in Q.bul(kos, n=n * 4, atla=atla):
        if key in ISIM:
            out.append((w[3], anlam(w), Q.kunye(w), TR[key], root_of(w), None))
        else:
            si = siga_of(w)
            if not si: continue
            out.append((w[3], anlam(w), Q.kunye(w), SIGA[si], root_of(w), bab_of(w)))
        if len(out) >= n: break
    return out

def kok_sec(key, rnd, n, haric=()):
    havuz = [k for k, b, m, l in KOK if k not in haric and (key not in PASSIF or not l) and not (key == 'meful' and l) and sec(k, BABI[k], key)]
    if key in ('tafdil', 'teaccub'): havuz = [k for k in havuz if BABI[k] in (1, 2, 3, 4, 6)]
    rnd.shuffle(havuz)
    # farklı bâblardan seç
    out, gor = [], set()
    for k in havuz:
        if BABI[k] in gor: continue
        out.append(k); gor.add(BABI[k])
    out = out[:n] + [k for k in havuz if k not in out][:max(0, n - len(out))]
    return out

def bab_alani(k, key, rnd):
    if key in ISIM or key in PASSIF: ipucu = f'Bâb ({cift(k)})'
    elif key in ('mazi', 'maziN'): ipucu = f'Bâb (muzâri‘si {muz1(k)})'
    else: ipucu = f'Bâb (mâzîsi {mazi1(k)})'
    return alan(ipucu, BABAD[BABI[k]], BABAD[1:], rnd)

def unite(key, ui):
    rnd = random.Random('emsile' + key)
    grup, ad, hedef, dy, _, _ = B[key]
    S = SR[key]; s0 = sec('نصر', 1, key)
    E = []
    # 1. Hatırla
    E.append({"tip": "bilgi", "baslik": "Hatırla", "p": [S['k'][0], 'Ayrıntılı açıklama, istisnalar ve kelime tahlilleri için Emsile’de bu bölümün altındaki **Şerh** kutusunu açın.'],
              "kaide": S['kd'][:4], "istisna": S['is'][:1]})
    # 2. Kur’an’dan örnekler
    ay = ayet_bul(key, 6)
    if ay:
        E.append({"tip": "ornek", "baslik": "Kur’an’dan örnekler", "fiiller": [[a, f'{b} — {c}', d] for a, b, c, d, *_ in ay]})
    # 3. Model fiille çekim
    model = {'maziM': 'ضرب', 'maziMN': 'ضرب', 'muzM': 'فتح', 'muzMN': 'فتح', 'lanM': 'علم', 'lamM': 'ضرب', 'emrGM': 'فتح', 'nehyM': 'علم', 'meful': 'ضرب'}.get(key, ['ضرب', 'فتح', 'علم', 'حسب', 'كرم'][ui % 5])
    if key in PASSIF and model == 'كرم': model = 'علم'
    sm = sec(model, MODEL[model][0], key) or sec('ضرب', 2, key); model = model if sec(model, MODEL[model][0], key) else 'ضرب'
    ks = [satir_k(r) for r in sm['rows']]
    E.append(cekim(f'«{sm["rows"][0]["f"]}» ile {ad.lower() if ad[0] != "İ" else ad}', model, MODEL[model][0], key, ks[1::2] if len(ks) > 3 else ks[1:],
                   'Emsile’deki «نَصَرَ» çekimini bu köke uygulayın. Hareke koymasanız da kabul edilir.'))
    # 4. Doğru mu yanlış mı
    E.append({"tip": "dy", "maddeler": [{"s": s, "d": bool(d), "a": a} for s, d, a in dy]})
    # ---------- PEKİŞTİRME ----------
    E.append({"tip": "ara", "baslik": "Pekiştirme", "p": ['Yeni köklerle çekim, sîga–bâb tahlili, aslını bulma, Kur’an’dan kelimeler ve Emsile metninden boşluk doldurma. Her etkinliği bitirince “Kontrol et”e basın.']})
    yeni = kok_sec(key, rnd, 6, haric=MODEL)
    n_ay = len(ayet_bul(key, 5, atla='ikinci' if key in AYET_EL else [Q.yalin(a[0]) for a in ay]))
    for k in yeni[:2 if n_ay >= 3 else 3]:
        s = sec(k, BABI[k], key); ks = [satir_k(r) for r in s['rows']]
        bos = ks if len(ks) <= 3 else sorted(rnd.sample(ks, min(7, len(ks) - 1)), key=ks.index)
        E.append(cekim(f'Yeni kök: «{cift(k)}» ({MANA[k]})', k, BABI[k], key, bos))
    # tahlil
    mad = []
    digerler = [x for x in SIRA if x != key and (x in ISIM) == (key in ISIM)]
    for k in yeni[:6]:
        s = sec(k, BABI[k], key); rows = tekil_satirlar(s); r = rnd.choice(rows)
        kipler = [TR[x] for x in digerler if sec(k, BABI[k], x) and all(rr['f'] != r['f'] for rr in sec(k, BABI[k], x)['rows'])]
        alanlar = [alan('Sîga' if key not in ISIM else 'Şekil', satir_ad(r), [satir_ad(x) for x in rows], rnd), alan('Kalıp', TR[key], kipler, rnd), bab_alani(k, key, rnd)]
        mad.append({"k": r['f'], "alan": alanlar, "a": f'«{r["f"]}»: kök «{" ".join(k)}» ({MANA[k]}), {BABAD[BABI[k]]} bâbı («{cift(k)}»), {satir_ad(r).lower()}, {TR[key].lower()}. Kısım: sahih-sâlim.'})
    E.append({"tip": "tahlil", "baslik": "Sîga, kalıp ve bâb tahlili", "yon": "Her kelimenin sîgasını (şeklini), hangi kalıptan olduğunu ve bâbını seçin.", "maddeler": mad})
    # aslını bulma
    sat = [["Kelime", "Kök (fâ-ayn-lâm)", "Mâzîsi (müfred müzekker gâib)"]]
    for k in kok_sec(key, random.Random('asl' + key), 5, haric=list(MODEL) + yeni[:2]):
        s = sec(k, BABI[k], key); r = rnd.choice(s['rows'])
        sat.append([r['f'], '?' + ' '.join(k) + '|' + k, '?' + mazi1(k)])
    E.append({"tip": "tablo", "baslik": "Aslını bulun", "yon": "Kelimenin kökünü (harekesiz, harfleri ayırarak ya da bitişik) ve ma‘lûm mâzîsini yazın.", "satirlar": sat})
    # Kur’an tahlili
    ay2 = ayet_bul(key, 5, atla='ikinci' if key in AYET_EL else [Q.yalin(a[0]) for a in ay])
    if ay2:
        mad = []
        for a, mana, kun, sg, rt, bb in ay2:
            if key in ISIM:
                havuz = [TR[x] for x in SIRA if x in ISIM]
                alanlar = [alan('Kalıp', TR[key], havuz, rnd)]
                if key in ('fail', 'meful') and rt and sound(rt): alanlar.append(alan('Kök', ' '.join(rt), [' '.join(x) for x in [rt[1] + rt[0] + rt[2], rt[0] + rt[2] + rt[1], rt[2] + rt[1] + rt[0]]], rnd))
            else:
                alanlar = [alan('Sîga', sg, [x for x in SIGA[1:] if x != sg], rnd), alan('Kalıp', TR[key], [TR[x] for x in SIRA if x not in ISIM], rnd)]
                if bb: alanlar.append(alan('Bâb', BABAD[bb], BABAD[1:], rnd))
            mad.append({"k": a, "alan": alanlar, "a": f'{kun}: «{a}» — {mana}.' + (f' Kök «{" ".join(rt)}»' if rt else '') + (f', {BABAD[bb]} bâbı' if bb else '') + f'; {sg.lower()}, {TR[key].lower()}.'})
        E.append({"tip": "tahlil", "baslik": "Kur’an’dan kelimeler", "yon": "Âyetlerden alınmış kelimeleri tahlil edin. Kelimenin başındaki «وَ، فَ» ve sonundaki zamirler sîgayı değiştirmez.", "maddeler": mad})
    # Emsile metninden boşluk
    rows = s0['rows']; idx = sorted(rnd.sample(range(len(rows)), min(4, len(rows))))
    E.append({"tip": "bosluk", "baslik": "Emsile metninden boşluk doldurma", "ar": True, "kay": f'Emsile, «{s0["tr"]}» bölümü', "maddeler": [kloz_satir(rows, i) for i in idx]})
    return {"ad": ad, "ar": s0['ar'], "grup": grup, "hedef": hedef, "etkinlik": E}

def muhtelife_unite():
    rnd = random.Random('muhtelife'); S = SR['muhtelife']; mh = motor([('نصر', 1)])[('نصر', 1)]['mh']
    E = [{"tip": "bilgi", "baslik": "Hatırla", "p": S['k'][:2] + ['Bütün satırın şerhi Emsile sayfasında “Emsile-i muhtelife” başlığının altındadır.'], "kaide": S['kd'][:4], "tablo": S['tb'][0]['t'][:8]},
         {"tip": "tablo", "baslik": "Harfleri ayırın", "yon": "Her fiilin fâ, ayn ve lâm harfini yazın.", "satirlar": [["Fiil", "Fâ’ü’l-fiil", "Ayn’ül-fiil", "Lâm’ül-fiil"]] + [[mazi1(k), '?' + k[0], '?' + k[1], '?' + k[2]] for k in ['كتب', 'جلس', 'ذهب', 'علم', 'شرف']]},
         {"tip": "bosluk", "baslik": "Muhtelife satırını tamamlayın", "ar": True, "kay": "Emsile-i muhtelife", "maddeler": [kloz_satir([{'f': x['f']} for x in mh], i, 2) for i in range(1, len(mh), 2)]},
         {"tip": "eslestir", "baslik": "Kalıbı adıyla eşleştirin", "ciftler": [[x['f'], x['ad']] for x in mh if x['k'] in ('muz', 'maziN', 'lam', 'lan', 'nehy', 'emr', 'emrGM', '_m', 'meful', 'alet', 'tafdil', 'zaman')]},
         {"tip": "dy", "maddeler": [{"s": "Emsile-i muhtelife her kalıbın yalnız ilk sîgasını verir.", "d": True, "a": "Bütün sîgalar muttaride’de çekilir."},
                                    {"s": "Sülâsî mücerredin masdarları kıyâsîdir.", "d": False, "a": "Semâîdir."},
                                    {"s": "«فَهُوَ نَاصِرٌ» ifadesindeki «هُوَ» kalıbın bir parçasıdır.", "d": False, "a": "Sıfat olduğunu hatırlatmak için konmuştur."},
                                    {"s": "Basra âlimlerine göre masdar asıl, fiil ondan türemiştir.", "d": True, "a": "Kûfe âlimleri tersini söyler."}]},
         {"tip": "ara", "baslik": "Pekiştirme", "p": ['Muhtelife satırını başka köklerle kurun.']}]
    for k in kok_sec('mazi', rnd, 3, haric=MODEL):
        m = motor([(k, BABI[k])])[(k, BABI[k])]['mh']
        E.append({"tip": "tablo", "baslik": f'«{cift(k)}» ({MANA[k]}) muhtelifesi', "yon": "Eksik kalıpları yazın.", "rtl": False,
                  "satirlar": [["Kalıp", "Şekil"]] + [[x['ad'], ('?' + x['f']) if i % 2 else x['f']] for i, x in enumerate(m) if x['k'] != '_m']})
    E.append({"tip": "sec", "baslik": "Hangi bâb?", "maddeler": [{"s": f'«{cift(k)}»', "k": BABAD[1:], "d": BABI[k] - 1, "a": f'Mâzî ayn harekesi ve muzâri‘ ayn harekesi: {BABAD[BABI[k]]} ({BABAR[BABI[k]]}).'} for k in ['كتب', 'جلس', 'ذهب', 'شرب', 'حسب', 'شرف', 'رفع', 'غفر']]})
    return {"ad": "Emsile-i muhtelife", "ar": "الأمثلة المختلفة", "grup": "Giriş", "hedef": ["Kök ve vezin («ف ع ل») kavramını oturtmak", "Muhtelife satırını ezbere söylemek", "Her kalıbın adını ve bâbları tanımak"], "etkinlik": E}

def deneme(UN):
    rnd = random.Random('emsile-deneme'); E = [{"tip": "bilgi", "baslik": "Genel deneme", "p": ['Bu ünite Emsile’nin bütün bölümlerinden karışık sorular içerir. Önce kitabı ve çalışma kitabını bitirin; sonra bu denemeyi tek oturuşta, kitaba bakmadan çözün. Hedef: her etkinlikte %80 ve üstü.']}]
    mad = []
    for key in rnd.sample(SIRA, 15):
        k = kok_sec(key, rnd, 1, haric=MODEL)[0]; s = sec(k, BABI[k], key); r = rnd.choice(tekil_satirlar(s))
        mad.append({"k": r['f'], "alan": [alan('Kalıp', TR[key], [TR[x] for x in SIRA if all(rr['f'] != r['f'] for rr in (sec(k, BABI[k], x) or {'rows': []})['rows'])], rnd), alan('Sîga / şekil', satir_ad(r), [satir_ad(x) for x in tekil_satirlar(s)], rnd)],
                    "a": f'Kök «{" ".join(k)}» ({MANA[k]}), {BABAD[BABI[k]]}; {TR[key].lower()}, {satir_ad(r).lower()}.'})
    E.append({"tip": "tahlil", "baslik": "Karışık tahlil (15)", "maddeler": mad})
    for key, k in [('lam', 'شرب'), ('emr', 'جمع'), ('tekS', 'ذكر')]:
        s = sec(k, BABI[k], key); ks = [satir_k(r) for r in s['rows']]
        E.append(cekim(f'«{cift(k)}» — {TR[key]}', k, BABI[k], key, ks[::2]))
    mad = []
    for key in ['mazi', 'muz', 'lam', 'lan', 'nehy', 'emr', 'muzM', 'fail', 'meful', 'tafdil']:
        a = ayet_bul(key, 3)
        if a: x = a[-1]; mad.append({"k": x[0], "alan": [alan('Kalıp', TR[key], [TR[y] for y in SIRA], rnd)], "a": f'{x[2]}: {x[1]}; {x[3].lower()}.'})
    E.append({"tip": "tahlil", "baslik": "Kur’an’dan kelimeler (10)", "maddeler": mad})
    E.append({"tip": "dy", "baslik": "Doğru mu, yanlış mı? (12)", "maddeler": [m for U in UN[1:] for e in U['etkinlik'] if e['tip'] == 'dy' for m in e['maddeler'][:1]][:12]})
    E.append({"tip": "eslestir", "baslik": "Edat ve amel", "ciftler": [["لَنْ", "nasbeder"], ["لَمْ", "cezmeder, geçmişe çevirir"], ["لَا (nâfiye)", "amel etmez"], ["لَا (nâhiye)", "cezmeder, yasaklar"], ["لِـ (emr)", "cezmeder, emreder"], ["مَا (nâfiye)", "mâzîyi olumsuzlar, amel etmez"], ["لَـ (kasem)", "te’kîd nûnuyla gelir"]]})
    return {"ad": "Genel deneme", "ar": "اختبار عام", "grup": "Genel deneme", "hedef": ["Emsile’nin bütün kalıplarını karışık sorularda tanımak", "Yeni köklerle tam çekim yapmak", "Kur’an kelimelerini tahlil etmek"], "etkinlik": E}

UN = [muhtelife_unite()] + [unite(k, i) for i, k in enumerate(SIRA)]
UN.append(deneme(UN))
NO = {k: i + 1 for i, k in enumerate(SIRA)}
def g(*ks): return [[f'Ünite {NO[k] + 1}: {B[k][1]}', f'#/calisma/emsile/{NO[k]}'] for k in ks]
OKU = ['Emsile’de bölümleri ve şerhlerini okuyun', '#/emsile']
TEK = lambda: [['Bugünün tekrarı', '#/tekrar'], ['Emsile karışık alıştırma', '#/emsile/alistirma']]
PROG = [
 {"ad": "Giriş: Emsile-i muhtelife", "is": [OKU, ['Ünite 1: muhtelife satırı ve bâblar', '#/calisma/emsile/0'], ['Muhtelifeyi sesli ezberleyin', '#/emsile']]},
 {"ad": "Mâzî ve mâzî menfî", "is": [OKU] + g('mazi', 'maziN')},
 {"ad": "Mâzî meçhûl", "is": [OKU] + g('maziM', 'maziMN')},
 {"ad": "Tekrar: mâzî", "is": TEK() + [['Mâzî ünitelerindeki Pekiştirme’yi yeniden çözün', '#/calisma/emsile/1']]},
 {"ad": "Muzâri‘ ve muzâri‘ menfî", "is": [OKU] + g('muz', 'muzN')},
 {"ad": "Muzâri‘ meçhûl", "is": [OKU] + g('muzM', 'muzMN')},
 {"ad": "Len ile nasb", "is": [OKU] + g('lan', 'lanM')},
 {"ad": "Lem ile cezm (cahd)", "is": [OKU] + g('lam', 'lamM')},
 {"ad": "Tekrar: muzâri‘, nasb ve cezm", "is": TEK() + [['Yanlışlarım', '#/yanlislar']]},
 {"ad": "Emr-i gâib ve meçhûl emir", "is": [OKU] + g('emrG', 'emrGM')},
 {"ad": "Nehiy", "is": [OKU] + g('nehy', 'nehyM')},
 {"ad": "Emr-i hâzır", "is": [OKU] + g('emr')},
 {"ad": "Te’kîd nûnları", "is": [OKU] + g('tekS', 'tekH', 'emrT')},
 {"ad": "Tekrar: emir, nehiy, te’kîd", "is": TEK() + [['Zayıf konularım', '#/rapor']]},
 {"ad": "İsm-i fâil ve mef‘ûl", "is": [OKU] + g('fail', 'meful')},
 {"ad": "Zaman-mekân ve âlet", "is": [OKU] + g('zaman', 'alet')},
 {"ad": "Tafdîl ve teaccüb", "is": [OKU] + g('tafdil', 'teaccub')},
 {"ad": "Tekrar: isimler", "is": TEK() + [['Muhtelifeyi başka bir kökle baştan sona söyleyin', '#/emsile']]},
 {"ad": "Genel deneme", "is": [[f'Ünite {len(UN)}: Genel deneme (kitaba bakmadan)', f'#/calisma/emsile/{len(UN) - 1}']]},
 {"ad": "Bitiriş", "is": [['Karışık alıştırma: %80 üstü hedef', '#/emsile/alistirma'], ['Yanlışlarım', '#/yanlislar'], ['Sıradaki kitap: Binâ', '#/kitap/bina']]},
]
yaz('emsile', {"id": "emsile", "baslik": "Emsile Çalışma Kitabı",
  "giris": "Emsile’nin her bölümü ayrı bir ünitedir: önce kısa hatırlatma ve Kur’an’dan örnekler, sonra çekim ve doğru-yanlış; ardından geniş bir Pekiştirme (yeni köklerle çekim, sîga-kalıp-bâb tahlili, aslını bulma, Kur’an kelimeleri, metinden boşluk). Kitabın sonunda genel deneme var. Arapça cevaplarda hareke şart değildir; doğru harekeli şekil altta gösterilir.",
  "uniteler": UN, "program": PROG})
