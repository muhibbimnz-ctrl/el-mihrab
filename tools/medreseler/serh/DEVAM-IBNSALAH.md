# DEVAM: Mukaddimetü İbni's-Salâh (anahtar `ibnsalah`, raf `hadis`, dal `claude/sira-ibnsalah`)

Asıl adı Ma‘rifetü envâ‘i ilmi'l-hadîs; Ebû Amr İbnü's-Salâh eş-Şehrezûrî, ö. 643/1245. Kitap yarımken yayınlanmaz; bitince onay sormadan `main`e yayınlanır.

## Durum
- Yazılan ünite: 1–184 / 184. Kitap tamam.
- İki okuma, mukaddime, PDF (iki cilt, 1684 sayfa) ve kayıt tamam; sw v1257 ile yayınlandı.
- Hocaya sorulacaklar: `kaynak/ibnsalah-notlar.txt` sonunda.
- Yayında aynı kayıt dala ve main’e birlikte gönderilmez: Cloudflare yalnız dalın önizlemesini yapabilir, main ayrı kayıtla gönderilir.

## Yeni oturumda
1. `export KAY=…/kay; mkdir -p $KAY; python3 tools/medreseler/kaynak/ibnsalah-ara.py indir` (OpenITI, harekesiz, sayfalı). shamela.ws erişimi varsa `ibnsalah-samila.py` harekeli Itr'ı ve Irâkī ile Bintü'ş-Şâtı' baskılarını indirir; kurulmuş harekeli metin `kaynak/ibnsalah.txt`tedir, yeniden indirmek şart değildir.
2. Ünite metni ve her kaynakta geçtiği sayfalar: `ibnsalah-yer.py 16 17`. Sayfaları okumak: `ibnsalah-sayfa.py "nuk 1/449-460" "ira 58-62"`. Arama: `ibnsalah-ara.py "ira|ibare|3|100|500"`. Çıktı bir komutta 28 bin baytı geçmesin.
3. Ünite `kaynak/ibnsalah-unite/NNN.txt`; biçim `ibnsalah-kur.py` başında, örnek 013. Dipnot aynı `bs:` içinde `[[ira 48]]` diye tekrar edilir, yeni `bs:`te tam yazılır. `p:` parçası olmayan `bs:` açılmaz.
4. Denetim: `ibnsalah-coz.py 16` (dipnotun sayfasını bulur ve doğrular), `ibnsalah-kur.py`, `ibnsalah-serh.py --fark`. Bulunmayan 0, hata 0 olmalı; tek `fark: 1` yazılmamış kalan metindir.
5. Metin düzeltmesi `ibnsalah-duzelt.txt`ye yazılır, `ibnsalah-metin.py` ile kurulur; nüsha farkı `ibnsalah-fark.py`, notlar `ibnsalah-notlar.txt`.
6. `ibnsalah-unite/00.txt` kitabın mukaddimesidir.

## Kaynak anahtarları
itr (Itr), fah (Fahl–Hemîm), bin (Bintü'ş-Şâtı' ve altında Bulkīnî'nin Mehâsin'i), jk (OpenITI JK000537), ira (Irâkī), nuk (İbn Hacer), zer (Zerkeşî), ebn (Ebnâsî), mah (Bulkīnî'nin eklediği nev‘ler), tak (Takrîb), ted (Tedrîb), feth (Fethu'l-mugīs), nuz (Nüzhe).

## Plan (65 nev‘, 184 ünite)
Başlangıç ibareleri `kaynak/ibnsalah-plan.txt` içindedir.

**Mukaddime**
1. Müellifin mukaddimesi
2. Altmış beş nev‘in fihristi

**1. nev‘**
3. Sahih hadis: tarifi ve kayıtları
4. Sahihin dereceleri ve en sahih isnad
5. Sonraki asırlarda bir hadise sahih demek
6. Sahihte ilk eser: Buhârî ile Müslim
7. Sahîhayn’da bulunmayan sahih hadisler
8. Müstahreçler ve faydaları
9. Sahîhayn’daki muallak hadisler
10. Sahihin yedi kısmı ve kesinlik bildirmesi
11. Hadisi kitaptan almanın şartı

**2. nev‘**
12. Hasen hadis: tarifi ve iki kısmı
13. Hasenin rütbesi ve zayıfın kuvvetlenmesi
14. Hasenin sahihe yükselmesi ve hasenin kaynakları
15. Mesâbîh’in taksimi ve müsnedlerin yeri
16. “İsnadı sahih” ve “hasen sahih” sözleri

**3. nev‘**
17. Zayıf hadis ve kısımları

**4. nev‘**
18. Müsned

**5. nev‘**
19. Muttasıl

**6. nev‘**
20. Merfû

**7. nev‘**
21. Mevkuf

**8. nev‘**
22. Maktû‘ ve “şöyle yapardık” sözü
23. “Bize emredildi” sözü, sahâbî tefsiri ve merfûa kinaye lafızlar

**9. nev‘**
24. Mürsel: tarifi ve ihtilaflı şekilleri
25. Mürselin hükmü

**10. nev‘**
26. Münkatı‘

**11. nev‘**
27. Mu‘dal
28. Mu‘an‘an isnad
29. “Enne fülânen” (mü’ennen) isnad
30. Görüşme bilinince hangi lafızla olursa olsun ittisal
31. Ta‘lîk
32. Vasl ile irsâlin, ref‘ ile vakfın çatışması

**12. nev‘**
33. Tedlîs: tarifi ve iki kısmı
34. Tedlîsin hükmü

**13. nev‘**
35. Şâz: tarifleri
36. Şâz hakkında tafsil ve sonuç

**14. nev‘**
37. Münker

**15. nev‘**
38. İ‘tibar, mütâbaat ve şâhid

**16. nev‘**
39. Güvenilir râvilerin ziyadeleri

**17. nev‘**
40. Ferd hadisler

**18. nev‘**
41. Muallel: tarifi ve illetin bilinmesi
42. İlletin yeri ve misalleri

**19. nev‘**
43. Muztarib

**20. nev‘**
44. Müdrec: metne yapılan idrâc
45. Müdrec: isnaddaki idrâc

**21. nev‘**
46. Mevzû

**22. nev‘**
47. Maklûb ve isnadın zayıflığından söz etme

**23. nev‘**
48. Râvide aranan şartlar; adaletin ve zabtın bilinmesi
49. Cerh ve ta‘dilin sebebini söylemek
50. Bir kişinin cerh ve ta‘dili; çatışmaları
51. Müphem ta‘dil ve rivayetin ta‘dil sayılması
52. Meçhul râvi
53. Bid‘atçının rivayeti
54. Yalandan tövbe edenin rivayeti
55. Rivayetini inkâr eden veya unutan şeyh
56. Hadis için ücret alan ve gevşek davranan râviler
57. Son asırlarda şartların gevşetilmesi
58. Ta‘dil lafızları
59. Cerh lafızları

**24. nev‘**
60. Hadis işitme ehliyeti ve yaşı
61. Küçüğün işitmesinin en erken vakti
62. Semâ: şeyhin ağzından işitmek
63. “Haddesenâ”, “ahberenâ” ve “kāle lenâ”nın yeri
64. Kıraat (arz) ve derecesi
65. Kıraatle alınanın ifadesi
66. Aslın başkasının elinde olması ve şeyhin susması
67. Çoğul ve tekil siga; lafza bağlı kalmak
68. İstinsah ederken veya konuşurken işitmek
69. Müstemlîden işitmek
70. Perde arkasından işitmek ve şeyhin rivayetten dönmesi
71. İcâzet: belli kişiye belli kitap
72. İcâzetin ikinci ve üçüncü nev‘i
73. İcâzetin dördüncü nev‘i: meçhul ve şarta bağlı icâzet
74. İcâzetin beşinci nev‘i: mevcut olmayana ve küçüğe icâzet
75. İcâzetin altıncı ve yedinci nev‘i
76. İcâzet lafzı ve edepleri
77. Münâvele: icâzetle birlikte olan
78. Münâvelenin öbür şekilleri
79. İcâzet ve münâveleyle alınanın ifadesi
80. İcâzette ayrılan ıstılahlar
81. Mükâtebe
82. İ‘lâm ve vasiyet
83. Vicâde
84. Vicâdeyle amel

**25. nev‘**
85. Hadis yazmanın hükmü
86. Harekeleme ve zabt
87. Mühmel harflerin işaretleri ve rumuz
88. Hadislerin arasını ayırma, isimleri bölmeme
89. Salât ve selâmı yazma
90. Mukabele
91. Mukabele edilmemiş kitaptan rivayet
92. Lahak: eksik kelimenin kenara yazılması
93. Hâşiye, tashih ve tazbîb
94. Fazlalığın silinmesi: darb, hakk ve mahv
95. Farklı rivayetlerin yazılması
96. “Haddesenâ” ile “ahberenâ”nın kısaltılması ve “ح” harfi
97. Semâ kaydı
98. Semâ kaydı bulunan kitabı ödünç vermek

**26. nev‘**
99. Rivayette aşırılık ve gevşeklik
100. Âmânın rivayeti ve başka nüshadan rivayet
101. Hâfıza ile kitabın ayrılması
102. Mâna ile rivayet
103. Hadisin ihtisarı ve bölünmesi
104. Lahn ve tashiften sakınma
105. Hatalı rivayetin düzeltilmesi
106. Eksiğin tamamlanması
107. İki şeyhin rivayetini birleştirmek
108. Şeyhin nesebine ekleme yapmak
109. “Kāle”nin düşürülmesi ve nüshaların rivayeti
110. Metnin isnaddan öne alınması; “misluhu” ile “nahvuhu”
111. Hadisin bir kısmı okunup “ve zekera’l-hadîs” denmesi
112. “Nebî” yerine “Resûl” demek; müzâkerede işitilen
113. İki râvinin birlikte zikri; parçalı semâ

**27. nev‘**
114. Muhaddisin edepleri: niyet ve yaş
115. Muhaddisin edepleri: hadis meclisi
116. İmlâ meclisi

**28. nev‘**
117. Talebenin edepleri: ihlâs, gayret ve yolculuk
118. Talebenin edepleri: amel, şeyhe hürmet, ilmi gizlememe
119. Hadis yazma ve seçme
120. Okunacak kitaplar ve hıfz
121. Tahric ve tasnif

**29. nev‘**
122. Âlî isnad ve birinci, ikinci kısmı
123. Muvâfakat, bedel, müsâvât ve musâfaha
124. Vefat ve semâ önceliğiyle gelen ulüv
125. Nüzûl

**30. nev‘**
126. Meşhur hadis

**31. nev‘**
127. Garîb ve azîz hadis

**32. nev‘**
128. Garîbü’l-hadîs

**33. nev‘**
129. Müselsel

**34. nev‘**
130. Nâsih ve mensuh

**35. nev‘**
131. Musahhaf: isnadda ve metinde tashif
132. Tashifin kısımları

**36. nev‘**
133. Muhtelifü’l-hadîs

**37. nev‘**
134. Muttasıl isnada yapılan ziyade

**38. nev‘**
135. İrsâli gizli olan mürseller

**39. nev‘**
136. Sahâbînin tarifi
137. Sahâbenin adaleti ve çok rivayet edenler
138. Sahâbenin fakihleri, sayısı ve tabakaları
139. Sahâbenin en faziletlisi
140. İlk Müslümanlar ve son vefat eden sahâbîler

**40. nev‘**
141. Tâbiîn: tarifi ve tabakaları
142. Tâbiînin büyükleri

**41. nev‘**
143. Büyüklerin küçüklerden rivayeti

**42. nev‘**
144. Müdebbec ve akranın rivayeti

**43. nev‘**
145. Kardeş râviler

**44. nev‘**
146. Babaların oğullarından rivayeti

**45. nev‘**
147. Oğulların babalarından rivayeti

**46. nev‘**
148. Sâbık ve lâhık

**47. nev‘**
149. Kendisinden tek kişi rivayet edenler: sahâbe
150. Kendisinden tek kişi rivayet edenler: tâbiîn ve sonrası

**48. nev‘**
151. Çeşitli isim ve sıfatlarla anılan râviler

**49. nev‘**
152. Tek olan isimler
153. Tek olan künyeler ve lakaplar

**50. nev‘**
154. İsimler ve künyeler: künyesi adı olanlar
155. Künyeyle lakaplananlar ve künyesi ihtilaflı olanlar
156. Adı ihtilaflı olanlar ve öbür kısımlar

**51. nev‘**
157. İsmiyle bilinenlerin künyeleri

**52. nev‘**
158. Muhaddislerin lakapları: ilk kısım
159. Muhaddislerin lakapları: ikinci kısım

**53. nev‘**
160. Mü’telif ve muhtelif: Selâm, Sellâm ve benzerleri
161. Mü’telif ve muhtelif: genel zabt
162. Sahîhayn ve Muvatta’daki isimler: Beşşâr’dan Hırâş’a
163. Sahîhayn ve Muvatta’daki isimler: Husayn’dan Süleym’e
164. Sahîhayn ve Muvatta’daki isimler: Süreyc’den Vâkıd’a
165. Sahîhayn ve Muvatta’daki nisbeler

**54. nev‘**
166. Müttefik ve müfterik: isim ve baba adı
167. Müttefik ve müfterik: künye, nisbe ve baba adı
168. Müttefik ve müfterik: yalnız ad veya nisbe

**55. nev‘**
169. İki nev‘den kurulan nev‘ (müteşâbih)

**56. nev‘**
170. Baba ve oğul adı yer değiştirerek benzeşenler

**57. nev‘**
171. Babasından başkasına nisbet edilenler

**58. nev‘**
172. Zâhirinin aksine olan nisbeler

**59. nev‘**
173. Mübhemler

**60. nev‘**
174. Râvilerin tarihleri: faydası
175. Resûlullah’ın ve sahâbenin vefat tarihleri
176. Mezhep imamlarının ve hadis imamlarının tarihleri

**61. nev‘**
177. Güvenilir ve zayıf râviler

**62. nev‘**
178. Ömrünün sonunda karıştıranlar: ilk kısım
179. Ömrünün sonunda karıştıranlar: ikinci kısım

**63. nev‘**
180. Râvilerin tabakaları

**64. nev‘**
181. Mevâlî
182. Zührî ile Abdülmelik’in konuşması

**65. nev‘**
183. Râvilerin vatanları ve beldeleri
184. Hâtime: müellifin üç isnadı
