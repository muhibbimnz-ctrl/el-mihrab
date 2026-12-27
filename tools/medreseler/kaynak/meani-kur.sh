#!/bin/bash
# Yeni oturumda bir defa: bash tools/medreseler/kaynak/meani-kur.sh
# Kaynakları $K'ya indirir (depoya konmaz), Şâmile'den alınan kısa alıntıları yazar, yardımcı betikleri /tmp'ye koyar.
# Depo /home/claude/el-mihrab değilse betiklerdeki yol için oraya bağ kurulur.
D=$(cd "$(dirname "$0")/../../.." && pwd); K=${KAY:-/home/claude/kay}; mkdir -p "$K" /home/claude
[ -e /home/claude/el-mihrab ] || ln -s "$D" /home/claude/el-mihrab
R=https://raw.githubusercontent.com/OpenITI
al(){ [ -s "$K/$1.txt" ] || curl -sSfL --retry 3 -o "$K/$1.txt" "$R/$2" || echo "İNMEDİ $1"; }
T=0800AH/master/data/0792IbnCumarTaftazani/0792IbnCumarTaftazani.MukhtasarMacani/0792IbnCumarTaftazani.MukhtasarMacani
Q=0750AH/master/data/0739JalalDinQazwini
al muh1 $T.Sham19Y0147062BK1-ara1
al muh2 $T.ShamAY0033799-ara1
al muh3 $T.Shia003956-ara1
al des 1250AH/master/data/1230IbnAhmadDasuqi/1230IbnAhmadDasuqi.HashiyaCalaMukhtasarMacani/1230IbnAhmadDasuqi.HashiyaCalaMukhtasarMacani.Sham19Y0147062BK2-ara1
al telhis $Q/0739JalalDinQazwini.TalkhisMiftah/0739JalalDinQazwini.TalkhisMiftah.Shamela0042822BK1-ara1.completed
al idah $Q/0739JalalDinQazwini.IdahFiCulumBalagha/0739JalalDinQazwini.IdahFiCulumBalagha.JK001001-ara1
al arus 0775AH/master/data/0773BahaDinSubki/0773BahaDinSubki.CarusAfrah/0773BahaDinSubki.CarusAfrah.Sham19Y0011151-ara1
al mea 0975AH/master/data/0963CabdRahmanAbuFathCabbasi/0963CabdRahmanAbuFathCabbasi.MacahidTansis/0963CabdRahmanAbuFathCabbasi.MacahidTansis.Shamela0006951-ara1
al mif 0650AH/master/data/0626IbnMuhammadKhwarazmiSakkaki/0626IbnMuhammadKhwarazmiSakkaki.MiftahCulum/0626IbnMuhammadKhwarazmiSakkaki.MiftahCulum.Shamela0026581-ara1
al del 0475AH/master/data/0471CabdQahirJurjani/0471CabdQahirJurjani.DalailIcjaz/0471CabdQahirJurjani.DalailIcjaz.Shamela0012055-ara1
cat > "$K/hiz.txt" <<'X'
#META# Bağdâdî, Hizânetü'l-edeb, Şâmile 12732 sayfa 2079 (alıntı)
#META#Header#End#
وأنشد بعده: العائذات الطير وهو قطعة من بيت للنابغة الذبياني وهو: والمؤمن العائذات الطير يمسحها ... ركبان مكة بين الغيل والسند وقد تقدم شرحه في الشاهد السابع والأربعين بعد الثلاثمائة
PageV05P183
وهو من أبيات تسعة لسعد بن ناشب المازني أوردها أبو تمام في أوائل الحماسة وهي سأغسل عني العار بالسيف جالبا ... علي قضاء الله ما كان جالبا
PageV08P141
X
cat > "$K/yak.txt" <<'X'
#META# Yâkût, Mu'cemü'l-büldân, Şâmile 23735 sayfa 2028 (alıntı)
#META#Header#End#
وقد سمّاها عبدة بن الطبيب كوفة الجند فقال: إن التي وضعت بيتا مهاجرة ... بكوفة الجند غالت ودّها غول وأما تمصيرها وأوّليته فكانت في أيام عمر بن الخطاب
PageV04P491
X
cat > "$K/teb.txt" <<'X'
#META# Tebrîzî, Şerhu Dîvâni'l-Hamâse, Şâmile 6907 (alıntı: 213-215)
#META#Header#End#
وقال أبي بن سلمي بن ربيعة بن زبان الضبي وخيل تلافيت ريعانها ... بعجلزة جمزى المدخر هو شاعر جاهلي أيضا
PageV01P214
فلو طار ذو حافر قبلها ... لطارت ولكنه لم يطر فلو طار الخ معناه لو كان يطير فرس قبل هذه لطارت هذه من سرعتها ولكن هذا ما لا يكون
PageV01P215
X
cat > "$K/mun.txt" <<'X'
#META# el-Müntahal, Şâmile 21105 (alıntı)
#META#Header#End#
وقال أبو محمد الخازن:
لا أستقرُّ بأرضٍ أو أسيرُ إلى ... أخرى بشخص قريبٍ عزمهُ نائي
يوماً بحزوى ويوماً بالعراق ويو ... ماً بالعذيب ويوماً بالخُليصاءِ
PageV01P218
X
cat > "$K/has.txt" <<'X'
#META# Seâlibî, Hâssu'l-hâss, Şâmile 7830 sayfa 193-194 (alıntı)
#META#Header#End#
أبو نصر محمد بن عبد الجبار العتبي: بنفسي من غدا ضيفا عزيزا ... علي وإن لقيت به عذابا
PageV01P199
وقوله في العتاب: لا تحسبن بشاشتي لك عن رضى ... فوحق فضلك إنني أتملق ولئن نطقت بشكر برك مفصحا ... فلسان حالي بالشكاية أنطق
PageV01P200
X
cat > "$K/nef.txt" <<'X'
#META# Makkarî, Nefhu't-tîb, Şâmile 1002 sayfa 1609-1610 (alıntı)
#META#Header#End#
وفضح كل من طمع بعده في اللحاق، وهو أبو إسحاق ابن خفاجة القائل
PageV03P200
والقائل: لله نهر سال في بطحاء ... أشهى ورودا من لمى الحسناء والريح تعبث بالغصون وقد جرى ... ذهب الأصيل على لجين الماء
PageV03P201
X
cat > "$K/tem.txt" <<'X'
#META# Seâlibî, et-Temsîl ve'l-muhâdara, Şâmile 5683 (alıntı)
#META#Header#End#
كثير: كما أبرقت قوما عطاشا غمامة ... فلما رجوها أقشعت وتجلت
PageV01P239
X
cat > "$K/env.txt" <<'X'
#META# İbn Ma'sûm, Envârü'r-rebî', Şâmile 5446 (alıntı)
#META#Header#End#
ومن الغلو المقبول، ما أخرج مخرج الهزل والخلاعة كقول أبي الشكر محمود بن سليمان بن سعيد الموصلي المعروف بابن المحتسب من قصيدة: أمر بالكرم خلف حائطه ... تأخذني نشوة من الطرب أسكر بالأمس إن عزمت على الشرب غدا إن ذا من العجب
PageV01P318
X
cat > "$K/fut.txt" <<'X'
#META# el-Kādî, Şi'ru'l-fütûhi'l-İslâmiyye, Şâmile 10001 sayfa 188-190 (alıntı)
#META#Header#End#
إذ يروى أن نونيته المطولة صدرت عنه في الفتوح، ويصف فيها بلاءه في القادسية ونهاوند
PageV01P194
والقادسية حين زاحم رستم ... كنا الحماة بهن كالأشطان الضاربين بكل أبيض مخذم ... والطاعنين مجامع الأضغان
PageV01P196
X
cp "$D"/tools/medreseler/kaynak/meani-arac/* /tmp/
rm -f "$K"/*.ara.pkl
python3 - "$K" <<'P'
import re,sys
for f in ('mea','mif','del'):  # numarası boş (V00P000) sayfalar: önceki sayfa + 1
    y=f'{sys.argv[1]}/{f}.txt';q=re.split(r'(PageV\d+P\d+)',open(y,encoding='utf8').read());v,p=1,0
    for i in range(1,len(q),2):
        a,b=map(int,re.findall(r'\d+',q[i]))
        if (a,b)==(0,0):a,b=v,p+1;q[i]=f'PageV{a:02d}P{b:03d}'
        v,p=a,b
    open(y,'w',encoding='utf8').write(''.join(q))
t=open(sys.argv[1]+'/des.txt',encoding='utf8').read().split('#META#Header#End#')[-1].replace('\n~~',' ').replace('\n',' ')
q=re.split(r'PageV(\d+)P(\d+)',t);S={}
for i in range(0,len(q)-1,3):a=f'{int(q[i+1])}/{int(q[i+2])}';S[a]=(S.get(a,'')+' '+q[i]).strip()
open('/tmp/des-oku.txt','w',encoding='utf8').write('\n'.join(f'[[{a}]] {x}' for a,x in S.items()))
print('Desûkî sayfa:',len(S))
P
python3 -c "import playwright,numpy,PIL" 2>/dev/null || echo "PDF ve ekran görüntüsü için: pip install --break-system-packages playwright numpy pillow; Chromium yolu CHROME değişkenine"
ls -la "$K"/*.txt
