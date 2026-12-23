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
}
f='data/ihtisas/kitap-pdf.json';ham=open(f,encoding='utf8').read();j=json.loads(ham)
for k,(ia,c) in P.items(): j['k']['mds:'+k]={'k':'ia','ia':ia,'c':[[a,b,max(1,s//1024)] for a,b,s in c]}
j['k']['mds:munsaib']={'r':'mds:mizan'}
open(f,'w',encoding='utf8').write(json.dumps(j,ensure_ascii=False,separators=(',',':') if ', "' not in ham[:400] else None)+('\n' if ham.endswith('\n') else ''))
print(len(P)+1)
