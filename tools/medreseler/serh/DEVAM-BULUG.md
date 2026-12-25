# Bulûğu’l-merâm: devam çizelgesi (dal: bulug)
Metin tamam: `../kaynak/bulug.txt` (1582 numara, 1573 kayıt, 107 bölüm; Züheyrî numarası). Nüsha farkları: `../kaynak/bulug-nusha.txt`. Konu usulüyle toplam yaklaşık 225 ünite.

## Nerede kalındı (25 Aralık 2026, ikinci tur)
**Metin ve tercüme 1–1582 tamam (165 ünite). ŞERH TAMAM DEĞİLDİR.** 473’ten sonraki 62 ünitenin şerhi aceleyle, hadis başına 5–40 kelimeyle yazılmıştı; kullanıcı bunu kabul etmedi: “oldu bitti olmasın, kısa şerhleri yeniden yaz, dipnotlara dikkat et.” 1–472 arası hadis başına 40–350 kelimedir; ölçü orasıdır.

**Yeniden yazıldı:** 473–482 korku namazı, 483–499 bayram namazları, 500–510 güneş tutulması, 511–521 yağmur duası, 522–531 giyim, 532–541 ölüm anı, 542–552 yıkama ve kefen. **Kalan: 55 ünite** (aşağıdaki liste). Sıradaki: 553–567 cenaze namazı.

**Kullanıcı kararı (25 Aralık 2026):** kelimeler geri gelmeyecek; şerh geniş ve güzel olacak, kitap aldı bittiye gelmeyecek. Kısaltılmış tercümeler de tam yazılır (503 böyle düzeltildi).

### Yeniden yazma usulü
1. Babın bütün el-Bedrü’t-temâm sayfaları (`bulug-oku.py bt …`, süzülmüş `bulug-suz.py` DEĞİL) ve dört mezhebin kendi kitabı açılıp okunur: `hid`/`red`, `zah`, `mug`, `kud`; gerekince `feth`, `nev`.
2. Yeni şerh `sr:`’den ünite sonuna kadar ayrı dosyaya yazılır. Dipnot `[[bt 4/13]]`, aynı `sr:` öbeğinin sonunda `N bt 4/13 | ne alındı`. Sonra: `python3 tools/medreseler/kaynak/bulug-yenile.py serh/bulugN.txt <ilk hadis no> yeni.txt`
3. Her hadis şerhte ele alınır: kapalı söz, sebep, hüküm, dört mezhep, yanlış anlaşılacak yer, gündelik misal. Ünite başına yaklaşık 1000–1500 kelime; hadisi çok olan üniteler (712, 742, 921, 1138, 1271, 1397, 1493, 1552 gibi) önce bölünür.
4. Eski şerhteki hüküm olduğu gibi taşınmaz, kaynaktan yeniden bakılır. (Örnek: eski 473 özeti Ebû Hanîfe’nin şiddetli korkuda namazı geciktirdiğini söylüyordu; el-Hidâye 1/88’e göre binekte, tek tek, ima ile kılınır; yalnız çarpışırken kılınmaz.)
5. `serh.py bulug`, `dipnot.py bulug`, `bulug-denet.py`; kaydet, `bulug` dalına gönder, listeden sil.

### Yeniden yazılacaklar (ünite: kelime / dipnot)
- 111. Cenaze namazı (553–567): 217 / 15
- 112. Cenazeyi taşıma ve gömme (568–583): 189 / 13
- 113. Kabir ziyareti ve yas (584–597): 199 / 10
- 114. Zekât: hayvanlar, para ve şartlar (598–612): 191 / 9
- 115. Ekin, ziynet, ticaret malı ve define (613–626): 183 / 10
- 116. Fıtır sadakası (627–630): 163 / 7
- 117. Gönüllü sadaka, istemek ve zekâtın verileceği yerler (631–649): 292 / 14
- 118. Oruç: hilâl, niyet, iftar ve sahur (650–664): 225 / 13
- 119. Orucu bozan, bozmayan ve izinliler (665–679): 197 / 12
- 120. Nâfile oruç ve oruç tutulmayan günler (680–696): 154 / 10
- 121. Terâvih, itikâf ve Kadir gecesi (697–707): 175 / 8
- 122. Hac: fazileti ve kime farz olduğu (708–721): 162 / 7
- 123. Mîkat, ihram ve harem (722–741): 213 / 17
- 124. Haccın yapılışı (742–783): 284 / 19
- 125. Neyin satışı helâl? (784–799): 228 / 11
- 126. Belirsizlik, aldatma ve pazara müdahale (800–827): 267 / 16
- 127. Satıştan dönme hakkı (828–831): 129 / 8
- 128. Ribâ (832–849): 163 / 10
- 129. Ağaç ve meyve satışı (850–856): 145 / 6
- 130. Selem, borç ve rehin (857–866): 148 / 7
- 131. İflas, kısıtlama, sulh ve kefalet (867–883): 231 / 12
- 132. Ortaklık, vekâlet, ödünç ve gasp (884–903): 188 / 8
- 133. Şuf‘a, emek–sermaye ve kira (904–920): 181 / 9
- 134. Boş arazi, vakıf, bağış ve buluntu (921–951): 219 / 12
- 135. Miras (952–964): 129 / 6
- 136. Vasiyet ve emanet (965–973): 104 / 6
- 137. Evlilik: teşvik, seçim ve söz kesme (974–988): 138 / 11
- 138. Velî, rıza ve yasak nikâhlar (989–1008): 208 / 11
- 139. Denklik ve nikâhı bozma hakkı (1009–1022): 144 / 6
- 140. Eşlerin birlikte yaşaması (1023–1036): 133 / 8
- 141. Mehir ve düğün yemeği (1037–1058): 182 / 11
- 142. Sofra âdâbı, eşler arasında adalet ve hul‘ (1059–1079): 152 / 8
- 143. Boşama ve geri dönme (1080–1098): 181 / 9
- 144. Yaklaşmama yemini, zıhâr ve liân (1099–1113): 190 / 8
- 145. İddet ve yas (1114–1137): 151 / 8
- 146. Süt akrabalığı, nafaka ve çocuğun bakımı (1138–1168): 227 / 14
- 147. Cana karşı suçlar ve kısas (1169–1187): 177 / 12
- 148. Diyet ve kasâme (1188–1202): 151 / 5
- 149. İsyan, nefis müdafaası ve dinden dönme (1203–1215): 147 / 7
- 150. Zinanın cezası (1216–1234): 183 / 9
- 151. İftira ve hırsızlık cezası (1235–1252): 151 / 8
- 152. İçki cezası ve ta‘zîr (1253–1270): 140 / 8
- 153. Savaşın hukuku (1271–1319): 247 / 14
- 154. Cizye, barış ve yarış (1320–1332): 156 / 7
- 155. Yenenler, av ve kesim (1333–1359): 196 / 13
- 156. Kurban ve akîka (1360–1373): 187 / 8
- 157. Yemin ve adak (1374–1396): 206 / 10
- 158. Yargı, şahitlik ve dava (1397–1432): 235 / 14
- 159. Köle azadı (1433–1451): 123 / 6
- 160. Edep: selâm, sofra, giyim (1452–1467): 137 / 5
- 161. İyilik ve akrabalık (1468–1481): 123 / 4
- 162. Dünyaya bağlanmamak ve şüpheliden sakınmak (1482–1492): 131 / 3
- 163. Kötü huylar (1493–1532): 195 / 8
- 164. Güzel huylar (1533–1551): 131 / 5
- 165. Zikir ve dua (1552–1582): 170 / 5

Bunlar bitince: 1–472 ünitelerinin dipnotları da sayfası açılarak denetlenir, sonra yayın (kullanıcının onayıyla).

## KONU ÜNİTELERİ (geçerli düzen; 473. hadisten itibaren)
- Hadisler teker teker şerh edilmez. Ünite = bir konu; önce **bütün hadisler, her birinin hemen altında tercümesi** (`p: ##1023` + `t: **1023.** …`), şerh ve her şey **en sonda**.
- Şerh `sr:` alt başlıklarıyla konuya göre akar (`k:`/`kd:`/`tb:`), dipnot `[^1]`’den ünite boyunca sürer, `ky:` listesi ünite sonunda tek yerdedir; `bulug-dag.py` öbeklere dağıtır.
- **Kelime satırı (`w:`) yoktur** (kullanıcı kaldırdı).
- Her `k:`/`kd:` ya dipnot taşır ya `**İzah:**` ile başlar.
- Akış: taslak → `bulug-dag.py taslak >> serh/bulugN.txt` → `bulug-kur.py` → `serh.py bulug` → `dipnot.py bulug` → `bulug-denet.py`. Kısa kaynak okuması: `bulug-suz.py bt 7/199 8/5 200`, arama `bulug-suz.py "hid:regex@300"`.

## Çalışma usulü (yeni sohbet buradan başlar)
1. `git checkout bulug`. Oku: `KOMUT.md`, `KOMUT-AKAID-FIKIH.md`, bu dosya, üslup için `bulug0.txt`’nin 2. ve 6. ünitesi.
2. Kaynak metinleri indir: `python3 tools/medreseler/kaynak/bulug-indir.py /home/claude/kay` (OpenITI, Şâmile sayfa numaralı; 28 kitap, 2 dk).
3. Babın şerhini oku: `python3 tools/medreseler/kaynak/bulug-oku.py bt 1/145 1/170` · mezhep kitabında ara: `… bulug-oku.py hid -a "regex" [adet]` (hemzesiz, `ه` ile). Kısaltmalar `bulug-kur.py` > `KAY`.
4. Hadisi asıl kaynakta ara: `python3 tools/medreseler/kaynak/hadis-ara.py "ibare"`. `hd:` satırında yazım verideki gibidir (ي/ه, «الدايم», «ماوه»).
5. Metin elle yazılmaz: `p: #12`. Dipnot kısa yazılır: `ky: @bt 1/56 | ne alındı`. Açan: `python3 tools/medreseler/kaynak/bulug-kur.py serh/bulugN.txt`. `°`/`¿` işaretli hadiste durur; harekeye `kaynak/bulug.txt`’de bakılır, işaret silinir.
6. Denetim: `SERH_N=0 python3 tools/medreseler/serh.py bulug`; `python3 tools/medreseler/dipnot.py bulug`; `python3 tools/medreseler/kaynak/bulug-not.py` (okunan sayfa listesini yeniler).
7. Her babdan sonra bu çizelgeyi işaretle, kaydet, `bulug` dalına gönder. Kitap bitmeden `main`’e konmaz.

## Yayın (yalnız kitap bitince)
Dalda hazır (25 Aralık 2026): raf satırı ve `kayit.py` işlendi, Kelime adımı bu kitapta kapatıldı (`KELSIZ`), örnek üniteler telefonda denendi. Kalan: şerhlerin yeniden yazımı ve dipnot denetimi, `pdf_serh.py`, `dene.py`, `?v=`/`sw.js`, `data/medreseler/{serh,metin}/bulug.json`, `main` ve `kadem`.

- `medrese.js` > `CALISMALAR`’a yeni satır: `['hadiskitap', 'Hadis', 'الحديث', '#5a3a1a', [], 'kahve'],` («Hadis usûlü» satırının altına; o satıra dokunulmaz). Sonra `kayit.py bulug hadiskitap ar "Bulûğu’l-merâm" "بلوغ المرام"`, `pdf_serh.py`, `dene.py bulug`, `?v=` ve `sw.js` sürümü, `main` ve `kadem`.

## Dikkat
- el-Hidâye’nin dijital metninde “Mest” babının başı (1/31) eksiktir; o yerler el-Binâye 1/570–588’den verildi.
- Mağribî Zeydî muhitindendir: “الهادي، المؤيد بالله، أبو طالب، الناصر، القاسم، المهدي، العترة، المذهب” Zeydî görüşleridir, alınmaz. Dört mezhep **kendi kitabından** verilir; Mağribî’nin mezhep nakli tek başına yetmez.
- Tezad: el-Hidâye 1/22 Şâfiî’ye “sinek suyu bozar” der; Mugni’l-muhtâc 1/126’da meşhur görüş bozmadığıdır. Mezhep kendi kitabından yazıldı.

## Kaynağı bulunamayanlar
- Hanbelîlerde ayakkabının silinerek temizlenmesi (ünite 57) ve Hanefîlerde kadının el çırpması (58): kendi kitabından okunmadı; birincisi yazılmadı, ikincisi Mağribî’den verildi.
- Vakitler babında (41–46) Mâlikî görüşleri İbn Rüşd’den alındı; Mâlikî kitabından ayrıca okunmadı. Kaçan sünnetin ikindiden sonra kazâsında Hanefîlerin görüşü el-Mugnî 2/89’dan naklen verildi.
- Mâlikîlerde özür sahibinin abdesti (ünite 21) ve namazda abdesti bozulanın kaldığı yerden devam etmesi (24): kendi kitabından okunmadı, Mağribî’den nakledildi. Mâlikîlerde kusmak ve kan (24): el-Mugnî’den. Ovmanın şart oluşu (16): Mağribî’den.
- Kendi kitabından okunamayıp Nevevî veya Mağribî’den nakledilen mezhep görüşleri: Hanbelîlerde şarabın sirkeye çevrilmesi (ünite 11), Mâlikîlerde bebek idrarı (12) ve köpekte toprak (5), Hanefîlerde ehl-i kitabın kabı (10).
- Mâlikîlerde özür kanında kanın ayırt edilmesi (ünite 38): el-Mugnî’den naklen. Hacamat guslünün mezheplerdeki hükmü (ünite 32) ve cünübün yatmadan önceki abdesti (33): mezhep kitaplarından ayrı ayrı okunmadı, Mağribî ve İbn Rüşd’den.
- Mâlikîlerde yerin güneşle temizlenmesi: kendi kitabından henüz okunmadı, Mağribî’den nakledildi (ünite 6).

## Hocanın bakması gereken yerler
- 551–552. hadisler: Mağribî (4/168) Ahmed’in “kadın kocasını yıkamaz” dediğini nakleder; el-Mugnî 2/390 aksini, ihtilafsız yıkadığını yazar. Şerhte mezhebin kendi kitabı esas alındı.
- 522. hadis: «الحر» (zina) / «الخز» (ipekli kumaş) okunuşları (Mağribî 4/105–106); metin ve tercüme birincisine göredir, şerhte ikisi de bildirildi.
- 529–530: aspurlu elbise Hanefîlerde mekruh; tahrîmen mi tenzîhen mi olduğu ihtilaflı (Reddü’l-muhtâr 6/358). İkisi de yazıldı.
- 542–552: Şâfiî ve Hanbelîlerde kadının kefeni kendi kitaplarından okunmadı, çizelgede boş bırakıldı.
- 518. hadis: müellif “أخرجاه” der, Mağribî (4/100) Buhârî ve Müslim diye açıklar; elimizdeki Müslim metninde bu lafız yok, “رحمة” dediği geçer. Şerhte bildirildi.
- 521: Hanefîlerde ridâ hakkında fetva Muhammed’in görüşünedir (Reddü’l-muhtâr 2/184), el-Hidâye yalnız Ebû Hanîfe ile Muhammed’in sözlerini verir.
- 346. hadisten sonraki konu ünitelerinde hadis sırası konuya göre değişmiştir; numaralar metnin başındadır.
- 443. hadis: Züheyrî neşrindeki «نَجْمَعُ» harekesi mânâya göre «نُجَمِّعُ» (cuma kılardık) yapıldı. 367: «فلما يخرج» → «فلم يخرج» (Mağribî 3/256).
- 400. hadis: «ترعد» Mağribî’nin zabtına göre (3/305) «تُرْعَدُ» harekelendi.
- 380–381. hadisler: Hanefînin vitirde iki rekâtta selâm veren imama uyması Reddü’l-muhtâr 2/8’e göre daha doğru görüşte sahih değildir; şerhte böyle yazıldı.
- 390. hadis: müellif yalnız Tirmizî’ye bağlar; hadis Müslim’dedir (uygulamadaki no 1746).
- 396–399: Mâlikîlerde cemaatin hükmü ez-Zahîre 2/265’ten; Hanefîlerde sünnet/vâcip farkı Reddü’l-muhtâr 1/552’den.
- 409, 420: Mâlikîlerde fâsığın imamlığı ez-Zahîre 2/239’a göre kabul edilmez; mezhepteki mu‘temed görüşe ayrıca bakılmalı.
- 415. hadis: metinde köşeli ayraçta «الجهني»; Mağribî (3/350) Vâbisa’yı Esed kabilesinden sayar.
- 424–437: yolculuk mesafesinin bugünkü kilometre karşılığı yazılmadı, müftülüğe havale edildi.
- 430: Şâfiî ve Mâlikîlerde dört gün ölçüsü Mağribî 3/381’den; ez-Zahîre 2/361 üç günü aşanı ikamet sayar.
- 445–447: hutbede ayakta durmanın Mâlikî ve Şâfiî hükmü Mağribî’den (3/411) nakledildi.
- 456: bayramla cumanın birleşmesinde Mâlikî görüşü okunmadı, yazılmadı. 455. hadiste cumada okunan sûrelerin mezhep hükümleri yazılmadı.
- 343. hadis: Ebû Hanîfe’nin şükür secdesi hakkındaki iki görüşü Mağribî’den (3/230) nakledildi; Hanefî fetvasına ayrıca bakılmalı.
- 335. hadis: Hanbelîlerde on beş secde Mağribî’den (3/219) naklen verildi; tilâvet secdesinin Hanbelî hükmü ayrıca yazılmadı.
- 334. hadis: müellif zayıf der, Mağribî (3/216) zayıf saymaya itiraz eder; ikisi de yazıldı.
- 331. ve 333. hadisler: Züheyrî neşrinde düşmüş kelimeler eklendi («عبد الله بن جعفر», «رضي الله عنه عن النبي»).
- 325c. hadis: metinde yastığın “üzerine secde” kısmı, 439. hadiste ve şerhte (3/183) geldiği gibi okunup harekelendi.
- 318. hadis: elimizdeki Ebû Dâvûd metninde (no 997) ikinci selâmda «وبركاته» yok; Züheyrî neşrinde köşeli ayraçta.
- 311. hadis: Hanefîlerde parmakla işaret: Reddü’l-muhtâr metninde “fetva işaret etmemek üzerinedir”, mu‘temed olan ise işaret etmek (1/508–509). İkisi de yazıldı.
- 308–309. hadisler: müellif Ebû Hüreyre hadisini, Hattâbî (el-Mugnî 1/370) Vâil hadisini daha kuvvetli bulur; ikisi de yazıldı.
- 303–305. hadisler: Mağribî (3/125) sabah kunutunda dört halifeyi hem “sünnet sayanlar” arasında anar hem 305. hadis aksini söyler; şerhte rivayetler yan yana verildi.
- 299. hadis: Hanbelî hükmü el-Mugnî’nin nâfile bahsinden (2/105) alındı; hastanın farzdaki oturuşuna ayrıca bakılmalı.
- 285. hadis: Züheyrî neşrindeki «والأخريين من الظهر» dizgi hatası; Fahl neşrine ve Mağribî’ye (3/86) göre «على النصف من ذلك» yapıldı.
- 271. hadis: Mâlikîlerde istiâze, 267. hadis: Mâlikîlerde oturuş, 273–276: Mâlik’in el bağlama rivayetleri kendi kitabından değil el-Mugnî ve Mağribî’den nakledildi.
- 278. hadis: Şâfiîlerde besmelenin sesli okunması el-Mugnî 1/345’ten naklen verildi; Mugni’l-muhtâc’dan bakılmalı.
- 259. hadis: müellif “muttefekun aleyh” der; elimizdeki Müslim metninde bulunamadı, Buhârî 439’dadır. Şerhte bildirildi.
- 256. hadis: Ebû Dâvûd’daki lafız (no 4490) «نهى … أن يستقاد في المسجد…» şeklindedir. Şerhte bildirildi.
- 255. hadis: Züheyrî neşrinde «قال» düşmüş; Fahl neşrine göre eklendi. 253. hadiste «ينشد/أنشد» şiir mânâsına göre «يُنْشِدُ/أُنْشِدُ» harekelendi.
- 250–251. hadisler: kabir üstüne mescit yapmanın hükmü yalnız Hanbelî kitabından (el-Mugnî 2/379) okundu; öteki üç mezhep yazılmadı.
- 226. hadis: «من الإثم» sözü Buhârî’nin yalnız Küşmîhenî rivayetindedir (Mağribî 2/355); müellif “lafız Buhârî’nindir” der. Şerhte bildirildi.
- 227. hadis: üç arşın ile koyun geçimi rivayetlerinin birleştirilmesini Mağribî (2/357) ile ez-Zahîre (2/157) ters yönde nakleder; ikisi de yazıldı.
- 233. hadis: «فإن معه القرين» Müslim’de (no 1130) Ebû Saîd’in değil İbn Ömer’in rivayetidir. Şerhte bildirildi.
- 246. hadis: Müslim’de «أقوام»; Hanefî ve Mâlikîlerin göğe bakma hükmü kendi kitaplarından okunmadı, yazılmadı.
- 215. hadis: Mağribî (2/331) tanıtımda Ebû Mersed ile oğlu Mersed’i karıştırır (Recî‘ şehidi oğludur); râvi Kennâz b. Husayn’dır (el-İsâbe 1/280). Şerhte yalnız doğrulanan kısım yazıldı.
- 206. hadis: “darsa belden bağla” kısmını müellif Müslim’e nisbet eder; aynı lafız Buhârî’de de vardır (no 361). Şerhte bildirildi.
- 214. hadis: el-Hidâye (1/93) Kâbe’nin üstünde namazı câiz sayar; Reddü’l-muhtâr’daki metin (1/379) mekruh yerler arasında anar. İkisi de yazıldı.
- 218. hadis: Mâlikîlerde bilmeyenin konuşması: ez-Zahîre 2/138 iki görüş, 2/139 “meşhur olan bozmasıdır” der; meşhuru yazıldı.
- 205. hadis: ez-Zahîre (2/101–105) Mâlikîlerde örtünmenin şart olup olmadığında ihtilaf nakleder; şerhte yalnız “vakit içinde yeniden kılar” yazıldı.
- 203b. hadis: müellif “dörtler” der, hadis Buhârî’dedir (uygulamadaki no 614). Şerhte bildirildi.
- 181. hadis: müellif “Müslim istisnayı zikretmedi” der; elimizdeki Müslim metninde (no 838) istisna Eyyûb’un sözü olarak geçer. Şerhte bildirildi.
- 187. hadis: el-Hidâye (1/143) Câbir’den “bir ezan, **bir** kamet” nakleder; Müslim’deki Câbir metninde kamet **ikidir**. Şerhte bildirildi.
- 191. hadis: hadis imamları merfû oluşunu hata sayar, Mağribî (2/280) yollarının birbirini kuvvetlendirdiğini söyler; ikisi de yazıldı.
- 198. hadis: Mağribî (2/297) Ebû Hanîfe’ye “cünübün ezanı sahih değildir” der; el-Hidâye (1/44) mekruh sayar, iadesini güzel görür. Kendi kitabından yazıldı.
- 178. hadis: İbn Rüşd (1/114) Şâfiî’nin “namaz uykudan hayırlıdır” demediğini nakleder; Mugni’l-muhtâc (1/322) sünnet sayar. Kendi kitabından yazıldı.
- 163. hadis: metinde «حتى تطلع الشمس»; elimizdeki Buhârî metninde «حتى ترتفع الشمس». Şerhte bildirildi.
- 164–165. hadisler: “ikinci hüküm” sözünü Mağribî (2/231) üç vakitteki namaz yasağı diye açıklar; Ebû Hüreyre hadisi ise yalnız öğle tepe vaktini anar (İbn Rüşd 1/110). Tercüme sözün aslına bırakıldı.
- 164. hadis: Mâlik’in tepe vaktindeki görüşü: İbn Rüşd (1/109) “câiz”, el-Mugnî (2/91) “bildiğimde mekruh görürüm” diye nakleder. Şerhte İbn Rüşd’ünki yazıldı; Mâlikî kitabından bakılmalı.
- 151. hadis: el-Hidâye (1/40–41) Şâfiî’ye “akşam üç rekâtlık vakittir, yatsı üçte birde biter” der; Mugni’l-muhtâc 1/301–302’de tercih edilen, akşamın şafağa ve yatsının fecre kadar sürmesidir. Kendi kitabından yazıldı.
- 171. hadis: «في أول وقتها» lafzı tartışmalıdır (Mağribî 2/243); aslı «على وقتها». Şerhte bildirildi.
- 176. hadis: «أفنقضيهما … لا» ziyadesini Mağribî (2/226) zayıf sayar. Şerhte bildirildi.
- 77. hadis: Mağribî (2/48) Abdullah b. Ebî Bekir’i Hz. Ebû Bekir’in oğlu diye tanıtır; Muvatta’daki sened (uygulamadaki no 1552) onun Abdullah b. Ebî Bekir b. Muhammed b. Amr b. Hazm olduğunu gösterir. Tanıtım şerhe alınmadı.
- 80–81 ve 82–85. hadisler birlikte (tek tercüme altında) işlendi.
- Hareke: `bulug.txt`’de `°`/`¿` işareti olmayan hadislerde de yanlış hareke çıkıyor (32–57 arasında 12 yer düzeltildi: «سَمِعْتَ»→«سَمِعْتُ», «أَتَى»→«أُتِيَ» gibi). Her babda metin yazmadan önce baştan okunur.
- 145–149. hadisler: göbekle diz arasında Mâlik’i İbn Rüşd (1/62) “yasak” diyenlerden, Mağribî (2/190) “câiz” diyenlerden sayar; şerhte İbn Rüşd’ünki yazıldı, Mâlikî kitabından bakılmalı.
- 140. hadis: el-Hidâye’ye göre ilk defa görüp kanı kesilmeyen on gün sayar; Hamne hadisindeki altı–yedi gün Hanefî ölçüsü değildir.
- 133. hadis: Mağribî (2/160) vakit içinde su bulanın namazı yeniden kılmasını “çoğunluğun” görüşü sayar; el-Mugnî 1/179 dört mezhebin aksini söylediğini yazar. Şerhte dört mezhebin görüşü verildi.
- el-Hidâye 1/32’de «ولا يجوز المسح على الجبائر» dizgi hatasıdır; gerekçesi ve devamı «ويجوز» olduğunu gösterir.
- 113. hadis: Sümâme’ye guslün **emredildiği** Buhârî–Müslim’de yoktur, yalnız guslettiği anlatılır (Mağribî 2/109). Şerhte bildirildi.
- 116. hadis: Tirmizî sahih, Şâfiî ve Nevevî’ye göre çoğunluk zayıf sayar.
- 94. hadis: «رواه» sözünün sahibi üç nüshada da boştur; metinde öyle bırakıldı, şerhte bildirildi.
- 98. hadis: müellif Hz. Âişe’den der; Ebû Dâvûd’da Ebû Hüreyre’dendir (Mağribî 2/80). Şerhte bildirildi.
- 86. hadis: Tirmizî sahih, Ebû Dâvûd münker sayar; ikisi de yazıldı.
- 36. hadis: Mağribî (1/204) Ahmed ile Mâlik’i “kulaklar başın suyuyla” diyenlerden sayar; el-Mugnî 1/79 ikisini “yeni su” diyenlerden sayar. Şerhte bildirildi.
- 45. hadis: Mağribî sağdan başlamayı gerekli görmeye meyleder; dört mezhep öyle değildir. Şerhte bildirildi.
- 4. hadis: Züheyrî «الماء طاهر», Fahl ve el-Bedrü’t-temâm «الماء طهور». Metinde birincisi bırakıldı, şerhte bildirildi.
- 1. hadisin sonundaki «ورواه مالك والشافعي وأحمد» ve 34. hadisteki «وأخرجه النسائي والترمذي بإسناد صحيح…» yalnız Züheyrî neşrindedir; öteki iki nüshada yok, metne alınmadı.
- 15. hadis: «فهو ميت» (Züheyrî, Fahl) / «فهو ميتة» (Mağribî).
- 10. hadiste «طهور» zamme ile harekelendi (Nevevî 3/184: meşhuru zamme, fetha da câiz).
- 31. hadisi müellif Tirmizî’ye nisbet eder; elimizdeki Tirmizî metninde bulunamadı, Ebû Dâvûd 365’tedir.
- 19. hadisin «دباغ جلود الميتة طهورها» lafzı İbn Hibbân’da Hz. Âişe’dendir; Seleme’nin lafzı Ebû Dâvûd 4125’te «دباغها طهورها».
- 25. hadiste «الأهلية» Züheyrî’de köşeli ayraçta; metinde bırakıldı.
- 26. hadis: «على كتفي» / Müsned’de «بين كتفي».
- 35. hadis: Züheyrî’de «عبد الله بن يزيد بن عاصم» dizgi hatası; «زيد» yapıldı (Fahl).
- Sayfa numaraları dijital metindendir (Şâmile/OpenITI); basılı nüshayla karşılaştırılmalı.

## Plan

### bulug0.txt — Tahâret (hadis 1–150)
| Kitap / bab | Hadis | Adet | Tahmini ünite | Durum |
|---|---|---|---|---|
| Mukaddime | M1–M6 | – | 1 | yazıldı |
| كتاب الطهارة · باب المياه | 1–15 | 15 | 6 | yazıldı |
| كتاب الطهارة · باب الآنية | 16–23 | 8 | 3 | yazıldı |
| كتاب الطهارة · باب إزالة النجاسة وبيانها | 24–31 | 8 | 2 | yazıldı |
| كتاب الطهارة · باب الوضوء | 32–57 | 26 | 6 | yazıldı |
| كتاب الطهارة · باب المسح على الخفين | 58–66 | 9 | 2 | yazıldı |
| كتاب الطهارة · باب نواقض الوضوء | 67–85 | 19 | 5 | yazıldı |
| كتاب الطهارة · باب قضاء الحاجة | 86–107 | 22 | 5 | yazıldı |
| كتاب الطهارة · باب الغسل وحكم الجنب | 108–125 | 18 | 4 | yazıldı |
| كتاب الطهارة · باب التيمم | 126–137 | 12 | 3 | yazıldı |
| كتاب الطهارة · باب الحيض | 138–150 | 13 | 3 | yazıldı |

### bulug1.txt — Namaz: vakitler, ezan, şartlar, sütre, huşû, mescitler (hadis 151–264)
| Kitap / bab | Hadis | Adet | Tahmini ünite | Durum |
|---|---|---|---|---|
| كتاب الصلاة · باب المواقيت | 151–177 | 27 | 6 | yazıldı |
| كتاب الصلاة · باب الأذان | 178–203b | 26 | 6 | yazıldı |
| كتاب الصلاة · باب شروط الصلاة | 204–225 | 23 | 6 | yazıldı |
| كتاب الصلاة · باب سترة المصلي | 226–235 | 10 | 3 | yazıldı |
| كتاب الصلاة · باب الحث على الخشوع في الصلاة | 236–248 | 13 | 3 | yazıldı |
| كتاب الصلاة · باب المساجد | 249–264 | 16 | 4 | yazıldı |

### bulug2.txt — Namaz: kılınışı, sehiv secdesi, nâfile (hadis 265–392)
| Kitap / bab | Hadis | Adet | Tahmini ünite | Durum |
|---|---|---|---|---|
| كتاب الصلاة · باب صفة الصلاة | 265–325c | 63 | 16 | yazıldı |
| كتاب الصلاة · باب سجود السهو وغيره | 326–334 | 9 | 2 | yazıldı |
| كتاب الصلاة · فصل | 335–345 | 11 | 3 | yazıldı |
| كتاب الصلاة · باب صلاة التطوع | 346–392 | 46 | 5 | yazıldı |

### bulug3.txt — Namaz: cemaat, yolcu, cuma, korku, bayram, küsuf, istiskā, elbise; Cenâiz (hadis 393–597)
| Kitap / bab | Hadis | Adet | Tahmini ünite | Durum |
|---|---|---|---|---|
| كتاب الصلاة · باب صلاة الجماعة والإمامة | 393–423 | 31 | 4 | yazıldı |
| كتاب الصلاة · باب صلاة المسافر والمريض | 424–440 | 17 | 2 | yazıldı |
| كتاب الصلاة · باب صلاة الجمعة | 441–472 | 31 | 3 | yazıldı |
| كتاب الصلاة · باب صلاة الخوف | 473–482 | 9 | 2 | yazıldı |
| كتاب الصلاة · باب صلاة العيدين | 483–499 | 17 | 4 | yazıldı |
| كتاب الصلاة · باب صلاة الكسوف | 500–510 | 11 | 3 | yazıldı |
| كتاب الصلاة · باب صلاة الاستسقاء | 511–521 | 11 | 3 | yazıldı |
| كتاب الصلاة · باب اللباس | 522–531 | 10 | 3 | yazıldı |
| كتاب الجنائز | 532–597 | 65 | 15 | yazıldı |

### bulug3.txt (devamı) — Zekât, oruç, hac (hadis 598–783)
| Kitap / bab | Hadis | Adet | Tahmini ünite | Durum |
|---|---|---|---|---|
| كتاب الزكاة | 598–626 | 27 | 6 | yazıldı |
| كتاب الزكاة · باب صدقة الفطر | 627–630 | 4 | 1 | yazıldı |
| كتاب الزكاة · باب صدقة التطوع | 631–642 | 12 | 3 | yazıldı |
| كتاب الزكاة · باب قسم الصدقات | 643–649 | 7 | 2 | yazıldı |
| كتاب الصيام | 650–679 | 29 | 7 | yazıldı |
| كتاب الصيام · باب صوم التطوع وما نهي عن صومه | 680–696 | 17 | 4 | yazıldı |
| كتاب الصيام · باب الاعتكاف وقيام رمضان | 697–707 | 11 | 3 | yazıldı |
| كتاب الحج · باب فضله وبيان من فرض عليه | 708–721 | 14 | 4 | yazıldı |
| كتاب الحج · باب المواقيت | 722–726 | 5 | 2 | yazıldı |
| كتاب الحج · باب وجوه الإحرام وصفته | 727–727 | 1 | 1 | yazıldı |
| كتاب الحج · باب الإحرام وما يتعلق به | 728–741 | 14 | 4 | yazıldı |
| كتاب الحج · باب صفة الحج ودخول مكة | 742–779 | 37 | 9 | yazıldı |
| كتاب الحج · باب الفوات والإحصار | 780–782 | 3 | 1 | yazıldı |

### bulug4.txt — Alışveriş (büyû‘), miras, vasiyet (hadis 784–973)
| Kitap / bab | Hadis | Adet | Tahmini ünite | Durum |
|---|---|---|---|---|
| كتاب البيوع · باب شروطه وما نهي عنه منه | 784–827 | 44 | 10 | yazıldı |
| كتاب البيوع · باب الخيار | 828–831 | 4 | 1 | yazıldı |
| كتاب البيوع · باب الربا | 832–849 | 18 | 4 | yazıldı |
| كتاب البيوع · باب الرخصة في العرايا وبيع الأصول والثمار | 850–866 | 17 | 4 | yazıldı |
| كتاب البيوع · باب التفليس والحجر | 867–875 | 9 | 2 | yazıldı |
| كتاب البيوع · باب الصلح | 876–879 | 4 | 1 | yazıldı |
| كتاب البيوع · باب الحوالة والضمان | 880–883 | 4 | 1 | yazıldı |
| كتاب البيوع · باب الشركة والوكالة | 884–891 | 8 | 2 | yazıldı |
| كتاب البيوع · باب الإقرار | 892–892 | 1 | 1 | yazıldı |
| كتاب البيوع · باب العارية | 893–897 | 5 | 2 | yazıldı |
| كتاب البيوع · باب الغصب | 898–903 | 6 | 2 | yazıldı |
| كتاب البيوع · باب الشفعة | 904–908 | 5 | 2 | yazıldı |
| كتاب البيوع · باب القراض | 909–911 | 3 | 1 | yazıldı |
| كتاب البيوع · باب المساقاة والإجارة | 912–920 | 9 | 2 | yazıldı |
| كتاب البيوع · باب إحياء الموات | 921–930 | 10 | 3 | yazıldı |
| كتاب البيوع · باب الوقف | 931–933 | 3 | 1 | yazıldı |
| كتاب البيوع · باب الهبة | 934–945 | 11 | 3 | yazıldı |
| كتاب البيوع · باب اللقطة | 946–951 | 6 | 2 | yazıldı |
| كتاب البيوع · باب الفرائض | 952–964 | 13 | 3 | yazıldı |
| كتاب البيوع · باب الوصايا | 965–972 | 8 | 2 | yazıldı |
| كتاب البيوع · باب الوديعة | 973–973 | 1 | 1 | yazıldı |

### bulug4.txt (devamı) — Nikâh, talak, nafaka, hadâne (hadis 974–1168)
| Kitap / bab | Hadis | Adet | Tahmini ünite | Durum |
|---|---|---|---|---|
| كتاب النكاح | 974–1008 | 35 | 8 | yazıldı |
| كتاب النكاح · باب الكفاءة والخيار | 1009–1022 | 14 | 4 | yazıldı |
| كتاب النكاح · باب عشرة النساء | 1023–1036 | 14 | 4 | yazıldı |
| كتاب النكاح · باب الصداق | 1037–1048 | 12 | 3 | yazıldı |
| كتاب النكاح · باب الوليمة | 1049–1065 | 17 | 4 | yazıldı |
| كتاب النكاح · باب القسم | 1066–1075 | 10 | 3 | yazıldı |
| كتاب النكاح · باب الخلع | 1076–1079 | 4 | 1 | yazıldı |
| كتاب الطلاق | 1080–1096 | 17 | 4 | yazıldı |
| كتاب الطلاق · باب الرجعة | 1097–1098 | 2 | 1 | yazıldı |
| كتاب الطلاق · باب الإيلاء والظهار والكفارة | 1099–1104 | 6 | 2 | yazıldı |
| كتاب الطلاق · باب اللعان | 1105–1113 | 9 | 2 | yazıldı |
| كتاب الطلاق · باب العدة والإحداد | 1114–1137 | 24 | 6 | yazıldı |
| كتاب الطلاق · باب الرضاع | 1138–1148 | 11 | 3 | yazıldı |
| كتاب الطلاق · باب النفقات | 1149–1161 | 13 | 3 | yazıldı |
| كتاب الطلاق · باب الحضانة | 1162–1168 | 7 | 2 | yazıldı |

### bulug4.txt (devamı) — Cinayetler, hadler, cihad (hadis 1169–1332)
| Kitap / bab | Hadis | Adet | Tahmini ünite | Durum |
|---|---|---|---|---|
| كتاب الجنايات | 1169–1187 | 18 | 4 | yazıldı |
| كتاب الجنايات · باب الديات | 1188–1200 | 13 | 3 | yazıldı |
| كتاب الجنايات · باب دعوى الدم والقسامة | 1201–1202 | 2 | 1 | yazıldı |
| كتاب الجنايات · باب قتال أهل البغي | 1203–1208 | 6 | 2 | yazıldı |
| كتاب الجنايات · باب قتال الجاني وقتل المرتد | 1209–1215 | 7 | 2 | yazıldı |
| كتاب الحدود · باب حد الزاني | 1216–1234 | 18 | 4 | yazıldı |
| كتاب الحدود · باب حد القذف | 1235–1239 | 5 | 2 | yazıldı |
| كتاب الحدود · باب حد السرقة | 1240–1252 | 13 | 3 | yazıldı |
| كتاب الحدود · باب حد الشارب وبيان المسكر | 1253–1264 | 12 | 3 | yazıldı |
| كتاب الحدود · باب التعزير وحكم الصائل | 1265–1270 | 6 | 2 | yazıldı |
| كتاب الجهاد | 1271–1319 | 49 | 11 | yazıldı |
| كتاب الجهاد · باب الجزية والهدنة | 1320–1327 | 8 | 2 | yazıldı |
| كتاب الجهاد · باب السبق والرمي | 1328–1332 | 5 | 2 | yazıldı |

### bulug4.txt (devamı) — Yiyecekler, av, kurban, yemin, kazâ, ıtk (hadis 1333–1451)
| Kitap / bab | Hadis | Adet | Tahmini ünite | Durum |
|---|---|---|---|---|
| كتاب الأطعمة | 1333–1345 | 13 | 3 | yazıldı |
| كتاب الأطعمة · باب الصيد والذبائح | 1346–1359 | 14 | 4 | yazıldı |
| كتاب الأطعمة · باب الأضاحي | 1360–1368 | 9 | 2 | yazıldı |
| كتاب الأطعمة · باب العقيقة | 1369–1373 | 5 | 2 | yazıldı |
| كتاب الأيمان والنذور | 1374–1396 | 23 | 6 | yazıldı |
| كتاب القضاء | 1397–1413 | 17 | 4 | yazıldı |
| كتاب القضاء · باب الشهادات | 1414–1422 | 9 | 2 | yazıldı |
| كتاب القضاء · باب الدعوى والبينات | 1423–1432 | 10 | 3 | yazıldı |
| كتاب العتق | 1433–1444 | 12 | 3 | yazıldı |
| كتاب العتق · باب المدبر والمكاتب وأم الولد | 1445–1451 | 7 | 2 | yazıldı |

### bulug4.txt (devamı) — el-Câmi‘: edep, birr, zühd, ahlâk, zikir (hadis 1452–1582)
| Kitap / bab | Hadis | Adet | Tahmini ünite | Durum |
|---|---|---|---|---|
| كتاب الجامع · باب الأدب | 1452–1467 | 16 | 4 | yazıldı |
| كتاب الجامع · باب البر والصلة | 1468–1481 | 14 | 4 | yazıldı |
| كتاب الجامع · باب الزهد والورع | 1482–1492 | 11 | 3 | yazıldı |
| كتاب الجامع · باب الرهب من مساوئ الأخلاق | 1493–1532 | 40 | 9 | yazıldı |
| كتاب الجامع · باب الترغيب في مكارم الأخلاق | 1533–1551 | 19 | 5 | yazıldı |
| كتاب الجامع · باب الذكر والدعاء | 1552–1582 | 31 | 7 | yazıldı |
