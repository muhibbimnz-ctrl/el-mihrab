"""Nasihat bölümüne ek (10 Aralık 2026): âyet, hadis ve büyüklerin sözleri. Depo kökünden: python3 tools/nasihat_ek_2026_12.py"""
import json
P = 'data/nasihat.json'
H = [  # (başlık, metin, kaynak, kısa nasihat)
 ('Akrabayı gözetmek', 'Rızkının genişlemesini ve ömrünün bereketlenmesini isteyen, akrabasını gözetsin.', 'Buhârî, Edeb 12; Müslim, Birr 20', 'Bu hafta uzun zamandır aramadığın bir akrabanı ara.'),
 ('Komşu hakkı', 'Cebrâil bana komşu hakkında o kadar çok tavsiyede bulundu ki komşuyu mirasçı kılacak sandım.', 'Buhârî, Edeb 28; Müslim, Birr 140', 'Komşunun hâlini sor; pişirdiğinden ona da pay ayır.'),
 ('Haset', 'Hasetten sakının; çünkü ateşin odunu yiyip bitirdiği gibi haset de iyilikleri yer bitirir.', 'Ebû Dâvûd, Edeb 44', 'Başkasındaki nimeti görünce “Allah artırsın” de; kıskançlık kalbi karartır.'),
 ('Zan', 'Zandan sakının; çünkü zan sözlerin en yalanıdır. Birbirinizin kusurunu araştırmayın.', 'Buhârî, Edeb 57; Müslim, Birr 28', 'Bir kardeşin hakkında kötü düşündüğünde ona yetmiş mazeret ara.'),
 ('Sadaka', 'Sadaka malı eksiltmez. Affeden kulun Allah izzetini artırır. Allah için alçak gönüllü olanı Allah yükseltir.', 'Müslim, Birr 69', 'Bugün az da olsa bir sadaka ver; bir tebessüm de sadakadır.'),
 ('Selamı yaymak', 'İman etmedikçe cennete giremezsiniz; birbirinizi sevmedikçe de iman etmiş olmazsınız. Size, yaptığınızda birbirinizi seveceğiniz bir şey söyleyeyim mi? Aranızda selamı yayın.', 'Müslim, Îmân 93', 'Tanıdığına da tanımadığına da selam ver.'),
 ('Ailesine hayırlı olan', 'Sizin en hayırlınız ailesine karşı en hayırlı olanınızdır; ben de aileme karşı en hayırlı olanınızım.', 'Tirmizî, Menâkıb 63', 'Güzel ahlak önce evde görünür; aileni güler yüz ve tatlı sözden mahrum etme.'),
 ('Yetimi gözetmek', 'Ben ve yetimi gözeten kimse cennette şöyle yan yanayız — ve şehadet parmağı ile orta parmağını gösterdi.', 'Buhârî, Talâk 25; Edeb 24', 'Bir yetimin, bir kimsesizin başını okşamak Resûlullah’a yakınlıktır.'),
 ('Tövbe edenler', 'Âdemoğlunun hepsi hata eder; hata edenlerin en hayırlısı tövbe edenlerdir.', 'Tirmizî, Kıyâmet 49; İbn Mâce, Zühd 30', 'Hatada ısrar etme; düştüğün yerden hemen kalk.'),
 ('Zulüm karanlıktır', 'Zulüm, kıyamet gününde karanlıklar olacaktır.', 'Buhârî, Mezâlim 8; Müslim, Birr 57', 'Kimsenin hakkını yeme; küçük bir haksızlık da zulümdür.'),
 ('Mümin aynadır', 'Mümin, mümin kardeşinin aynasıdır.', 'Ebû Dâvûd, Edeb 49', 'Kardeşinin kusurunu ayna gibi yalnız ona ve yumuşakça göster; başkasına anlatma.'),
 ('Mazlumun duası', 'Mazlumun duasından sakın; çünkü onunla Allah arasında perde yoktur.', 'Buhârî, Zekât 63; Müslim, Îmân 29', 'Gücün yettiği kimseye haksızlık etme; onun duası seni bulur.'),
 ('Kardeşlik', 'Müslüman, müslümanın kardeşidir; ona zulmetmez, onu yardımsız bırakmaz. Kim kardeşinin ihtiyacını giderirse Allah da onun ihtiyacını giderir.', 'Buhârî, Mezâlim 3; Müslim, Birr 58', 'Bir kardeşinin işini kolaylaştır; Allah da seninkini kolaylaştırır.'),
 ('Teşekkür', 'İnsanlara teşekkür etmeyen Allah’a da şükretmez.', 'Ebû Dâvûd, Edeb 11; Tirmizî, Birr 35', 'Sana iyilik edene “Allah razı olsun” demeyi unutma.'),
 ('Ölümü anmak', 'Lezzetleri yok edeni, yani ölümü çok anın.', 'Tirmizî, Zühd 4', 'Ölümü anmak hayatı karartmaz; vakti kıymetli kılar.'),
 ('Şüpheliden sakınmak', 'Helal bellidir, haram da bellidir; ikisinin arasında pek çok kimsenin bilmediği şüpheli şeyler vardır. Şüpheliden sakınan dinini ve namusunu korumuş olur.', 'Buhârî, Îmân 39; Müslim, Müsâkât 107', 'Emin olmadığın lokmayı ve sözü bırak.'),
 ('Sabırda yarışmak', 'Ey iman edenler! Sabredin, sabırda yarışın, nöbette durun ve Allah’tan korkun ki kurtuluşa eresiniz.', 'Âl-i İmrân, 3/200', 'Sabır yalnız katlanmak değil, doğruda direnmektir.'),
 ('Zerre kadar', 'Kim zerre ağırlığınca hayır işlerse onu görür; kim zerre ağırlığınca şer işlerse onu görür.', 'Zilzâl, 99/7-8', 'Küçük iyiliği küçümseme, küçük günaha da “önemsiz” deme.'),
 ('Kötülüğü iyilikle savmak', 'İyilikle kötülük bir olmaz. Kötülüğü en güzel olanla sav; bir de bakarsın aranızda düşmanlık bulunan kimse sıcak bir dost oluvermiş.', 'Fussilet, 41/34', 'Sana sert davranana yumuşak cevap ver; kalpler böyle kazanılır.'),
 ('Adalet', 'Bir topluluğa olan kininiz sizi adaletsizliğe sevk etmesin. Adaletli olun; bu, takvaya daha yakındır.', 'Mâide, 5/8', 'Sevmediğin kimse hakkında da hakkaniyetle konuş.'),
 ('Alay etmemek', 'Ey iman edenler! Bir topluluk bir başka toplulukla alay etmesin; belki onlar kendilerinden daha hayırlıdır. Birbirinizi ayıplamayın, kötü lakaplarla çağırmayın.', 'Hucurât, 49/11', 'Şaka diye kimseyi küçük düşürme.'),
 ('Ümit kesmeyin', 'De ki: Ey kendi aleyhine haddi aşan kullarım! Allah’ın rahmetinden ümit kesmeyin. Allah bütün günahları bağışlar.', 'Zümer, 39/53', 'Ne kadar uzaklaşmış olursan ol, dönüş kapısı açıktır.'),
 ('Şükür artırır', 'Eğer şükrederseniz elbette size nimetimi artırırım.', 'İbrâhîm, 14/7', 'Bugün sahip olduğun üç nimeti say ve şükret.'),
 ('Ben yakınım', 'Kullarım sana beni sorarsa, bilsinler ki ben yakınım. Bana dua edenin duasına karşılık veririm.', 'Bakara, 2/186', 'Derdini önce Allah’a aç; O, şah damarından yakındır.'),
 ('Emeğin karşılığı', 'İnsan için ancak çalıştığının karşılığı vardır. Çalışması da ileride görülecektir.', 'Necm, 53/39-40', 'Temenniyle yetinme; niyetini emekle tamamla.'),
 ('Lokmân’ın öğüdü', 'Yavrum! Namazı kıl, iyiliği emret, kötülükten sakındır, başına gelene sabret. İnsanlara yüz çevirme, yeryüzünde böbürlenerek yürüme.', 'Lokmân, 31/17-18', 'Ana babanın çocuğa en güzel mirası bu öğütlerdir.'),
]
S = [  # (başlık, metin, kaynak, kısa nasihat, kim)
 ('Ömrün hülâsası', 'Hâsılı ömrüm şu üç sözden ibarettir: Hamdım, piştim, yandım.', 'Mevlânâ’ya nispet edilir', 'Olgunluk bir anda gelmez; ham meyve ancak güneşte pişer.', 'Mevlânâ'),
 ('Olduğun gibi', 'Ya olduğun gibi görün, ya göründüğün gibi ol.', 'Mevlânâ’ya nispet edilir; Mesnevî’de bu lafızla geçmez', 'İçinle dışın bir olsun; riya kalbin hastalığıdır.', 'Mevlânâ'),
 ('Gönül yıkmak', 'Bir kez gönül yıktın ise bu kıldığın namaz değil; yetmiş iki millet dahi elin yüzün yumaz değil.', 'Yunus Emre, Dîvân', 'İbadet kalp kırmanın bedelini ödemez; önce gönlü yap.', 'Yunus Emre'),
 ('Dervişlik', 'Dövene elsiz gerek, sövene dilsiz gerek; derviş gönülsüz gerek, sen derviş olamazsın.', 'Yunus Emre, Dîvân', 'Kırgınlığa kırgınlıkla, söze sözle karşılık verme.', 'Yunus Emre'),
 ('Sözün gücü', 'Söz ola kese savaşı, söz ola kestire başı; söz ola ağulu aşı bal ile yağ ede bir söz.', 'Yunus Emre, Dîvân', 'Konuşmadan önce düşün: sözün barıştırır mı, yaralar mı?', 'Yunus Emre'),
 ('Gönül yapmak', 'Ben gelmedim dava için, benim işim sevi için; dostun evi gönüllerdir, gönüller yapmaya geldim.', 'Yunus Emre, Dîvân', 'Tartışmayı kazanmak değil, gönül kazanmak hedefin olsun.', 'Yunus Emre'),
 ('Derdin dermanı', 'Derman arardım derdime, derdim bana derman imiş; burhan sorardım aslıma, aslım bana burhan imiş.', 'Niyâzî-i Mısrî, Dîvân', 'Sıkıntı bazen insanı Allah’a götüren yoldur.', 'Niyâzî-i Mısrî'),
 ('Dil arslandır', 'Dil arslandır, kapıda yatar; ey ev sahibi, dikkat et, başını yer.', 'Yûsuf Has Hâcib, Kutadgu Bilig', 'Dilini tutan, başını korur.', 'Yûsuf Has Hâcib'),
 ('Uykudaki insanlar', 'İnsanlar uykudadır; öldüklerinde uyanırlar.', 'Hz. Ali’ye nispet edilir', 'Uyanmak için ölümü beklemeye gerek yok; bugün uyan.', 'Hz. Ali'),
 ('Önce kendini eğit', 'Kendini insanlara önder yapan, başkasını eğitmeden önce kendini eğitmeye başlasın; dili ile öğretmeden önce hâli ile öğretsin.', 'Nehcü’l-belâğa, Hikem', 'Nasihatin en etkilisi hâl ile verilendir.', 'Hz. Ali'),
 ('İki sabır', 'Sabır ikidir: hoşlanmadığın şeye karşı sabır ve sevdiğin şeye (harama) karşı sabır.', 'Nehcü’l-belâğa, Hikem', 'Belaya sabır kadar nefsin arzusuna sabır da sabırdır.', 'Hz. Ali'),
 ('Ölüme hazırlık', 'Ölüme hırslı ol ki sana hayat bağışlansın.', 'Hz. Ebû Bekir’e nispet edilir', 'Ölümü hatırlayan cesur ve cömert olur.', 'Hz. Ebû Bekir'),
 ('İnsanı yaşat', 'İnsanı yaşat ki devlet yaşasın.', 'Şeyh Edebâli’ye nispet edilir', 'İdarecinin ilk vazifesi insanın hakkını korumaktır.', 'Şeyh Edebâli'),
 ('Tasavvuf', 'Tasavvuf, Hakk’ın seni sende öldürmesi ve kendisiyle diriltmesidir.', 'Kuşeyrî, er-Risâle, Tasavvuf bâbı', 'Benliği azaltan, Rabbine yaklaşır.', 'Cüneyd-i Bağdâdî'),
]
D = json.load(open(P, encoding='utf8'))
var = {(x['k'], x['b']) for x in D['n']} | {x['n'] for x in D['n']}
ek = [{"b": b, "n": n, "k": k, "s": s, "t": "h"} for b, n, k, s in H] + [{"b": b, "n": n, "k": k, "s": s, "t": "s", "kim": kim} for b, n, k, s, kim in S]
ek = [e for e in ek if (e['k'], e['b']) not in var and e['n'] not in var]
D['n'] += ek
json.dump(D, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=0)
print('eklendi:', len(ek), '→ toplam', len(D['n']))
