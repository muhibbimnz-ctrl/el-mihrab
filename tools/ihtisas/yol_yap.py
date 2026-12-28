# data/ihtisas/yol.json: her ilimde sırayla okunacak kitaplar, lazım oldukça bakılacaklar ve uyarılar.
# Satır: [kitap kimliği, program kaydı (j: aynı seviye, "s.j": başka seviye, -1: yok), not]. 'p' = kitap değil, programdaki iş.
# python3 tools/ihtisas/yol_yap.py  (denetler: her kitap ya sırada ya başvuruda)
import json, os
K = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'data', 'ihtisas')
SAC = 'Saçaklızâde, Tertîbü’l-ulûm, '
def sh(b, p): return f'https://shamela.ws/book/{b}/{p}'
HAS = ['Diyanet Haseki Dinî Yüksek İhtisas Merkezi: hadiste Ebû Dâvûd, tefsirde Nesefî ve İbn Kesîr, fıkıhta Hidâye', 'https://istanbulihtisas.diyanet.gov.tr/Sayfalar/ContentDetail.aspx?MenuCategory=Kurumsal1&ContentID=tanitim']
TER = [SAC + 's. 210: ilimlerin sırası', sh(20970, 132)]
YOK = 'Bu ilim için medreselerde veya ihtisas merkezlerinde yerleşmiş bir kitap sırası bulamadık. Sıra kolaydan zora kuruldu: önce Türkçe giriş, sonra klasik kaynak, en son ayrıntılı araştırma.'
Y = {
'tefsir': {
 'g': 'Sıra, medrese usulüne göre kısa tefsirden büyük tefsire gider. Saçaklızâde tefsiri fıkıh ve hadisten sonraya koyar; yani bu yola girmeden önce Arapça, fıkıh ve hadis temeli gerekir.',
 'kay': [TER, [SAC + 's. 211: tefsirde kısa, orta ve geniş mertebe', sh(20970, 133)], HAS],
 's': [
  [['p', 0], ['p', 1], ['p', 2]],
  [['tefsir5', 0], ['tefsir1', -1, 'Küçük bir risale. Tefsirin hangi kaynaklarla yapılacağını kısaca öğretir.'], ['tefsir2', 1]],
  [['tefsir8', 0], ['tefsir10', 2], ['tefsir7', 1], ['tefsir4', 3]],
  [['tefsir11', 0], ['tefsir12', 1], ['tefsir14', 3], ['tefsir13', 2], ['tefsir3', 4]],
  [['tefsir30', 0], ['p', 1], ['tefsir16', 2], ['tefsir18', 2], ['p', 3]]],
 'b': [['tefsir6', 'Âyetin kısa ve kolay anlamı için.'], ['tefsir17', 'Türkçe geniş açıklama için.'], ['tefsir19', 'Bugünün Türkçesiyle tefsir için.'], ['tefsir24', 'Bir âyetin iniş sebebine bakmak için.'], ['tefsir25', 'İniş sebebini Vâhidî ile karşılaştırmak için.'], ['tefsir26', 'Nesih meselesi geçtiğinde.'], ['tefsir9', 'Rivayet tefsirini kısaca görmek için.'], ['tefsir15', 'Beyzâvî okurken, Osmanlı âlimlerinin yorumu için.'], ['tefsir29', 'Usûl konularını kısaca toparlamak için.'], ['tefsir27', 'İ‘câz konusunda.'], ['tefsir28', 'İ‘câz ve nazım konusunda; Belâgat alanında baştan sona okunur.'], ['tefsir21', 'Kıraat çalışacaksan önce bu.'], ['tefsir22', 'Kıraatte Teysîr’den sonra; ezberlenir.'], ['tefsir23', 'Kıraatin en geniş kaynağı.'], ['tefsir20', 'Yedi kıraatin ilk kaynağı.']],
 'u': [['Taberî, Râzî ve Kurtubî ile başlama', 'Saçaklızâde bu büyüklükteki tefsirleri son mertebe sayar. Önce kısa, sonra orta boy bir tefsir bitir.'], ['Keşşâf’ı tek başına okuma', 'Belâgatta çok güçlüdür, fakat müellifi Mu‘tezilîdir. İtikad konularında yanında İbnü’l-Müneyyir’in el-İntisâf’ı bulunsun.'], ['Medârik ile Beyzâvî’yi aynı anda başlatma', 'Biri bitsin, öbürü başlasın; ikisi de Keşşâf’tan beslenir ve birbirine karışır.']]},
'fikih': {
 'g': 'Sıra Hanefî medrese yoludur: Kudûrî ilk, Hidâye orta mertebedir. Saçaklızâde Kudûrî’yi sarf ve nahivden hemen sonraya, Hidâye’yi ise fıkıh usûlünden sonraya koyar.',
 'kay': [TER, [SAC + 's. 213: Kudûrî ve Hidâye’nin mertebesi', sh(20970, 135)], ['Halebî, Mülteka’l-ebhur, s. 13: Kudûrî, Muhtâr, Kenz ve Vikāye’yi topladığını söyler', sh(6185, 4)], ['Berketî, Kavâidü’l-fıkh, s. 574: fetvada tek başına kullanılmayan kitaplar', sh(6284, 556)], HAS],
 's': [
  [['fikih1', 0], ['fikih2', 1]],
  [['fikih3', 0], ['usul4', 1], ['fikih4', 2]],
  [['usul5', -1, 'Hidâye’den önce usûl. Bir şerhle oku.'], ['fikih6', 0], ['fikih8', 1], ['fikih12', 2]],
  [['usul6', -1, 'Menâr’dan sonra usûlün ileri kitabı.'], ['kut:fikih:30', 1], ['fikih9', 0], ['kut:fikih:45', 3]],
  [['usul23', 0], ['usul22', -1, 'Makāsıd ilminin ana kitabı.'], ['p', 1], ['p', 2]]],
 'b': [['kut:fikih:33', 'Mülteka’da anlamadığın yerin şerhi.'], ['fikih11', 'Bir meselenin delilini düzenli hâlde görmek için.'], ['fikih10', 'Bir meseleyi en geniş hâliyle görmek için.'], ['kut:fikih:15', 'Fetva aramak için.'], ['usul24', 'Kavâid ve muamelât için.'], ['fikih5', 'Kısa ve çok yoğun metin. Mülteka onu zaten içine alır.'], ['fikih7', 'Osmanlı’nın yaygın ders kitabı. Mülteka yerine de okunabilir.'], ['fikih13', 'Şâfiî görüşü için.'], ['fikih14', 'Mâlikî görüşü için.'], ['fikih15', 'Hanbelî görüşü için.'], ['usul1', 'Usûle kolay bir giriş istersen.'], ['usul2', 'Usûle kolay bir giriş istersen.'], ['usul3', 'Türkçe usûl kitabı.'], ['usul7', 'Mirkāt’ı bitirip derinleşmek istersen.'], ['usul8', 'Hanefî kaidelerinin ilk kaynağı.'], ['usul9', 'Hanefî usûlünün ilk büyük kitabı.'], ['usul10', 'Menâr’ın dayandığı kitap.'], ['usul11', 'Menâr’ın dayandığı ikinci kitap.'], ['usul12', 'İki usûl yolunu birleştirir; zordur.'], ['usul13', 'Usûlün ilk kitabı.'], ['usul16', 'Kelâmcıların usûlünde önce buna bak.'], ['usul14', 'Mu‘tezile usûlü.'], ['usul15', 'Şâfiî usûlü.'], ['usul17', 'Şâfiî usûlü, ileri.'], ['usul18', 'Şâfiî usûlü, ileri.'], ['usul19', 'Şâfiî usûlünün kısa metni.'], ['usul20', 'Şâfiî usûlünün geç dönem metni.'], ['usul21', 'Birbirine benzeyen kaidelerin farkı için.']],
 'u': [['Hidâye’ye usûlden önce geçme', 'Saçaklızâde, Kudûrî’nin usûl bilmeden anlaşılacağını, Hidâye’nin ise anlaşılmayacağını söyler.'], ['Şu kitaplardan tek başına fetva çıkarma', 'ed-Dürrü’l-muhtâr, en-Nehrü’l-fâik, Aynî’nin Kenz şerhi ve el-Eşbâh çok kısadır. Berketî, hâşiye ve şerhlerine bakmadan bunlarla fetva verilmemesini söyler.'], ['Zayıf nakil taşıyan kitaplar', 'Zâhidî’nin el-Kunye’si, Molla Miskîn’in Kenz şerhi ve Kuhistânî’nin Nikāye şerhi. Berketî, bunlardaki bilginin asıl kaynağı bulunmadan fetvada kullanılmamasını söyler.'], ['Reddü’l-muhtâr ders kitabı değildir', 'Baştan sona okumaya kalkma. Bir babı seç, onu bitir; gerisi başvuru içindir.']]},
'hadis': {
 'g': 'Kısa hadis kitaplarından Kütüb-i Sitte’ye, oradan şerhlere gidilir. Sahîhayn’dan sonra sünenlerin gelmesi İbnü’s-Salâh ve Nevevî’nin verdiği sıradır.',
 'kay': [['Nevevî, İrşâdü tullâbi’l-hakāik, 1/520: önce Sahîhayn, sonra Ebû Dâvûd, Tirmizî, Nesâî', sh(127654, 517)], ['Ahmed Şâkir, el-Bâisü’l-hasîs, s. 325: sünenlerden sonra müsnedler ve Muvatta', sh(150481, 318)], ['Bekir Ebû Zeyd, Hilyetü tâlibi’l-ilm, s. 156: Kırk Hadis, Umde, Bulûğ, sonra ana kitaplar; usûlde Nuhbe', sh(9884, 19)], TER, HAS],
 's': [
  [['hadis1', 0], ['hadis2', 1], ['hadis6', 2], ['hadis4', -1, 'Kısa bir manzume. Hadis terimlerini ezberlemek için.']],
  [['hadis5', 0], ['hadis3', 1], ['p', 2]],
  [['hadis8', 0], ['hadis9', 1], ['hadis10', 2], ['hadis11', 2], ['hadis12', -1, 'Ebû Dâvûd ve Tirmizî’den sonra.'], ['hadis13', -1, 'Altı kitabın sonuncusu; öncekilerde olmayan hadislerine dikkat et.'], ['hadis17', -1, 'Nuhbe’den sonra usûlün ana kitabı.'], ['hadis18', 3]],
  [['hadis7', -1, 'Hem hadis hem fıkıh kitabı. Sünenlerden sonra oku.'], ['hadis14', 0], ['hadis15', 1], ['hadis26', 3]],
  [['hadis25', 2], ['p', 0], ['p', 1]]],
 'b': [['hadis16', 'Müslim okurken anlamadığın yerin şerhi.'], ['hadis19', 'Bir râvinin durumuna hızlıca bakmak için.'], ['hadis20', 'Râvinin hocaları ve talebeleri için.'], ['hadis21', 'Tenkit edilmiş râviler için.'], ['hadis27', 'Cerh ve ta‘dîl lafızlarını anlamak için.'], ['hadis28', 'Hanefîlerin hadis usûlü için.'], ['hadis22', 'Usûlün ilk kitabı.'], ['hadis23', 'Usûlün ilk kaynaklarından.'], ['hadis24', 'Rivayet kaideleri için.']],
 'u': [['Fethu’l-bârî ile başlama', 'Önce Buhârî’nin metnini bitir. Şerhi seçtiğin bölümlerde kullan.'], ['Ricâl kitapları baştan sona okunmaz', 'Mîzân ve Tehzîb sözlük gibidir; râvi araştırırken açılır.'], ['Yalnız okuyup geçme', 'İbnü’s-Salâh, hadisi anlamadan sadece dinleyip yazmakla yetinmeyi doğru bulmaz.']]},
'akaid': {
 'g': 'Önce delile girmeden akaid metni, sonra şerhi, en son geniş kelâm kitapları. Saçaklızâde kelâmı mantık ve münazaradan sonraya koyar.',
 'kay': [TER, [SAC + 's. 212: kelâmda üç mertebe', sh(20970, 134)], [SAC + 's. 214: Mevâkıf ve Makāsıd son mertebedir', sh(20970, 136)]],
 's': [
  [['p', 1], ['akaid2', 0]],
  [['akaid1', 1], ['akaid4', 0], ['akaid5', 0], ['akaid23', 2]],
  [['akaid12', 2], ['akaid11', 2], ['akaid8', 0], ['akaid9', 1], ['p', 3]],
  [['akaid14', 0], ['akaid13', 1], ['kut:akaid:73', 2], ['p', 3]],
  [['p', 0], ['p', 1], ['p', 2]]],
 'b': [['akaid3', 'Mâtürîdî akaidini ezberlemek istersen.'], ['akaid6', 'Eş‘arî akaidini ezberlemek istersen.'], ['akaid7', 'Selefî çizgiyi kendi metninden görmek için.'], ['akaid10', 'Eş‘arî’nin kendi görüşü için.'], ['akaid15', 'Şerhu’l-Akāid’den sonra bir Hanefî kelâmcının özeti.'], ['akaid17', 'İlk dönem Eş‘arî kelâmı.'], ['akaid19', 'Bilgi konusunda, ileri.'], ['akaid20', 'Münazara âdâbını öğrenmek için.'], ['akaid21', 'Fırkaların görüşü için ilk kaynak.'], ['akaid22', 'Fırkaları karşılaştırmak için.'], ['akaid24', 'Eş‘arî ve Mâtürîdî farkları için.'], ['akaid25', 'Eş‘arî ve Mâtürîdî farkları için.']],
 'u': [['Mevâkıf ve Makāsıd’a erken geçme', 'Saçaklızâde bu iki kitabı son mertebeye koyar.'], ['Tartışmaya dalma', 'Gazzâlî, sonradan çıkan cedel tartışmalarından şiddetle sakındırır. Saçaklızâde de kelâmla uzun uğraştıktan sonra bundan döndüğünü anlatır.'], ['Mantık bilmeden Şerhu’l-Akāid zordur', 'Önce Îsâgūcî gibi kısa bir mantık kitabı oku.']]},
'belagat': {
 'g': 'Önce sarf ve nahiv, sonra belâgat. Belâgatta ilk kitap Telhîs, orta kitap el-Îzâh, son mertebe şerhlerdir.',
 'kay': [[SAC + 's. 215: Telhîs, Îzâh, sonra şerhler', sh(20970, 137)], [SAC + 's. 216: nahivde Kâfiye ve Muğni’l-lebîb', sh(20970, 138)], TER],
 's': [
  [['belagat1', -1, 'Fiil çekimlerini ezberle.'], ['belagat2', -1, 'Sarfın ikinci kitabı.'], ['belagat4', -1, 'Nahve giriş; âmilleri ezberle.'], ['belagat5', 0], ['belagat6', 0], ['belagat11', 1]],
  [['belagat14', 0], ['belagat15', 1]],
  [['belagat16', '3.2'], ['belagat20', 0], ['belagat21', 1], ['belagat17', 2], ['belagat10', -1, 'Saçaklızâde’ye göre nahivde orta mertebe bunsuz tamam olmaz.']],
  [['belagat18', 1], ['belagat26', 0], ['belagat27', -1, 'Kur’an i‘câzı üzerine ilk büyük kitaplardan.']],
  [['p', 0], ['p', 1]]],
 'b': [['belagat3', 'Maksûd’dan sonra sarfı pekiştirmek için.'], ['belagat7', 'Kâfiye’de anlamadığın yerin şerhi.'], ['belagat8', 'İzhâr ve Kâfiye yerine de okunabilir.'], ['belagat9', 'Nahvi Elfiyye yolundan okumak istersen.'], ['belagat12', 'Bol örnek ve alıştırma için.'], ['belagat13', 'Terimlerin Türkçesi için.'], ['belagat19', 'Telhîs’in geniş şerhi.'], ['belagat22', 'Edebiyat zevki için.'], ['belagat23', 'Bedî‘ ilminin ilk kitabı.'], ['belagat24', 'Nesir ve şiir sanatı için.'], ['belagat25', 'Fesahat konusunda.'], ['belagat28', 'İ‘câz konusunda kısa bir risale.'], ['belagat29', 'Bir âyetin i‘râbı için.'], ['belagat30', 'Mutavvel’de zor yerler için.'], ['belagat31', 'Türkçe belâgat kaideleri için.']],
 'u': [['Nahiv bitmeden Telhîs’e geçme', 'Belâgat, cümle bilgisinin üstüne kurulur.'], ['Mutavvel ile başlama', 'Saçaklızâde şerhleri son mertebe sayar. Önce Telhîs ve el-Îzâh.'], ['Bir seferde bir metin', 'Telhîs, Muhtasar ve Mutavvel aynı konuları işler. Birini bitirmeden öbürünü açma.']]},
'islamtarihi': {
 'g': YOK, 'kay': [],
 's': [
  [['islamtarihi2', 0], ['islamtarihi3', 1]],
  [['islamtarihi1', 1], ['islamtarihi6', 0], ['islamtarihi11', 2]],
  [['islamtarihi12', 0], ['islamtarihi15', -1, 'Emevî dönemine Türkçe giriş.'], ['islamtarihi16', -1, 'Abbâsî dönemine Türkçe giriş.'], ['islamtarihi14', 1], ['islamtarihi17', 2]],
  [['islamtarihi23', 0], ['islamtarihi19', 1], ['islamtarihi25', 2]],
  [['islamtarihi30', -1, 'Osmanlı çalışacaksan ilk kitap.'], ['p', 0], ['p', 1]]],
 'b': [['islamtarihi4', 'Siyeri geniş Türkçe okumak istersen.'], ['islamtarihi5', 'O dönemin hayatı ve kurumları için.'], ['islamtarihi7', 'Gazvelerin ayrıntısı için.'], ['islamtarihi8', 'Sahâbe ve tâbiîn hayatları için.'], ['islamtarihi9', 'Siyerden çıkan hükümler için.'], ['islamtarihi10', 'Siyer rivayetlerini karşılaştırmak için.'], ['islamtarihi13', 'Aileler ve Emevî dönemi için.'], ['islamtarihi18', 'Kültür ve coğrafya bilgisi için.'], ['islamtarihi20', 'Bağdat ve âlimler için.'], ['islamtarihi21', 'Olayları yıl yıl aramak için.'], ['islamtarihi22', 'Vefat eden âlimleri aramak için.'], ['islamtarihi24', 'Tarih ilminin değeri ve usûlü için.'], ['islamtarihi26', 'Hangi dönemin kaynağı nedir, görmek için.'], ['islamtarihi27', 'Selçuklu dönemi için.'], ['islamtarihi28', 'Eyyûbî ve Memlük dönemi için.'], ['islamtarihi29', 'İlk Osmanlı dönemi için.'], ['islamtarihi31', 'Kolay okunan genel tarih.']],
 'u': [['Taberî ve İbnü’l-Esîr ile başlama', 'Ciltlerce rivayettir. Önce dönemin çerçevesini kısa bir kitaptan öğren.'], ['Kaynakta geçen her haber doğru demek değildir', 'Taberî rivayetleri râvileriyle aktarır, elemeyi okuyana bırakır. Farklı rivayetleri karşılaştır.'], ['Vâkıdî’yi tek başına delil yapma', 'Gazveler konusunda zengindir, fakat hadisçiler onu tenkit etmiştir. İbn Hişâm ve hadis kitaplarıyla karşılaştır.']]},
'dinler': {
 'g': YOK, 'kay': [],
 's': [
  [['dinler1', 0], ['dinler4', 1], ['p', 2]],
  [['dinler2', 0], ['dinler3', 1], ['p', 2]],
  [['dinler6', 0], ['dinler8', 1], ['dinler30', 3], ['dinler7', 2]],
  [['dinler23', 0], ['dinler24', 1], ['dinler27', 2], ['dinler25', 2], ['dinler28', 3]],
  [['p', 0], ['dinler31', 1], ['p', 2], ['p', 3]]],
 'b': [['dinler5', 'Tümer ve Küçük yerine de okunabilir.'], ['dinler17', 'Yahudilik çalışacaksan.'], ['dinler18', 'Hıristiyanlık çalışacaksan.'], ['dinler19', 'Hint ve Çin dinleri için.'], ['dinler20', 'Sâbiîler için.'], ['dinler21', 'Zerdüştîlik ve eski İran için.'], ['dinler22', 'Hint kutsal metinleri için.'], ['dinler9', 'Takvimler ve bayramlar için.'], ['dinler10', 'Câhiliye putları için.'], ['dinler16', 'Hıristiyanlıkla tartışmada en geniş kitaplardan.'], ['dinler15', 'Hıristiyanlığa cevap; geniş.'], ['dinler14', 'Hıristiyan ve Yahudilere cevap; kısa.'], ['dinler11', 'İlk reddiyelerden; kısa.'], ['dinler12', 'Hıristiyan fırkaları için ilk kaynak.'], ['dinler13', 'Kelâmcının diğer dinlere cevabı.'], ['dinler26', 'Dinlerin genel tarihi için.'], ['dinler29', 'Yöntem konusunda.'], ['dinler32', 'Batılı araştırmacıları tanımak için.'], ['dinler33', 'Din kavramı üzerine; İngilizce.'], ['dinler34', 'Karşılaştırma yöntemi için; İngilizce.'], ['dinler35', 'Madde aramak için; İngilizce.']],
 'u': [['Reddiyeyle başlama', 'Reddiye cevap vermek için yazılır. Önce o dini tanıtan bir kitap ve kendi kutsal metninden bir bölüm oku.'], ['Batılı teorilere erken geçme', 'Eliade, Otto ve Durkheim kendi görüşlerini savunur. Dinleri tanımadan okursan onların gözüyle bakmaya başlarsın.']]},
'mezhepler': {
 'g': YOK, 'kay': [],
 's': [
  [['mezhepler1', 0], ['p', 1]],
  [['mezhepler2', 0], ['mezhepler3', 2], ['mezhepler4', 1]],
  [['mezhepler13', 1], ['mezhepler11', 0], ['mezhepler12', 2], ['mezhepler7', 3]],
  [['mezhepler10', 0], ['mezhepler18', 0], ['mezhepler16', 1], ['mezhepler17', 1], ['mezhepler15', 3], ['mezhepler22', 3], ['p', 2]],
  [['p', 0], ['p', 1], ['p', 2], ['p', 3]]],
 'b': [['mezhepler5', 'Terimlere bakmak için.'], ['mezhepler6', 'İlk ayrılıkların sebebi için.'], ['mezhepler8', 'Hâricîler ve İbâdiyye için.'], ['mezhepler9', 'İlk Şiî hareketler için.'], ['mezhepler32', 'İsmâiliyye için.'], ['mezhepler33', 'Şîa’nın genel tarihi için.'], ['mezhepler19', 'İmâmiyye’nin kendi görüşü için.'], ['mezhepler20', 'İsmâilî bir müellifin gözüyle fırkalar.'], ['mezhepler21', 'İbâdî bir müellifin gözüyle fırkalar.'], ['mezhepler25', 'Zeydî bir müellifin gözüyle fırkalar.'], ['mezhepler14', 'Bağdâdî’nin yolunda kısa bir kitap.'], ['mezhepler23', 'Fırkaların kısa listesi için.'], ['mezhepler24', 'Farsça ilk kaynaklardan.'], ['mezhepler26', 'Bid‘at tenkidi için.'], ['mezhepler27', 'Anadolu’daki tarikatlar için.'], ['mezhepler28', 'Bektaşîlik için.'], ['mezhepler29', 'Osmanlı’daki tartışmalar için.'], ['mezhepler30', 'Türkler ve mezhepler için.'], ['mezhepler31', 'Selçuklu dönemi için.']],
 'u': [['Bir fırkayı yalnız karşıtından öğrenme', 'Mu‘tezile’yi Bağdâdî’den okuduysan Hayyât’tan da oku. İkisini yan yana koy.'], ['Yazarın mezhebini unutma', 'Fırka kitaplarının çoğunu bir tarafın âlimi yazmıştır. Kitabı açmadan önce müellifin kim olduğuna bak.']]},
'sanatlar': {
 'g': YOK, 'kay': [],
 's': [
  [['p', 0], ['sanatlar1', 1]],
  [['sanatlar5', 0], ['sanatlar3', 1]],
  [['sanatlar6', 0], ['sanatlar2', 1]],
  [['sanatlar8', 0], ['sanatlar13', 2], ['sanatlar11', 1]],
  [['sanatlar4', 0], ['sanatlar14', 1]]],
 'b': [['sanatlar9', 'Mimar Sinan’ın yapı listesi için.'], ['sanatlar7', 'Ebru çalışacaksan.'], ['sanatlar10', 'Mûsiki nazariyatının ilk risaleleri.'], ['sanatlar12', 'İbn Sînâ’nın mûsiki bahsi.'], ['sanatlar15', 'Merâgī’nin geniş kitabı.'], ['sanatlar16', 'Türkçe ilk edvâr kitaplarından.'], ['sanatlar17', 'Osmanlı makamları ve notası için.']],
 'u': [['Sanat kitaptan öğrenilmez', 'Bu kitaplar tarihini ve nazariyatını öğretir. Hat, tezhip, ebru ve mûsikinin kendisi bir hocadan meşk edilir.'], ['Eski Batılı kitaplara dikkat', 'Buradaki Fransızca ve İngilizce kitaplar yüz yıl kadar öncesine aittir. Tarihlendirme ve yorumlarını yeni araştırmalarla karşılaştır.']]},
}
AYNI = {'akaid16', 'akaid18'}  # akaid8 ve akaid12 ile aynı kitap
def main():
    pd = json.load(open(f'{K}/kitap-pdf.json'))['k']; hata = []
    for a, y in Y.items():
        d = json.load(open(f'{K}/{a}.json'))
        ids = [b['id'] for s in d['basamaklar'] + (d.get('usul') or {}).get('basamaklar', []) for b in s['kitaplar']]
        g = []
        if len(y['s']) != len(d['program']): hata.append(f'{a}: seviye sayısı')
        for i, s in enumerate(y['s']):
            for r in s:
                j = r[1]
                if j != -1:
                    sv, jj = map(int, j.split('.')) if isinstance(j, str) else (i, j)
                    d['program'][sv]['oku'][jj]
                elif len(r) < 3: hata.append(f'{a} {r}: not yok')
                if r[0] != 'p': g.append(r[0])
        g += [r[0] for r in y['b']]
        for x in g:
            if x.startswith('kut:'):
                if x not in pd or not d['kutuphane'][int(x.split(':')[2])]: hata.append(x)
            elif x not in ids: hata.append(f'{a}: {x} yok')
        if len(g) != len(set(g)): hata.append(f'{a}: tekrar {[x for x in g if g.count(x) > 1]}')
        ek = set(ids) - set(g) - AYNI
        if ek: hata.append(f'{a}: yerleşmemiş {sorted(ek)}')
    print('\n'.join(hata) or 'tamam'); assert not hata
    json.dump(Y, open(f'{K}/yol.json', 'w'), ensure_ascii=False, separators=(',', ':'))
if __name__ == '__main__': main()
