/* el-Mihrâb · Sesli Kitaplık (Ravi tarzı sesli kitap kataloğu)
   Katalog IslamHouse API'sinden telefonda kurulur ve saklanır (aşağıda "katalog").
   Ses ve PDF dosyaları IslamHouse sunucusunda kalır; uygulama yalnız bağlantı verir, kaynak her kitapta belirtilir.
   Telefonda saklananlar (hesaba gönderilmez): sesli.v1 = {k:{id:{p,t,son,b:[biten bölümler]}}, fav:[id], is:[{id,p,t,n,z}], hiz} */
(function(){
'use strict';
var API='https://api3.islamhouse.com/v3/paV29H2gm56kvLPy/main/';
/* kapak renkleri: canlı, mavisiz */
var RAF_RENK={kitap:['#173d30','#245a46'],akaid:['#1d2c4a','#2d4270'],hadis:['#173d30','#245a46'],fikih:['#4a1a1c','#6e2a2c'],usul:['#4a3a1a','#6b552a'],nahiv:['#3a2a4a','#54406a'],tecvid:['#173d3d','#245a5a'],tefsir:['#1f3a2a','#2f5a40'],mutun:['#4a2a1a','#6b402a'],ahlak:['#4a1a2c','#6e2a44'],arapca:['#1a3a3a','#2a5555'],siyer:['#3f2e14','#5e4520'],farsca:['#2a1a3a','#40285a'],ingilizce:['#1d2c4a','#2d4270'],turkce:['#4a1a1c','#6e2a2c'],klasik:['#2a3a1a','#40552a']};
var RAFLAR=[['akaid','Akaid'],['hadis','Hadis'],['fikih','Fıkıh'],['usul','Usûl-i Fıkıh'],['tefsir','Tefsir'],['tecvid','Tecvid ve Kırâat'],['nahiv','Nahiv ve Sarf'],['mutun','Diğer Mütûn'],['ahlak','Dua ve Ahlak'],['siyer','Siyer ve Tarih'],['arapca','Arapça Edebiyat'],['farsca','Farsça ve Doğu Edebiyatı'],['kitap','Sesli Kitaplar'],['turkce','Türkçe Sesli Kitaplar'],['ingilizce','English'],['klasik','English Classics']];
var RAF_AR={akaid:'العقيدة',hadis:'الحديث',fikih:'الفقه',usul:'أصول الفقه',tefsir:'التفسير',tecvid:'التجويد والقراءات',nahiv:'النحو والصرف',mutun:'المتون',ahlak:'الأذكار والآداب',arapca:'الأدب العربي',siyer:'السيرة والتاريخ',farsca:'ادبیات فارسی',kitap:'كتب صوتية',ingilizce:'English',klasik:'Classics',turkce:'Türkçe'};
/* Yalnız klasik, Ehl-i Sünnet'in ortak kabul ettiği metinler alınır (IslamHouse için izin listesi).
   Vehhâbî/Selefî müelliflerin kitapları ve bu çevrenin şerh/dersleri alınmaz (15 Aralık 2026 kararı).
   [normalize başlıkta aranan, raf, Türkçe ad, müellif] */
var IZIN=[
 ['زاد المعاد','siyer',"Zâdü'l-Meâd fî Hedyi Hayri'l-İbâd",'ابن قيم الجوزية'],
 ['^الفوائد لابن (ال)?قيم','ahlak',"el-Fevâid",'ابن قيم الجوزية'],
 ['الداء والدواء','ahlak',"ed-Dâ ve'd-Devâ (el-Cevâbü'l-Kâfî)",'ابن قيم الجوزية'],
 ['عده الصابرين','ahlak',"Uddetü's-Sâbirîn ve Zahîratü'ş-Şâkirîn",'ابن قيم الجوزية'],
 ['طريق الهجرتين','ahlak',"Tarîku'l-Hicreteyn ve Bâbü's-Saâdeteyn",'ابن قيم الجوزية'],
 ['الوابل الصيب','ahlak',"el-Vâbilü's-Sayyib mine'l-Kelimi't-Tayyib",'ابن قيم الجوزية'],
 ['الميميه لابن القيم|ميميه ابن القيم','ahlak',"el-Kasîdetü'l-Mîmiyye",'ابن قيم الجوزية'],
 ['^وصف الجنه من نونيه ابن القيم','ahlak',"Nûniyye'den Cennet'in vasfı",'ابن قيم الجوزية'],
 ['^نونيه ابن القيم','akaid',"en-Nûniyye (el-Kâfiyetü'ş-Şâfiye)",'ابن قيم الجوزية'],
 ['^شرح شذور الذهب','nahiv',"Şerhu Şüzûri'z-Zeheb (müellifin kendi şerhi)",'ابن هشام الأنصاري',1],
 ['^شرح كافيه ابن الحاجب','nahiv',"Şerhu Kâfiyeti İbni'l-Hâcib",'رضي الدين الأستراباذي',1],
 ['الطحاويه','akaid',"el-Akîdetü't-Tahâviyye",'الإمام أبو جعفر الطحاوي'],
 ['الاربعين النوويه|الاربعون النوويه|الاربعين للنووي|الاربعين النووي','hadis',"Erbaîn (Nevevî'nin Kırk Hadisi)",'الإمام النووي'],
 ['رياض الصالحين','hadis',"Riyâzü's-Sâlihîn",'الإمام النووي'],
 ['بلوغ المرام','hadis',"Bulûğu'l-Merâm",'ابن حجر العسقلاني'],
 ['عمده الاحكام','hadis',"Umdetü'l-Ahkâm",'عبد الغني المقدسي'],
 ['مختصر صحيح البخاري للقرطبي','hadis',"Muhtasaru Sahîhi'l-Buhârî (Ebü'l-Abbas el-Kurtubî)",'أبو العباس القرطبي'],
 ['تلخيص صحيح مسلم','hadis',"Telhîsu Sahîhi Müslim (Ebü'l-Abbas el-Kurtubî)",'أبو العباس القرطبي'],
 ['صحيح البخاري','hadis',"Sahîh-i Buhârî",'الإمام البخاري'],
 ['صحيح مسلم','hadis',"Sahîh-i Müslim",'الإمام مسلم'],
 ['سنن الترمذي|جامع الترمذي','hadis',"Sünen-i Tirmizî",'الإمام الترمذي'],
 ['سنن ابن ماجه','hadis',"Sünen-i İbn Mâce",'ابن ماجه'],
 ['سنن النسائي','hadis',"Sünen-i Nesâî",'الإمام النسائي'],
 ['سنن ابي داود','hadis',"Sünen-i Ebû Dâvûd",'أبو داود السجستاني'],
 ['الموطا|موطا مالك','hadis',"el-Muvatta",'الإمام مالك بن أنس'],
 ['الشمائل','hadis',"eş-Şemâilü'l-Muhammediyye",'الإمام الترمذي'],
 ['الادب المفرد','hadis',"el-Edebü'l-Müfred",'الإمام البخاري'],
 ['اللؤلؤ والمرجان','hadis',"el-Lü'lü' ve'l-Mercân (Buhârî ve Müslim'in ittifak ettiği hadisler)",'محمد فؤاد عبد الباقي'],
 ['جامع العلوم والحكم','hadis',"Câmiu'l-Ulûm ve'l-Hikem (Erbaîn üzerine)",'ابن رجب الحنبلي'],
 ['البيقونيه','hadis',"el-Manzûmetü'l-Beykûniyye (usûl-i hadis)",'عمر بن محمد البيقوني'],
 ['نخبه الفكر','hadis',"Nuhbetü'l-Fiker (usûl-i hadis)",'ابن حجر العسقلاني'],
 ['مختصر القدوري|متن القدوري','fikih',"Muhtasarü'l-Kudûrî (Hanefî)",'الإمام القدوري'],
 ['نور الايضاح','fikih',"Nûru'l-Îzâh (Hanefî)",'الشرنبلالي'],
 ['متن ابي شجاع|الغايه والتقريب','fikih',"Metn-i Ebî Şücâ‘ (Şâfiî)",'أبو شجاع الأصفهاني'],
 ['عمده السالك','fikih',"Umdetü's-Sâlik (Şâfiî)",'ابن النقيب المصري'],
 ['الرساله لابن ابي زيد|رساله ابن ابي زيد','fikih',"er-Risâle (Mâlikî)",'ابن أبي زيد القيرواني'],
 ['الاخضري','fikih',"Muhtasarü'l-Ahdarî (Mâlikî)",'عبد الرحمن الأخضري'],
 ['المرشد المعين|متن ابن عاشر','fikih',"el-Mürşidü'l-Muîn (Mâlikî)",'ابن عاشر'],
 ['مختصر خليل','fikih',"Muhtasar-ı Halîl (Mâlikî)",'خليل بن إسحاق'],
 ['عمده الفقه','fikih',"Umdetü'l-Fıkh (Hanbelî)",'ابن قدامة المقدسي'],
 ['المغني','fikih',"el-Muğnî (Hanbelî)",'ابن قدامة المقدسي'],
 ['زاد المستقنع','fikih',"Zâdü'l-Müstakni‘ (Hanbelî)",'الحجاوي'],
 ['دليل الطالب','fikih',"Delîlü't-Tâlib (Hanbelî)",'مرعي الكرمي'],
 ['اخصر المختصرات','fikih',"Ahsarü'l-Muhtasarât (Hanbelî)",'ابن بلبان'],
 ['الرحبيه','fikih',"er-Rahbiyye (ferâiz)",'الرحبي'],
 ['روضه الناظر','usul',"Ravzatü'n-Nâzır (usûl-i fıkıh)",'ابن قدامة المقدسي'],
 ['الورقات','usul',"el-Varakât",'إمام الحرمين الجويني'],
 ['مراقي السعود','usul',"Merâki's-Su‘ûd",'سيدي عبد الله العلوي الشنقيطي'],
 ['جمع الجوامع','usul',"Cem‘u'l-Cevâmi‘",'تاج الدين السبكي'],
 ['الدره البهيه','nahiv',"ed-Dürretü'l-Behiyye (İmrîtî'nin Âcurrûmiyye nazmı)",'شرف الدين العمريطي'],
 ['نظم الاجروميه لعبيد ربه','nahiv',"Âcurrûmiyye nazmı (Ubeydü Rabbih eş-Şinkîtî)",'عبيد ربه الشنقيطي'],
 ['الاجروميه','nahiv',"el-Âcurrûmiyye",'ابن آجروم الصنهاجي'],
 ['اوضح المسالك','nahiv',"Evdahu'l-Mesâlik ilâ Elfiyyeti İbn Mâlik",'ابن هشام الأنصاري'],
 ['الفيه ابن مالك|الخلاصه الالفيه','nahiv',"Elfiyye (İbn Mâlik)",'ابن مالك'],
 ['قطر الندي','nahiv',"Katru'n-Nedâ",'ابن هشام الأنصاري'],
 ['شذور الذهب','nahiv',"Şüzûru'z-Zeheb",'ابن هشام الأنصاري'],
 ['ملحه الاعراب','nahiv',"Mulhatü'l-İ‘râb",'الحريري'],
 ['لاميه الافعال','nahiv',"Lâmiyyetü'l-Ef‘âl (sarf)",'ابن مالك'],
 ['شذا العرف','nahiv',"Şeze'l-Arf fî Fenni's-Sarf",'أحمد الحملاوي'],
 ['تحفه الاطفال','tecvid',"Tuhfetü'l-Etfâl",'سليمان الجمزوري'],
 ['الجزريه|المقدمه الجزريه|المقدمه فيما يجب علي قارئه','tecvid',"el-Mukaddimetü'l-Cezeriyye",'ابن الجزري'],
 ['الشاطبيه|حرز الاماني','tecvid',"eş-Şâtıbiyye",'الإمام الشاطبي'],
 ['الدره المضيه','tecvid',"ed-Dürretü'l-Mudiyye",'ابن الجزري'],
 ['طيبه النشر','tecvid',"Tayyibetü'n-Neşr",'ابن الجزري'],
 ['هدايه المرتاب','tecvid',"Hidâyetü'l-Mürtâb (müteşâbih)",'علم الدين السخاوي'],
 ['التحفه السمنوديه','tecvid',"et-Tuhfetü's-Semennûdiyye",'إبراهيم السمنودي'],
 ['بهجه اللحاظ','tecvid',"Behcetü'l-Lihâz (Hafs, Ravzatü'l-Huffâz tarîki)",'إبراهيم السمنودي'],
 ['السلسبيل الشافي','tecvid',"es-Selsebîlü'ş-Şâfî (tecvid nazmı)",'عثمان سليمان مراد'],
 ['غايه المريد في علم التجويد','tecvid',"Gâyetü'l-Mürîd fî İlmi't-Tecvîd",'عطية قابل نصر'],
 ['التبيان في اداب حمله القران','tecvid',"et-Tibyân fî Âdâbi Hameleti'l-Kur'ân",'الإمام النووي'],
 ['تفسير ابن كثير','tefsir',"Tefsîru İbn Kesîr",'ابن كثير'],
 ['تفسير الجلالين','tefsir',"Tefsîru'l-Celâleyn",'المحلي والسيوطي'],
 ['تفسير الطبري|جامع البيان','tefsir',"Câmi‘u'l-Beyân (Taberî)",'ابن جرير الطبري'],
 ['التسهيل لعلوم التنزيل','tefsir',"et-Teshîl li-Ulûmi't-Tenzîl",'ابن جزي الكلبي'],
 ['الزمزميه','tefsir',"ez-Zemzemiyye (usûl-i tefsir)",'الزمزمي'],
 ['السلم المنورق','mutun',"es-Süllemü'l-Münevrak (mantık)",'الأخضري'],
 ['الجوهر المكنون','mutun',"el-Cevherü'l-Meknûn (belâgat)",'الأخضري'],
 ['عقود الجمان','mutun',"Ukûdü'l-Cümân (belâgat)",'السيوطي'],
 ['الاذكار للنووي|الاذكار النوويه|كتاب الاذكار','ahlak',"el-Ezkâr",'الإمام النووي'],
 ['حصن المسلم','ahlak',"Hısnü'l-Müslim (dualar)",'سعيد بن وهف القحطاني'],
 ['صيد الخاطر','ahlak',"Saydü'l-Hâtır",'ابن الجوزي'],
 ['جامع بيان العلم','ahlak',"Câmiu Beyâni'l-İlm ve Fadlihî",'ابن عبد البر'],
 ['القناعه لابن السني','ahlak',"Kitâbü'l-Kanâ‘a",'ابن السني'],
 ['منظومه الاداب','ahlak',"Manzûmetü'l-Âdâb",'ابن عبد القوي'],
 ['نونيه البستي|عنوان الحكم','arapca',"Unvânü'l-Hikem (Büstî'nin Nûniyyesi)",'أبو الفتح البستي'],
 ['لاميه العجم','arapca',"Lâmiyyetü'l-Acem",'الطغرائي'],
 ['منظومه ابي اسحاق الالبيري','arapca',"Elbîrî'nin Tâiyyesi (ilme teşvik)",'أبو إسحاق الإلبيري'],
 ['موطاه الفصيح','arapca',"Muvatta'etü'l-Fasîh (Fasîh-i Sa‘leb nazmı, lügat)",'ابن المرحل'],
 ['البرده','arapca',"Kasîde-i Bürde",'الإمام البوصيري'],
 ['المعلقات','arapca',"el-Muallakât",''],
 ['ديوان الشافعي|ديوان الامام الشافعي','arapca',"Dîvânü'ş-Şâfiî",'الإمام الشافعي'],
 ['تفسير البغوي|معالم التنزيل','tefsir',"Meâlimü't-Tenzîl (Tefsîru'l-Beğavî)",'الإمام البغوي'],
 ['الفيه العراقي','hadis',"Elfiyyetü'l-Irâkî (usûl-i hadis)",'زين الدين العراقي'],
 ['احاديث شهر رمضان','hadis',"Ramazan hadisleri cüzü (İbn Asâkir)",'ابن عساكر'],
 ['تلبيس ابليس','ahlak',"Telbîsü İblîs",'ابن الجوزي'],
 ['الرساله المغنيه في السكوت','ahlak',"er-Risâletü'l-Muğniye fi's-Sükût ve Lüzûmi'l-Büyût",'ابن البناء الحنبلي'],
 ['فضل علم السلف','ahlak',"Fazlu İlmi's-Selef ale'l-Halef",'ابن رجب الحنبلي'],
 ['الذل والانكسار','ahlak',"ez-Züll ve'l-İnkisâr li'l-Azîzi'l-Cebbâr",'ابن رجب الحنبلي'],
 ['صور من حياه الصحابه','siyer',"Suverun min Hayâti's-Sahâbe (sahâbe hayatından 108 tablo)",'عبد الرحمن رأفت الباشا'],
 ['الدره المضيئه في السيره','siyer',"ed-Dürretü'l-Mudîe fi's-Sîreti'n-Nebeviyye",'عبد الغني المقدسي'],
 ['العواصم من القواصم','siyer',"el-Avâsım mine'l-Kavâsım",'أبو بكر بن العربي'],
 ['^التفسير الميسر','tefsir',"et-Tefsîru'l-Müyesser (Fâtiha–Ankebût okuması)",'مجمع الملك فهد لطباعة المصحف الشريف'],
 ['^الميسر في غريب القران','tefsir',"el-Müyesser fî Garîbi'l-Kur'ân",'مجمع الملك فهد لطباعة المصحف الشريف'],
 ['^المختصر في تفسير القران','tefsir',"el-Muhtasar fi't-Tefsîr (sûre sûre)",'مركز تفسير للدراسات القرآنية'],
 ['^فتح القدير','tefsir',"Fethu'l-Kadîr (Şevkânî)",'محمد بن علي الشوكاني'],
 ['^جامع الصحيحين','hadis',"Câmiu's-Sahîhayn",'أحمد السويلم'],
 ['^حصن المسلم','ahlak',"Hısnü'l-Müslim (Kitap ve Sünnet'ten dualar)",'سعيد بن علي بن وهف القحطاني'],
 ['^تيسير مصطلح الحديث','hadis',"Teysîru Mustalahi'l-Hadîs (usûl-i hadis)",'محمود الطحان',1],
 ['^دروس في ترتيل القران','tecvid',"Kur'ân'ı tertîl dersleri",'فائز عبد القادر شيخ الزور',1],
 ['^كيف نتعلم قراءه القران','tecvid',"Kur'an okumayı nasıl öğreniriz? (kolay tecvid dizisi)",'أحمد عامر'],
 ['المصحف المعلم للقارئ محمد صديق المنشاوي','tecvid',"Muallim Mushaf — Minşâvî (Amme cüzü, tekrarlı)",'محمد صديق المنشاوي'],
 ['المصحف المعلم للقارئ الحسيني العزازي','tecvid',"Muallim Mushaf — Hüseynî el-Azâzî (Amme cüzü, tekrarlı)",'الحسيني العزازي'],
 ['المصحف المعلم للقارئ محمد جبريل','tecvid',"Muallim Mushaf — Muhammed Cibrîl (Amme cüzü, tekrarlı)",'محمد جبريل']
].map(function(x){return{re:new RegExp(x[0]),r:x[1],tr:x[2],y:x[3],s:!!x[4]}});
/* bunlar hiçbir şekilde alınmaz: başlıkta, müellif/okuyucuda ya da açıklamada geçerse kitap çıkarılır */
var YASAK=/محمد بن عبد الوهاب|ابن عبد الوهاب|ابن باز|عبد العزيز بن باز|العثيمين|ابن عثيمين|الفوزان|الالباني|السعدي|ابن جبرين|العصيمي|العنقري|البراك|الراجحي|ال الشيخ|ابن مانع|حافظ الحكمي|حافظ بن احمد الحكمي|سلم الوصول|الجوهره الفريده|اعلام السنه المنشوره|الوادعي|المدخلي|عبد الرزاق البدر|عبد المحسن العباد|ابن قاسم|بكر ابو زيد|كتاب التوحيد|الاصول الثلاثه|ثلاثه الاصول|القواعد الاربع|كشف الشبهات|نواقض الاسلام|لمعه الاعتقاد|مسائل الجاهليه|الدروس المهمه|الوسائل المفيده|السفارينيه|نونيه القحطاني|القحطاني الاندلسي|حليه طالب العلم|تحفه الاخيار/;
function normA(s){return String(s||'').replace(/[ً-ْٰـ]/g,'').replace(/[أإآٱ]/g,'ا').replace(/ة/g,'ه').replace(/ى/g,'ي')}
/* 16. tur (kullanıcı kararı): İbn Teymiyye'nin eserleri alınmaz; yalnız ad/müellifte bakılır (İbnü'l-Kayyim kitaplarının açıklamasında hocası olarak geçer) */
function yasakli(k){return /ابن تيميه|العقيده الواسطيه|الحمويه|التدمريه|العبوديه/.test(normA(k.t+' '+(k.y||[]).join(' ')))||YASAK.test(normA(k.t+' '+(k.y||[]).join(' ')+' '+(k.yz||[]).join(' ')+' '+(k.d||'')))}
/* IslamHouse kitabını izin listesine göre süz: şerh/ders hiç alınmaz; klasik metinse adı, müellifi ve rafı düzeltilir */
function secIH(L){var en={},out=[];L.forEach(function(k){var t=normA(k.t),m=null;if(yasakli(k))return;for(var i=0;i<IZIN.length;i++)if(IZIN[i].re.test(t)){m=i;break}
  if(m==null)return;if(!IZIN[m].s&&(k.serh||/شرح|تعليق|حاشي|دروس|تقرير|(^|\s)فوائد|توضيح|تيسير|مجالس|مجلس|اسئله|فتاوي|محاضر/.test(t)))return;var z=IZIN[m];k.tr=z.tr;k.yz=k.y;k.y=z.y?[z.y]:[];k.r=[z.r];k.d='';
  var o=en[m];if(o==null){en[m]=out.length;out.push(k)}else if(k.p.length>out[o].p.length||(k.pdf&&!out[o].pdf&&k.p.length===out[o].p.length))out[o]=k});return out}
/* Uygulamanın kendi bölümlerinden açılış: sesli.html?bolum=… (yalnız o bölümün rafları; geri o bölüme döner) */
var BOLUM={medrese:{ad:'Sesli Mütûn',ust:'Medrese',r:['nahiv','mutun'],geri:'medrese.html'},tefsir:{ad:'Tefsir · Sesli',ust:'İhtisas',r:['tefsir'],geri:'ihtisas.html#tefsir'},fikih:{ad:'Fıkıh · Sesli',ust:'İhtisas',r:['fikih','usul'],geri:'ihtisas.html#fikih'},hadis:{ad:'Hadis · Sesli',ust:'İhtisas',r:['hadis'],geri:'ihtisas.html#hadis'},akaid:{ad:'Akaid · Sesli',ust:'İhtisas',r:['akaid'],geri:'ihtisas.html#akaid'},arapca:{ad:'Arapça sesli kitaplar',ust:'Diller',r:['arapca','kitap'],geri:'diller.html'},farsca:{ad:'Farsça sesli kitaplar',ust:'Diller',r:['farsca'],geri:'diller.html'},ingilizce:{ad:'English audiobooks',ust:'Diller',r:['ingilizce','klasik'],geri:'diller.html'}};
var BK=new URLSearchParams(location.search).get('bolum'),B=BOLUM[BK]||null;
/* İngilizce kitaplar (~1000) ana listede, Kategoriler'de, Müellifler'de ve Okuyucular'da görünmez; yalnız English bölümünde (?bolum=ingilizce) */
function bolumde(k){if(!B)return k.dil!=='en';return k.r.some(function(r){return B.r.indexOf(r)>=0})}
var SERH=/^\s*(شرح|التقريرات|التعليق|تعليق|حواشي|حاشية|دروس|درس|مقامات|منارات|أسهل طريقة|دورة|مجالس|تقريب|توضيح|فوائد)/;
var HIZ=[0.75,1,1.25,1.5,1.75,2];
var KAT=null,BYID={},S=LS.get('sesli.v1',{}),sek='kitap',raf='',q='',metinli=false,serh=false,goster=60;
S.k=S.k||{};S.fav=S.fav||[];S.is=S.is||[];S.hiz=S.hiz||1;
function kaydet(){LS.set('sesli.v1',S)}
var P=$('#skp'),A=sesKur($('#skA')),cal=null,uyku=null,uykuSon=false,tekrar=false;

/* ---------- katalog ----------
   IslamHouse API'sinden (kategori listeleri, ~20 istek) telefonda kurulur ve Cache Storage'da saklanır;
   3 günden eskiyse açılışta eski kopya gösterilir, yenisi arkada kurulur (bir sonraki açılışta görünür).
   data/sesli/pdf.json: kendi PDF'i olmayan sesli kitaplara eşlenen aynı adlı IslamHouse kitabının PDF'i (yalnız şerh olmayanlar). */
var KATEG=[[81795,'kitap'],[278241,'akaid'],[296381,'hadis'],[729179,'fikih'],[729178,'usul'],[729177,'nahiv'],[729176,'tecvid'],[729175,'tefsir'],[192529,'mutun']];
var CK='mihrab-sesli',CU=location.origin+'/__sesli-katalog',KSURUM=20,IA='https://archive.org/';
function bayt(s){var m=/([\d.]+)\s*(KB|MB|GB)/i.exec(s||'');return m?Math.round(+m[1]*{KB:1024,MB:1048576,GB:1073741824}[m[2].toUpperCase()]):0}
function liste(d){d=d&&d.data;return Array.isArray(d)?d:d?Object.values(d):[]}
function getJ(u){return fetch(u).then(function(r){if(!r.ok)throw new Error(r.status);return r.json()})}
function temizAd(t){return(t||'').replace(/\s*\[\s*(كتاب صوتي|قراءة صوتية)\s*\]/g,'').trim()||t}
function donustur(x,kod){var at=x.attachments||[],mp3=at.filter(function(a){return /mp3/i.test(a.extension_type||'')}).sort(function(a,b){return(a.order||0)-(b.order||0)}),pdf=at.filter(function(a){return /pdf/i.test(a.extension_type||'')})[0];
 if(!mp3.length)return null;
 return{id:x.id,t:(x.title||'').trim(),d:(x.description||'').trim(),y:(x.prepared_by||[]).map(function(p){return p.title}).filter(Boolean),r:[kod],serh:SERH.test(x.title||''),o:{exceptional:4,critical:3,high:2,normal:1}[x.importance_level]||0,z:x.add_date||0,
  p:mp3.map(function(a){return{d:(a.description||'').trim(),u:a.url,s:bayt(a.size)}}),pdf:pdf?{u:pdf.url,s:bayt(pdf.size)}:null}}
/* Internet Archive / LibriVox (kamu malı): data/sesli/arsiv.json'daki her kitabın bölümleri archive.org/metadata'dan okunur */
function ilk(v){return Array.isArray(v)?v[0]:v}
function arsivKitap(a){return getJ(IA+'metadata/'+a.ia).then(function(m){var md=m.metadata||{},F=(m.files||[]).filter(function(f){return /_64kb\.mp3$/i.test(f.name||'')}).sort(function(x,y){return x.name<y.name?-1:x.name>y.name?1:0});
 if(!F.length)return null;
 var ac=String(ilk(md.description)||'').replace(/<[^>]+>/g,' ').replace(/&[a-z#0-9]+;/gi,' ').replace(/\s+/g,' ').trim();if(ac.length>420)ac=ac.slice(0,400).replace(/\s\S*$/,'')+'…';
 return{id:'ia-'+a.ia,ia:a.ia,kay:'ia',dil:a.dil||'en',t:a.t||String(ilk(md.title)||a.ia).replace(/^LibriVox recording of\s*/i,''),tr:a.tr||'',y:a.y||[].concat(md.creator||[]).map(String),d:ac,r:a.r.slice(),serh:false,o:a.dil==='ar'?3:2,z:0,
  p:F.map(function(f){return{d:String(f.title||f.name.replace(/_64kb\.mp3$/i,'')).trim(),u:IA+'download/'+a.ia+'/'+encodeURIComponent(f.name),s:+f.size||0}}),pdf:null}}).catch(function(){return null})}
/* 16. tur: archive.org'daki Arapça klasik okumalar (data/sesli/ia-ar.json). Katalogda yalnız ad/süre; bölümler kitap ilk açılınca
   archive.org/metadata'dan okunur (yalnız özgün mp3'ler, doğal sıra; 'f' varsa o sıra). Telegram'daki dosyalar açık adresle çalınamadığı için bu yol seçildi. */
function iaAr(){return getJ('data/sesli/ia-ar.json?v='+KSURUM).then(function(j){return(j.kitaplar||[]).map(function(e){
  return{id:'ia-'+e.ia.split('|')[0]+(e.sec?'-'+kisaH(e.sec.join('|')):''),ia:e.ia,iaar:1,f:e.f,sec:e.sec,haric:e.haric,kay:'ia',dil:'ar',lz:1,t:e.t,tr:e.tr||'',y:[e.y],d:'',r:e.r.split(','),serh:false,o:2,z:e.yeni?1797897600+e.yeni:0,yeni:e.yeni||0,n:e.n,sn:e.sn,p:[{d:'',u:'',s:0}],pdf:null}})}).catch(function(){return[]})}
function kisaH(x){var h=0;for(var i=0;i<x.length;i++)h=(h*31+x.charCodeAt(i))|0;return(h>>>0).toString(36)}
/* 17. tur: dosya adında rakam yoksa Arapça sıra sayısından (المجلس الأول، الحادي عشر، الثاني والعشرون…) sıra çıkarılır */
var SIRA_AR={'الاول':1,'الحادي':1,'الثاني':2,'الثالث':3,'الرابع':4,'الخامس':5,'السادس':6,'السابع':7,'الثامن':8,'التاسع':9,'العاشر':10};
function siraNo(n){var s=normA(rakam(n)).replace(/\.(mp3|opus|ogg)$/i,''),m=s.match(/\d+/);if(m)return+m[0];var v=0,W=s.split(/[\s_\[\]()]+/);
 for(var i=0;i<W.length;i++)if(SIRA_AR[W[i]]!=null){v=SIRA_AR[W[i]];break}
 if(v){if(v<10&&/عشر(?!ون|ين)/.test(s))v+=10;if(/العشرون|العشرين/.test(s))v+=20;if(/الثلاثون|الثلاثين/.test(s))v+=30;if(/الاربعون|الاربعين/.test(s))v+=40;if(/الخمسون|الخمسين/.test(s))v+=50}
 else if(/العشرون/.test(s))v=20;else if(/الثلاثون/.test(s))v=30;else if(/الاربعون/.test(s))v=40;else if(/الخمسون/.test(s))v=50;else if(/الستون/.test(s))v=60;return v}
function iaSure(v){v=String(v||'');return Math.round(v.indexOf(':')>=0?v.split(':').reduce(function(a,x){return a*60+(+x||0)},0):+v||0)}
function rakam(s){return String(s).replace(/[٠-٩]/g,function(d){return'٠١٢٣٤٥٦٧٨٩'.indexOf(d)})}
function iaArHazir(k){var ids=k.ia.split('|');return Promise.all(ids.map(function(id){return getJ(IA+'metadata/'+id).then(function(m){
   var F=(m.files||[]).filter(function(f){return /\.(mp3|opus|ogg)$/i.test(f.name||'')&&f.source==='original'&&!/before-patch/i.test(f.name)});
   if(k.sec)F=F.filter(function(f){return k.sec.indexOf(f.name)>=0});if(k.haric)F=F.filter(function(f){return k.haric.indexOf(f.name)<0});
   if(k.f){var o={};k.f.forEach(function(n,i){o[n]=i+1});F.sort(function(a,b){return(o[a.name]||999)-(o[b.name]||999)})}
   else if(k.sec){var q={};k.sec.forEach(function(n,i){q[n]=i+1});F.sort(function(a,b){return q[a.name]-q[b.name]})}
   else F.sort(function(a,b){return siraNo(a.name)-siraNo(b.name)||(a.name<b.name?-1:1)});
   return F.map(function(f){var d=String(f.title&&!/[ØÙ]/.test(f.title)?f.title:f.name).replace(/\.(mp3|opus|ogg)$/i,'');if(d.indexOf('»')>=0){var S=d.split('»'),A=S.filter(function(x){return/[\u0600-\u06FF]/.test(x)});d=(A.length?A[0]:S.pop())}d=d.replace(/\s*(mp3)?\s*\(M4A_128K\)/i,'').replace(/_/g,' ').replace(/^(dros audio )?\d{4} \d{3} (?=\D)/,'').replace(/\(\s*\d+kbps\s*\)/i,'').replace(/\s+/g,' ').trim();
    return{d:d,u:IA+'download/'+id+'/'+f.name.split('/').map(encodeURIComponent).join('/'),s:+f.size||0,sn:iaSure(f.length)}})}).catch(function(){return[]})})).then(function(L){
   var P=[].concat.apply([],L);if(P.length>2){var on=P.reduce(function(a,p){var i=0;while(i<a.length&&a[i]===p.d[i])i++;return a.slice(0,i)},P[0].d),c=Math.max(on.lastIndexOf(' '),on.lastIndexOf('-'));if(c>5)P.forEach(function(p){p.d=p.d.slice(c+1).replace(/^[\s،,:_-]+/,'')||p.d})}
   if(P.length){if(P.length===1)P[0].d=k.t;else P.forEach(function(p,i){if(!p.d||/^(www\.)?(morocco.)?islamic\.com$/i.test(p.d)||/^(track)?[\s\d٠-٩.,_()-]*$/i.test(p.d))p.d=(i+1)+'. bölüm'});k.p=P;delete k.lz}delete k._h;return k})}
/* data/sesli/librivox.json: ~1000 LibriVox kitabı. Katalogda yalnız ad/müellif durur (istek atılmaz);
   bölümler kitap ilk açıldığında archive.org/metadata'dan okunur (hazir). */
function librivox(){return getJ('data/sesli/librivox.json?v='+KSURUM).then(function(j){return(j.kitaplar||[]).map(function(e){
  return{id:'ia-'+e[0],ia:e[0],kay:'ia',dil:'en',lz:1,t:e[2],tr:'',y:e[3]?[e[3]]:[],d:'',r:e[1].split(','),serh:false,o:e[1]==='klasik'?1:2,z:0,p:[{d:'',u:'',s:0}],pdf:null}})}).catch(function(){return[]})}
/* IslamHouse'un Türkçe klasik okumaları (8. tur): get-item/<id>/tr ile okunur. [id, ilim rafı, ad, müellif] */
var TURKCE=[[63987,'tefsir',"İbn Kesîr Tefsiri (Türkçe okuma)",'İbn Kesîr'],[63884,'hadis',"Sünen-i Dârimî (Türkçe okuma)",'İmam Dârimî'],[63746,'hadis',"Sünen-i Nesâî (Türkçe okuma)",'İmam Nesâî']];
function turkce(){return Promise.all(TURKCE.map(function(e){return getJ(API+'get-item/'+e[0]+'/tr/json').then(function(x){var k=donustur(x,e[1]);if(!k)return null;
  k.kay='ih';k.dil='tr';k.t=e[2];k.tr='';k.y=[e[3]];k.yz=[];k.d=(x.description||'').trim();k.serh=false;k.o=3;k.r=[e[1],'turkce'];
  k.p.forEach(function(p){if(!p.d||p.d==='null')p.d=decodeURIComponent(String(p.u).split('/').pop()).replace(/\.mp3$/i,'').replace(/^tk_/,'').replace(/ibn_katheer_?/,'').replace(/[_-]+/g,' ').trim()});return k}).catch(function(){return null})})).then(function(L){return L.filter(Boolean)})}
/* YouTube rafı (9. tur): data/sesli/youtube.json. Ses YouTube'dan indirilmez; uygulama içindeki görünür YouTube oynatıcısında çalar
   (YouTube kuralları). Bölümler kitap ilk açıldığında data/sesli/yt/<liste>.json'dan okunur. */
function youtube(){return getJ('data/sesli/youtube.json?v='+KSURUM).then(function(j){return(j.kitaplar||[]).map(function(e){var tk=e.dil==='tr';
  return{id:'yt-'+e.yt,yt:e.yt,kay:'yt',dil:e.dil,lz:1,t:e.t,tr:e.tr||'',y:[e.y],yz:e.kanal?[e.kanal]:[],kanal:e.kanal||'',kurl:e.kurl||'',n:e.n,sn:e.sn,d:'',r:e.r.split(','),serh:false,o:tk?3:2,z:0,p:[{d:'',u:'',s:0}],pdf:null}})}).catch(function(){return[]})}
function ytHazir(k){return getJ('data/sesli/yt/'+k.yt+'.json?v='+KSURUM).then(function(L){if(L&&L.length){k.p=L.map(function(v){return{d:v[1],u:'yt:'+v[0],s:0,sn:v[2]}});delete k.lz}delete k._h;return k}).catch(function(){delete k._h;return k})}
function saat(sn){sn=+sn||0;var s=Math.floor(sn/3600),d=Math.round(sn%3600/60);return s?s+' sa'+(d?' '+d+' dk':''):d+' dk'}
function boy(k){return(k.kay==='yt'||k.iaar)?saat(k.sn||k.p.reduce(function(a,p){return a+(p.sn||0)},0)):mb(k.p.reduce(function(a,p){return a+(p.s||0)},0))}
function ltr(k){return k.dil==='en'||k.dil==='tr'}
function hazir(k){if(!k||!k.lz)return Promise.resolve(k);if(k._h)return k._h;if(k.kay==='yt'){k._h=ytHazir(k);return k._h}if(k.iaar){k._h=iaArHazir(k);return k._h}
 k._h=arsivKitap({ia:k.ia,r:k.r,t:k.t,y:k.y,tr:k.tr,dil:k.dil}).then(function(x){delete k._h;if(x){k.p=x.p;k.d=x.d;delete k.lz}return k});return k._h}
function arsiv(){return getJ('data/sesli/arsiv.json?v='+KSURUM).then(function(j){return Promise.all((j.kitaplar||[]).map(arsivKitap))}).then(function(L){return L.filter(Boolean)}).catch(function(){return[]})}
/* IslamHouse'ta raf kategorilerinde olmayan klasik okumalar (İbn Kesîr ve Beğavî tefsir serileri, Sahâbe tabloları, Buhârî/Müslim okumaları…):
   data/sesli/ih-ek.json'daki her kayıt get-item ile tek tek okunur (8'er istek); izin listesi yine uygulanır. */
function ekler(L,say){var out=[],i=0;
  function bir(){if(i>=L.length)return Promise.resolve();var e=L[i++];return getJ(API+'get-item/'+e[0]+'/ar/json').then(function(x){var k=donustur(x,e[1]);if(k)out.push(k)}).catch(function(){}).then(function(){say();return bir()})}
  var w=[];for(var n=0;n<8;n++)w.push(bir());return Promise.all(w).then(function(){return out})}
function insa(ilerle){var K={},bitti=0,top=KATEG.length+1;function say(){bitti++;if(ilerle)ilerle(bitti,top)}
 var pdfP=getJ('data/sesli/pdf.json?v='+KSURUM).catch(function(){return{}}),arP=Promise.all([arsiv(),librivox(),turkce(),youtube(),iaAr()]).then(function(X){var g={};X[0].forEach(function(k){g[k.ia]=1});return X[0].concat(X[1].filter(function(k){return!g[k.ia]}),X[2],X[3],X[4])}),ekP=getJ('data/sesli/ih-ek.json?v='+KSURUM).then(function(j){var L=j.kitaplar||[];top+=L.length-1;return ekler(L,say)}).catch(function(){say();return[]});
 return Promise.all(KATEG.map(function(c){var url=function(p){return API+'get-category-items/'+c[0]+'/audios/ar/ar/'+p+'/50/json'};
  return getJ(url(1)).then(function(j){var n=+((j.links||{}).pages_number)||1,ps=[Promise.resolve(j)];top+=n-1;if(ilerle)ilerle(bitti,top);
   for(var i=2;i<=n;i++)ps.push(getJ(url(i)).then(function(x){say();return x}).catch(function(){say();return{}}));say();return Promise.all(ps)})
  .then(function(J){return[c[1],J]}).catch(function(){say();return[c[1],[]]})}).concat([ekP]))
 .then(function(R){var EK=R.pop();
  /* raf sırasıyla birleştir (bir kitap birden çok rafta olabilir) */
  KATEG.forEach(function(c){var J=(R.filter(function(r){return r[0]===c[1]})[0]||[0,[]])[1];J.forEach(function(j){liste(j).forEach(function(x){if(K[x.id]){if(K[x.id].r.indexOf(c[1])<0)K[x.id].r.push(c[1]);return}var k=donustur(x,c[1]);if(k)K[x.id]=k})})});
  EK.forEach(function(k){if(!K[k.id])K[k.id]=k});
  if(!Object.keys(K).length)throw new Error('bos');
  /* ayrı yüklenmiş meclisler ("… [ 12 ] …") tek kitapta */
  var SERI=/^(.*?\S)\s*\[\s*(\d+)(?:\s*-\s*\d+)?\s*\]\s*(.*)$/,gr={};
  Object.keys(K).forEach(function(i){var k=K[i],m=SERI.exec(k.t);if(m)(gr[m[1]]=gr[m[1]]||[]).push([+m[2],m[3].replace(/^[\s-]+|[\s-]+$/g,''),k])});
  Object.keys(gr).forEach(function(taban){var L=gr[taban];if(L.length<2)return;L.sort(function(a,b){return a[0]-b[0]});var ana=L[0][2],y={};for(var q in ana)y[q]=ana[q];y.t=taban.trim();y.p=[];y.r=[];
   L.forEach(function(e){var n=e[0],ad=e[1],k=e[2];k.p.forEach(function(pr){y.p.push({d:k.p.length===1?n+'. '+(ad||pr.d):n+'. '+ad+' — '+pr.d,u:pr.u,s:pr.s})});k.r.forEach(function(r){if(y.r.indexOf(r)<0)y.r.push(r)});y.pdf=y.pdf||k.pdf;y.o=Math.max(y.o,k.o);y.z=Math.max(y.z,k.z);delete K[k.id]});
   K[y.id]=y});
  return Promise.all([pdfP,arP]).then(function(X){var PM=X[0],L=Object.keys(K).map(function(i){var k=K[i];k.t=temizAd(k.t);k.kay='ih';k.dil='ar';
    if(!k.pdf&&!k.serh&&PM[k.id]){var u=PM[k.id][0];k.pdf={u:/^https?:/.test(u)?u:'https://d1.islamhouse.com/data/ar/ih_books/'+u,s:PM[k.id][1]*1024}}return k});
   L=secIH(L).concat(X[1].filter(function(k){return!yasakli(k)}));L.sort(function(a,b){return(b.o-a.o)||(b.z-a.z)});
   var d=new Date();return{v:KSURUM,zaman:Date.now(),guncelleme:d.toLocaleDateString('tr-TR',{day:'numeric',month:'long',year:'numeric'}),kitaplar:L}})})}
function onbellek(){try{return caches.open(CK).then(function(c){return c.match(CU)}).then(function(r){return r?r.json():null}).then(function(j){return j&&j.v===KSURUM&&j.kitaplar&&j.kitaplar.length?j:null}).catch(function(){return null})}catch(e){return Promise.resolve(null)}}
function sakla(j){try{caches.open(CK).then(function(c){return c.put(CU,new Response(JSON.stringify(j),{headers:{'Content-Type':'application/json'}}))}).catch(function(){})}catch(e){}return j}
function yukle(){return onbellek().then(function(c){
 if(c){if(Date.now()-c.zaman>3*864e5)insa().then(sakla).catch(function(){});return c}
 var ic=$('#skIc'),
  /* ilk kurulum: yükleme çubuğu yok; salavat ve okumaya teşvik eden âyetler sırayla gelir (kaynakları altta yazılı) */
  SZ=[{ar:'اللَّهُمَّ صَلِّ عَلَى مُحَمَّدٍ، وَعَلَى آلِ مُحَمَّدٍ، كَمَا صَلَّيْتَ عَلَى آلِ إِبْرَاهِيمَ، إِنَّكَ حَمِيدٌ مَجِيدٌ، اللَّهُمَّ بَارِكْ عَلَى مُحَمَّدٍ، وَعَلَى آلِ مُحَمَّدٍ، كَمَا بَارَكْتَ عَلَى آلِ إِبْرَاهِيمَ، إِنَّكَ حَمِيدٌ مَجِيدٌ',tr:"Allah'ım! Muhammed'e ve Muhammed'in âline, İbrâhim'in âline rahmet ettiğin gibi rahmet eyle; şüphesiz sen övülmeye lâyıksın, şanı yücesin. Allah'ım! Muhammed'e ve Muhammed'in âline, İbrâhim'in âline bereket verdiğin gibi bereket ver; şüphesiz sen övülmeye lâyıksın, şanı yücesin.",k:'Buhârî, 6357 (Ka‘b b. Ucre)'},
   {ar:'اقْرَأْ بِاسْمِ رَبِّكَ الَّذِي خَلَقَ',tr:'Yaratan Rabbinin adıyla oku!',k:'Alak, 96/1'},
   {ar:'وَقُل رَّبِّ زِدْنِي عِلْمًا',tr:'Ve de ki: Rabbim, ilmimi artır.',k:'Tâhâ, 20/114'}],ipN=0;
 function sz(i){var x=SZ[i];return'<div class="ar" lang="ar">'+x.ar+'</div><p class="m">'+x.tr+'</p><small class="k">'+x.k+'</small>'}
 var IKON='<svg class="ik" viewBox="0 0 160 120" aria-hidden="true"><g fill="none" stroke="var(--yg)" stroke-width="9" stroke-linecap="round"><path d="M38 78V62a42 42 0 0 1 84 0v16"/></g><rect x="26" y="62" width="20" height="34" rx="9" fill="var(--yg)"/><rect x="114" y="62" width="20" height="34" rx="9" fill="var(--yg)"/>'+
  '<path d="M80 72c-9-7-20-9-30-8v32c10-1 21 1 30 8z" fill="#E8CF97" stroke="var(--yg)" stroke-width="3" stroke-linejoin="round"/><path d="M80 72c9-7 20-9 30-8v32c-10-1-21 1-30 8z" fill="#F1DDAE" stroke="var(--yg)" stroke-width="3" stroke-linejoin="round"/><path d="M80 72v32" stroke="var(--yg)" stroke-width="3"/>'+
  '<g stroke="#C9A45C" stroke-width="3" stroke-linecap="round"><path d="M10 74v12M17 68v24M3 78v4M150 74v12M143 68v24M157 78v4"/></g><path d="M58 110l22 7 22-7" fill="none" stroke="#C9A45C" stroke-width="3" stroke-linecap="round"/></svg>',
  CAMI='<svg class="cm" viewBox="0 0 400 90" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><path fill="currentColor" d="M0 90V70c30-8 60-14 95-10 20-10 40-12 60-8l10-14h2l2 14c6-1 12-1 18 0 4-14 12-24 13-36h1c1 12 9 22 13 36 6-1 12-1 18 0l2-14h2l10 14c20-4 40-2 60 8 35-4 65 2 95 10v20z"/><path fill="currentColor" d="M118 90V30l3-8 3 8v60zM276 90V30l3-8 3 8v60zM176 90V58q24-26 48 0v32z"/></svg>';
 ic.innerHTML='<div class="sk-ilk"><div class="kemer">'+IKON+'</div><h2 class="yk">Yükleniyor…</h2><div class="cb"><i data-cb></i></div><div class="yz" data-yz>%0</div><p class="al">Sesli kitaplar hazırlanıyor, lütfen bekleyin…</p><div class="ay"><span></span><b>◇</b><span></span></div><div class="sz" data-sz>'+sz(0)+'</div><div class="ks"><span>📖<br>Sesli Kitaplar</span><span>🕌<br>Kur’an-ı Kerîm</span><span>🖋<br>Tefsir ve İlimler</span></div>'+CAMI+'</div>';
 var ipT=setInterval(function(){var e=$('[data-sz]',ic);if(!e){clearInterval(ipT);return}e.style.opacity=0;setTimeout(function(){ipN=(ipN+1)%SZ.length;e.innerHTML=sz(ipN);e.style.opacity=1},600)},9000);
 var gor=0;function ilerle(n,t){var y=Math.max(gor,Math.min(99,Math.round(100*n/(t||1))));gor=y;var c=$('[data-cb]',ic),z=$('[data-yz]',ic);if(c)c.style.width=Math.max(4,y)+'%';if(z)z.textContent='%'+y}
 ilerle(0,1);return insa(ilerle).then(function(j){clearInterval(ipT);return sakla(j)})})}

/* ---------- yardımcılar ---------- */
function sure(t){t=Math.max(0,Math.floor(t||0));var s=Math.floor(t/3600),d=Math.floor(t%3600/60),n=t%60;return(s?s+':'+String(d).padStart(2,'0'):d)+':'+String(n).padStart(2,'0')}
function mb(b){return b?(b/1048576).toFixed(b>10485760?0:1)+' MB':''}
function norm(s){return String(s||'').replace(/[ً-ْٰـ]/g,'').replace(/[أإآٱ]/g,'ا').replace(/ة/g,'ه').replace(/ى/g,'ي').toLowerCase()}
/* İngilizce kitaplar yalnız İngilizce raflarında durur (Arapça, Farsça, Siyer vb. raflara karışmaz) */
var EN_RAF=['ingilizce','klasik'];
function dilRaf(k){if(k.dil!=='en')return k;var r=k.r.filter(function(x){return EN_RAF.indexOf(x)>=0});k.r=r.length?r:['ingilizce'];return k}
function rafAd(k){var r=RAFLAR.filter(function(x){return x[0]===k})[0];return r?r[1]:k}
function kod(i){if(typeof i==='number')return i;var h=0;for(var j=0;j<String(i).length;j++)h=(h*31+String(i).charCodeAt(j))>>>0;return h}
var YILDIZ='<svg class="yz8" viewBox="0 0 100 100" aria-hidden="true"><path d="M50 4l11 23 25-6-6 25 23 11-23 11 6 25-25-6-11 23-11-23-25 6 6-25L4 61l23-11-6-25 25 6z" fill="none" stroke="currentColor" stroke-width="2.2"/><circle cx="50" cy="50" r="17" fill="none" stroke="currentColor" stroke-width="2"/></svg>';
function kapak(k){var c=RAF_RENK[k.r[0]]||RAF_RENK.kitap,st=S.k[k.id],y=0;
 if(st&&k.p.length&&!k.lz){y=Math.round(100*((st.b||[]).length)/k.p.length)}
 return'<div class="sk-kp" style="--k1:'+c[0]+';--k2:'+c[1]+'">'+YILDIZ+'<span class="rz">'+esc(RAF_AR[k.r[0]]||'')+'</span><div class="t"'+(ltr(k)?' dir="ltr" style="font-family:var(--disp)"':'')+'>'+esc(k.t)+'</div><div class="y"'+(ltr(k)?' dir="ltr"':'')+'>'+esc(k.y[0]||'')+'</div>'+(y?'<span class="bd" style="width:'+y+'%"></span>':'')+'</div>'}
var IKON={akaid:'<path d="M12 3l2.6 5.6 6 .7-4.5 4.1 1.2 6L12 16.4 6.700 19.400l1.200-6L3.400 9.300l6-.7z"/>',hadis:'<path d="M4 5h16v11H9l-5 4z"/><path d="M8 9h8M8 12h5"/>',fikih:'<path d="M12 4v16M7 20h10M5 7h14M5 7l-3 6h6zM19 7l-3 6h6z"/>',usul:'<path d="M12 20v-7M12 13c0-4-6-3-6-8M12 13c0-4 6-3 6-8M12 13V4"/>',tefsir:'<path d="M12 7c-2.500-1.600-5.500-2-9-2v13c3.500 0 6.500.4 9 2 2.500-1.600 5.500-2 9-2V5c-3.500 0-6.500.4-9 2zM12 7v13"/>',tecvid:'<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/>',nahiv:'<path d="M4 20l1-5L16 4l4 4L9 19zM14 6l4 4"/>',mutun:'<path d="M7 3h11v18H7a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2zM9 8h6M9 12h6"/>',ahlak:'<path d="M12 20S4 15 4 9a4 4 0 0 1 8-1.500A4 4 0 0 1 20 9c0 6-8 11-8 11z"/>',siyer:'<path d="M4 20V11c0-4 4-5 8-8 4 3 8 4 8 8v9zM10 20v-5a2 2 0 0 1 4 0v5"/>',arapca:'<path d="M20 4C11 4 6 9 5 19M5 19c7 0 12-3 13-9M9 14h6"/>'};
function rafIkon(r){return'<svg class="ik8" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'+(IKON[r]||IKON.tefsir)+'</svg>'}
function kart(k){return'<div class="sk-k" data-id="'+k.id+'">'+kapak(k)+'<div class="ad">'+esc(k.tr||k.t)+'</div><div class="alt">'+(k.iaar?boy(k):k.lz?rafAd(k.r[0]):k.p.length>1?k.p.length+' bölüm':mb(k.p[0].s))+(k.pdf?'<i>📖 metin</i>':'')+'</div></div>'}

/* ---------- ekranlar (Ravi tarzı: Kitaplar · Kategoriler · Müellifler · Okuyucular; ♡ Kitaplığım) ---------- */
var mul='',oku='',sira='one',SIRA={one:'Önerilen',ad:'Ada göre (elif-bâ)',bol:'Bölüm sayısına göre',yeni:'Yeni eklenenler'};
function okuyucular(k){if(k.kay==='ia')return['LibriVox gönüllüleri'];if(k.kay==='yt')return k.kanal?[k.kanal]:[];var a=normA(k.y[0]||'');return(k.yz||[]).filter(function(x){return x&&normA(x)!==a&&k.y.indexOf(x)<0})}
function muellif(k){return k.y[0]||'—'}
function uygun(k){var nq=norm(q);return bolumde(k)&&(!raf||k.r.indexOf(raf)>=0)&&(!mul||muellif(k)===mul)&&(!oku||okuyucular(k).indexOf(oku)>=0)&&(!nq||norm(k.t+' '+(k.tr||'')+' '+k.y.join(' ')+' '+(k.yz||[]).join(' ')+' '+k.d+' '+k.r.map(rafAd).join(' ')).indexOf(nq)>=0)}
function sirala(L){var c=L.slice();if(sira==='ad')c.sort(function(a,b){return String(a.t).localeCompare(String(b.t),'ar')});else if(sira==='bol')c.sort(function(a,b){return b.p.length-a.p.length});else if(sira==='yeni')c.sort(function(a,b){return(+b.z||0)-(+a.z||0)});return c}
var SV_K='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 15v-3a8 8 0 0 1 16 0v3"/><rect x="3" y="14" width="4" height="6" rx="1.5"/><rect x="17" y="14" width="4" height="6" rx="1.5"/></svg>',SV_B='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><path d="M12 7c-2.5-1.6-5.5-2-9-2v13c3.5 0 6.5.4 9 2 2.5-1.6 5.5-2 9-2V5c-3.5 0-6.5.4-9 2zM12 7v13"/></svg>',SV_O='<svg viewBox="0 0 24 24" fill="currentColor"><path d="M7 4v16l13-8z"/></svg>';
function satir(k){var st=S.k[k.id],y=0,en=ltr(k),fav=S.fav.indexOf(k.id)>=0;if(st&&k.p.length&&!k.lz)y=Math.round(100*((st.b||[]).length)/k.p.length);
 var n=k.kay==='yt'&&k.lz?k.n:k.p.length,bt=boy(k),ust=k.tr&&!en?'<b>'+esc(k.tr)+'</b><span class="ar2" lang="ar">'+esc(k.t)+'</span>':'<b'+(en?'':' class="ar" lang="ar"')+'>'+esc(k.t)+'</b>';
 var mt=[];if(k.kay==='yt'||k.iaar){if(bt)mt.push(bt)}if(k.lz&&k.kay!=='yt'&&!k.iaar)mt.push(rafAd(k.r[0]));else mt.push((k.iaar&&k.lz?k.n:n)+' bölüm');if(k.pdf)mt.push('Metinli');
 return'<div class="sk-sat kt" data-id="'+esc(String(k.id))+'"><div class="kpm">'+kapak(k)+'</div><div class="bil">'+ust+'<span class="yz" dir="auto">'+esc(k.y.join(en?', ':'، ')||'—')+'</span><span class="mt">'+(k.yeni?'<i>Yeni</i>':'')+'<span>'+esc(mt.join(' · '))+'</span></span>'+(y?'<span class="ilr"><i style="width:'+y+'%"></i></span>':'')+'</div><div class="dgm"><button class="oy" data-dn aria-label="Dinle">'+SV_O+'</button><button class="ek'+(fav?' on':'')+'" data-ek aria-label="'+(fav?'Kitaplığımdan çıkar':'Kitaplığıma ekle')+'">'+(fav?'♥':'♡')+'</button></div></div>'}
function adSatir(ad,n,veri,ar){var h=String(ad).replace(/^(الإمام|الشيخ|الحافظ|أبو|ابن|ال)\s*/,'').replace(/^ال(?=..)/,'').charAt(0);
 return'<div class="sk-sat ks" '+veri+'><span class="hr'+(ar?' ar':'')+'">'+esc(h)+'</span><div class="bil"><b dir="auto"'+(ar?' class="ar"':'')+'>'+esc(ad)+'</b><small>'+n.toLocaleString('tr-TR')+' kitap</small></div><span class="ok">›</span></div>'}
function bagla(el){$$('.sk-sat[data-id]',el).forEach(function(d){var k=BYID[d.dataset.id];d.onclick=function(e){if(e.target.closest('[data-dn]')){var s_=S.k[k.id]||{};cal_(k,s_.son?s_.p:0,s_.son?s_.t:0,true);return}var b=e.target.closest('[data-ek]');if(b){var i=S.fav.indexOf(k.id);if(i>=0)S.fav.splice(i,1);else S.fav.unshift(k.id);kaydet();b.classList.toggle('on',i<0);b.textContent=i<0?'♥':'♡';toast(i<0?'Kitaplığına eklendi':'Kitaplığından çıkarıldı');if(sek==='kitaplik')ciz();return}detay(k)}})}
function sayiYaz(n){$('#skSay').textContent=n==null?'':n.toLocaleString('tr-TR')}
function daha(ic,n){var dh=$('#skDh',ic);if(dh)dh.onclick=function(){goster+=60;ciz()}}
function ciz(){var ic=$('#skIc');if(!KAT){return}basYaz();
 $$('.sk-tab button').forEach(function(x){x.classList.toggle('on',x.dataset.s===sek)});$('#skKut').textContent=(sek==='kitaplik'||sek==='isaret')?'♥':'♡';
 if(sek==='kitaplik'||sek==='isaret')return kitaplik(ic);
 var nq=norm(q),h='',BK_=KAT.kitaplar.filter(bolumde);
 if(sek==='kat'){var RL=RAFLAR.map(function(r){return[r,BK_.filter(function(k){return k.r.indexOf(r[0])>=0}).length]}).filter(function(x){return x[1]&&(!B||B.r.indexOf(x[0][0])>=0)&&(!nq||norm(x[0][1]+' '+RAF_AR[x[0][0]]).indexOf(nq)>=0)});
  sayiYaz(RL.length);ic.innerHTML=RL.length?'<div class="sk-kat">'+RL.map(function(x){var r=x[0][0],c=RAF_RENK[r]||RAF_RENK.kitap;return'<button type="button" data-r="'+r+'" style="--k1:'+c[0]+';--k2:'+c[1]+'">'+YILDIZ+rafIkon(r)+(RAF_AR[r]&&RAF_AR[r]!==x[0][1]?'<span class="sk-ar" lang="ar">'+esc(RAF_AR[r])+'</span>':'')+'<b>'+esc(x[0][1])+'</b><small>'+x[1].toLocaleString('tr-TR')+' kitap</small></button>'}).join('')+'</div>'+(!B&&!nq?'<a class="sk-en" href="sesli.html?bolum=ingilizce" dir="ltr"><b>English audiobooks</b><span>İngilizce sesli kitaplar ayrı bölümde ›</span></a>':''):'<div class="sk-bos">Bu aramaya uyan kategori yok.</div>';
  $$('[data-r]',ic).forEach(function(d){d.onclick=function(){raf=d.dataset.r;mul='';oku='';sekGec('kitap')}});return}
 if(sek==='mul'||sek==='oku'){var M={};BK_.forEach(function(k){(sek==='mul'?[muellif(k)]:okuyucular(k)).forEach(function(a){if(a&&a!=='—')M[a]=(M[a]||0)+1})});
  var A_=Object.keys(M).filter(function(a){return!nq||norm(a).indexOf(nq)>=0}).sort(function(a,b){return(M[b]-M[a])||a.localeCompare(b,'ar')});sayiYaz(A_.length);
  ic.innerHTML=A_.length?'<div class="sk-ls">'+A_.slice(0,goster).map(function(a,i){return adSatir(a,M[a],'data-a="'+i+'"',/[؀-ۿ]/.test(a))}).join('')+'</div>'+(A_.length>goster?'<button class="sk-dh" id="skDh">Daha fazla göster ('+(A_.length-goster)+')</button>':''):'<div class="sk-bos">'+(sek==='mul'?'Müellif':'Okuyucu')+' bulunamadı.</div>';
  $$('[data-a]',ic).forEach(function(d){d.onclick=function(){var a=A_[+d.dataset.a];if(sek==='mul'){mul=a;oku=''}else{oku=a;mul=''}raf='';sekGec('kitap')}});daha(ic);return}
 /* Kitaplar */
 var L=sirala(KAT.kitaplar.filter(uygun));sayiYaz(L.length);
 var F=[];if(raf)F.push(['r',rafAd(raf)]);if(mul)F.push(['m','Müellif: '+mul]);if(oku)F.push(['o','Okuyucu: '+oku]);if(sira!=='one')F.push(['s','Sıra: '+SIRA[sira]]);
 if(F.length)h+='<div class="sk-fil">'+F.map(function(f){return'<span dir="auto">'+esc(f[1])+'<button data-f="'+f[0]+'" aria-label="Kaldır">✕</button></span>'}).join('')+'</div>';
 var devam=Object.keys(S.k).map(function(i){return[BYID[i],S.k[i]]}).filter(function(x){return x[0]&&x[1].son&&bolumde(x[0])}).sort(function(a,b){return b[1].son-a[1].son}).slice(0,2);
 if(!q&&!F.length&&devam.length)h+='<div class="sk-bas"><h2>Dinlemeye devam et</h2></div><div class="sk-ls">'+devam.map(function(x){return satir(x[0])}).join('')+'</div>';
 if(!q&&!F.length&&!B){var YN=KAT.kitaplar.filter(function(k){return k.yeni}).sort(function(a,b){return b.yeni-a.yeni});
  h+='<div class="sk-cip">'+RAFLAR.filter(function(r){return KAT.kitaplar.some(function(k){return k.r.indexOf(r[0])>=0})}).map(function(r){return'<button type="button" data-cr="'+r[0]+'">'+esc(r[1])+'</button>'}).join('')+'</div>';
  if(YN.length)h+='<div class="sk-bas"><h2>Yeni eklenenler</h2><button type="button" class="sk-tm" data-yn>Tümü ›</button></div><div class="sk-raf">'+YN.slice(0,14).map(kart).join('')+'</div>';
  h+='<div class="sk-bas"><h2>Bütün kitaplar</h2></div>'}
 h+=L.length?'<div class="sk-ls">'+L.slice(0,goster).map(satir).join('')+'</div>'+(L.length>goster?'<button class="sk-dh" id="skDh">Daha fazla göster ('+(L.length-goster)+')</button>':''):'<div class="sk-bos">Bu ölçüte uyan kitap yok.</div>';
 if(B)h+='<a class="sk-dh" style="display:block;text-align:center;text-decoration:none" href="sesli.html">Bütün Sesli Kitaplık ›</a>';
 ic.innerHTML=h;bagla(ic);daha(ic);
 $$('.sk-k[data-id]',ic).forEach(function(d){d.onclick=function(){detay(BYID[d.dataset.id])}});
 $$('[data-cr]',ic).forEach(function(d){d.onclick=function(){raf=d.dataset.cr;goster=60;ciz();scrollTo(0,0)}});
 var yn=$('[data-yn]',ic);if(yn)yn.onclick=function(){sira='yeni';goster=60;ciz();scrollTo(0,0)};
 $$('[data-f]',ic).forEach(function(b){b.onclick=function(){var f=b.dataset.f;if(f==='r')raf='';if(f==='m')mul='';if(f==='o')oku='';if(f==='s')sira='one';goster=60;ciz()}})}
function basYaz(){var h=$('#skBas'),a=$('#skAlt');if(!h||B)return;if(sek==='kitap'&&raf){h.textContent=rafAd(raf);a.innerHTML=RAF_AR[raf]?'<span class="sk-ar" lang="ar">'+esc(RAF_AR[raf])+'</span>':''}else if(sek==='kitaplik'||sek==='isaret'){h.textContent='Kitaplığım';a.textContent='Dinlediklerin ve eklediklerin'}else{h.textContent='Sesli Kitaplık';a.textContent='İlim yolculuğuna davet…'}}
function kitaplik(ic){sayiYaz(null);var alt='<div class="sk-alt2"><button data-k="kitaplik"'+(sek==='kitaplik'?' class="on"':'')+'>Kitaplığım</button><button data-k="isaret"'+(sek==='isaret'?' class="on"':'')+'>İşaretlerim</button></div>';
 if(sek==='isaret'){isaretler(ic,alt)}else{
 var F=S.fav.map(function(i){return BYID[i]}).filter(Boolean),G=Object.keys(S.k).map(function(i){return[BYID[i],S.k[i]]}).filter(function(x){return x[0]&&x[1].son}).sort(function(a,b){return b[1].son-a[1].son}).map(function(x){return x[0]});
 ic.innerHTML=alt+'<div class="sk-bas"><h2>Eklediklerim</h2><small>'+F.length+'</small></div>'+(F.length?'<div class="sk-ls">'+F.map(satir).join('')+'</div>':'<div class="sk-bos">Kitapların yanındaki ♡ ile kitaplığına ekleyebilirsin.</div>')+
  '<div class="sk-bas"><h2>Dinlediklerim</h2><small>'+G.length+'</small></div>'+(G.length?'<div class="sk-ls">'+G.map(satir).join('')+'</div>':'<div class="sk-bos">Henüz dinlenen kitap yok.</div>');bagla(ic)}
 $$('[data-k]',ic).forEach(function(b){b.onclick=function(){sek=b.dataset.k;ciz()}})}
function isaretler(ic,alt){var I=S.is.slice().sort(function(a,b){return b.z-a.z});
 ic.innerHTML=alt+'<div class="sk-bas"><h2>İşaretlerim ve notlarım</h2><small>'+I.length+'</small></div>'+(I.length?'<div class="sk-ii">'+I.map(function(x,i){var k=BYID[x.id];if(!k)return'';return'<div class="i" data-i="'+S.is.indexOf(x)+'"><span class="z">'+sure(x.t)+'</span><div class="m"><b>'+esc(k.t)+'</b><small>'+(k.p.length>1?(x.p+1)+'. bölüm · ':'')+(x.n?esc(x.n):'İşaret')+'</small></div><button data-sil aria-label="Sil">🗑</button></div>'}).join('')+'</div>':'<div class="sk-bos">Dinlerken oynatıcıdaki 🔖 ile bulunduğun yeri işaretleyip not düşebilirsin.</div>');
 $$('.sk-ii .i',ic).forEach(function(d){var x=S.is[+d.dataset.i];d.onclick=function(e){if(e.target.closest('[data-sil]')){S.is.splice(+d.dataset.i,1);kaydet();ciz();return}cal_(BYID[x.id],x.p,x.t,true)}})}
var YER={kitap:'Kitaplarda ara',kat:'Kategorilerde ara',mul:'Müelliflerde ara',oku:'Okuyucularda ara'};
function sekGec(s){sek=s;q='';goster=60;var i=$('#skQ');i.value='';i.placeholder=YER[s]||'Kitaplarda ara';$('#skSira').style.visibility=s==='kitap'?'':'hidden';ciz();scrollTo(0,0)}

/* ---------- kitap sayfası ---------- */
function detay(k){if(k&&k.lz){toast('Bölümler yükleniyor…');hazir(k).then(function(){if(k.lz)toast('Bölümler alınamadı; internet bağlantısını kontrol edin.');else detay(k)});return}if(!k)return;var st=S.k[k.id]||{},w=document.createElement('div');w.className='sk-sh';
 var fav=S.fav.indexOf(k.id)>=0;
 var rc=RAF_RENK[k.r[0]]||RAF_RENK.kitap;w.innerHTML='<div class="sk-shi"><div class="sk-ust" style="--k1:'+rc[0]+';--k2:'+rc[1]+'">'+YILDIZ+'<button class="sk-kpt" data-x aria-label="Kapat">✕</button><div class="sk-det">'+kapak(k)+'<h3 dir="auto">'+esc(k.tr||k.t)+'</h3>'+(k.tr?'<div class="ar3" lang="ar" dir="rtl">'+esc(k.t)+'</div>':'')+'<div class="yz" dir="auto">'+esc(k.y.join(ltr(k)?', ':'، '))+'</div><div class="ozt"><span>'+esc(k.r.map(rafAd).join(', '))+'</span><span>'+k.p.length+' bölüm</span>'+(boy(k)?'<span>'+boy(k)+'</span>':'')+'</div>'+(k.kay==='yt'?'<span class="sk-ytk"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="2" y="5" width="20" height="14" rx="4" fill="#e62117"/><path d="M10 9v6l5-3z" fill="#fff"/></svg>YouTube · '+esc(k.kanal||'kanal')+'</span>':'')+'</div></div>'+
  (k.d?'<div class="sk-ac" dir="auto"'+(ltr(k)?' style="text-align:left;font-family:inherit;font-size:15px"':' lang="ar"')+'>'+esc(k.d)+'</div>':'')+
  '<div class="sk-bt"><button class="a" data-dinle>▶ '+(st.son?'Kaldığın yerden: '+(k.p.length>1?(st.p+1)+'. bölüm, ':'')+sure(st.t):'Dinle')+'</button>'+(k.pdf?'<button class="a" data-metin style="background:var(--gold)">📖 Metinle dinle</button>':'')+'<button class="b'+(fav?' on':'')+'" data-fav>'+(fav?'♥ Kayıtlı':'♡ Kaydet')+'</button></div>'+
  (k.pdf?'<p style="font-size:13px;color:var(--muted);margin:4px 0">“Metinle dinle” kitabın PDF’ini ('+(mb(k.pdf.s)||'boyutu bilinmiyor')+') bir kez indirir; sonra internetsiz de açılır. Ses altta çalmaya devam eder, sayfayı sen çevirirsin.</p>':'')+
  '<div class="sk-bas"><h2>Bölümler</h2><small>'+k.p.length+'</small></div><div class="sk-bl">'+k.p.map(function(p,i){var bit=(st.b||[]).indexOf(i)>=0;return'<div class="p'+(cal&&cal.k.id===k.id&&cal.i===i?' cal':'')+'" data-i="'+i+'"><span class="n">'+(i+1)+'</span><span class="d" dir="auto">'+esc(p.d||k.t)+'</span>'+(bit?'<span class="bit">✓</span>':'')+'<small>'+(p.sn?sure(p.sn):mb(p.s))+'</small></div>'}).join('')+'</div>'+
  '</div>';
 document.body.appendChild(w);
 function kapa(){w.remove()}w.onclick=function(e){if(e.target===w)kapa()};w.querySelector('[data-x]').onclick=kapa;
 w.querySelector('[data-dinle]').onclick=function(){kapa();cal_(k,st.son?st.p:0,st.son?st.t:0,true)};
 var m=w.querySelector('[data-metin]');if(m)m.onclick=function(){kapa();if(!cal||cal.k.id!==k.id)cal_(k,st.son?st.p:0,st.son?st.t:0,true);metinAc()};
 w.querySelector('[data-fav]').onclick=function(){var i=S.fav.indexOf(k.id);if(i>=0)S.fav.splice(i,1);else S.fav.unshift(k.id);kaydet();this.classList.toggle('on',i<0);this.textContent=i<0?'♥ Kayıtlı':'♡ Kaydet';ciz()};
 $$('.sk-bl .p',w).forEach(function(d){d.onclick=function(){kapa();var i=+d.dataset.i;cal_(k,i,(st.p===i&&st.son)?st.t:0,true)}})}

/* ---------- ses kaynağı: <audio> ya da YouTube oynatıcısı ----------
   Aynı arayüz (src, play, pause, currentTime, duration, paused, playbackRate, olaylar). "yt:<videoId>" adresi
   YouTube IFrame oynatıcısına gider; oynatıcı #skYT kutusunda görünür durur (YouTube kuralı: ses ayrılmaz, oynatıcı gizlenmez). */
function sesKur(AE){
 var W=document.createElement('span'),mod='a',yt=null,api=null,vid='',bas=0,oyna=false,durum=-1,hiz=1,basladi=false,tik=null,bekle=null;
 function yay(n){W.dispatchEvent(new Event(n))}
 ['timeupdate','play','pause','ended','error','waiting','playing','loadedmetadata'].forEach(function(n){AE.addEventListener(n,function(){if(mod==='a')yay(n)})});
 function apiYukle(){if(api)return api;api=new Promise(function(ok,no){if(window.YT&&YT.Player)return ok();var e=window.onYouTubeIframeAPIReady;window.onYouTubeIframeAPIReady=function(){if(e)try{e()}catch(x){}ok()};
  var s=document.createElement('script');s.src='https://www.youtube.com/iframe_api';s.async=true;s.onerror=function(){api=null;no()};document.head.appendChild(s)});return api}
 function kutu(on){var b=document.getElementById('skYT');if(b)b.classList.toggle('on',!!on);document.body.classList.toggle('sk-yt',!!on);requestAnimationFrame(function(){document.documentElement.style.setProperty('--skh',P.offsetHeight+'px')})}
 function zaman(){clearInterval(tik);tik=setInterval(function(){if(mod==='y'&&durum===1)yay('timeupdate')},500)}
 function baslat(){bekle=null;if(mod!=='y')return;var id=vid;kutu(oyna);apiYukle().then(function(){if(mod!=='y'||id!==vid)return;
   var o={videoId:id,startSeconds:Math.floor(bas||0)};
   if(!yt){yt=new YT.Player('skYTp',{width:'100%',height:'100%',videoId:id,playerVars:{playsinline:1,rel:0,controls:0,disablekb:1,fs:0,iv_load_policy:3,modestbranding:1,start:Math.floor(bas||0),origin:location.origin},events:{
     onReady:function(){try{yt.setPlaybackRate(hiz)}catch(e){}if(oyna)yt.playVideo()},
     onStateChange:function(e){durum=e.data;if(e.data===1){basladi=true;try{yt.setPlaybackRate(hiz)}catch(x){}yay('play');yay('playing');zaman()}else if(e.data===2)yay('pause');else if(e.data===0){kutu(false);yay('pause');yay('ended')}else if(e.data===3)yay('waiting')},
     onError:function(){oyna=false;durum=-1;yay('error');yay('pause')}}})}
   else if(oyna)yt.loadVideoById(o);else yt.cueVideoById(o);basladi=false}).catch(function(){oyna=false;yay('error');yay('pause')})}
 var A={addEventListener:function(n,f,o){W.addEventListener(n,f,o)},removeEventListener:function(n,f){W.removeEventListener(n,f)},dispatchEvent:function(e){return W.dispatchEvent(e)},
  load:function(){if(mod==='a')AE.load()},
  play:function(){if(mod==='a')return AE.play();oyna=true;kutu(true);if(yt&&yt.playVideo&&!bekle){if(!basladi&&bas>1&&yt.loadVideoById)yt.loadVideoById({videoId:vid,startSeconds:Math.floor(bas)});else yt.playVideo()}return Promise.resolve()},
  pause:function(){if(mod==='a')return AE.pause();oyna=false;kutu(false);if(yt&&yt.pauseVideo)yt.pauseVideo()}};
 Object.defineProperties(A,{
  src:{get:function(){return mod==='y'?'yt:'+vid:AE.src},set:function(u){u=String(u||'');
   if(/^yt:/.test(u)){if(mod==='a'){AE.pause()}mod='y';vid=u.slice(3);bas=0;oyna=false;durum=-1;basladi=false;if(yt&&yt.pauseVideo)try{yt.pauseVideo()}catch(e){}if(!bekle)bekle=setTimeout(baslat,0)}
   else{if(mod==='y'){if(yt&&yt.stopVideo)try{yt.stopVideo()}catch(e){}kutu(false);clearInterval(tik)}mod='a';AE.src=u}}},
  readyState:{get:function(){return mod==='y'?1:AE.readyState}},
  paused:{get:function(){return mod==='y'?!(durum===1||durum===3||(bekle&&oyna)):AE.paused}},
  currentTime:{get:function(){if(mod==='a')return AE.currentTime;if(!basladi||!yt||!yt.getCurrentTime)return bas;return yt.getCurrentTime()||0},
   set:function(t){if(mod==='a'){AE.currentTime=t;return}if(!basladi||!yt){bas=t;return}yt.seekTo(t,true);yay('timeupdate')}},
  duration:{get:function(){if(mod==='a')return AE.duration;var d=yt&&yt.getDuration?yt.getDuration():0;return d||NaN}},
  playbackRate:{get:function(){return mod==='a'?AE.playbackRate:hiz},set:function(r){AE.playbackRate=r;hiz=r;if(yt&&yt.setPlaybackRate)try{yt.setPlaybackRate(r)}catch(e){}}},
  defaultPlaybackRate:{get:function(){return AE.defaultPlaybackRate},set:function(r){AE.defaultPlaybackRate=r}}});
 return A}
/* ---------- oynatıcı ---------- */
var IK={oy:'<svg viewBox="0 0 24 24" fill="currentColor"><path d="M7 4v16l13-8z"/></svg>',dur:'<svg viewBox="0 0 24 24" fill="currentColor"><path d="M6 4h4v16H6zM14 4h4v16h-4z"/></svg>'};
function dugme(){var h=A.paused?IK.oy:IK.dur;$$('[data-oy]',P).forEach(function(b){b.innerHTML=h})}
function cal_(k,i,t,oynat){if(k&&k.lz){hazir(k).then(function(){if(!k.lz)cal_(k,i,t,oynat)});return}if(!k)return;i=Math.min(Math.max(0,i||0),k.p.length-1);cal={k:k,i:i};
 var u=k.p[i].u;if(A.src!==u){A.src=u;A.load()}
 var ilk=function(){if(t&&isFinite(t))try{A.currentTime=t}catch(e){}};if(A.readyState>=1)ilk();else A.addEventListener('loadedmetadata',ilk,{once:true});
 A.playbackRate=S.hiz;A.defaultPlaybackRate=S.hiz;
 $('#skpT').textContent=k.t;$('#skpP').textContent=(k.p.length>1?(i+1)+'/'+k.p.length+' · ':'')+(k.p[i].d&&k.p[i].d!==k.t?k.p[i].d:k.y.join('، '));
 P.classList.add('on');document.body.classList.add('sk-pl');document.documentElement.style.setProperty('--skh',P.offsetHeight+'px');
 $('[data-metin]',P).style.display=k.pdf?'':'none';
 var s=S.k[k.id]=S.k[k.id]||{b:[]};s.p=i;s.t=t||0;s.son=Date.now();S.sonId=k.id;S.sonAd=k.tr||k.t;kaydet();
 if(oynat){var pr=A.play();if(pr&&pr.catch)pr.catch(function(){dugme()})}
 if('mediaSession' in navigator){try{navigator.mediaSession.metadata=new MediaMetadata({title:k.t+(k.p.length>1?' ('+(i+1)+'/'+k.p.length+')':''),artist:k.y.join('، '),album:'el-Mihrâb Sesli Kitaplık',artwork:[{src:'icon-512.png',sizes:'512x512',type:'image/png'}]})}catch(e){}}
 dugme()}
function ilerle(){if(!cal)return;var s=S.k[cal.k.id];if(!s)return;s.t=A.currentTime||0;s.son=Date.now();kaydet()}
var sonKayit=0;
A.addEventListener('timeupdate',function(){var d=A.duration||0,t=A.currentTime||0;$('#skpCz').style.width=(d?100*t/d:0)+'%';
 if(P.classList.contains('buyuk')){if(!surukleniyor)$('#skpR').value=d?Math.round(1000*t/d):0;$('#skpS').textContent=sure(t);$('#skpK').textContent=d?'-'+sure(d-t):'…'}
 if(Date.now()-sonKayit>5000){sonKayit=Date.now();ilerle()}});
A.addEventListener('play',dugme);A.addEventListener('pause',function(){dugme();ilerle()});
A.addEventListener('ended',function(){if(!cal)return;var s=S.k[cal.k.id];if(s&&s.b.indexOf(cal.i)<0)s.b.push(cal.i);
 if(tekrar){A.currentTime=0;A.play();return}
 if(uykuSon){uykuSon=false;uykuGoster();s.t=0;kaydet();dugme();return}
 if(cal.i<cal.k.p.length-1)cal_(cal.k,cal.i+1,0,true);else{s.t=0;kaydet();dugme();toast('Kitap bitti. Allah faydalı kılsın.')}});
A.addEventListener('error',function(){if(cal)toast(/^yt:/.test(A.src)?'Bu bölüm YouTube oynatıcısında açılamadı. Bir sonraki bölümü deneyebilirsin.':'Ses açılamadı. İnternet bağlantını kontrol et.')});
A.addEventListener('waiting',function(){$('#skpP').style.opacity=.5});A.addEventListener('playing',function(){$('#skpP').style.opacity=''});
function oyDur(){if(!cal)return;if(A.paused)A.play().catch(function(){});else A.pause()}
function atla(n){if(!cal)return;A.currentTime=Math.max(0,Math.min((A.duration||1e9)-1,(A.currentTime||0)+n))}
$$('[data-oy]',P).forEach(function(b){b.onclick=oyDur});$$('[data-g15]',P).forEach(function(b){b.onclick=function(){atla(-15)}});
$('[data-i30]',P).onclick=function(){atla(30)};
$('[data-onc]',P).onclick=function(){if(!cal)return;if(A.currentTime>5||cal.i===0)A.currentTime=0;else cal_(cal.k,cal.i-1,0,!A.paused)};
$('[data-son]',P).onclick=function(){if(cal&&cal.i<cal.k.p.length-1)cal_(cal.k,cal.i+1,0,!A.paused)};
$$('[data-buyut]',P).forEach(function(b){b.onclick=function(){P.classList.toggle('buyuk');$('#skpOk').setAttribute('d',P.classList.contains('buyuk')?'M6 9l6 6 6-6':'M6 15l6-6 6 6');A.dispatchEvent(new Event('timeupdate'))}});
$('[data-kapat]',P).onclick=function(){ilerle();cal=null;try{A.pause()}catch(e){}A.src='';P.classList.remove('on','buyuk');$('#skpOk').setAttribute('d','M6 15l6-6 6 6');document.body.classList.remove('sk-pl','sk-yt');var b=document.getElementById('skYT');if(b)b.classList.remove('on');try{if('mediaSession' in navigator)navigator.mediaSession.metadata=null}catch(e){}};
$('[data-cz]',P).onclick=function(e){var r=this.getBoundingClientRect();if(A.duration)A.currentTime=A.duration*(e.clientX-r.left)/r.width};
var surukleniyor=false,R=$('#skpR');R.oninput=function(){surukleniyor=true;if(A.duration)$('#skpS').textContent=sure(A.duration*R.value/1000)};R.onchange=function(){if(A.duration)A.currentTime=A.duration*R.value/1000;surukleniyor=false};
function hizGoster(){$('#skpH').textContent=String(S.hiz).replace('.',',')+'×'}hizGoster();
$('[data-hiz]',P).onclick=function(){var i=HIZ.indexOf(S.hiz);S.hiz=HIZ[(i+1)%HIZ.length];A.playbackRate=S.hiz;A.defaultPlaybackRate=S.hiz;kaydet();hizGoster()};
$('[data-tekrar]',P).onclick=function(){tekrar=!tekrar;this.classList.toggle('on',tekrar);toast(tekrar?'Bu bölüm tekrar tekrar çalacak':'Tekrar kapandı')};
function uykuGoster(){var b=$('[data-uyku]',P);b.classList.toggle('on',!!(uyku||uykuSon));$('#skpU').textContent=uykuSon?'⏹':uyku?Math.max(1,Math.round((uyku.son-Date.now())/60000))+'dk':'☾'}
setInterval(function(){if(uyku){if(Date.now()>=uyku.son){A.pause();uyku=null;toast('Uyku zamanlayıcısı: durduruldu')}uykuGoster()}},15000);
$('[data-uyku]',P).onclick=function(){menu('<h4>Uyku zamanlayıcısı</h4><div class="sec">'+[5,15,30,45,60,90].map(function(d){return'<button data-d="'+d+'">'+d+' dk</button>'}).join('')+'<button data-d="b">Bölüm bitince</button><button data-d="0">Kapat</button></div>',function(m){$$('[data-d]',m).forEach(function(b){b.onclick=function(){var d=b.dataset.d;uyku=null;uykuSon=false;if(d==='b')uykuSon=true;else if(+d)uyku={son:Date.now()+d*60000};uykuGoster();m.kapa();toast(d==='0'?'Zamanlayıcı kapandı':d==='b'?'Bölüm bitince duracak':d+' dakika sonra duracak')}})})};
$('[data-isaret]',P).onclick=function(){if(!cal)return;var t=A.currentTime||0;menu('<h4>🔖 '+sure(t)+' işareti</h4><textarea placeholder="Not (isteğe bağlı)"></textarea><div class="sec"><button class="on" data-k>Kaydet</button><button data-v>Vazgeç</button></div>',function(m){$('[data-v]',m).onclick=m.kapa;$('[data-k]',m).onclick=function(){S.is.push({id:cal.k.id,p:cal.i,t:t,n:$('textarea',m).value.trim(),z:Date.now()});kaydet();m.kapa();toast('İşaret kaydedildi');if(sek==='isaret')ciz()};setTimeout(function(){$('textarea',m).focus()},50)})};
$('[data-bolum]',P).onclick=function(){if(!cal)return;var k=cal.k,s=S.k[k.id]||{b:[]};menu('<h4>Bölümler</h4><div class="sk-bl" style="max-height:55vh;overflow:auto">'+k.p.map(function(p,i){return'<div class="p'+(i===cal.i?' cal':'')+'" data-i="'+i+'"><span class="n">'+(i+1)+'</span><span class="d" dir="auto">'+esc(p.d||k.t)+'</span>'+((s.b||[]).indexOf(i)>=0?'<span class="bit">✓</span>':'')+'</div>'}).join('')+'</div>'+
 (S.is.some(function(x){return x.id===k.id})?'<h4 style="margin-top:14px">Bu kitaptaki işaretlerin</h4><div class="sk-ii">'+S.is.filter(function(x){return x.id===k.id}).map(function(x){return'<div class="i" data-p="'+x.p+'" data-t="'+x.t+'"><span class="z">'+sure(x.t)+'</span><div class="m"><small>'+(k.p.length>1?(x.p+1)+'. bölüm · ':'')+(x.n?esc(x.n):'İşaret')+'</small></div></div>'}).join('')+'</div>':''),
 function(m){$$('.sk-bl .p',m).forEach(function(d){d.onclick=function(){m.kapa();cal_(k,+d.dataset.i,0,true)}});$$('.sk-ii .i',m).forEach(function(d){d.onclick=function(){m.kapa();cal_(k,+d.dataset.p,+d.dataset.t,true)}})})};
$('[data-metin]',P).onclick=metinAc;
function menu(h,f){var w=document.createElement('div');w.className='sk-mn';w.innerHTML='<div>'+h+'</div>';document.body.appendChild(w);w.kapa=function(){w.remove()};w.onclick=function(e){if(e.target===w)w.kapa()};f(w)}
if('mediaSession' in navigator){try{var ms=navigator.mediaSession;ms.setActionHandler('play',function(){A.play()});ms.setActionHandler('pause',function(){A.pause()});ms.setActionHandler('seekbackward',function(){atla(-15)});ms.setActionHandler('seekforward',function(){atla(30)});
 ms.setActionHandler('previoustrack',function(){$('[data-onc]',P).click()});ms.setActionHandler('nexttrack',function(){$('[data-son]',P).click()})}catch(e){}}
addEventListener('pagehide',ilerle);document.addEventListener('visibilitychange',function(){if(document.hidden)ilerle()});

/* ---------- metinle dinleme ---------- */
function metinAc(){if(!cal||!cal.k.pdf)return;var k=cal.k;
 if(!window.Kitaplik||!Kitaplik.acUrl){toast('Okuyucu yükleniyor, bir saniye…');setTimeout(metinAc,800);return}
 P.classList.remove('buyuk');$('#skpOk').setAttribute('d','M6 15l6-6 6 6');document.body.classList.add('sk-oku');document.documentElement.style.setProperty('--skh',P.offsetHeight+'px');
 Kitaplik.acUrl(k.pdf.u,{id:'ih'+k.id,ad:k.t,ilim:'sesli',ilimAd:'Sesli Kitaplık'},function(){document.body.classList.remove('sk-oku')})}

/* ---------- başlat ---------- */
$$('.sk-tab button').forEach(function(b){b.onclick=function(){raf='';mul='';oku='';sekGec(b.dataset.s)}});
$('#skKut').onclick=function(){if(sek==='kitaplik'||sek==='isaret')sekGec('kitap');else{sek='kitaplik';ciz();scrollTo(0,0)}};
$('#skSira').onclick=function(){menu('<h4>Sırala</h4><div class="sec">'+Object.keys(SIRA).map(function(k){return'<button data-o="'+k+'"'+(k===sira?' class="on"':'')+'>'+SIRA[k]+'</button>'}).join('')+'</div>',function(m){$$('[data-o]',m).forEach(function(b){b.onclick=function(){sira=b.dataset.o;goster=60;m.kapa();ciz()}})})};
var qT;$('#skQ').oninput=function(){var v=this.value;clearTimeout(qT);qT=setTimeout(function(){q=v.trim();goster=60;if(sek==='kitaplik'||sek==='isaret')sek='kitap';ciz()},250)};
function ytKaynak(){if(!KAT)return'';var M={};KAT.kitaplar.forEach(function(k){if(k.kay==='yt'&&k.kanal){var m=M[k.kanal]=M[k.kanal]||{u:k.kurl,n:0};m.n++}});var A_=Object.keys(M).sort(function(a,b){return M[b].n-M[a].n});if(!A_.length)return'';
 return'<p style="line-height:1.6;margin:0 0 6px"><b>YouTube</b> kitapları (kitap sayfasında kırmızı YouTube işaretiyle): sesi indirilmez, uygulamanın içindeki YouTube oynatıcısında kanalın kendi videosundan çalar; oynatıcı açık kalmalıdır ve ekran kapanınca durur. Okuyan kanallar:</p><ul class="sk-ytl">'+A_.map(function(a){return'<li><a href="'+esc(M[a].u||'https://www.youtube.com')+'" target="_blank" rel="noopener" dir="auto">'+esc(a)+'</a> <small>'+M[a].n+' kitap</small></li>'}).join('')+'</ul>'}
$('#skBilgi').onclick=function(){menu('<h4>Sesli Kitaplık hakkında</h4><p style="line-height:1.6;margin:0 0 8px">Klasik ilmî metinlerin (mütûn) okumaları ve kamu malı klasikler. Yalnız Ehl-i Sünnet’in ortak kabul ettiği klasik eserler alınır; Vehhâbî/Selefî müelliflerin kitapları ve bu çevrenin şerh ve dersleri kitaplıkta yoktur. Kaynaklar: <b>IslamHouse.com</b>’un herkese açık arşivi ve <b>LibriVox</b>’un gönüllü okumaları (Internet Archive’da, telifsiz). el-Mihrâb dosyaları kopyalamaz, doğrudan kaynağından çalar: Arapça kitaplar IslamHouse’tan, İngilizce kitaplar LibriVox / Internet Archive’dan gelir. Bazı Arapça klasik okumalar (Behcetü’l-Mecâlis, Umdetü’l-Fıkh, Makâmât-ı Hemedânî vb.) de <b>Internet Archive</b>’daki gönüllü yüklemelerden çalınır.</p>'+ytKaynak()+'<p style="line-height:1.6;margin:0 0 8px">Kitaplar kendi bölümlerinde de var: İhtisas’ta Tefsir, Fıkıh, Hadis ve Akaid; Medrese’de sesli mütûn; Diller’de Arapça ve İngilizce sesli kitaplar.</p><p style="line-height:1.6;margin:0 0 8px">📖 işaretli kitapların metni de vardır: “Metinle dinle” ile kitap açılır, ses altta çalmaya devam eder.</p><p style="line-height:1.6;margin:0;color:var(--muted);font-size:14px">Kaldığın yer, kaydettiğin kitaplar ve işaretlerin yalnız bu cihazda saklanır.'+(KAT?' Katalog: '+esc(KAT.guncelleme)+'.':'')+'</p><div class="sec" style="margin-top:12px"><button class="on" data-v>Tamam</button></div>',function(m){$('[data-v]',m).onclick=m.kapa})};
if(B){document.addEventListener('DOMContentLoaded',function(){var g=$('.sk-hd .geri');if(g)g.setAttribute('href',B.geri)});$('#skBas').textContent=B.ad;$('#skAlt').textContent=B.ust+' · Sesli Kitaplık';document.title=B.ad+' — el-Mihrâb'}
yukle().then(function(j){KAT=j;j.kitaplar.forEach(function(k){dilRaf(k);BYID[k.id]=k});
 /* bölüm düğmeleri için kitap sayıları (şerhsiz) */
 try{var say={toplam:j.kitaplar.length};Object.keys(BOLUM).forEach(function(b){say[b]=j.kitaplar.filter(function(k){return k.r.some(function(r){return BOLUM[b].r.indexOf(r)>=0})}).length});localStorage.setItem('sesli.say',JSON.stringify(say))}catch(e){}
 $('#skNot').innerHTML='';
 var hs=new URLSearchParams(location.search).get('k');if(hs&&BYID[hs])detay(BYID[hs]);
 /* son dinlenen kitabı oynatıcıda hazır beklet (çalmadan) */
 var son=Object.keys(S.k).map(function(i){return[BYID[i],S.k[i]]}).filter(function(x){return x[0]&&x[1].son}).sort(function(a,b){return b[1].son-a[1].son})[0];
 if(son)cal_(son[0],son[1].p,son[1].t,false);
 ciz()}).catch(function(){$('#skIc').innerHTML='<div class="sk-bos">Katalog yüklenemedi. İnternet bağlantını kontrol edip sayfayı yenile.</div>'});
})();
