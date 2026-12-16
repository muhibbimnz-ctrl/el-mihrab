# Kütüphane sekmesi kitaplarının PDF kaynakları (Aralık 2026). Her kayıt tarayıcıda açılarak doğrulandı:
# IslamHouse API (get-item: başlık, müellif, PDF ekleri) ve archive.org metadata (başlık, müellif, PDF dosyaları, erişim kısıtı yok).
# Biçim: IA[kimlik] = [(dosya, KB), ...]  (KB = archive.org'daki boyut);  IH[ad] = (ortak_yol, [(dosya, KB), ...])
# KUT[anahtar] = 'kimlik' | 'kimlik1|kimlik2' (ayrı kayıtlarda duran ciltler) | 'ih:ad'
def S(p, a, b, kb, w=2, s='.pdf'):
    kb = kb if isinstance(kb, list) else [kb] * (b - a + 1)
    return [(f'{p}{str(i).zfill(w)}{s}', kb[i - a]) for i in range(a, b + 1)]

IA = {
 'Al-Tabqaat-ul-Kubra_Ibn-e-Saad': S('الطبقات الكبرى لإبن سعد – دار صادر – جلد ', 1, 9, [10753, 7826, 12990, 7631, 9643, 7104, 8611, 8570, 4184]),
 'Maghazi_Waghidi': [('magwaq01.pdf', 36015), ('magwaqfh1.pdf', 2016)],
 '20191123_20191123_1212': [('كتاب السير والمغازي سيرة ابن اسحاق تحقیق سھیل زكار.pdf', 6845)],
 'Rawd_Al_Enf_Siheili': S('Rodanf', 1, 7, [12310, 8447, 8466, 8090, 11137, 16833, 14236]),
 '02_20200516_20200516_1826': [(f'0{i} - المواهب اللدنية بالمنح المحمدية - القسطلاني.pdf', k) for i, k in zip(range(1, 5), [9563, 10801, 8394, 9938])],
 '10_20210501': S('', 1, 12, [13566, 11997, 15989, 11522, 15789, 13583, 11400, 13000, 12348, 18853, 15778, 14079]),
 'Alesteeab_Ibn_Abdelbar': [('Alesteeab_Ibn_Abdelbar.pdf', 18240)],
 'AssadGhaba': S('asdghsh', 1, 8, [17208, 13969, 14356, 11303, 10073, 9345, 7545, 9184], 1),
 'EsaabaFiTamyizSahaba': [('1.pdf', 9098), ('1_2.pdf', 14950), ('2.pdf', 8927), ('2_2.pdf', 13522)] + S('', 3, 13, [8106, 8052, 7822, 12423, 9763, 9860, 9073, 11392, 9457, 9732, 8927], 1),
 'WafiyatAyanIbnKhalkan': [('Wafiyat_Ayan_Ibn_Khalkan.pdf', 57219)],
 'wafi_wafiat': S('wafiw', 1, 29, [6480, 6829, 7408, 6834, 6131, 6838, 6931, 7832, 7437, 7317, 8922, 7480, 8611, 3946, 7643, 9510, 9056, 8536, 8639, 5917, 7419, 7253, 3187, 7350, 7975, 1358, 6873, 2287, 4713]),
 '20200629_20200629_1124': [('الشقائق النعمانية في علماء الدولة العثمانية.pdf', 12730)],
 'jamhrh': [('jamhrh1.pdf', 23083)], 'jamhrh2': [('jamhrh2.pdf', 18614)],
 'jamharat-ansab-al3arab': [('jamharat-ansab-3arab.pdf', 14413)],
 'ansab_smani': S('ansabs', 1, 5, [10079, 10338, 10330, 10631, 12415], 1),
 'tatikh_khalefa_pdfbook_ara': [('tkhalefa.pdf', 10450)],
 'yaqubi': [('1.pdf', 11626), ('2.pdf', 16297)],
 'elhilalymohamad_gmail_20170915_0357': [('الأخبار الطوال لأبي حنيفة الدينوري.pdf', 27976)],
 'Tajarob_Omam': S('', 1, 8, [16573, 14048, 14752, 14196, 13562, 14261, 16551, 18500]),
 'hm5525': [('001-المقدمة.pdf', 17600), ('002-المقدمة.pdf', 11973)] + S('', 3, 14, [22595, 22942, 25392, 22850, 18423, 22946, 29590, 28470, 18397, 20067, 14469, 31115], 4),
 'Tarikh_Baghdad': S('taba', 1, 17, [9371, 9332, 10371, 10462, 8727, 9364, 9451, 10615, 7567, 7715, 8875, 7559, 8939, 7831, 9629, 9782, 8473]),
 'TarikhDimashq': [('00.pdf', 686)] + S('', 1, 76, [7060, 7428, 9451, 7352, 8926, 8444, 8902, 8225, 8808, 10200, 9849, 9084, 9015, 8911, 7541, 8510, 8455, 8106, 9845, 7850, 9332, 9203, 8774, 9003, 9159, 8442, 7937, 5719, 6831, 9356, 7560, 9429, 8649, 9216, 8976, 9075, 9711, 8404, 10395, 10388, 10411, 12175, 10222, 8925, 9310, 9407, 9797, 8537, 9409, 7514, 8493, 8652, 8513, 9119, 8139, 9391, 8051, 8504, 8346, 8837, 8841, 8585, 8018, 7137, 7967, 6581, 7198, 4912, 9239, 5571, 6996, 7092, 6964, 5573, 4555, 5089]) + [('77-78.pdf', 16225), ('79-80.pdf', 14149)],
 'Wefa_Alwefa_Semhudi': [('Semhudi_wefa.alwefa.01.pdf', 11416), ('Semhudi_wefa.alwefa.02.pdf', 11502), ('Semhudi_wefa.alwefa.03-04.pdf', 16005)],
 'mizkathar': S('mizka', 1, 6, [19061, 16141, 20342, 21351, 20515, 12667], 1),
 'Mu3jam_Buldan_Shanqiti': [('Mu3jam_Buldan_Shanqiti.pdf', 62500)],
 'AhsanAlTakaseemFeyMarefatAlAkaleem': [('AhsanAlTakaseemFeyMarefatAlAkaleem.pdf', 15441)],
 'hm2866': S('lis02098-', 1, 6, [16259, 11504, 10438, 13775, 3684, 4712]),
 'AlahkamSultaniya': [('21-AlahkamSultaniya.pdf', 6801)],
 'kutadgu-bilig-fergana-nushasi': [('681053.pdf', 16736)],
 'KAAAARAAAAAAJ': [('KAAAARAAAAAAJ.pdf', 8390)],
 'almoamltv_gmail_20140319_1502': [('فرق الشيعة.pdf', 4712)],
 'Meroujzahab': S('MRJ', 1, 4, [5213, 6018, 6430, 6011]),
 'AlElamBemaqebAlIslam': [('الإعلام بمناقب الإسلام.pdf', 4821)],
 'Mafatih-al--ulum-Al-Khwarizmi': [('mafti7 al3oulom - alkhawrizmi.pdf', 4712)],
 'alfihrist-alma3rifa': [('alfihrist-alma3rifa.pdf', 11528)],
 'AAlexandrina-139188': [('139188_اعتقادات_فرق_المسلمين_والمشركين.pdf', 8471)],
 '1_20210416_20210416_1840': [('دبستان مذاهب 1.pdf', 6794), ('دبستان مذاهب 2.pdf', 5155)],
 'tathbitnbwh': [('tathbitnbwh.pdf', 43946)],
 'radgasali3alanasara': [('radgasali3alanasara.pdf', 1832)],
 'tohfatAribRadAhlSalib': [('taras.pdf', 1925)],
 'introductiontosc00ml': [('introductiontosc00ml.pdf', 21523)],
 'primitiveculture01tylouoft': [('primitiveculture01tylouoft.pdf', 44259)],
 'goldenboughstudy01fraz': [('goldenboughstudy01fraz.pdf', 22487)],
 'varietiesofrelig00jameuoft': [('varietiesofrelig00jameuoft.pdf', 33363)],
 'osooluldeen': [('osooluldeen.pdf', 7469)],
 'Al-borhan_Fi_Marifat_Aqaidi_Ahlil_Adyan': [('البرهان في معرفة عقائد أهل الأديان.pdf', 13693)],
 'in.ernet.dli.2015.106844': [('2015.106844.Vorlesungen-Uber-Den-Islam.pdf', 25782)],
 'hak-dini-kuran-dili-1-10-elmalili-hamdi-yazir-azim-dag.': [("Hak Dini Kur'an Dili  1-10 Elmalılı Hamdi Yazır Azim Dağ..pdf", 264802)],
 '1-1955': [(f'معاني القرآن للفراء  {i} 1955.pdf', k) for i, k in zip(range(1, 4), [280242, 238401, 218453])],
 'BahrMuhit': S('tbm', 1, 8, [17584, 14903, 14805, 14122, 14651, 12844, 13776, 13719], 1),
 'hanafi_01_20150713': S('', 1, 5, [8612, 8057, 7902, 8326, 8324]),
 'Dur_Almanthur': S('drm', 1, 15, [11336, 11080, 12049, 11269, 9958, 11695, 11640, 10315, 10825, 11104, 11698, 11729, 12135, 12212, 12025]) + [('drm16-17.pdf', 21090)],
 'NathmDurarBaghae': S('ndrr', 1, 22, [9441, 7483, 9469, 9570, 11091, 7548, 9512, 14305, 8455, 9156, 10957, 10599, 9050, 9861, 11138, 11433, 10494, 9547, 10910, 10208, 7723, 8522]),
 '20190626_20190626_1610': [('المرشد الوجيز إلى علوم تتعلق بالكتاب العزيز تحقيق الطبطبائي.pdf', 6937)],
 'alentsar_baklany': [('alentsar_baklany.pdf', 15837)],
 'alfirdwsiy2018_gmail_1461_201809': [('المقنع في رسم مصاحف الأمصار ويليه كتاب النقط - الداني - ت قمحاوي - ط الكليات الأزهرية  كتاب   اقرا  اونلاين  1461.pdf', 2992)],
 'hqs0_20200416': S('hqs', 1, 7, [6319, 6743, 6286, 6281, 6802, 6242, 3007], 1),
 'MagazCoran': [('Magaz_alkuraan01.pdf', 6519), ('Magaz_alkuraan02.pdf', 5556)],
 '1111045': [('الدر المصون في علوم الكتاب المكنون - السمين الحلبي - ت الخراط - ط القلم 1 - 11  كتاب   اقرا  اونلاين  1045.pdf', 126204)],
 '01-8383': [('01_8383.pdf', 9168), ('02_8384.pdf', 7947), ('03_8385.pdf', 7083), ('04_8386.pdf', 6822), ('005_8387.pdf', 5566)],
 'tafseer_abdelrazzaq': [('tafseer_abdelrazzaq.pdf', 22079)],
 '00152451_201911': [(f'{i:02d}_{152450 + i}.pdf', k) for i, k in zip(range(1, 34), [8009, 8784, 8174, 8829, 8528, 7812, 9055, 8253, 9458, 9644, 9461, 10753, 8671, 9735, 8608, 8796, 8714, 9006, 8433, 8690, 10028, 9864, 9063, 9136, 8742, 9510, 8049, 7550, 8093, 7976, 11930, 7094, 6348])],
 'taawilatquran': S('tquran', 1, 18, [7269, 7466, 5849, 5252, 6333, 6937, 7585, 5483, 6580, 6341, 6841, 5770, 6511, 5362, 4628, 4719, 5421, 3297]),
 '20200201_20200201_0800': [('المحرر الوجيز في تفسير الكتاب العزيز تفسير ابن عطية.pdf', 71360)],
 'zadelmaseer': S('zmser', 1, 9, [8122, 7217, 7545, 7573, 7333, 7894, 7103, 6640, 4580], 1),
 'tafssir-chokani': [('فتح القدير الجامع بين فني الرواية والدراية من علم التفسير تفسير الشوكاني - الجزء الأول.pdf', 18859), ('فتح القدير الجامع بين فني الرواية والدراية من علم التفسير تفسير الشوكاني - الجزء الثاني.pdf', 16660), ('فتح القدير الجامع بين فني الرواية والدراية من علم التفسير تفسير الشوكاني الجزء الثالث.pdf', 14902), ('فتح القدير الجامع بين فني الرواية والدراية من علم التفسير تفسير الشوكاني الجزء الرابع.pdf', 16697), ('فتح القدير الجامع بين فني الرواية والدراية من علم التفسير تفسير الشوكاني الجزء الخامس.pdf', 15101)],
 '03ltaesh': [(f'0{i}_ltaesh.pdf', k) for i, k in zip(range(1, 4), [12266, 12250, 13542])],
 'roohub': S('roohub-', 1, 10, [27143, 28508, 33927, 29516, 31171, 29566, 28836, 31762, 31266, 32082]),
 '20200114_20200114_1255': [('حاشية محي الدين شيخ زاده على تفسير القاضي البيضاوي.pdf', 144009)],
 'HashiyatShibabBaydawi': S('', 1, 8, [25405, 23039, 22864, 26717, 25515, 30169, 29687, 24400]),
 '0609202319425106092023194251': S('', 1, 4, [71850, 74907, 60309, 80335], 1),
 'MN41643ucmf_1': [('MN41643ucmf_1.pdf', 10795)],
 'books-23_ahlalhdeeth': [('01.pdf', 20061)],
 '03-56769_202304': [(f'0{i}_{56766 + i}.pdf', k) for i, k in zip(range(1, 6), [17530, 16275, 18777, 15202, 6347])],
 'tfseer_manar': S('tmnar', 1, 12, [9739, 10441, 8731, 10172, 9017, 11237, 14168, 11216, 15678, 12604, 10365, 6445]),
 '20201217_20201217_0722': [('التحبير في علم التفسير  -جلال الدين السيوطي.pdf', 5663)],
 '20200130_20200130_1034': [('فنون الأفنان في عيون علوم القرآن.pdf', 8517)],
 'zweoq': S('', 1, 10, [10089, 11575, 10927, 11225, 10742, 10402, 10740, 10972, 9002, 9320]),
 'nuruosmaniye-476': [('NURUOSMANIYE476 التيسير في قواعد علم التفسير الكافيجي.pdf', 110598)],
 'FatawaHindiya': S('hindia', 1, 6, [45047, 45396, 50566, 47563, 42036, 35634]),
 '01_20200513_20200513': [('01 - فتاوي قاضي خان.pdf', 16302), ('02 - فتاوى قاضي خان.pdf', 15414), ('03 - فتاوى قاضي خان.pdf', 13886)],
 'AlbarAlrayigh': [(f'0{i}_{50265 + i}.pdf', k) for i, k in zip(range(1, 10), [19619, 18959, 16912, 16925, 13956, 13620, 14544, 13562, 11167])],
 'hanafi_20150702_1605': [('الدر المختار شرح تنوير الأبصار وجامع البحار - الحصفكي.pdf', 20305)],
 'meraqialfelah': [('Meraqi_al_felah.pdf', 17600)],
 'mizrakli-ilmihal': [('mızraklı ilmihal.pdf', 47564)],
 'AloumShafiee': S('alom', 1, 11, [6272, 14447, 14734, 11294, 15495, 16233, 12233, 17290, 9561, 5863, 5432]),
 'feqhmaliki05': S('G', 1, 4, [11213, 11238, 10794, 13275], 1),
 'smbhryn': S('smbmn', 1, 10, [10066, 9233, 9560, 10846, 8967, 9301, 9158, 9485, 8686, 6472], 1),
 'TabyinHaghayeq': S('thkd', 1, 6, [15702, 30580, 21708, 18906, 36609, 19392], 1),
 'FathAlqadeer': S('BSQ0008_', 1, 10, [26842, 26440, 24684, 23736, 26594, 25681, 24172, 27620, 26761, 29440]),
 'al-inayah-sharh-al-hidaya': [(f'العناية_شرح_الهداية_الجزء_{c}_تأليف_الشيخ_اكمل_الدين_محمد_الحنفي.pdf', k) for c, k in [('الأول', 15526), ('الثاني', 16237), ('الثالث', 16027), ('الرابع', 11348), ('الخامس', 11723), ('السادس', 13806)]],
 'bnaiash': S('bnaia', 1, 12, [18237, 18674, 16943, 18533, 15867, 19202, 13211, 13643, 12459, 16259, 14004, 15008]),
 'MujamaeAnhur': [(f'0{i}_{77360 + i}.pdf', k) for i, k in zip(range(1, 5), [13444, 14727, 14073, 13897])],
 'HalabiKabir': [('Halabi Kabir.pdf', 26113)],
 'alikhtear': [('1-2.pdf', 9016), ('3-5.pdf', 13873)],
 'hanafi_11': S('', 1, 13, [5994, 6488, 10655, 10288, 10546, 10588, 10440, 10878, 10463, 10790, 10891, 10147, 6288]),
 'shrh_seyar_kabeer_0p': [('shrh_seyar_kabeer_0p.pdf', 1066)] + S('shrh_seyar_kabeer_', 1, 5, [6444, 6561, 4607, 9514, 10514]),
 '20210205_20210205_2231': [('الفتاوى البزازية - أو الجامع الوجيز في مذهب الامام الأعظم أبي حنيفة - المكتبة الشاملة.pdf', 2204)],
 'Fatawatatarkhania': S('Fattatar', 0, 20, [2177, 8473, 5165, 8897, 5800, 5616, 3759, 6481, 3821, 4080, 3124, 3864, 4527, 3337, 3740, 3996, 5093, 4849, 6011, 4288, 6901]),
 '111-pdf': [('111 pdf عقود رسم المفتي لابن عابدين.pdf', 1935)],
 'abdurrahmaantidaanii_gmail_20180307': [('شرح القواعد الفقهية مصطفى أحمد الزرقا.pdf', 6907)],
 'mohalafsm': S('masmi', 1, 19, [8959, 12331, 12305, 12356, 11667, 11707, 11699, 12641, 11436, 12307, 11477, 11373, 10870, 10842, 10072, 10200, 10882, 16988, 22180], 1),
 'MajmueSharhMuhathab': S('magm', 1, 5, [12655, 13533, 14592, 12010, 12878]),
 'al_tanbeeh': [('al_tanbeeh.pdf', 10711)],
 '20200726_20200726_0434': [('ميزان الأصول في نتائج العقول - مقدمة التحقيق.pdf', 2525), ('ميزان الأصول في نتائج العقول.pdf', 12700)],
 '20200806_20200806_2341': [('شرح العضد على مختصر المنتهى الأصولي.pdf', 10773)],
 '1_20200421_20200421_2149': [('شرح التلويح على التوضيح لمتن التنقيح - 1.pdf', 10330), ('شرح التلويح على التوضيح لمتن التنقيح - 2.pdf', 10279)],
 '20200605_20200605_0117': [('نور الأنوار في شرح المنار.pdf', 5242)],
 '20260228_20260228_0259': [('تقويم الأدلة في أصول الفقه.pdf', 8996)],
 'hanafi_03_20150714': S('', 1, 4, [16861, 21247, 22601, 20896]),
 'fwrh1': [('fwrh1.pdf', 12882), ('fwrh2.pdf', 12162)],
 'Bakillani': S('Bakillani', 1, 3, [7024, 6336, 7820], 1),
 '20200821_20200821_1022': [('المنخول من تعليقات الأصول الإمام الغزالي.pdf', 6409)],
 'SharhTanqihMahsul': [('42-TanqihAlfusul.pdf', 8381)],
 '6_20210817_202108': [('البحر المحيط في أصول الفقه بدر الدين الزركشي المقدمه.pdf', 713)] + [(f'البحر المحيط في أصول الفقه بدر الدين الزركشي ج{i}.pdf', k) for i, k in zip(range(1, 7), [7847, 7856, 9106, 9548, 6342, 9831])],
 'QuawaeedAhkam': [('qama1.pdf', 6703), ('qama1p.pdf', 2441), ('qama2.pdf', 8034)],
 '20210210_20210210_0310': [('تاريخ التشريع الإسلامي محمد الخضري.pdf', 18958)],
 'MukhtassarMuzani': [('07-MukhtassarMuzani.pdf', 12273), ('08-MukhtassarMuzani.pdf', 8030)],
 'TuhfatulMuhtaj': S('TuhfatulMuhtaj', 1, 10, [38598, 20171, 20318, 21622, 19410, 19668, 22605, 21261, 18160, 19746]),
 'NihayatAlmuhtaj': S('NihayatAlmuhtaj', 0, 8, [3431, 21202, 29060, 26450, 25593, 25178, 24692, 25365, 24840]),
 'mkhff': [('01.pdf', 3741)],
 'KashafAlghina': S('KashafulKina', 1, 5, [17495, 15644, 21206, 13406, 12917]),
 '1092-pdf-.': [('1092 كتاب    pdf  كتاب الأموال لأبي عبيد القاسم بن سلام -دراسة وتقديم وتحقيق د. محمد عمارة.pdf', 19088)],
 'nasai_yopmail_20180224_1108': [('الأشباه_والنظائر_في قواعد الفقه .pdf', 11850)],
 'DurarHukamSharhMajala': [(f'0{i}_{61351 + i}.pdf', k) for i, k in zip(range(1, 5), [14721, 11325, 11747, 12056])],
 'hanafi_20150708_1341': [('كنز الوصول إلى معرفة الأصول - البزدوي - تخريج أحاديث أصول البزدوي - ابن قطلوبغا - أصول الكرخي.pdf', 15574)],
 'ihkamfoa': [('ifoa1-2.pdf', 8152), ('ifoa3-4.pdf', 9520), ('ifoa5-6.pdf', 8153), ('ifoa7-8.pdf', 8358)],
 'Almosanaf': S('', 1, 9, [9822, 10748, 10750, 11205, 10292, 10050, 9833, 10288, 9394], 1),
 'msnfshiba': [('00_152371.pdf', 1117)] + [(f'{i:02d}_{152370 + i}.pdf', k) for i, k in zip(range(1, 26), [17466, 6039, 6755, 6310, 6883, 6329, 6137, 6060, 6396, 5736, 5979, 6251, 6476, 6377, 6032, 6321, 6573, 7271, 7203, 7199, 7357, 9037, 8416, 10648, 11885])],
 'SunanDarimiMiraj': S('Sunan_Darimi', 1, 2, [9396, 10764]),
 'mstasahih': S('mstdrk', 1, 6, [10696, 10841, 8856, 13623, 14902, 5682], 1),
 'snnkb': S('skb', 1, 11, [12821, 13316, 10886, 10979, 10715, 10957, 14993, 10977, 11030, 10489, 9518]),
 '23_20200221': [(f'مجمع الزوائد ومنبع الفوائد - الهيثمي/مجمع الزوائد المنهاج{i}.pdf', k) for i, k in zip(range(0, 24), [3925, 11854, 7703, 7829, 11466, 12123, 9907, 10317, 11709, 11005, 9245, 10456, 10841, 14371, 12562, 10401, 12064, 8502, 13298, 13764, 9529, 10485, 6954, 32906])],
 'Zailai': [('Zailai.pdf', 58834)],
 'maqhasana': S('mhama', 1, 5, [13251, 12536, 19173, 13138, 14200], 1),
 'alhelawy05': S('shsm', 1, 18, [6112, 5811, 5801, 5781, 5796, 5908, 5592, 5672, 5732, 5849, 5402, 5790, 5478, 5808, 5285, 5416, 5007, 3820]),
 'Tuhfatul-Ahwadhi_Bi_Sharh_Jami-At-Tirmidhi': [('تحفة الأحوذي بشرح جامع الترمذي – دار الفكر، بيروت – مقدمة - جلد 01.pdf', 10336), ('تحفة الأحوذي بشرح جامع الترمذي – دار الفكر، بيروت – مقدمة - جلد 02.pdf', 4042)] + S('تحفة الأحوذي بشرح جامع الترمذي – دار الفكر، بيروت – جلد ', 1, 10, [14532, 14009, 17018, 18265, 12636, 13435, 11462, 12953, 11527, 10904]),
 'AlilmaIlaMarifahUsulAlriwayah': [('Alilma_Ila_Marifah_Usul_Alriwayah.pdf', 8989)],
 'alfirdwsiy2018_gmail_2011': [('2011 - توجيه النظر إلى أصول الأثر - نسخة عتيقة منسقة   كتاب  اقرا  اونلاين.pdf', 13526)],
 'Tarikh_Kabir_Bukhari': S('Tarikh_Bukhari', 1, 12, [14342, 7360, 10752, 8909, 11604, 12229, 10854, 8641, 2323, 4012, 10033, 11983]),
 'Al-Jarah_wal_Tadeel_Li_Ibn-e-Abi-Hatim_Al-Razi': S('الجرح والتعديل - أبو محمد عبد الرحمن بن محمد، ابن أبي حاتم الرازي – جلد ', 1, 9, [24889, 11167, 13884, 11588, 9247, 8935, 7498, 9801, 9623]),
 'kdra3_202210': S('kdra', 1, 9, [8362, 7507, 8464, 7750, 7827, 8135, 7644, 7376, 6048], 1),
 'TEHBUTTEHB03IbnHaderElAsqaln': [(f'TEHZIBU-T-TEHZIB 0{i} - Ibn Hadzer el-Asqalani.pdf', k) for i, k in zip(range(1, 5), [12093, 11305, 13229, 11917])],
 'Lisan_Mizan_Ibn_Hajar': S('Lisan_Mizan_', 1, 10, [8531, 6783, 6602, 6753, 6539, 6992, 6848, 6392, 4772, 4587]),
 'elaldar': S('', 1, 10, [4993, 6067, 5464, 6720, 5909, 5780, 6302, 5657, 6350, 9226]),
 '01631pdf325': [('0163 - التلخيص الحبير في تخريج أحاديث الرافعي الكبير- (مجلد 1 كتاب صيغة بي دي اف اقرا اونلاين  pdf     325.pdf', 74568)],
 'kkmi-01': [('kkmi-01.pdf', 14332), ('kkmi-02.pdf', 14106)],
 'jofarasoul': S('jofar', 1, 13, [19108, 15095, 15880, 17560, 15791, 15626, 15551, 12532, 9940, 12430, 9756, 9971, 8407], 1),
 'Aljaameussageer': [('الجامع الصغير.pdf', 17814)],
 '10_20210509_20210509_1041': [(f'إرشاد الساري لشرح صحيح البخاري وبهامشه صحيح مسلم بشرح النووي ج{i}.pdf', k) for i, k in zip(range(1, 11), [20777, 21277, 18338, 17776, 17950, 23646, 19602, 20364, 18801, 74844])],
 '01172271': [(f'{i:02d}_{172270 + i}.pdf', k) for i, k in zip(range(1, 18), [14259, 10968, 13819, 8718, 12141, 10448, 8870, 9226, 9632, 9224, 11941, 9984, 11675, 8758, 10501, 7686, 9124])],
 'MirghatAlmafatih': S('mmsmm', 1, 12, [16166, 20541, 18963, 17599, 22294, 18118, 19960, 18154, 19143, 20000, 14511, 3998]),
 'FayduAlghadir': [('Faytheelkadir.pdf', 88163)],
 'shmaathar': S('', 1, 5, [8933, 4686, 5651, 6791, 7718]),
 'NihayaFiGharibHadith': [(f'0{i}_{1282 + i}.pdf', k) for i, k in zip(range(1, 6), [10113, 10344, 9285, 7781, 7914])],
 '02_20220418_20220418_0802': [('01.pdf', 1442), ('02.pdf', 4461)],
 'MusnadBazar': S('musbaz', 1, 15, [9294, 6939, 7581, 6696, 7840, 8302, 6534, 8637, 9088, 10492, 9176, 7898, 12422, 5263, 5522]),
 'MujamTabaraniKabir': S('mtk', 1, 12, [7589, 7179, 7449, 5910, 6008, 6502, 7380, 8299, 9517, 8229, 9800, 9029]) + [('mtk13.pdf', 6635), ('mtk13_1.pdf', 3055), ('mtk14.pdf', 6072)] + S('mtk', 17, 25, [7529, 7070, 8195, 9454, 3723, 9067, 8092, 8266, 6937]),
 'SahihIbnKhuzeima': S('shuzaima', 1, 4, [6275, 5886, 6648, 6634], 1),
 'SahihIbnHibanTartibIbnBilban': S('SahehBnHibban_', 1, 18, [6959, 6069, 6451, 7684, 7538, 6392, 6149, 5283, 6055, 7320, 7278, 6238, 5692, 7237, 6655, 6248, 5432, 3866]),
 'KanzAlumal': S('kaom', 1, 18, [9444, 10655, 12665, 8936, 13408, 11807, 11912, 10007, 10942, 10280, 12057, 10472, 11519, 10260, 13210, 10756, 13779, 16416]),
 'TuhfatAlashrafMazi': S('tashraf', 1, 7, [9323, 10088, 9965, 9181, 9513, 12859, 9852]) + [('tashraf8.pdf', 10313)] + S('tashraf', 9, 14, [9905, 10047, 9318, 11083, 8036, 10135]),
 '1-1932-34': [(f'معال السنن وهو شرح سنن الامام ابي داوود  {i} - الخطابي - حلب ; 1932-34.pdf', k) for i, k in zip(range(1, 5), [167981, 147604, 144817, 165282])],
 'ilalsaghir': [('ilalsaghir.pdf', 3095)],
 '20240101_20240101_1045': [('قواعد التحديث من فنون مصطلح الحديث.pdf', 231215)],
 'tamhid-nasafi': [('التمهيد لقواعد التوحيد-أبو المعين النسفى.pdf', 8850)],
 'nazmul-fawayed': [('nazmul-fawayd.pdf', 4684)],
 'ahmedsamirgo4_gmail': [('قواعد العقائد.pdf', 1465)],
 'Umm.Al-barahin': [('kitab.PDF', 6988)],
 'i3tiqad_lalkaei': [('i3tiqad_lalkaei.pdf', 27497), ('o3tiqad.pdf', 22005)],
 '20200516_20200516_1940': [('بحر الكلام - النسفي - تحقيق محمد البرسيجي.pdf', 4895)],
 '20200516_20200516_1849': [('البداية في أصول الدين - نور الدين الصابوني.pdf', 1819)],
 'isharatal-maram_min_ibarat_al-imam_abi_hanifa_an-numan': [('إشارات المرام من عبارات الإمام أبي حنيفة النعمان في أصول الدين - ط العلمية.pdf', 10757)],
 'maturidi_alfiqhulakbar_sharhalqori_albashair': [('منح الروض الأزهر في شرح الفقه الأكبر للملا علي القاري ط. دار البشائر الإسلامية.pdf', 12078)],
 'ar116relig07': [('أبو الحسن الأشعري-كتاب اللمع في الرد على أهل الزيغ والبدع.pdf', 3229)],
 'al-iinsaf_fi_ma_yajib_aitaqaduhu': [('20. الإنصاف فيما يجب اعتقاده ولا يجوز الجهل به.pdf', 4065)],
 'nihayat_al-iqdam_fi_ilm_al-kalam': [('نهاية الإقدام في علم الكلام.pdf', 8027)],
 '20260801_20260801_0410': [('محصل أفكار المتقدمين والمتأخرين من العلماء والحكماء والمتكلمين # فخر الدين الرازي.pdf', 10215)],
 '40_fi_osol_din': [('الأربعين في أصول الدين 1.pdf', 8321), ('الأربعين في أصول الدين 2.pdf', 7905)],
 'AbkarElafkar': S('aafod', 1, 5, [9600, 9081, 8067, 7782, 6443], 1),
 'TuhfatulMuriid': [('tuhfatul-muriid.pdf', 13042)],
 'TawaliAnwar': [('Tawali_Anwar.pdf', 14521)],
 'sharh-adudiyya': [('شرح العقائد العضدية.pdf', 14182)],
 '20190710_20190710_2154': [('خيالي.pdf', 28381)],
 'fisalman': S('fsl', 1, 5, [7844, 7056, 7991, 6105, 6974], 1),
 'Tabsir_Fi_Din': [('Tabsir_Fi_Din.pdf', 9755)],
 'shrhalosolalkamsa': [('shrh alosol alkamsa.pdf', 2592)],
 '20240624_20240624_2222': [('كتاب الأسماء والصفات١ - البيهقي.pdf', 18841), ('كتاب الأسماء والصفات٢ - البيهقي.pdf', 12528)],
 'inf_00_hotmail': [('رسالة التوحيد محمد عبده تحقيق محمد عمارة.pdf', 2484)],
 'hamlaenglish_gmail_20180318_2258': [('موقف_العقل_والعلم_والعالم مذكرات مصطفى صبري شيخ الإسلام.pdf', 28287)],
 'tahafout_ghazali': [('tahafout_ghazali.pdf', 3891)],
 'BahtKalam': [('baht _ kalam.pdf', 448)],
 'mi3yar_al3ilm': [('معيار العلم.pdf', 10208)],
 'AsasTaghdis': [('Asas_Taghdis.pdf', 9883)],
 '20201226_20201226_0805': [('كتاب-فصل-المقال-وتقرير-ما-بين-الشريعة-والحكمة-من-الإتصال.pdf', 5481)],
 'manahij_adila': [('الكشف عن مناهج الأدلة في عقائد الملة.pdf', 6531)],
 'hmmt00235': [('hmmt00235.pdf', 13154)],
 '20191117_20191117_0037': [('تقرير القوانين في علم المناظرة.pdf', 5894)],
 'maktabahtahmilkutub_yopmail_20151216_0313': [('شرح الرسالة الولدية.pdf', 1764)],
 '20200502_20200502_1546': [('مكتبة نور ترتيب العلوم.pdf', 4785)],
 'TaweelMushkel': [('taauel00.pdf', 1299), ('taauel01.pdf', 8559)],
 'ar105crit54': [('قدامة بن جعفر-نقد الشعر.pdf', 2115)],
 'alfirdwsiy2018_gmail_1528_201809': [('النكت في إعجاز القرآن-الرماني  كتاب   اقرا  اونلاين  1528.pdf', 802)],
 '20220815_20220815_1420': [('تلخيص البيان في مجازات القرآن.pdf', 7380)],
 'AsasBalagha': [('assb1.pdf', 16022), ('assb2.pdf', 12689)],
 'Nihayet_AlEajaz': [('Nihayet_AlEajaz.pdf', 16738)],
 'AlMathalAlSaer': [('AlMathalAlSaer.pdf', 11048)],
 '2697pdf_202001': [('2697 كتاب اقرا اونلاين    pdf   تحرير التحبير في صناعة الشعر والنثر وبيان إعجاز القرآن لابن أبي الإصبع المصري.pdf', 14623)],
 'hm2689': [('hm2689.pdf', 17876)],
 'altrazlasraralblagah': [('altraz lasrar alblagah.pdf', 7639)],
 'faydalfatah': S('fayd', 1, 4, [5897, 11368, 9490, 8148], 1),
 'ali95_20161001_1236': [('الرسالة_السمرقندية_في_الاستعارات.pdf', 684)],
 'ar114rhet24': [('جلال الدين السيوطي-عقود الجمان في علم المعاني والبيان.pdf', 1348)],
 'ar102arab181': [('عبد الرحمن بن صغير الأخضري-الجوهر المكنون في صدف الثلاثة الفنون.pdf', 720)],
 'ar120vieux115_202212': [('ابن حجة الحموي-خزانة الأدب وغاية الأرب وبهامشه رسائل بديع الزمان الهمذاني.pdf', 20831)],
 'alfirdwsiy2018_gmail_2603': [('2603 - شرح الكافية البديعية في علوم البلاغة ومحاسن البديع لصفي الدين الحلي.pdf', 26530)],
 'hmmt00349': [('hmmt00349.pdf', 11230)],
 '1_20200424_20200424_1518': [('الشعر والشعراء - ابن قتيبة/الشعر والشعراء. ج1.pdf', 13677), ('الشعر والشعراء - ابن قتيبة/الشعر والشعراء. ج2.pdf', 6360)],
 'kutub-pdf.net_202102': [('عيار-الشعر-kutub-pdf.net.pdf', 2081)],
 '01mwshabbu': [('01_mwshabbu.pdf', 9013), ('02_mwshabbu.pdf', 5796), ('03_mwshabbu.pdf', 10589)],
 'ar102arab54': [('القاضي الجرجاني-الوساطة بين المتنبي وخصومه.pdf', 4743)],
 '20240829_20240829_1437': [('العمدة_في_محاسن_الشعر_وآدابه_ونقده_ابن_رشيق_القيرواني.pdf', 21814)],
 '1531pdf_201912': [('1531 كتاب اقرا اونلاين    pdf   الصبح المنبي عن حيثية المتنبي - مفهرس - دار المعارف.pdf', 9224)],
 'lis01685': [('TMA0028.pdf', 6923)],
 '20221201_20221201_1924': [('إعجاز القرآن والبلاغة النبوية (ط العصرية) - مصطفى صادق الرافعي.pdf', 6786)],
 'fra_20210729': [(f'كتاب العين ({i}).pdf', k) for i, k in zip(range(1, 5), [9087, 8155, 8812, 7641])],
 'TahthibLugha': S('TahthibLugha', 1, 8, [10253, 10804, 6612, 11164, 9538, 9512, 17365, 9664]) + [('TahthibLugha09.pdf', 10277), ('TahthibLugha09_2.pdf', 5018)] + S('TahthibLugha', 10, 16, [16419, 10671, 7068, 8170, 9978, 12828, 8286]),
 '1535pdf_201912': [('1535 كتاب اقرا اونلاين    pdf   الصحاح تاج اللغة وصحاح العربية - الجوهري - ط دار العلم للملايين.pdf', 52079)],
 'ar113lang32': [('أحمد بن فارس-الصاحبي في فقه اللغة العربية ومسائلها.pdf', 4341)],
 'AAlexandrina-196406': [('196406 - كتاب فقه اللغة وسر العربية.pdf', 46231)],
 'hm2433': S('', 1, 5, [25720, 17906, 20320, 19854, 8125], 3),
 'ZUB1965AR': [('0 - ب - تاج العروس.pdf', 9609), ('2- أ - تاج العروس.pdf', 10093), ('2- ب - تاج العروس.pdf', 9614)] + [(f'{i}-  تاج العروس.pdf', k) for i, k in zip(range(4, 10), [11841, 10854, 10246, 14618, 9007, 8889])] + [('10- تاج العروس.pdf', 10087)] + [(f'{i}-  تاج العروس.pdf', k) for i, k in zip(range(11, 29), [9221, 9654, 8533, 8101, 9541, 10017, 10573, 10271, 11039, 9949, 9823, 11275, 10115, 10370, 10333, 8220, 8546, 8715])] + [('29- أ-  تاج العروس.pdf', 8986), ('29- ب-  تاج العروس.pdf', 9715)] + [(f'{i}-  تاج العروس.pdf', k) for i, k in zip(range(31, 41), [10346, 9964, 10319, 10013, 10045, 9685, 9621, 9184, 10240, 10934])],
 'khsesjny1': [('khsesjny1.pdf', 8040)],
 'ar102arab63': [('جرجي زيدان-تاريخ آداب اللغة العربية.pdf', 13098)],
 'Tarikh_Adab_Arab': S('Tarikh_Adab_Arab', 1, 3, [7559, 7511, 7625]),
 'literaryhistoryo00nichrich': [('literaryhistoryo00nichrich.pdf', 25151)],
 'grammarofornamen00joneuoft': [('grammarofornamen00joneuoft.pdf', 13708)],
 'gri_33125014992479': [('gri_33125014992479.pdf', 8830)], 'gri_33125014992461': [('gri_33125014992461.pdf', 14546)],
 'india.history.resource.77162': [('77162.pdf', 16368)], 'india.history.resource.77163': [('77163.pdf', 11421)],
 'MIFAO43': [('MIFAO 43 Berchem, Max Van - Matériaux pour un Corpus Inscriptionum Arabicarum Part 2 Syrie du Sud T.1 Jérusalem «Ville» (1922) LR.pdf', 101889)],
 'MIFAO44': [('MIFAO 44 Berchem, Max Van - Matériaux pour un Corpus Inscriptionum Arabicarum Part 2 Syrie du Sud T.2 Jérusalem Haram (1927) LR.pdf', 83200)],
 'la-musique-arabe': [("D'Erlanger 1930 La Musique Arabe Tome 1.pdf", 20060), ("D'Erlanger 1935 La Musique Arabe Tome 2.pdf", 13234), ("D'Erlanger 1938 La Musique Arabe Tome 3.pdf", 25488)],
 '20220131_20220131_0802': [('رسائل_إخوان_الصفاء_وخلان_الوفاء_الجزء_الأول.pdf', 6223)],
 'rauf-yekta-turk-musikisi-osmanlica': [('MUSİKİ İSTİLAHATI_Kazım_Uz osmanlıca.pdf', 2580)],
}

H = 'https://d1.islamhouse.com/data/ar/ih_books/'
IH = {
 'semail': [(H + 'single8/ar_shmeel_mohamadia.pdf', 8294)],
 'siyer': [(H + f'chain/sir_a3lam_elnobalaa/ar_{n}_sir_a3lam_elnobalaa.pdf', k) for n, k in [('01', 2458), ('01p', 9114)] + [(f'{i:02d}', k) for i, k in zip(range(2, 26), [10342, 8806, 10240, 7885, 6758, 7066, 7782, 8397, 10035, 8909, 9626, 8909, 8806, 8294, 9011, 10752, 10445, 10445, 9933, 7885, 9421, 9728, 10854, 12390])]] + [(H + f'chain/sir_a3lam_elnobalaa/ar_sir_a3lam_elnobalaa_{n}.pdf', k) for n, k in [('sira', 8294), ('sira_2', 7373), ('kholafa', 4301), ('mafkod', 14131)]],
 'hulefa': [(H + 'single8/ar_history_of_kholfaa.pdf', 13312)],
 'ifham': [(H + 'single_010/ar_ef7am_elyahood.pdf', 3379)],
 'hidaye': [(H + 'single4/ar-hidayat-alhayaraa.pdf', 10312)],
 'minhac': [(H + f'chain_01/Minhaj_Alsunnah/ar-0{i}-minhaj-alsunnah.pdf', k) for i, k in zip(range(1, 10), [11889, 11223, 7813, 9984, 9595, 9605, 11059, 11715, 7834])],
 'cehmiyye': [(H + 'single_02/ar-alrd-ala-aljhmiah-walznadkah.pdf', 2929)],
 'tayyibe': [(H + 'single5/ar_tibah_alnshr_fi_alkraat_alashr.pdf', 631)],
 'tabmufes': [(H + 'single9/ar_Tabaqat_Mofassreen.pdf', 4506)],
 'mugni': [(H + f'chain/el_mogni/ar_{i:02d}_mogni.pdf', k) for i, k in zip(range(0, 16), [1331, 8192, 11059, 9318, 8602, 8090, 11162, 10138, 10547, 10138, 10342, 10752, 10138, 12390, 11469, 18022])],
 'insaf': [(H + f'chain_01/ar_alensaf_almardway/ar_{i:02d}_alensaf.pdf', k) for i, k in zip(range(1, 13), [10547, 11469, 11571, 9216, 10342, 9626, 8806, 8602, 9011, 6656, 6451, 5632])],
 'ilam': [(H + f'single-03/ar-Aalam-alMuwaqieen-0{i}.pdf', k) for i, k in zip(range(1, 7), [9687, 7260, 8540, 8448, 6574, 3564])],
 'elfiye': [(H + 'single_010/ar-335285-alhakamy-alfeiat-a3eraqi.pdf', 11663), (H + 'single_010/ar-335285-alqasim-alfiah-aliraqi-hawaashee.pdf', 13691), (H + 'single_010/ar-335285-alqasim-al3eraqi-pp.pdf', 3123)],
 'risale': [(H + 'single2/ar_rsalh_shafi.pdf', 21197)],
 'der': [(H + f'chain_01/Dra_Altaearud/ar_{i:02d}_Dra_taearud_aleaql_walnaql.pdf', k) for i, k in zip(range(1, 12), [9011, 5837, 6451, 4096, 6656, 5530, 7270, 7885, 6451, 4915, 4608])],
 'mekayis': [(H + 'chain/Majm_mkaiis_allghah/ar_Majm_mkaiis_allghah.pdf', 59802)],
 'lisan': [(H + 'single_01/ar_lesan_Alarab.pdf', 221594)],
 'kamus': [(H + 'single_01/ar_Alkamous_Almhit.pdf', 52736)],
}

KUT = {}
def _k(s):
    for x in s.split():
        a, b = x.split('=')
        KUT['kut:' + a] = b
_k('''islamtarihi:7=Al-Tabqaat-ul-Kubra_Ibn-e-Saad islamtarihi:31=Maghazi_Waghidi islamtarihi:32=20191123_20191123_1212 islamtarihi:35=ih:semail
islamtarihi:36=Rawd_Al_Enf_Siheili islamtarihi:37=02_20200516_20200516_1826 islamtarihi:38=10_20210501 islamtarihi:41=Alesteeab_Ibn_Abdelbar
islamtarihi:42=AssadGhaba islamtarihi:43=EsaabaFiTamyizSahaba islamtarihi:44=ih:siyer islamtarihi:45=WafiyatAyanIbnKhalkan islamtarihi:46=wafi_wafiat
islamtarihi:47=20200629_20200629_1124 islamtarihi:48=jamhrh|jamhrh2 islamtarihi:49=jamharat-ansab-al3arab islamtarihi:50=ansab_smani
islamtarihi:51=tatikh_khalefa_pdfbook_ara islamtarihi:52=yaqubi islamtarihi:53=elhilalymohamad_gmail_20170915_0357 islamtarihi:54=Tajarob_Omam
islamtarihi:55=hm5525 islamtarihi:56=ih:hulefa islamtarihi:58=Tarikh_Baghdad islamtarihi:59=TarikhDimashq islamtarihi:61=Wefa_Alwefa_Semhudi
islamtarihi:62=mizkathar islamtarihi:63=Mu3jam_Buldan_Shanqiti islamtarihi:64=AhsanAlTakaseemFeyMarefatAlAkaleem islamtarihi:65=hm2866
islamtarihi:67=AlahkamSultaniya islamtarihi:69=kutadgu-bilig-fergana-nushasi islamtarihi:70=KAAAARAAAAAAJ
dinler:39=almoamltv_gmail_20140319_1502 dinler:40=Meroujzahab dinler:41=AlElamBemaqebAlIslam dinler:42=Mafatih-al--ulum-Al-Khwarizmi
dinler:43=alfihrist-alma3rifa dinler:46=AAlexandrina-139188 dinler:47=1_20210416_20210416_1840 dinler:49=tathbitnbwh dinler:51=radgasali3alanasara
dinler:52=ih:ifham dinler:55=ih:hidaye dinler:56=tohfatAribRadAhlSalib dinler:65=introductiontosc00ml dinler:66=primitiveculture01tylouoft
dinler:67=goldenboughstudy01fraz dinler:68=varietiesofrelig00jameuoft
mezhepler:34=osooluldeen mezhepler:38=Mafatih-al--ulum-Al-Khwarizmi mezhepler:39=ih:minhac mezhepler:40=Al-borhan_Fi_Marifat_Aqaidi_Ahlil_Adyan
mezhepler:42=ih:cehmiyye mezhepler:64=in.ernet.dli.2015.106844 mezhepler:73=alfihrist-alma3rifa
tefsir:16=hak-dini-kuran-dili-1-10-elmalili-hamdi-yazir-azim-dag. tefsir:22=1-1955 tefsir:24=BahrMuhit tefsir:26=hanafi_01_20150713
tefsir:28=Dur_Almanthur tefsir:32=NathmDurarBaghae tefsir:33=20190626_20190626_1610 tefsir:35=alentsar_baklany tefsir:36=ih:tayyibe
tefsir:37=alfirdwsiy2018_gmail_1461_201809 tefsir:38=hqs0_20200416 tefsir:40=MagazCoran tefsir:41=1111045 tefsir:42=01-8383
tefsir:44=tafseer_abdelrazzaq tefsir:45=00152451_201911 tefsir:46=taawilatquran tefsir:47=20200201_20200201_0800 tefsir:48=zadelmaseer
tefsir:49=tafssir-chokani tefsir:51=03ltaesh tefsir:52=roohub tefsir:53=20200114_20200114_1255 tefsir:54=HashiyatShibabBaydawi
tefsir:55=0609202319425106092023194251 tefsir:67=MN41643ucmf_1 tefsir:71=ih:tabmufes tefsir:72=books-23_ahlalhdeeth tefsir:75=03-56769_202304
tefsir:76=20200201_20200201_0800 tefsir:77=zadelmaseer tefsir:78=1111045 tefsir:80=tfseer_manar
tefsir-usul:2=20201217_20201217_0722 tefsir-usul:4=20200130_20200130_1034 tefsir-usul:5=zweoq tefsir-usul:9=nuruosmaniye-476
fikih:15=FatawaHindiya fikih:16=01_20200513_20200513 fikih:17=AlbarAlrayigh fikih:18=hanafi_20150702_1605 fikih:19=meraqialfelah
fikih:20=mizrakli-ilmihal fikih:21=AloumShafiee fikih:22=feqhmaliki05 fikih:28=smbhryn fikih:29=TabyinHaghayeq fikih:30=FathAlqadeer
fikih:31=al-inayah-sharh-al-hidaya fikih:32=bnaiash fikih:33=MujamaeAnhur fikih:34=hanafi_20150702_1605 fikih:35=HalabiKabir fikih:36=alikhtear
fikih:37=hanafi_11 fikih:39=shrh_seyar_kabeer_0p fikih:40=KAAAARAAAAAAJ fikih:42=20210205_20210205_2231 fikih:43=Fatawatatarkhania fikih:45=111-pdf
fikih:48=abdurrahmaantidaanii_gmail_20180307 fikih:49=mohalafsm fikih:50=MajmueSharhMuhathab fikih:51=al_tanbeeh fikih:55=20200726_20200726_0434
fikih:57=20200806_20200806_2341 fikih:58=1_20200421_20200421_2149 fikih:59=20200605_20200605_0117 fikih:85=20260228_20260228_0259
fikih:86=hanafi_03_20150714 fikih:87=fwrh1 fikih:88=Bakillani fikih:89=20200821_20200821_1022 fikih:90=SharhTanqihMahsul fikih:91=6_20210817_202108
fikih:92=QuawaeedAhkam fikih:95=20210210_20210210_0310 fikih:100=ih:mugni fikih:104=MukhtassarMuzani fikih:106=TuhfatulMuhtaj
fikih:107=NihayatAlmuhtaj fikih:108=mkhff fikih:109=ih:insaf fikih:110=KashafAlghina fikih:111=AlahkamSultaniya fikih:112=1092-pdf-.
fikih:114=nasai_yopmail_20180224_1108 fikih:115=ih:ilam fikih:116=DurarHukamSharhMajala
fikih-usul:2=20260228_20260228_0259 fikih-usul:3=hanafi_20150708_1341 fikih-usul:4=hanafi_03_20150714 fikih-usul:17=fwrh1
fikih-usul:19=QuawaeedAhkam fikih-usul:21=ihkamfoa
hadis:22=Almosanaf hadis:23=msnfshiba hadis:24=SunanDarimiMiraj hadis:25=mstasahih hadis:26=snnkb hadis:27=23_20200221 hadis:28=Zailai
hadis:29=maqhasana hadis:30=alhelawy05 hadis:31=Tuhfatul-Ahwadhi_Bi_Sharh_Jami-At-Tirmidhi hadis:36=AlilmaIlaMarifahUsulAlriwayah hadis:37=ih:elfiye
hadis:39=alfirdwsiy2018_gmail_2011 hadis:41=Tarikh_Kabir_Bukhari hadis:42=Al-Jarah_wal_Tadeel_Li_Ibn-e-Abi-Hatim_Al-Razi hadis:43=kdra3_202210
hadis:44=TEHBUTTEHB03IbnHaderElAsqaln hadis:45=Lisan_Mizan_Ibn_Hajar hadis:46=EsaabaFiTamyizSahaba hadis:47=ih:siyer hadis:48=elaldar
hadis:50=01631pdf325 hadis:51=maqhasana hadis:52=kkmi-01 hadis:53=jofarasoul hadis:55=Aljaameussageer hadis:57=10_20210509_20210509_1041
hadis:58=01172271 hadis:59=MirghatAlmafatih hadis:60=FayduAlghadir hadis:61=shmaathar hadis:63=NihayaFiGharibHadith hadis:69=02_20220418_20220418_0802
hadis:71=msnfshiba hadis:72=MusnadBazar hadis:73=MujamTabaraniKabir hadis:74=SahihIbnKhuzeima hadis:75=SahihIbnHibanTartibIbnBilban
hadis:76=mstasahih hadis:77=KanzAlumal hadis:78=TuhfatAlashrafMazi hadis:79=1-1932-34 hadis:82=maqhasana hadis:83=kkmi-01 hadis:84=NihayaFiGharibHadith
hadis-usul:0=ih:risale hadis-usul:1=ilalsaghir hadis-usul:5=AlilmaIlaMarifahUsulAlriwayah hadis-usul:9=ih:elfiye hadis-usul:13=Tarikh_Kabir_Bukhari
hadis-usul:14=Al-Jarah_wal_Tadeel_Li_Ibn-e-Abi-Hatim_Al-Razi hadis-usul:15=kdra3_202210 hadis-usul:19=EsaabaFiTamyizSahaba hadis-usul:20=elaldar
hadis-usul:23=20240101_20240101_1045
akaid:15=taawilatquran akaid:17=tamhid-nasafi akaid:18=nazmul-fawayed akaid:20=ahmedsamirgo4_gmail akaid:21=Umm.Al-barahin akaid:23=i3tiqad_lalkaei
akaid:27=20200516_20200516_1940 akaid:28=20200516_20200516_1849 akaid:29=isharatal-maram_min_ibarat_al-imam_abi_hanifa_an-numan
akaid:30=maturidi_alfiqhulakbar_sharhalqori_albashair akaid:32=ar116relig07 akaid:33=al-iinsaf_fi_ma_yajib_aitaqaduhu
akaid:34=nihayat_al-iqdam_fi_ilm_al-kalam akaid:35=20260801_20260801_0410 akaid:36=40_fi_osol_din akaid:37=AbkarElafkar akaid:38=TuhfatulMuriid
akaid:39=TawaliAnwar akaid:40=sharh-adudiyya akaid:41=20190710_20190710_2154 akaid:42=nazmul-fawayed akaid:44=fisalman akaid:45=Tabsir_Fi_Din
akaid:47=shrhalosolalkamsa akaid:49=20240624_20240624_2222 akaid:50=inf_00_hotmail akaid:52=hamlaenglish_gmail_20180318_2258 akaid:65=Umm.Al-barahin
akaid:68=TawaliAnwar akaid:71=maturidi_alfiqhulakbar_sharhalqori_albashair akaid:72=nazmul-fawayed akaid:73=tahafout_ghazali akaid:76=i3tiqad_lalkaei
akaid-usul:1=BahtKalam akaid-usul:3=mi3yar_al3ilm akaid-usul:4=AsasTaghdis akaid-usul:5=20201226_20201226_0805 akaid-usul:6=manahij_adila
akaid-usul:7=ih:der akaid-usul:9=hmmt00235 akaid-usul:10=20191117_20191117_0037 akaid-usul:11=maktabahtahmilkutub_yopmail_20151216_0313
akaid-usul:14=20200502_20200502_1546
belagat:0=MagazCoran belagat:1=1-1955 belagat:3=TaweelMushkel belagat:5=ar105crit54 belagat:6=alfirdwsiy2018_gmail_1528_201809
belagat:10=20220815_20220815_1420 belagat:15=AsasBalagha belagat:16=Nihayet_AlEajaz belagat:18=AlMathalAlSaer belagat:19=2697pdf_202001
belagat:21=hm2689 belagat:24=altrazlasraralblagah belagat:28=faydalfatah belagat:30=ali95_20161001_1236 belagat:31=ar114rhet24 belagat:32=ar102arab181
belagat:33=ar120vieux115_202212 belagat:34=alfirdwsiy2018_gmail_2603 belagat:36=hmmt00349 belagat:37=1_20200424_20200424_1518
belagat:38=kutub-pdf.net_202102 belagat:39=01mwshabbu belagat:40=ar102arab54 belagat:41=20240829_20240829_1437 belagat:42=1531pdf_201912
belagat:45=lis01685 belagat:63=20221201_20221201_1924 belagat:74=fra_20210729 belagat:75=TahthibLugha belagat:76=1535pdf_201912 belagat:77=ih:mekayis
belagat:78=ar113lang32 belagat:79=AAlexandrina-196406 belagat:80=hm2433 belagat:82=ih:lisan belagat:83=ih:kamus belagat:84=ZUB1965AR
belagat:86=khsesjny1 belagat:92=ar102arab63 belagat:93=Tarikh_Adab_Arab belagat:104=literaryhistoryo00nichrich
sanatlar:18=grammarofornamen00joneuoft sanatlar:19=gri_33125014992479|gri_33125014992461 sanatlar:20=india.history.resource.77162|india.history.resource.77163
sanatlar:21=MIFAO43|MIFAO44 sanatlar:22=la-musique-arabe sanatlar:23=20220131_20220131_0802''')

# Kütüphane kaydına eklenen kısa açıklamalar (hangi kısım/baskı)
KNOT = {
 'kut:sanatlar:20': 'I ve III. ciltler.', 'kut:sanatlar:21': 'Kudüs: şehir (1922) ve Harem-i Şerîf (1927) ciltleri.',
 'kut:sanatlar:22': 'I-II: Fârâbî, el-Mûsîka’l-kebîr; III: Safiyyüddin el-Urmevî.', 'kut:sanatlar:23': 'Birinci cüz (mûsiki risalesi bu cüzdedir).',
 'kut:sanatlar:24': 'Osmanlıca baskı.', 'kut:tefsir:55': 'el-Keşşâf ile birlikte basılmış (İntisâf hâmişte).',
 'kut:hadis:57': 'Hâmişinde Nevevî’nin Müslim şerhi.', 'kut:akaid-usul:9': 'Semerkandî’nin şerhi içinde.',
 'kut:fikih:18': 'Tenvîrü’l-ebsâr metniyle birlikte.', 'kut:fikih:34': 'ed-Dürrü’l-muhtâr şerhi içinde.',
 'kut:fikih:22': 'Dört cilt.', 'kut:fikih:108': 'Metin.', 'kut:tefsir:72': 'Birinci cilt.',
 'kut:hadis:50': 'Birinci cilt.', 'kut:dinler:66': 'Birinci cilt.', 'kut:dinler:67': 'Birinci cilt (1894 baskısı).',
 'kut:islamtarihi:69': 'Fergana nüshasının tıpkıbasımı.', 'kut:hadis:79': 'Halep 1932-34 baskısı.',
}

# Dosya adından çıkarılamayan cilt adları (kaynak kimliğine göre)
ETIKET = {
 'ih:siyer': ['1. cilt', '1. cilt (devamı)'] + [f'{i}. cilt' for i in range(2, 26)] + ['Sîret (1)', 'Sîret (2)', 'Hulefâ-i Râşidîn', 'Kayıp kısım'],
 'Maghazi_Waghidi': ['Metin', 'Fihrist'],
 'hm5525': ['Mukaddime 1', 'Mukaddime 2'] + [f'{i}. cilt' for i in range(3, 15)],
 'ih:elfiye': ['Nüsha 1', 'Nüsha 2 (hâşiyeli)', 'Nüsha 3'],
 '20200726_20200726_0434': ['Muhakkik mukaddimesi', 'Metin'],
}

# Ahlâk ve tasavvuf kitapları (Ahlâk Dirâsesi'ndeki "Meşhur kitaplar" rafı: kitap-rafi.js). Yalnız tahkiksiz/eski baskılar; iç kapakları açılıp bakıldı.
# Büyük taramalarda archive.org'un küçültülmüş "_text.pdf" dosyası kullanılır (aynı sayfalar, telefonda çabuk açılır).
IA.update({
 'AAlexandrina-027943': [('027943 - كتاب ادب الدنيا والدين_text.pdf', 7966)],
 'ihya-ghazali': S('iud-dm-', 1, 4, [24083, 31189, 31291, 35674], 3),
 'AAlexandrina-110536': [('110536_الجزء_الاول_الثانى_من_كتاب_قوت_القلوب_فى_معاملة_المح_ام_الت_text.pdf', 26824)],
 'AAlexandrina-223996': [('223996_الرسالة_القشيرية_في_علم_التصوف_text.pdf', 8509)],
 'AAlexandrina-139916': [('139916 - كتاب عوارف المعارف_text.pdf', 11359)],
 '20221212_20221212_0333': [('متن الحکم العطائیة.pdf', 261)],
})
_k('ahlak:0=AAlexandrina-027943 ahlak:1=ihya-ghazali ahlak:2=AAlexandrina-110536 ahlak:3=AAlexandrina-223996 ahlak:4=AAlexandrina-139916 ahlak:5=20221212_20221212_0333')
KNOT.update({
 'kut:ahlak:0': 'Kahire, el-Matbaatü’l-Emîriyye, 1344/1925.', 'kut:ahlak:1': 'Altında Irâkî’nin hadis tahrîci (el-Muğnî) vardır.',
 'kut:ahlak:2': 'el-Matbaatü’l-Meymeniyye, 1310/1893; iki cüz bir arada.', 'kut:ahlak:3': 'Mısır, el-Matbaatü’s-Seniyye el-Hidîviyye, 1867.',
 'kut:ahlak:4': 'Kahire, 1358/1939.', 'kut:ahlak:5': 'Harekeli metin (şerhsiz).',
})
