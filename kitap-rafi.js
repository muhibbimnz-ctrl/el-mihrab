/* "Meşhur kitaplar" rafı — Fıkıh, Siyer ve Ahlâk dirâselerinin ilk ekranındaki yana kayan kitap sırası.
   Kullanım: KitapRafi.koy(kap,'fikih'|'siyer'|'ahlak')  → rafı kabın başına koyar (aynı raf her çizimde yeniden kullanılır).
   Kitabın PDF'i data/ihtisas/kitap-pdf.json'dan, okuma ve indirme kitaplik.js okuyucusundan gelir (İhtisas ile aynı kayıt ve kaldığın sayfa).
   İkisi de ancak rafa dokununca yüklenir; sayfanın açılışını yavaşlatmaz.
   Kitap: [anahtar, ad, Arapça ad, müellif, vefat, tanıtım, raftaki kısa ad (yoksa yalnız "Tümü" listesinde)] */
(function(){
'use strict';
var V={
 fikih:[["Fıkıh",[["Hanefî",[["kut:fikih:2","Muhtasarü’l-Kudûrî","مختصر القدوري","Ebü’l-Hüseyn el-Kudûrî","ö. 428/1037","Hanefî fıkhının bütün bâblarını kapsayan temel muhtasar; “el-Kitâb” diye anılır.","Kudûrî"],
  ["kut:fikih:3","el-Muhtâr ve el-İhtiyâr","المختار للفتوى والاختيار لتعليل المختار","Abdullah b. Mahmûd el-Mevsılî","ö. 683/1284","Metni fetvâya esas görüşleri, şerhi delilleri verir; Hanefî “mütûn-ı erbaa”dan.","el-İhtiyâr"],
  ["kut:fikih:4","Kenzü’d-dekâik","كنز الدقائق","Ebü’l-Berekât en-Nesefî","ö. 710/1310","Çok özlü ve yoğun metin; mütûn-ı erbaadan."],
  ["kut:fikih:5","Mülteka’l-ebhur","ملتقى الأبحر","İbrâhîm el-Halebî","ö. 956/1549","Dört muteber metni birleştiren Osmanlı’nın en çok okunan fıkıh kitabı."],
  ["kut:fikih:7","el-Hidâye","الهداية شرح بداية المبتدي","Burhâneddîn el-Merğînânî","ö. 593/1197","Hanefî fıkhının ders kitabı; her hükmü naklî ve aklî deliliyle verir.","el-Hidâye"],
  ["kut:fikih:10","Bedâiu’s-sanâi‘","بدائع الصنائع في ترتيب الشرائع","Alâeddîn el-Kâsânî","ö. 587/1191","Fıkhı mantıklı bir tertiple ve gerekçeleriyle sunan eşsiz kitap.","Bedâi‘"],
  ["kut:fikih:9","el-Mebsût","المبسوط","Şemsü’l-eimme es-Serahsî","ö. 483/1090","İmam Muhammed’in kitaplarına dayanan, hükümleri gerekçeleriyle tartışan büyük eser.","el-Mebsût"],
  ["kut:fikih:30","Fethu’l-kadîr","فتح القدير","İbnü’l-Hümâm","ö. 861/1457","Hidâye’nin delil yönünden en güçlü şerhi."],
  ["kut:fikih:8","Reddü’l-muhtâr (İbn Âbidîn Hâşiyesi)","رد المحتار على الدر المختار","İbn Âbidîn","ö. 1252/1836","Hanefî fetvâ birikiminin son büyük derlemesi; müftünün el kitabı.","İbn Âbidîn"]]],["Şâfiî",[["kut:fikih:21","el-Ümm","الأم","İmam Şâfiî","ö. 204/820","Şâfiî fıkhının kurucu eseri.","el-Ümm"],
  ["kut:fikih:104","Muhtasarü’l-Müzenî","مختصر المزني","Müzenî","ö. 264/878","Şâfiî fıkhının ilk özeti."],
  ["kut:fikih:105","Minhâcü’t-tâlibîn","منهاج الطالبين","Nevevî","ö. 676/1277","Şâfiî fetvasının esas metni.","Minhâc"],
  ["kut:fikih:50","el-Mecmû‘ şerhu’l-Mühezzeb","المجموع شرح المهذب","Nevevî","ö. 676/1277","Şâfiî mezhebinin ve mukayeseli fıkhın büyük eseri.","el-Mecmû‘"],
  ["kut:fikih:106","Tuhfetü’l-muhtâc","تحفة المحتاج","İbn Hacer el-Heytemî","ö. 974/1567","Minhâc şerhi; fetvada iki esas kaynaktan biri."],
  ["kut:fikih:107","Nihâyetü’l-muhtâc","نهاية المحتاج","Şemseddîn er-Remlî","ö. 1004/1596","Minhâc şerhi; Mısır Şâfiîlerinin esası."]]],["Mâlikî",[["kut:fikih:22","el-Müdevvene","المدونة","Sahnûn","ö. 240/854","Mâlikî fıkhının temel külliyatı.","el-Müdevvene"],
  ["kut:fikih:13","er-Risâle (Mâlikî)","الرسالة","İbn Ebû Zeyd el-Kayrevânî","ö. 386/996","Mâlikî mezhebinin ilk okunan metni.","er-Risâle"]]],["Hanbelî",[["kut:fikih:108","Muhtasarü’l-Hırakī","مختصر الخرقي","Hırakī","ö. 334/945","Hanbelî mezhebinin ilk metni."],
  ["kut:fikih:14","el-Umde","عمدة الفقه","İbn Kudâme","ö. 620/1223","Hanbelî mezhebinin kısa başlangıç metni.","el-Umde"],
  ["kut:fikih:100","el-Muğnî","المغني","İbn Kudâme","ö. 620/1223","Delilli mukayeseli fıkıh ansiklopedisi.","el-Muğnî"],
  ["kut:fikih:109","el-İnsâf","الإنصاف","Merdâvî","ö. 885/1480","Hanbelî mezhebinde râcih görüşleri belirleyen eser."],
  ["kut:fikih:110","Keşşâfü’l-kınâ‘","كشاف القناع","Buhûtî","ö. 1051/1641","Müteahhir Hanbelî fetvasının ana kaynağı."]]],["Mukayeseli",[["kut:fikih:99","Bidâyetü’l-müctehid ve nihâyetü’l-muktesıd","بداية المجتهد","İbn Rüşd (el-Hafîd)","ö. 595/1198","İhtilafların sebeplerini gösteren mukayeseli fıkıh klasiği.","Bidâyetü’l-müct."]]]]],["Usûl-i fıkıh",[["Hanefî (fukahâ yolu)",[["kut:fikih:64","Usûlü’ş-Şâşî","أصول الشاشي","Nizâmeddîn eş-Şâşî","IV/X. yy (kesin değil)","Hanefî usûlünün kısa klasik metni; müellifin kimliği ve vefatı ihtilaflıdır."],
  ["kut:fikih:69","Usûlü’l-Cessâs (el-Fusûl fi’l-usûl)","الفصول في الأصول","Ebû Bekir el-Cessâs","ö. 370/981","Günümüze ulaşan en eski kapsamlı Hanefî usûl kitabı."],
  ["kut:fikih:85","Takvîmü’l-edille","تقويم الأدلة","Debûsî","ö. 430/1039","Hanefî usûlünü sistemleştiren erken eser."],
  ["kut:fikih:70","Usûlü’l-Pezdevî (Kenzü’l-vüsûl)","كنز الوصول إلى معرفة الأصول","Fahrülislâm el-Pezdevî","ö. 482/1089","Hanefî usûlünün en etkili metni; sonraki bütün Hanefî usûl kitapları buna dayanır.","Pezdevî"],
  ["kut:fikih:71","Usûlü’s-Serahsî","أصول السرخسي","Şemsü’l-eimme es-Serahsî","ö. 483/1090","Örnekleri bol, akıcı üsluplu Hanefî usûlü; Mebsût’un yöntemini gösterir.","Serahsî"],
  ["kut:fikih:65","Menârü’l-envâr","منار الأنوار","Ebü’l-Berekât en-Nesefî","ö. 710/1310","Pezdevî usûlünün özeti; Osmanlı medresesinin usûl metni."],
  ["kut:fikih:86","Keşfü’l-esrâr şerhu Usûli’l-Pezdevî","كشف الأسرار","Abdülazîz el-Buhârî","ö. 730/1330","Pezdevî’nin en büyük şerhi."]]],["Şâfiî ve mütekellimîn",[["kut:fikih:73","er-Risâle","الرسالة","İmam Şâfiî","ö. 204/820","Fıkıh usûlü üzerine yazılan ilk kitap; beyân, sünnetin delilliği, icmâ ve kıyas.","er-Risâle (Şâfiî)"],
  ["kut:fikih:75","el-Burhân","البرهان في أصول الفقه","İmâmü’l-Harameyn el-Cüveynî","ö. 478/1085","Eş‘arî usûlünün temel eseri; çok yoğun bir dille yazılmıştır."],
  ["kut:fikih:76","el-Mustasfâ","المستصفى من علم الأصول","Gazzâlî","ö. 505/1111","Mantık mukaddimesiyle başlayan, en düzenli ve en çok okunan mütekellimîn usûlü.","el-Mustasfâ"],
  ["kut:fikih:77","el-Mahsûl","المحصول في علم أصول الفقه","Fahreddîn er-Râzî","ö. 606/1210","Dört temel kaynağın (Ahd, Mu‘temed, Burhân, Mustasfâ) özeti ve tenkidi."],
  ["kut:fikih:78","el-İhkâm fî usûli’l-ahkâm","الإحكام في أصول الأحكام","Seyfeddîn el-Âmidî","ö. 631/1233","Görüşleri delilleriyle karşılaştırarak veren derin eser."],
  ["kut:fikih:79","Minhâcü’l-vüsûl","منهاج الوصول إلى علم الأصول","Kādî Beyzâvî","ö. 685/1286","Şâfiî medreselerinin usûl metni."]]],["İki yolu birleştirenler",[["kut:fikih:67","et-Tavzîh fî halli ğavâmidi’t-Tenkīh","التوضيح في حل غوامض التنقيح","Sadrüşşerîa Ubeydullah b. Mes‘ûd","ö. 747/1346","Pezdevî’nin, Râzî ve İbnü’l-Hâcib’in usûlünü birleştiren eser."],
  ["kut:fikih:80","Cem‘u’l-cevâmi‘","جمع الجوامع","Tâceddîn es-Sübkî","ö. 771/1370","Şâfiî usûlünün son büyük derlemesi."],
  ["kut:fikih:72","et-Tahrîr","التحرير في أصول الفقه","Kemâleddîn İbnü’l-Hümâm","ö. 861/1457","İki yolu birleştiren son büyük metin; yoğun ve zordur."],
  ["kut:fikih:87","Müsellemü’s-sübût","مسلم الثبوت","Muhibbullâh el-Bihârî","ö. 1119/1707","Hint Hanefî usûlünün son büyük metni."]]],["Makâsıd",[["kut:fikih:82","el-Muvâfakât","الموافقات","Ebû İshâk eş-Şâtıbî","ö. 790/1388","Şerîatın amaçlarını (zarûriyyât, hâciyyât, tahsîniyyât) sistemleştiren eser.","el-Muvâfakât"]]]]]],
 siyer:[["",[["İlk kaynaklar",[["kut:islamtarihi:32","es-Sîre (Yûnus b. Bükeyr rivayeti)","السير والمغازي","İbn İshâk","ö. 151/768","İbn Hişâm dışındaki rivayet; farklı malzeme içerir.","Sîret-i İbn İshâk"],
  ["kut:islamtarihi:6","Kitâbü’l-Megāzî","كتاب المغازي","Vâkıdî","ö. 207/823","Gazveleri tarih ve yer ayrıntılarıyla en sistemli veren eser; muhaddisler râvi olarak zayıf sayar, tarihçiler bilgisinden istifade eder.","el-Megāzî"],
  ["kut:islamtarihi:5","es-Sîretü’n-nebeviyye","السيرة النبوية","İbn Hişâm (İbn İshâk’tan)","ö. 218/833 (İbn İshâk ö. 151/768)","İbn İshâk’ın kayıp Sîre’sinin İbn Hişâm tarafından ayıklanmış rivayeti; siyerin ana metni.","Sîret-i İbn Hişâm"],
  ["kut:islamtarihi:7","et-Tabakātü’l-kübrâ","الطبقات الكبرى","İbn Sa‘d","ö. 230/845","İlk iki cildi siyer, sonrası sahâbe ve tâbiûn biyografileri; Vâkıdî’nin kâtibi olarak onun birikimini aktarır.","et-Tabakāt"]]],["Şemâil ve hukuk",[["kut:islamtarihi:35","eş-Şemâilü’l-Muhammediyye","الشمائل المحمدية","Tirmizî","ö. 279/892","Şemâil türünün ilk ve en meşhur eseri.","Şemâil"],
  ["kut:islamtarihi:10","eş-Şifâ bi-ta‘rîfi hukūki’l-Mustafâ","الشفا","Kādî İyâz","ö. 544/1149","Peygamber’in şemâili, mucizeleri ve hakları; Osmanlı’da en çok okunan siyer-şemâil eseri.","eş-Şifâ"]]],["Sonraki büyük eserler",[["kut:islamtarihi:36","er-Ravzü’l-ünüf","الروض الأنف","Süheylî","ö. 581/1185","İbn Hişâm şerhi.",1],
  ["kut:islamtarihi:9","Uyûnü’l-eser","عيون الأثر","İbn Seyyidinnâs","ö. 734/1334","Rivayetleri senetleriyle karşılaştıran muhaddis siyeri.",1],
  ["kut:islamtarihi:8","Zâdü’l-meâd","زاد المعاد في هدي خير العباد","İbnü’l-Kayyim el-Cevziyye","ö. 751/1350","Peygamber’in hayatını uygulamadaki sünnetiyle birlikte işler.",1],
  ["kut:islamtarihi:37","el-Mevâhibü’l-ledünniyye","المواهب اللدنية","Kastallânî","ö. 923/1517","Siyer ve şemâil; Zürkānî şerhiyle okunur.","el-Mevâhib"],
  ["kut:islamtarihi:38","Sübülü’l-hüdâ ve’r-reşâd","سبل الهدى والرشاد","Sâlihî","ö. 942/1536","En kapsamlı siyer derlemelerinden.","Sübülü’l-hüdâ"]]]]]],
 ahlak:[["",[["Ahlâk",[["kut:hadis:1","Riyâzü’s-sâlihîn","رياض الصالحين","İmam Nevevî","ö. 676/1277","Ahlâk ve âdâb hadislerini konulara göre toplar; her bâbın başında âyetler.","Riyâzü’s-sâlihîn"],
  ["kut:ahlak:0","Edebü’d-dünyâ ve’d-dîn","أدب الدنيا والدين","Mâverdî","ö. 450/1058","Aklı, ilmi, dindarlığı ve dünya hayatının âdâbını âyet, hadis, hikmet ve şiirle anlatan ahlâk klasiği.","Edebü’d-dünyâ"],
  ["kut:ahlak:1","İhyâü ulûmi’d-dîn","إحياء علوم الدين","Gazzâlî","ö. 505/1111","İbadetler, âdetler, helâk edici ve kurtarıcı huylar olmak üzere dört bölümde din ilimlerini ahlâk ekseninde ele alan büyük eser.","İhyâ"]]],["Tasavvuf",[["kut:ahlak:2","Kûtü’l-kulûb","قوت القلوب","Ebû Tâlib el-Mekkî","ö. 386/996","Kalbin amellerini ve mürîdin günlük vird düzenini anlatan ilk dönem tasavvuf kaynağı; İhyâ’nın başlıca kaynaklarındandır.",1],
  ["kut:ahlak:3","er-Risâletü’l-Kuşeyriyye","الرسالة القشيرية","Abdülkerîm el-Kuşeyrî","ö. 465/1072","Sûfîlerin hayatlarını, ıstılahlarını, hâl ve makamları Sünnî çizgide toplayan temel tasavvuf kitabı.","Kuşeyrî Risâlesi"],
  ["kut:ahlak:4","Avârifü’l-maârif","عوارف المعارف","Şehâbeddin es-Sühreverdî","ö. 632/1234","Tekke hayatının, mürîd ve mürşid âdâbının, hâl ve makamların sistemli el kitabı.",1],
  ["kut:ahlak:5","el-Hikemü’l-Atâiyye","الحكم العطائية","İbn Atâullah el-İskenderî","ö. 709/1309","Tevekkül, ihlâs ve mârifet üzerine kısa ve özlü hikmetlerden oluşan, en çok şerhedilen tasavvuf metinlerinden.","el-Hikem"]]]]]]
};
var ILIM={fikih:'Fıkıh',islamtarihi:'İslâm Tarihi',hadis:'Hadis',ahlak:'Ahlâk ve Tasavvuf'},BAS={fikih:'Fıkıh kitapları',siyer:'Siyer kitapları',ahlak:'Ahlâk ve tasavvuf'};
var RENK=['#2f5d4e','#8a5a1e','#1f5b6e','#7a3b4e','#5b5330','#3b4f8a','#7a4a2e','#4d6b2f','#5a3f73'];
var CSS='.mkr{--a:#2f5d4e;--k:#fff;--c:#e1e6dc;--y:#22302a;--s:#6d7a72;--z:#eef1ec;--b:#e3eae2}.mkr.ahlak{--a:#7a3b4e;--c:#eadfdf;--y:#2e2427;--s:#7a6b70;--z:#f3eeee;--b:#f0e2e4}'+
'@media(prefers-color-scheme:dark){.mkr:not(.ahlak){--a:#9fd1bd;--k:#1b231f;--c:#2a352f;--y:#e2e8e2;--s:#9aa79f;--z:#121815;--b:#24302a}}'+
'.mkr,.mkr *{box-sizing:border-box}.mkr button{font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;cursor:pointer;-webkit-tap-highlight-color:transparent;touch-action:manipulation}'+
'.mkr-r{margin:0 -12px 10px}.mkr-r h2{font:600 13px system-ui;color:var(--s);margin:0 16px 6px}'+
'.mkr-s{display:flex;gap:8px;overflow-x:auto;padding:0 0 4px 12px;scrollbar-width:none;overscroll-behavior-x:contain;-webkit-overflow-scrolling:touch}.mkr-s::-webkit-scrollbar{display:none}'+
'.mkr-s .kt{flex:none;width:132px;height:58px;text-align:left;background:var(--k);color:var(--y);border:1px solid var(--c);border-left:5px solid var(--r);border-radius:6px 12px 12px 6px;padding:6px 8px;display:flex;flex-direction:column;justify-content:center;overflow:hidden}'+
'.mkr-s .kt b{font-size:13.5px;line-height:1.2;font-weight:600;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.mkr-s .kt small{font-size:12px;color:var(--s);margin-top:3px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}'+
'.mkr-s .tum{flex:none;position:sticky;right:0;height:58px;padding:0 14px;border:0;border-radius:14px 0 0 14px;background:var(--b);color:var(--a);font-size:14px;font-weight:600;box-shadow:-6px 0 10px -4px rgba(0,0,0,.18)}'+
'.mkr-t{position:fixed;inset:0;z-index:40;background:var(--z);color:var(--y);overflow-y:auto;overscroll-behavior:contain;font:16px/1.5 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}'+
'.mkr-t .ub{position:sticky;top:0;z-index:2;background:var(--z);border-bottom:1px solid var(--c);display:flex;align-items:center;gap:8px;padding:calc(8px + env(safe-area-inset-top,0px)) 12px 8px}.mkr-t .ub b{flex:1;text-align:center;font-size:17px;padding-right:76px}'+
'.mkr-t .ub button{border:0;background:var(--b);color:var(--a);border-radius:12px;min-height:44px;min-width:76px;font-size:15px;font-weight:600}'+
'.mkr-l{max-width:760px;margin:0 auto;padding:4px 12px calc(40px + env(safe-area-inset-bottom,0px))}.mkr-l h2{font-size:19px;margin:20px 4px 0}.mkr-l h3{font-size:14.5px;font-weight:600;color:var(--s);margin:16px 4px 6px;display:flex;align-items:center;gap:8px}.mkr-l h3 i{width:10px;height:10px;border-radius:3px;background:var(--r)}'+
'.mkr-l .st{width:100%;min-height:60px;display:flex;align-items:center;gap:10px;text-align:left;background:var(--k);color:var(--y);border:1px solid var(--c);border-left:5px solid var(--r);border-radius:8px 16px 16px 8px;padding:10px 12px;margin:0 0 8px}.mkr-l .st span{flex:1;min-width:0}.mkr-l .st b{display:block;font-size:16px;font-weight:600;line-height:1.3}.mkr-l .st small{font-size:13.5px;color:var(--s)}.mkr-l .st em{font-style:normal;color:var(--s);font-size:20px}'+
'.mkr-p{position:fixed;inset:0;z-index:41;background:rgba(0,0,0,.45);display:flex;align-items:flex-end;justify-content:center;font:16px/1.55 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}'+
'.mkr-p .ic{background:var(--k);color:var(--y);width:100%;max-width:600px;max-height:86vh;overflow-y:auto;overscroll-behavior:contain;border-radius:22px 22px 0 0;padding:18px 16px calc(18px + env(safe-area-inset-bottom,0px))}'+
'.mkr-p .bs{display:flex;align-items:flex-start;gap:10px}.mkr-p .bs h3{flex:1;margin:0;font-size:20px;line-height:1.3}.mkr-p .x{flex:none;border:0;background:var(--b);color:var(--a);border-radius:12px;min-width:48px;height:44px;font-size:17px}'+
'.mkr-p .ar{font-family:Amiri,serif;direction:rtl;font-size:21px;color:var(--a);text-align:left;margin:2px 0}.mkr-p .mu{color:var(--s);font-size:15px;margin:0 0 8px}.mkr-p p{margin:0 0 12px}.mkr-p .n{font-size:13.5px;color:var(--s)}'+
'.mkr-p .d{display:flex;gap:10px}.mkr-p .o,.mkr-p .i{min-height:52px;border-radius:14px;font-size:16px;font-weight:600;border:1px solid var(--a)}.mkr-p .o{flex:1.4;background:#2f5d4e;border-color:#2f5d4e;color:#fff}.mkr-p.ahlak .o{background:#7a3b4e;border-color:#7a3b4e}.mkr-p .i{flex:1;background:transparent;color:var(--a)}'+
'.mkr-p .cl{display:flex;align-items:center;gap:8px;padding:8px 0;border-top:1px solid var(--c)}.mkr-p .cl span{flex:1;min-width:0;font-weight:600;line-height:1.25}.mkr-p .cl small{display:block;font-weight:400;color:var(--s);font-size:13px}.mkr-p .cl .o{flex:none;min-height:48px;padding:0 16px}.mkr-p .cl .i{flex:none;width:52px;min-height:48px;padding:0;font-size:19px}'+
'.mkr button:focus-visible{outline:3px solid #b8975a;outline-offset:2px}';
var D=document,rafs={},yigin=[],pdfP=null,okP=null,geriZ=0;
function e(s){return String(s==null?'':s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function mb(kb){return kb>=1024?(kb/1024).toFixed(kb>=10240?0:1).replace('.',',')+' MB':Math.max(1,Math.round(kb))+' KB'}
function stil(){if(D.getElementById('mkr-css'))return;var s=D.createElement('style');s.id='mkr-css';s.textContent=CSS;D.head.appendChild(s)}
/* İhtisas'taki pdfler() ve pdfUrl() ile aynı: "r" alanı başka kaydın PDF'ine yönlendirir; archive.org dosyaları /api/pdf üzerinden gelir. */
function pdfler(){return pdfP||(pdfP=fetch('data/ihtisas/kitap-pdf.json?v=4',{cache:'no-cache'}).then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(j){return j.k}).catch(function(x){pdfP=null;throw x}))}
function pdfBul(id){return pdfler().then(function(K){var P=K[id];if(P&&P.r)P=K[P.r];if(!P||!P.c)throw 0;return P})}
var APIK=/(^|\.)el-mihrab\.(com|pages\.dev)$/.test(location.hostname)?'':'https://el-mihrab.com';
function pdfUrl(P,c){return P.k==='ia'?APIK+'/api/pdf?ia='+encodeURIComponent(c[3]||P.ia)+'&f='+encodeURIComponent(c[1]):c[1]}
function okuyucu(){if(window.Kitaplik&&Kitaplik.acCanli)return Promise.resolve();return okP||(okP=new Promise(function(ok,no){var s=D.createElement('script');s.src='kitaplik.js?v=8';s.onload=function(){ok()};s.onerror=function(){okP=null;s.remove();no()};D.head.appendChild(s)}))}
function hazirla(){pdfler().catch(function(){});okuyucu().catch(function(){})}
function defter(il){return function(x){var a='ihtisas.defter.v1',d={};try{d=JSON.parse(localStorage.getItem(a))||{}}catch(y){}(d[il]=d[il]||[]).push({t:new Date().toISOString().slice(0,10),k:x.k,s:x.s,n:x.n});try{localStorage.setItem(a,JSON.stringify(d))}catch(y){}}}

/* Açılan pencereler (tam liste, kitap penceresi) geçmişe birer adım ekler; geri tuşu en üsttekini kapatır. Okuyucu kendi adımını kendisi yönetir. */
function ac(el){if(!yigin.length)ac.ov=D.body.style.overflow;yigin.push(el);el._od=D.activeElement;D.body.appendChild(el);D.body.style.overflow='hidden';history.pushState({mkr:yigin.length},'')}
function geri(){if(Date.now()-geriZ<350)return;geriZ=Date.now();history.back()}
addEventListener('popstate',function(){if(!yigin.length)return;var s=history.state,n=s&&s.mkr||0;if(s&&s.kt)return;
 while(yigin.length>n){var x=yigin.pop();x.remove();if(x._od&&x._od.focus)x._od.focus({preventScroll:true})}
 if(!yigin.length)D.body.style.overflow=ac.ov||''});
addEventListener('keydown',function(v){if(v.key==='Escape'&&yigin.length&&!D.getElementById('kt-o'))geri()});

function pencere(b,tur){hazirla();var o=D.createElement('div');o.className='mkr mkr-p '+tur;o.setAttribute('role','dialog');o.setAttribute('aria-modal','true');o.setAttribute('aria-label',b[1]);
 o.innerHTML='<div class="ic"><div class="bs"><h3>'+e(b[1])+'</h3><button class="x" aria-label="Kapat">✕</button></div><div class="ar">'+e(b[2])+'</div><div class="mu">'+e(b[3])+' · '+e(b[4])+'</div><p>'+e(b[5])+'</p><div class="dg"></div></div>';
 var dg=o.querySelector('.dg');o.onclick=function(v){if(v.target===o)geri()};o.querySelector('.x').onclick=geri;ac(o);o.querySelector('.x').focus({preventScroll:true});
 function yukle(){dg.innerHTML='<p class="n">PDF hazırlanıyor…</p>';pdfBul(b[0]).then(function(P){
   dg.innerHTML=(P.n?'<p class="n">'+e(P.n)+'</p>':'')+(P.c.length===1?'<div class="d"><button class="o" data-i="0">📖 Oku</button><button class="i" data-i="0">⬇ İndir</button></div><p class="n" style="margin:8px 0 0">Arapça PDF · '+mb(P.c[0][2])+'</p>'
    :'<p class="n" style="margin:0 0 4px">Arapça PDF · '+P.c.length+' parça</p>'+P.c.map(function(c,i){var a=e(c[0]||(i+1)+'. cilt');return'<div class="cl"><span>'+a+'<small>'+mb(c[2])+'</small></span><button class="o" data-i="'+i+'" aria-label="'+a+' oku">📖 Oku</button><button class="i" data-i="'+i+'" aria-label="'+a+' indir">⬇</button></div>'}).join(''));
   [].forEach.call(dg.querySelectorAll('[data-i]'),function(d){d.onclick=function(){if(d.disabled)return;d.disabled=true;setTimeout(function(){d.disabled=false},1500);var i=+d.dataset.i,c=P.c[i],il=b[0].split(':')[1];
     okuyucu().then(function(){if(!o.isConnected)return;var y={id:'ihk-'+b[0]+'-'+i,ad:b[1]+(c[0]?' — '+c[0]:''),ilim:il,ilimAd:ILIM[il],boyut:c[2]*1024,defter:defter(il)};
      Kitaplik[d.className==='i'?'acUrl':'acCanli'](pdfUrl(P,c),y)}).catch(hata)}})}).catch(hata)}
 function hata(){dg.innerHTML='<p class="n">Kitap şu an açılamadı. İnternet bağlantını kontrol et.</p><div class="d"><button class="o">Tekrar dene</button></div>';dg.querySelector('button').onclick=function(){hazirla();yukle()}}
 yukle()}

function gez(tur,f){var r=0;V[tur].forEach(function(a){a[1].forEach(function(g){f(a,g,RENK[r++%RENK.length])})})}
function bagla(kok,tur){kok.addEventListener('click',function(v){var d=v.target.closest('[data-k]');if(!d)return;gez(tur,function(a,g){g[1].forEach(function(b){if(b[0]===d.dataset.k)pencere(b,tur)})})})}
function tumu(tur){var o=D.createElement('div'),h='',son=null;o.className='mkr mkr-t '+tur;o.setAttribute('role','dialog');o.setAttribute('aria-modal','true');o.setAttribute('aria-label','Meşhur kitaplar');
 gez(tur,function(a,g,r){if(a[0]&&a!==son)h+='<h2>'+e(a[0])+'</h2>';son=a;h+='<h3 style="--r:'+r+'"><i></i>'+e(g[0])+'</h3>'+g[1].map(function(b){return'<button class="st" style="--r:'+r+'" data-k="'+b[0]+'"><span><b>'+e(b[1])+'</b><small>'+e(b[3])+' · '+e(b[4])+'</small></span><em>›</em></button>'}).join('')});
 o.innerHTML='<div class="ub"><button>‹ Geri</button><b>'+BAS[tur]+'</b></div><div class="mkr-l">'+h+'</div>';o.querySelector('.ub button').onclick=geri;bagla(o,tur);ac(o)}
function raf(tur){var r=D.createElement('section'),h='',n=0;r.className='mkr mkr-r '+tur;r.setAttribute('aria-label','Meşhur kitaplar');
 gez(tur,function(a,g,c){g[1].forEach(function(b){n++;if(b[6])h+='<button class="kt" style="--r:'+c+'" data-k="'+b[0]+'"><b>'+e(b[6]===1?b[1]:b[6])+'</b><small>'+e(tur==='fikih'?(a[0]==='Fıkıh'?g[0]:'Fıkıh usûlü'):b[3].replace(/ \(.*$/,''))+'</small></button>'})});
 r.innerHTML='<h2>Meşhur kitaplar</h2><div class="mkr-s">'+h+'<button class="tum" aria-label="Tümü, '+n+' kitap">Tümü ›</button></div>';
 bagla(r,tur);r.querySelector('.tum').onclick=function(){tumu(tur)};r.addEventListener('pointerdown',hazirla,{once:true,passive:true});
 var s=r.querySelector('.mkr-s');s.addEventListener('scroll',function(){if(s.isConnected)r._x=s.scrollLeft},{passive:true});return r}
function koy(kap,tur){try{stil();var r=rafs[tur]||(rafs[tur]=raf(tur));kap.insertBefore(r,kap.firstChild);if(r._x)r.querySelector('.mkr-s').scrollLeft=r._x}catch(x){console.error(x)}}
if(history.state&&history.state.mkr)history.replaceState(null,'');
window.KitapRafi={koy:koy};
})();
