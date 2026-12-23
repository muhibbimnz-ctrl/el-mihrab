# Dünya Medreseleri: sayfa içinde açılan taranmış baskılar -> data/ihtisas/kitap-pdf.json ("mds:<kitap>").
# Her dosya 23 Aralık 2026'da archive.org'da açılıp denendi. [etiket, dosya adı, KB]
import json
P={
'mizan':('qayyumzamman_gmail_20170120_1021',[['Mîzân ve Münşaib bir arada, Urduca hâşiyeli','میزان الصرف (مع منشعب و اردو حواشی).pdf',9327103]]),
'penc':('20230719_20230719_0530',[['Farsça','پنج گنج.pdf',3857262]]),
'sarfmir':('sunnibook_yahoo_20170421',[['Kitâbü’l-Emsile ile birlikte, Farsça','صرف میر.pdf',6943918]]),
'siga':('ilmus_siga_farsi_moton',[['Farsça aslı','علم الصيغة (متن).pdf',4407233]]),
'nmir':('nahw_meer',[['Farsça aslı','نحو مير.pdf',8559014]]),
'hnahv':('Hidaya_Nahw',[['','Hidaya_Nahw_text.pdf',4109150]]),
'serhmie':('sharh_miata_amil_201911',[['','SMA_01.pdf',2726298]]),
'nacur':('agrom_201707',[['','agrom_text.pdf',2010002]]),
'turra':('AlfyatIbnMalikIhmirarIbnBouna',[['Elfiyye ile birlikte','02-Alfyat_Ibn_Malik_Ihmirar_Ibn_Bouna.pdf',7566986]]),
'seza':('Shada3rf',[['','Sh3r.pdf',14479868]]),
'serhizzi':('sohaibhassan33_yahoo_201510',[['Osmanlı baskısı','شرح التفتازاني تركية.pdf',5573417]]),
'nmaksud':('20201011_20201011_0328',[['','نظم المقصود في فن الصرف.pdf',363049]]),
'tmantik':('abu-abdurahman-kurdi-f_barid_20180209_1823',[['Farsça tercümesi','تیسیر المنطق-گنگوهی.pdf',1800818]]),
'mirkat':('mirqat-mantiq',[['','000.pdf',2987741]]),
'stehzib':('20200723_20200723_0433',[['','شرح التهذيب.pdf',34787594]]),
'kutbi':('ar-risalah_al-syamsiyah_202003',[['','تحرير القواعد المنطقية في شرح الرسالة الشمسية.pdf',11843506]]),
'sullem':('20201107_20201107_1924',[['','السلم المنورق.pdf',389541]]),
'dbelaga':('20200605_20200605_0129',[['Şümûsü’l-berâa hâşiyesiyle','دروس البلاغہ مکتبہ بشری.pdf',3986647]]),
'vikaye':('SharhWiqayah',[['1. cilt','SharhWiqayah1_text.pdf',14370244],['2. cilt','SharhWiqayah2_text.pdf',12145289]]),
'tevfik':('anassswaid_hotmail',[['','سلم التوفيق النسخة المطبوعة.pdf',23939742]]),
'durer':('20250610_20250610_1606',[['Mekke baskısı, 1303','الدرر البهية فيما يلزم المكلف من العلوم الشرعيه.pdf',1400168]]),
'avam':('MAwam',[['Şerhiyle','MAwam.pdf',2436977]]),
'kavam':('20250807_20250807_1632',[['','كفاية العوام فيما يجب عليهم من علم الكلام للشمس محمد بن شافع الفضالي الأزهري الشافعي المصري.pdf',550605]]),
'nehc':('2022_20221007_202210',[['Minhâcü’s-sünne ile aynı ciltte, ikinci kitap','2022_text.pdf',7338464]]),
'nubihar':('1990_20260823_202608',[['Kürtçe–Arapça','نوبهارا بجوكان - أحمد خاني - تحقيق حمدي عبد المجيد السلفي - بغداد - 1990م.pdf',6055825]]),
'cemre':('20200130_20200130_1453',[['','مختصر صحيح البخاري جمع النهاية في بدء الخير وغايه.pdf',5632068]]),
'talim':('talim_al-mutaallim_tariq_at-talim',[['','تعليم المتعلم طريق التعليم.pdf',2513344]]),
'cemal':('20251002_20251002_1336',[['Urduca','جمال القرآن ۔ اشرف علی تھانوی ۔ مکتبہ البشریٰ ۔حق .pdf',5782185]]),
'fevaid':('Fawaidemakkiah',[['Urduca','فوائد مکیہ.pdf',21423453]]),
'sibyan':('20220619_20220619_1619',[['','متن نظم هداية الصبيان.pdf',155179]]),
# — 3. tur (gerçek yıllara göre eklenen kitaplar) —
'behcem':('20210812_20210812_1547',[['','Arabi18848_البهجة_المرضية_في_شرح_الألفية_السيوطي_غيرملون.pdf',10506336]]),
'husami':('Husamy',[['Hint taşbaskısı','husami.pdf',14892452]]),
'siraci':('20200623_20200623_1524',[['Delîlü’l-vürrâs hâşiyesiyle','السراجي في الميراث.pdf',3876991]]),
'mugnic':('20220730_20220730_1534',[['','المغني_في_النحو_الجاربردي_text.pdf',2209670]]),
'smugni':('2_20220730_20220730_1541',[['','شرح المغني في النحو (2).pdf',2013238]]),
'meybuzi':('sohaibhassan33_yahoo_201707',[['Osmanlı baskısı','ميبذي = قاضي مير على هداية الحكمة_text.pdf',4586060]]),
'fenari':('fanarikoulahmedisagozi',[['Osmanlı baskısı, Kavl-i Ahmed ile birlikte','fanarikoulahmedisagozi_text.pdf',20361433]]),
'mugnitullab':('20220722_20220722_2050',[['','مغني الطلاب للمغنيسي شرح إيساغوجي.pdf',5929571]]),
'harida':('alkhareeda_maten',[['Harekeli metin','متن الخريدة  البهية في علم التوحيد (1).pdf',876042]]),
'kefaf':('ELkafaf',[['Müellifin şerhiyle','ELkafaf.pdf',4508650]]),
'velediyye':('AAlexandrina-192976',[['','192976_الرسالة_الولدية_فى_اداب_البحث_و_المناظرة_text.pdf',1385891]]),
'vesaya':('ditonation_gmail',[['','وصايا الآباء للأبناء.pdf',729704]]),
'fusulekb':('20230721_20230721_0442',[['Farsça','فصول اکبری _text.pdf',4108834]]),
'abdulgafur':('adb-gafour-mulla-jami',[['Osmanlı baskısı, 1309','AdbGafourMullaJami_text.pdf',10676422]]),
'hallmeakid':('compressed_20231126',[['','حل المعاقد -compressed_text.pdf',4652678]]),
'teyshallak':('20190720_201907',[['','تيسير الخلاق فتوك.pdf',22524217]]),
'sulemulum':('sullam_al-uloom',[['Lahor taşbaskısı','سلم العلوم_text.pdf',30880704]]),
'emsiletas':('amthilahtasrifiah',[['','amthilahtasrifiah.pdf',1363359]]),
}
f='data/ihtisas/kitap-pdf.json';ham=open(f,encoding='utf8').read();j=json.loads(ham)
for k,(ia,c) in P.items(): j['k']['mds:'+k]={'k':'ia','ia':ia,'c':[[a,b,max(1,s//1024)] for a,b,s in c]}
j['k']['mds:munsaib']={'r':'mds:mizan'};j['k']['mds:kavlahmed']={'r':'mds:fenari'}
open(f,'w',encoding='utf8').write(json.dumps(j,ensure_ascii=False,separators=(',',':') if ', "' not in ham[:400] else None)+('\n' if ham.endswith('\n') else ''))
print(len(P)+2)
