# DEVAM: Cem‘u'l-cevâmi‘ (anahtar `cem`, raf `usul`, dal `claude/sira-cem`)

Sübkî metni + Mahallî şerhi, iki renk, tam tercüme. Kitap 311 ünitedir; plan en alttadır.

## Durum
DURUM: ünite 1–311 yazıldı ve derlendi (hata 0, fark 0). Birinci okuma bitti (1–311). İkinci okuma bitti (1–311). Mukaddime yazıldı.
PDF'in 2985 sayfasına (1613 + 1372) ve 311 ünitenin telefon görüntüsüne bakıldı. `cem-kur.sh` boş klasörde denendi, aynı metni üretti. Kayıt yapıldı ve kitap 27 Aralık 2026'da yayınlandı (sw v1205, medreseler-veri v73, medreseler v59). Kitap tamamdır; sonraki değişiklik yalnız düzeltmedir.
PDF yenilemek için: `for i in 1 2; do python3 -W ignore tools/medreseler/cem-pdf.py cem "Cem‘u’l-cevâmi‘" "جمع الجوامع" "Tâceddîn es-Sübkî · Celâleddîn el-Mahallî" $i; done` (CHROME gerekir; ciltlerin üniteleri `kaynak/ciltler.txt` içindedir).

## Yeni oturumda
1. `bash tools/medreseler/kaynak/cem-kur.sh` (kaynakları /home/claude/kay'a indirir, yardımcıları /home/claude'a koyar).
2. `bash /home/claude/oku.sh 9 12` → /home/claude/y/1.txt… : her ünitenin harekeli metni, nüsha farkları, Ensârî, Gays, Teşnîf, Dürer, Attâr parçaları. Başından sonuna okunur.
3. Tam sayfa: `bash /home/claude/s.sh "att 1/82-84"`; arama: `bash /home/claude/s.sh "kes|harekesiz ibare|3|100|500"`. Hanefî görüşü yalnız tkr, tys, kes, tlv, cas sayfasından yazılır.
4. Metin hataları `kaynak/cem-duzelt.txt`'ye: `12| eski => yeni # sebep` (eski harekesiz yazılabilir, ünitede bir yerde geçmeli). Mânâyı değiştiren fark `cem-notlar.txt`'ye ve derse (`dk:`).
5. Ünite `kaynak/cem-unite/NN.txt`'ye yazılır; `=== N` ile ayrılmış birkaç ünite `python3 /home/claude/yaz.py` ile, küçük değişiklik `python3 /home/claude/d.py` ile (satır: `N@@eski@@yeni`).
6. `bash /home/claude/der.sh` → hata 0 olmalı. Sonra kayıt: `[CF-Pages-Skip] cem: …`, `git push -u origin claude/sira-cem`.

## Biçim
`##` Arapça | Türkçe · `g:` giriş · `m: > son kelimeler` + `t:` Sübkî'nin ibaresi (ünite başında) · `bs:` öbek başlığı · `p: > son kelimeler` (60 kelimeyi geçmez) · `t:` tercüme, Sübkî'nin karşılığı `{ }` içinde; öbekte ikinci parça `t: ¶` · `k:` izah, `kd:` ihtilaf/kaide, `dk:` nüsha notu (dipnotlu) · `mh:` el-Mihrâb izahı (dipnotsuz) · `or:` âyet · `hd:` hadis · `tb:` tablo · sonda `oz:` 3–6, `al: soru | cevap` ≥3, `s:` ≥4.
Dipnot: `[[ans 1/13|ne alındı|sayfadaki Arapça ibare]]`, aynı öbekte tekrarı `[[ans 1/13]]`; el-Gays tek ciltli: `[[gay 25|…|…]]`.

## Kaynaklar
att, ans, tes, gay, dur, asl (şerh ve hâşiyeler); ref, bah (Şâfiî usûlü); tkr, tys, kes, tlv, cas (Hanefî usûlü). Bennânî yalnız OCR metni olarak bulundu, sayfa numarası yok; dipnotta kullanılmaz. Ensârî dijitalinde Attâr 2/84–2/331 karşılığı eksiktir.

## Plan

**MUKADDİMELER**

1. Şerhin girişi ve hamd
2. Salât ve kitabın adı
3. Kitabın kaynakları ve tertibi
4. Usûl-i fıkhın tarifi
5. Usûlcü kimdir?
6. Fıkhın tarifi
7. Hükmün tarifi
8. Hüküm Allah’ındır; güzellik ve çirkinlik
9. Nimet verene şükür ve şeriattan önce hüküm
10. Gafilin, mecbur kalanın ve zorlananın teklifi
11. Emrin var olmayana taalluku; hükmün kısımları
12. Vaz‘î hüküm; farz ile vâcip
13. Mendup ve adları; başlayınca tamamlamak gerekir mi?
14. Sebep, şart ve mâni
15. Sıhhat ve iczâ
16. Butlân ve fesad
17. Edâ ve vakit
18. Kazâ
19. İade
20. Ruhsat ve azîmet
21. Delil
22. Delilden sonra gelen bilgi; had
23. Ezelde kelâm ve nazar
24. Tasavvur ve tasdikin kısımları
25. İlmin tarifi
26. Cehalet ve sehiv
27. Hasen, kabih ve terki câiz olanın vâcip olmayışı
28. Mendup ve mubah emredilmiş midir?
29. Muhayyer vâcip
30. Muhayyer haram; farz-ı kifâye
31. Farz-ı kifâye kimin üzerinedir?
32. Geniş vakitli vâcip
33. Tehir edenin hükmü
34. Vâcibin kendisiyle tamamlandığı şey
35. Mutlak emir mekruhu içine almaz
36. İki yönü olan fiil: gasbedilmiş yerde namaz
37. Yaralının üstüne düşen; muhâl ile teklif
38. Muhâl ile teklifin vukuu
39. Kâfirlerin fer‘î hükümlerle mükellef oluşu
40. Teklif yalnız fiille olur
41. Şartın bulunmayacağı bilinirken teklif
42. Hükmün iki şeye taalluku

**BİRİNCİ KİTAP: KİTAP VE SÖZÜN BAHİSLERİ**

43. Kur’an’ın tarifi
44. Besmele; âhâd nakil ve yedi kıraat
45. Şâz kıraat
46. Mânasız söz; mücmelin beyansız kalması
47. Mantûk: nas, zâhir ve delâlet
48. İktizâ ve işaret
49. Mefhûm-i muvâfaka
50. Mefhûm-i muhâlefet ve şartları
51. Mefhûm-i sıfat
52. Öbür mefhumlar
53. Mefhumların hüccet oluşu
54. Mefhumların sırası; ma‘mûlü öne almak
55. «إِنَّمَا» hasr bildirir mi?
56. Dil lafızları ve delâleti
57. Lafız ile mâna; vaz‘ın konusu
58. Muhkem ve müteşâbih
59. Dillerin kaynağı
60. Dilde kıyas
61. Lafız ile mânanın nisbetleri
62. Alem, alem-i cins ve ism-i cins
63. İştikak
64. Vasıf bulunmadan isim türetmek
65. Müştakın hakikat oluşu
66. Müterâdif
67. Müşterek lafzın varlığı
68. Müşterekin iki mânada kullanılması
69. Hakikat ile mecazı birleştirmek
70. Hakikat ve kısımları
71. Mecazın tarifi
72. Mecazın varlığı ve sebepleri
73. Mecaz, nakil, iştirak ve tahsis
74. Mecazın alâkaları
75. İsnadda, fiilde ve harfte mecaz
76. Mecazın alâmetleri
77. Muarreb kelime
78. Lafzın yorulduğu örf
79. Râcih mecaz ile mercuh hakikat
80. Kinaye ve ta‘riz
81. Harfler (1): «إِذَنْ», «إِنْ», «أَوْ», «أَيْ»
82. Harfler (2): «أَيُّ» ve «إِذْ»
83. Harfler (3): «إِذَا»
84. Harfler (4): «بِ», «بَلْ», «بَيْدَ»
85. Harfler (5): «ثُمَّ», «حَتَّى», «رُبَّ»
86. Harfler (6): «عَلَى» ve «فَ»
87. Harfler (7): «فِي», «كَيْ», «كُلّ»
88. Harfler (8): «لِ» ve «لَوْلَا»
89. Harfler (9): «لَوْ»
90. Harfler (10): «لَوْ»in öbür mânaları
91. Harfler (11): «لَنْ» ve «مَا»
92. Harfler (12): «مِنْ» ve «مَنْ»
93. Harfler (13): «هَلْ» ve «وَ»
94. Emir lafzı
95. Emrin tarifi
96. Emrin sîgası ve mânaları
97. «اِفْعَلْ» sîgasının hakikati
98. Yasaktan sonra gelen emir
99. Emir tekrar bildirir mi?
100. Emir fevr bildirir mi?
101. Emir kazâyı gerektirir mi?
102. Bir şeyi emretmek zıddını nehyetmek midir?
103. İki emrin art arda gelmesi
104. Nehiy ve sîgasının mânaları
105. Nehyin fesadı gerektirmesi
106. Dıştan gelen sebeple nehiy
107. Âmmın tarifi
108. Umûmun mahalli ve âmmın delâleti
109. Şahısların umûmu; umûm sîgaları
110. Mârife çoğul ve tekil
111. Olumsuz sözde nekre; örf ve akılla umûm
112. Umûmun ölçüsü; çoğulun en azı
113. Övme sözü, eşitliğin nefyi, fiilin nefyi
114. Umûmu olmayanlar
115. Hitabın Hz. Peygamber’e ve ümmete şümûlü
116. Kadınlara, tek kişiye ve Ehl-i kitaba hitap
117. Tahsis ve sınırı
118. Tahsis edilmiş âmm ile kendisiyle hâs kastedilen âmm
119. Tahsisten sonra âmmın hücceti
120. Tahsis edeni araştırmak; istisna
121. İstisnanın bitişik olması
122. Munkatı‘ istisna ve istisnanın takdiri
123. Tamamını kaplayan istisna; nefiyden istisna
124. Birden çok istisna ve atıflı cümlelerden sonra istisna
125. Müfredlerden sonra istisna; şart
126. Sıfat, gaye ve bedel ile tahsis
127. Ayrı delille tahsis: his, akıl, Kitap
128. Haber-i vâhid ve kıyas ile tahsis
129. Mefhum, fiil ve takrirle tahsis
130. Tahsis etmeyenler (1)
131. Tahsis etmeyenler (2): âdet ve hikâye
132. Soruya cevap ve özel sebep
133. Sebebin sureti
134. Âmm ile hâssın çatışması
135. Mutlakın tarifi
136. Mutlakı mukayyede hamletmek
137. Zâhir ve müevvel
138. Uzak te’viller (1)
139. Uzak te’viller (2)
140. Uzak te’viller (3); mücmel
141. Mücmel sayılmayanlar
142. Mücmelin misalleri
143. Mücmelin vukuu ve şer‘î mâna
144. Beyan
145. Beyanı geciktirmek
146. Tebliği ve tahsis edeni geciktirmek
147. Neshin tarifi
148. Tilâvetin ve hükmün neshi; yapmadan önce nesih
149. Kur’an ile sünnetin birbirini neshi
150. Kıyas ile nesih
151. Mefhumun neshi
152. Ebedîlik kaydı ve haberin neshi
153. Bedelli ve bedelsiz nesih; neshin vukuu
154. Aslın neshi ve neshin ulaşması
155. Nas üzerine ziyade
156. Nâsihi bilmenin yolları

**İKİNCİ KİTAP: SÜNNET**

157. Sünnet ve peygamberlerin ismeti
158. Hz. Peygamber’in fiilleri
159. Söz ile fiilin çatışması
160. Mürekkep söz ve kelâm
161. Taleb, inşâ ve haber
162. Doğru ile yalan arasında vasıta
163. Haberin medlûlü
164. Yalanlığı kesin haber
165. Doğruluğu kesin haber ve mütevâtir
166. Mütevâtirin bildirdiği bilgi
167. Haberin doğruluğunu göstermeyenler
168. Âlimlerin ihtilafı ve susulan haber
169. Haber-i vâhid
170. Haber-i vâhidle amel
171. Haber-i vâhidin terk edildiği söylenen yerler
172. Aslın fer‘i yalanlaması
173. Adl râvinin ziyadesi
174. Haberin bir kısmını hazfetmek; râvinin te’vili
175. Rivayeti kabul edilenler
176. Adâlet ve meçhul râvi
177. Büyük günah
178. Büyük günahlar (1)
179. Büyük günahlar (2)
180. Büyük günahlar (3)
181. Rivayet ile şahitlik
182. Cerh ve ta‘dîl
183. Ta‘dîl sayılan ve cerh sayılmayanlar
184. Sahâbî
185. Sahâbenin adâleti; mürsel
186. Mürselin desteklenmesi
187. Hadisi mâna ile nakletmek
188. Sahâbînin rivayet sözleri
189. Rivayet yolları

**ÜÇÜNCÜ KİTAP: İCMÂ**

190. İcmâın tarifi ve ehli
191. Herkesin ittifakı; sahâbe devri
192. Medine ehlinin ve başkalarının icmâı
193. Asrın sona ermesi
194. İhtilaftan sonra ittifak
195. En az söylenen; sükûtî icmâ
196. Sükûtî icmâın hükmü
197. İcmâın konusu ve dayanağı
198. İcmâın hücceti ve icmâa aykırılık
199. Yeni delil; ümmetin irtidadı
200. İcmâı inkâr edenin hükmü

**DÖRDÜNCÜ KİTAP: KIYAS**

201. Kıyasın tarifi ve hücceti
202. Kıyası bazı yerlerde kabul etmeyenler
203. Kıyasın yürümediği yerler
204. Kıyasın rükünleri: asıl
205. Aslın hükmünün şartları (1)
206. Aslın hükmünün şartları (2)
207. Aslın hükmünde ittifak
208. Fer‘ ve illetin onda bulunması
209. Fer‘in şartları (1)
210. Fer‘in şartları (2)
211. İlletin tarifi
212. İllet olan vasıflar
213. İlletin hikmeti içine alması
214. Hikmeti bilinmeyen illet; kāsır illet
215. İsimle ve birden çok illetle ta‘lîl
216. Bir illetle iki hüküm
217. İlletin asla dönmesi
218. İlletin öbür şartları
219. Muârızın bulunmaması
220. Muârazayı savmak
221. Vasfın üstünlüğü; mâniin illet oluşu
222. İlletin yolları: icmâ ve nas
223. Îmâ
224. Îmânın öbür çeşitleri
225. Sebr ve taksim
226. Sebrde itiraz ve iptal yolları
227. Münâsebet
228. Maksadın gerçekleşmesi
229. Zarûrî, hâcî, tahsînî
230. Müessir, mülâyim, mürsel
231. Zarûrî küllî maslahat; münâsebetin bozulması
232. Şebeh
233. Deverân ve tard
234. Tenkîhu’l-menât, ilgâü’l-fârik ve hâtime
235. Kādihler: nakz (1)
236. Nakz (2)
237. Nakz (3)
238. Kesr
239. Aks
240. Te’sirin bulunmaması (1)
241. Te’sirin bulunmaması (2)
242. Kalb (1)
243. Kalb (2)
244. Kavl bi’l-mûceb
245. Münâsebete itiraz ve fark
246. Fesâd-ı vaz‘
247. Fesâd-ı i‘tibâr ve illeti men etmek
248. Aslın hükmünü men etmek
249. Zâbitin farklılığı; istifsar
250. Taksim ve men
251. Kıyasın yeri ve kısımları

**BEŞİNCİ KİTAP: İSTİDLÂL**

252. İstidlâl
253. İstikrâ ve istishâb (1)
254. İstishâb (2)
255. Nefyedenden delil istenir mi? Önceki şeriat
256. Faydalı ve zararlı şeylerin aslı; istihsan
257. Sahâbî kavli
258. İlham ve fıkhın dayandığı kaideler

**ALTINCI KİTAP: TEÂDÜL VE TERCİH**

259. Delillerin denkliği
260. Bir müctehidden iki söz
261. Tercih ve iki delille amel
262. Birleştirmek mümkün olmayınca
263. Senedle tercih (1)
264. Senedle tercih (2)
265. Metinle tercih (1)
266. Metinle tercih (2)
267. Hükmün medlûlüyle tercih
268. Dışarıdan bir delille tercih
269. İcmâların tercihi; kıyasların tercihi (1)
270. Kıyasların tercihi (2)
271. Hadlerin tercihi

**YEDİNCİ KİTAP: İCTİHAD**

272. İctihad ve müctehid
273. İctihadın şartları ve müctehidin dereceleri
274. İctihadın bölünmesi; Hz. Peygamber’in ictihadı
275. İctihadda isabet
276. İctihadla verilen hükmün bozulması
277. Tefvîz
278. Taklid
279. Hâdisenin tekrarı; mefdûlü taklid
280. Fetva sorulacak kimse
281. Mezheple fetva; müctehidsiz zaman
282. Mezhebe bağlanmak ve ruhsatları aramak

**USÛLÜ’D-DÎN**

283. Akaidde taklid
284. Âlemin hudûsu ve Allah’ın birliği
285. Tenzih; kader, ilim ve kudret
286. Allah’ın isimleri ve sıfatları
287. Kelâm; sevap ve azap
288. Rü’yet
289. Saadet, rıza ve rızık
290. Hidayet, tevfik ve lutuf
291. Peygamberler ve mucize
292. İman, İslâm ve ihsan
293. Günahkâr mümin ve şefaat
294. Nefis, acbü’z-zeneb ve ruh
295. Keramet, tekfir ve isyan
296. Kabir, haşir, sırat, mîzan
297. Cennet ve cehennem; imâmet ve meâd
298. Hulefâ-yi râşidîn ve sahâbe
299. Mezhep imamları, Eş‘arî ve Cüneyd
300. Vücûd, ma‘dûm, isim ve müsemmâ
301. İstisnalı iman; cevher ve hâl
302. Nisbetler, araz ve zıtlar
303. Mümkün ve sebep
304. Mekân ve zaman
305. Cisimler, illet ile ma‘lûl, lezzet

**TASAVVUF HÂTİMESİ**

306. İlk vâcip ve yüksek himmet
307. Düşük himmet; hatıra gelen iş
308. Hatıra, nefs-i emmâre ve tövbe
309. Tövbenin sıhhati ve şüpheli iş
310. Kesb, tevekkül ve sebepler
311. Kitabın sonu
