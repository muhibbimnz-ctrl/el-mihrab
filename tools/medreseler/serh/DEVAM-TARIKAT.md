# DEVAM: et-Tarîkatü'l-Muhammediyye ve's-sîretü'l-Ahmediyye (anahtar `tarikat`, raf `adab`, dal `claude/sira-tarikat`)

Birgivî Mehmed Efendi, ö. 981/1573. Sahibinin tam komutu: `KOMUT-TARIKAT.md`. **Komutun sonunda "İngilizce iptal" denildi: yalnız Türkçesi yapılır.** Kitap yarımken yayınlanmaz.

## Durum
- Plan: 212 ünite, 70.969 kelime. İlk ünite gösterildi, sahibi ONAYLADI. Bitene kadar durmadan yazılır; "devam" beklenmez, ara rapor verilmez.
- Yazılan ünite: 212 / 212 (hata 0, fark 0).
- İki okuma, mukaddime, ünite başlıkları, site kayıtları, PDF (1127 sayfa, hepsine bakıldı) ve README bitti. Kalan: dene.py sonucu, sürüm artırma, yayın, canlı kontrol, rapor.
- İtikad faslının (15–21) sitedeki Akaid-i Nesefî dersine bağlanması istendi; sitede numaralı böyle bir ders bulunamadı (`cakaid` başka kitaptır). Sonunda yeniden bakılır, yoksa sahibine bildirilir.

## Sahibinin onaydan sonraki sözleri (bağlayıcı)
1. Şerh yalnız gerektiği yerde ve kısa; kitap çok uzun sürmesin.
2. Kendinden hadis ve âyet eklenmez (yalnız müellifin metnindekilerin yeri gösterilir).
3. Terim izahı yalnız gereken yerde; ünite başına bir iki soru, çok konmaz.

## Usul
- `k:` ancak gerekince ve dipnotlu; şerhsiz öbek serbesttir. `oz:` 2–3, `s:` 1–2.
- Hadisin yeri tercümede: `(Buhârî [2697], Müslim [4492])`; depoda numarası yoksa kaynak adı + `[[dip s|…|ibare]]`. Âyet yeri taslakta `@@`.
- Taslaktan üniteye: `tarikat-hazir.py <çıktı klasörü> ILK SON` (harekesi kaynaktan) → taslak → `tarikat-ac.py` → `tarikat-kur.py` → `tarikat-serh.py --fark`. Kurulan ünite sonradan doğrudan `tarikat-unite/NN.txt` içinde düzeltilir.

## Çalışma sırası (depo kökünden, KAY = kaynak klasörü)
1. Kaynaklar: `python3 tools/medreseler/kaynak/tarikat-indir.py had mug zuh ihy kus sif red`; Halep dizgisi `$KAY/hlp.json` ({sayfa: {m: metin, d: dipnot}}): archive.org'daki .rar içindeki .bok, mdb-export ile açılır.
2. Metin: `tarikat-metin.py plan kur` (tarikat-duzelt.txt, tarikat-plan.txt → tarikat.txt).
3. Ünite: `tarikat-unite/NN.txt` → `tarikat-coz.py NN` → `tarikat-kur.py` (hata 0) → `tarikat-serh.py --fark` (fark 0).
4. PDF: `tarikat-pdf.py`; telefon: `isarat-yardim/tel.py`.
5. Nablusî'nin dizgisi yoktur; görüntüden okunan yerler `tarikat-el-kaynak.txt`'ye yazılır.

## Plan (başlıklar yazarken düzeltilebilir)
| Ünite | Bahis | Kelime | Halep s. |
|---|---|---|---|
| 1 | Dîbâce: kitabın yazılış sebebi | 264 | 12–13 |
| 2 | Kitap’a sarılmak (1): âyetler ve ilk hadisler | 332 | 14–16 |
| 3 | Kitap’a sarılmak (2): Kur’an hakkındaki hadisler | 328 | 16–18 |
| 4 | Sünnet’e sarılmak (1): âyetler ve İrbâz hadisi | 377 | 18–19 |
| 5 | Sünnet’e sarılmak (2): Resûlullah’ın hükmü Allah’ın hükmü gibidir | 397 | 19–21 |
| 6 | Sünnet’e sarılmak (3): hidayete çağırmak ve sünneti diriltmek | 404 | 21–23 |
| 7 | Bid‘at (1): hadisler ve bid‘atın mânası | 367 | 24–25 |
| 8 | Bid‘at (2): itikadda, ibadette ve âdette bid‘at | 362 | 25–28 |
| 9 | Bid‘at (3): Kitap ve Sünnet’in yeterliliği, ilham | 325 | 28–29 |
| 10 | Bid‘at (4): tasavvuf büyüklerinin sünnete bağlılığı | 337 | 29–31 |
| 11 | Amelde orta yol (1): âyetler ve üç sahâbînin hadisi | 373 | 32–33 |
| 12 | Amelde orta yol (2): kolaylık hadisleri | 274 | 33–34 |
| 13 | Amelde orta yol (3): Abdullah b. Amr hadisi ve fakihlerin sözleri | 446 | 34–36 |
| 14 | Amelde orta yol (4): çok ibadet edenler hakkındaki haberlerin izahı | 381 | 37–38 |
| 15 | İtikad (1): Allah’ın sıfatları, kabir ve âhiret | 359 | 39–40 |
| 16 | İtikad (2): iman, büyük günah, peygamberler ve melekler | 316 | 40–42 |
| 17 | İtikad (3): imâmet, sahâbe ve küfür sayılan sözlerin başı | 336 | 42–44 |
| 18 | İtikad (4): Tatarhâniyye’den küfür sözleri | 329 | 44–45 |
| 19 | İtikad (5): tekfir edilen fırkalar | 342 | 45–46 |
| 20 | İtikad (6): Ehl-i sünnet yakîni ve sahâbenin fazileti | 335 | 46–48 |
| 21 | İtikad (7): sahâbe hakkındaki hadisler | 344 | 48–50 |
| 22 | Öğrenilmesi emredilen ilimler: farz-ı ayn ve farz-ı kifâye | 375 | 50–52 |
| 23 | Yasaklanan ilimler (1): kelâm ve yıldız ilmi | 308 | 53–54 |
| 24 | Yasaklanan ilimler (2): yıldız ilminin haram olan kısmı | 287 | 54–56 |
| 25 | Mendup ilimler (1): faziletler, tıp | 341 | 56–58 |
| 26 | Mendup ilimler (2): tedavi ve tevekkül | 329 | 58–60 |
| 27 | İlmin fazileti (1): âyetler ve ilk hadisler | 330 | 60–62 |
| 28 | İlmin fazileti (2): hadisler | 322 | 62–64 |
| 29 | İlmin fazileti (3): Muâz hadisi ve sonrası | 345 | 64–65 |
| 30 | İlmin fazileti (4): fakihlerin sözleri | 368 | 65–67 |
| 31 | İlme çalışmak ve ibadetle ilmin karşılaştırılması | 312 | 67–69 |
| 32 | Takvânın fazileti (1): âyetlerin ilk kısmı | 353 | 69–71 |
| 33 | Takvânın fazileti (2): âyetlerin kalan kısmı | 249 | 71–73 |
| 34 | Takvânın fazileti (3): âyetlerden çıkan netice ve hadisler | 297 | 73–74 |
| 35 | Takvânın fazileti (4): hadislerin devamı | 346 | 74–76 |
| 36 | Takvânın lugat ve şeriat mânası | 395 | 76–78 |
| 37 | Takvânın işlediği yerler; huyun tarifi ve kaynağı | 463 | 79–81 |
| 38 | Huyun değişmesi, ahlâkın orta noktası ve ilacı | 387 | 81–84 |
| 39 | Kalbin âfetleri; küfür ve kısımları | 407 | 84–87 |
| 40 | Baş olma sevgisi, kınanma korkusu, övülme sevgisi | 364 | 87–89 |
| 41 | Övülme sevgisinin ilacı; iman | 393 | 89–92 |
| 42 | Bid‘at itikadı ve hevâya uymak | 368 | 92–94 |
| 43 | Hevâ (devamı), taklit ve Ehl-i sünnet itikadı | 339 | 94–96 |
| 44 | Riyâ (1): tarifi ve kısımları | 157 | 96–97 |
| 45 | Riyâ (2): riyâ ne ile yapılır? | 411 | 97–99 |
| 46 | Riyâ (3): riyâ kim için yapılır? | 351 | 99–101 |
| 47 | Riyâ (4): riyâ ile istenen şeyler, devamı | 336 | 101–102 |
| 48 | Riyâ (5): gizli riyâ ve alâmetleri | 341 | 103–104 |
| 49 | Riyâ (6): riyânın hükümleri | 390 | 105–107 |
| 50 | Tûl-i emel (1): tarifi ve ölümü anmak | 254 | 107–109 |
| 51 | Tûl-i emel (2): ölümü anma hadisleri | 301 | 109–111 |
| 52 | Uzun emelin kötülüğü; tamah | 358 | 111–113 |
| 53 | Riyâ (7): ihlâs ile riyâ arasında kalan işler, havâtır | 306 | 113–114 |
| 54 | Riyâ (8): hayır ve şer hâtırayı ayırmak, şeytanın hileleri | 355 | 114–116 |
| 55 | Riyâ (9): şeytanın son hileleri ve cevapları | 335 | 116–117 |
| 56 | Riyâ (10): kader vesvesesi ve cüz’î irade | 328 | 117–119 |
| 57 | Riyâ (11): başkalarıyla birlikte ibadet etmek | 376 | 119–121 |
| 58 | Riyâ (12): ameli gizlemek ve göstermek | 375 | 121–123 |
| 59 | Riyâ (13): günahı terk etmek ve örtmek, hayâ | 304 | 123–124 |
| 60 | Riyânın ilacı (1): riyânın zararları | 315 | 125–126 |
| 61 | Riyânın ilacı (2): âyet ve hadisler, ihlâs | 244 | 126–128 |
| 62 | Riyânın ilacı (3): kökünden sökmek ve hâtırayı uzaklaştırmak | 332 | 128–130 |
| 63 | Riyânın ilacı (4): ibadet içinde gelen riyâ, korku ve ümit | 330 | 130–131 |
| 64 | Kibir (1): tarifi, zıddı ve hükmü | 475 | 132–134 |
| 65 | Kibir (2): kısımları ve âfetleri | 282 | 134–136 |
| 66 | Kibir (3): hadisler | 327 | 136–137 |
| 67 | Kibir (4): sebepleri; ilimle kibir | 397 | 137–139 |
| 68 | Kibir (5): âlimin kibri ve ilacı | 376 | 140–142 |
| 69 | Kibir (6): kibir yalnız Allah’a yaraşır | 355 | 142–143 |
| 70 | Kibir (7): ibadet, soy ve güzellikle kibir | 284 | 143–145 |
| 71 | Kibir (8): kuvvet, mal ve taraftarla kibir | 245 | 145–146 |
| 72 | Kibir (9): alâmetleri | 350 | 146–147 |
| 73 | Tevazu: sebepleri, faydaları ve fazileti | 412 | 147–149 |
| 74 | Ucub: kendini beğenme | 298 | 149–151 |
| 75 | Hased (1): tarifi, zıddı ve hükmü | 319 | 151–153 |
| 76 | Hased (2): ihtiyarda olmayan hased | 312 | 153–154 |
| 77 | Hased (3): gıpta ve gayret | 345 | 154–155 |
| 78 | Hased (4): zararları | 338 | 156–157 |
| 79 | Hased (5): ilim ve amelle ilacı | 176 | 158–158 |
| 80 | Hased (6): sebepleri ve kökünden ilacı | 314 | 158–160 |
| 81 | Kin (1): tarifi ve hükmü | 193 | 160–161 |
| 82 | Kin (2): zararları; başkasının belasına sevinmek ve dargınlık | 359 | 161–163 |
| 83 | Kin (3): sebebi; gazap, korkaklık ve atılganlık | 380 | 163–165 |
| 84 | Gazap (1): zararları ve öfkeyi yutmanın faydaları | 370 | 165–167 |
| 85 | Gazap (2): öfkenin ilacı | 366 | 167–169 |
| 86 | Ahde vefasızlık, hıyanet ve sözden dönmek | 337 | 169–171 |
| 87 | Gazabın câhilce sebepleri | 286 | 171–172 |
| 88 | Hilim (1): hilmin faydaları | 194 | 172–174 |
| 89 | Hilim (2): yumuşaklığın faydaları ve hilmi kazanmak | 281 | 174–175 |
| 90 | Sûizan (1): tarifi ve hükmü | 381 | 175–177 |
| 91 | Sûizan (2) ve hüsnüzan; uğursuz sayma | 390 | 178–180 |
| 92 | Fal; cimrilik ve israfın tarifi | 346 | 180–182 |
| 93 | Cömertlik ve îsâr | 328 | 182–184 |
| 94 | Cimrilik: zararları, mal sevgisinin sebebi ve ilacı | 416 | 184–186 |
| 95 | Dünya sevgisi (1): kötülüğü | 358 | 186–188 |
| 96 | Dünya sevgisi (2): neticeleri; hırs ve zühd | 426 | 188–191 |
| 97 | Fakirliğin fazileti | 314 | 191–192 |
| 98 | İsraf (1): kötülüğü | 264 | 192–194 |
| 99 | İsraf (2): israfın niçin kötü olduğu | 391 | 194–196 |
| 100 | İsraf (3): kısımları | 420 | 196–198 |
| 101 | İsraf (4): yemekte ve meskende israf | 382 | 198–200 |
| 102 | İsraf (5): sadakada israf olur mu? | 283 | 200–201 |
| 103 | İsraf (6): sadaka hakkındaki hadisler | 283 | 201–203 |
| 104 | İsraf (7): ilacı ve sebepleri; tembellik | 327 | 203–205 |
| 105 | Acelecilik | 300 | 205–207 |
| 106 | Teennî ve erteleme; katı kalplilik | 221 | 207–208 |
| 107 | Hayâsızlık ve hayâ | 265 | 208–209 |
| 108 | Sabırsızlık, nankörlük ve kadere kızmak | 357 | 209–212 |
| 109 | Sebeplere bağlanmak; fâsıkları sevmek | 350 | 212–214 |
| 110 | Âlimlere ve sâlihlere buğz; Allah’a karşı cüret | 376 | 214–216 |
| 111 | Ümit ve korku hakkındaki haberler | 394 | 216–218 |
| 112 | Ye’s ve dünya için üzülmek | 342 | 218–220 |
| 113 | Dünya işinden korkmak | 337 | 220–221 |
| 114 | Musibete sabır; hile ve aldatma | 373 | 221–223 |
| 115 | Fitne, müdâhene, insanlarla ünsiyet ve hafiflik | 413 | 223–226 |
| 116 | İnat, isyankârlık, kendini övme, nifak ve öbürleri | 379 | 226–228 |
| 117 | Kalbin âfetlerinin toplamı; güzel huyların sayılması | 356 | 228–231 |
| 118 | Güzel huyların toplamı; hikmet ve şecaatin dalları | 352 | 231–233 |
| 119 | İffet ve adaletin dalları | 322 | 233–235 |
| 120 | Kötü huylardan sakınma: ucub ve kibirden kurtulmak | 402 | 235–237 |
| 121 | Dili korumanın vâcip oluşu (1) | 328 | 237–239 |
| 122 | Dili korumanın vâcip oluşu (2): hadisler | 311 | 239–241 |
| 123 | Dilin âfetlerinin taksimi; küfür sözü ve hata | 195 | 241–242 |
| 124 | Yalan (1): hükmü ve iftira | 343 | 242–244 |
| 125 | Yalan (2): Allah’a ve Resûlü’ne iftira | 367 | 244–247 |
| 126 | Yalan (3): câiz olduğu yerler ve ta‘riz | 384 | 247–249 |
| 127 | Gıybet (1): tarifi ve hükmü | 402 | 249–251 |
| 128 | Gıybet (2): gıybet sayılmayan sözler | 231 | 251–253 |
| 129 | Gıybet (3): kısımları ve tevbesi; nemîme | 296 | 253–255 |
| 130 | Alay ve lânet | 349 | 255–258 |
| 131 | Sövme, fuhuş söz, ayıplama ve ölüye ağıt | 333 | 258–260 |
| 132 | Mirâ, cedel ve husumet | 415 | 260–262 |
| 133 | Gınâ (1): Kur’an’ı ve ezanı tegannî ile okumak | 388 | 263–265 |
| 134 | Gınâ (2): fakihlerin sözleri | 335 | 265–268 |
| 135 | Sır saklamamak ve bâtıla dalmak | 234 | 268–269 |
| 136 | İnsanlardan mal ve menfaat istemek | 418 | 269–272 |
| 137 | Allah’ın zâtını ve kapalı meseleleri sormak; ifade hataları | 301 | 272–274 |
| 138 | Sözde hata: dua ve hitap lafızları | 309 | 274–277 |
| 139 | Sözlü nifak | 251 | 277–278 |
| 140 | İki dillilik ve kötü şefaat | 326 | 278–281 |
| 141 | Kötülüğü emretmek ve iyilikten men etmek | 317 | 281–282 |
| 142 | Emr-i bi’l-ma‘rûfun hükmü | 287 | 283–284 |
| 143 | Kaba söz, ayıp araştırmak, âlimin yanında söze başlamak | 402 | 284–287 |
| 144 | Ezan, namaz ve hutbe sırasında konuşmak | 301 | 287–289 |
| 145 | Helâda ve cimada konuşmak; beddua ve mescitte dünya kelâmı | 362 | 289–291 |
| 146 | Kötü lakap, yemîn-i gamûs ve Allah’tan başkasına yemin | 300 | 291–293 |
| 147 | Allah’tan başkasına yemin (devamı) ve çok yemin | 277 | 293–295 |
| 148 | Emirlik, kadılık ve vakıf idaresi istemek | 346 | 295–297 |
| 149 | Vasîlik istemek; kendine beddua ve ölümü temenni | 365 | 297–299 |
| 150 | Özrü kabul etmemek; Kur’an’ı reyiyle tefsir | 412 | 300–302 |
| 151 | Mümini korkutmak, sözünü kesmek, emre karşılık vermek | 249 | 302–303 |
| 152 | Helâli haramı soruşturmak; gizli konuşma ve selâm | 360 | 303–306 |
| 153 | Günah olan işe izin vermek | 397 | 306–308 |
| 154 | Mizah ve övmek (1) | 384 | 309–311 |
| 155 | Övmenin şartları | 402 | 311–313 |
| 156 | Şiir, secî ve fesahat | 215 | 313–314 |
| 157 | Mâlâyânî ve fazla söz | 322 | 314–316 |
| 158 | Muamele ve ibadet sözleri; âfetleri | 326 | 317–318 |
| 159 | Susmanın âfetleri (1) | 299 | 319–320 |
| 160 | Susmanın âfetleri (2): izin istemek, aksırana dua ve selâm | 280 | 321–322 |
| 161 | Dilin âfetlerinin toplamı ve susmanın fazileti | 452 | 322–324 |
| 162 | Kulağın âfetleri | 478 | 325–327 |
| 163 | Gözün âfetleri (1): haram bakış | 387 | 327–330 |
| 164 | Gözün âfetleri (2): bakmanın câiz olduğu yerler | 377 | 330–334 |
| 165 | Elin âfetleri (1) | 247 | 334–336 |
| 166 | Elin âfetleri (2): suret yapmak ve oyunlar | 304 | 336–338 |
| 167 | Elin âfetleri (3): mescitte, silahta ve yazıda | 310 | 338–340 |
| 168 | Elin âfetleri (4): yüzük, rüşvet ve öbürleri | 407 | 341–343 |
| 169 | Karnın âfetleri (1): haram ve şüpheli lokma | 338 | 343–345 |
| 170 | Karnın âfetleri (2): tokluğun kötülüğü | 302 | 345–347 |
| 171 | Karnın âfetleri (3): yemek âdâbı | 297 | 347–350 |
| 172 | Karnın âfetleri (4): içmek âdâbı ve terk edilenler | 273 | 350–351 |
| 173 | Fercin âfetleri (1) | 225 | 352–353 |
| 174 | Fercin âfetleri (2): yolda ve gölgede abdest bozmak | 267 | 353–356 |
| 175 | Ayağın âfetleri (1) | 322 | 356–358 |
| 176 | Ayağın âfetleri (2): zalimlerin kapısına gitmek | 254 | 358–360 |
| 177 | Ayağın âfetleri (3): yapılması gerekeni terk etmek | 307 | 360–362 |
| 178 | Bütün bedenin âfetleri (1) | 382 | 362–364 |
| 179 | Bütün bedenin âfetleri (2): avret, ipek ve dokunmak | 371 | 364–366 |
| 180 | Bütün bedenin âfetleri (3): akrabayla bağı koparmak | 363 | 366–369 |
| 181 | Bütün bedenin âfetleri (4): karı koca hakları ve halvet | 397 | 369–371 |
| 182 | Bütün bedenin âfetleri (5): kaçan köle ve komşu hakkı | 360 | 371–374 |
| 183 | Bütün bedenin âfetleri (6): kötü arkadaş ve oturma yerleri | 279 | 374–376 |
| 184 | Bütün bedenin âfetleri (7): sihir, muska ve öbürleri | 367 | 376–378 |
| 185 | Bütün bedenin âfetleri (8): dövme, saç ve sakal | 347 | 378–381 |
| 186 | Bütün bedenin âfetleri (9): uyku ve yolculuk | 380 | 381–384 |
| 187 | Bütün bedenin âfetleri (10): namaz ve hac terki | 373 | 384–386 |
| 188 | Bütün bedenin âfetleri (11): borç, hibe ve alışveriş | 348 | 386–388 |
| 189 | Bütün bedenin âfetleri (12): yazıya hürmet ve kalanları | 327 | 388–390 |
| 190 | Bedenin âfetlerinin toplamı | 263 | 390–391 |
| 191 | Sâlike üç tavsiye: itikad, ilm-i hâl ve takvâ | 366 | 391–393 |
| 192 | Takvâdan sanılan işler; temizlikte aşırılığın başı | 154 | 394–394 |
| 193 | Temizlikte aşırılık (1): Resûlullah’ın ve ilk asırların hâli | 347 | 394–396 |
| 194 | Temizlikte aşırılık (2): hadislerin devamı | 325 | 396–398 |
| 195 | Temizlikte aşırılık (3): sahâbenin hâli | 320 | 398–399 |
| 196 | Hanefî imamlarının sözleri (1) | 397 | 399–401 |
| 197 | Hanefî imamlarının sözleri (2): ayakkabı, elbise ve kap | 406 | 401–403 |
| 198 | Hanefî imamlarının sözleri (3): hayvan artıkları ve kuyular | 399 | 403–405 |
| 199 | Hanefî imamlarının sözleri (4): sular | 418 | 405–407 |
| 200 | Vesvesenin kötülüğü ve âfetleri | 255 | 408–409 |
| 201 | Vesvesenin ilacı | 299 | 409–410 |
| 202 | Suyun temizliğinde mezhepler (1): Zâhiriyye ve Mâlik | 315 | 411–412 |
| 203 | Suyun temizliğinde mezhepler (2): Şâfiî ve delilleri | 248 | 412–413 |
| 204 | Suyun temizliğinde mezhepler (3): Hanefîler | 368 | 413–416 |
| 205 | Temizlikte asıl kaide (1): galip zan | 299 | 416–417 |
| 206 | Temizlikte asıl kaide (2): gayrimüslimlerin kapları | 344 | 417–418 |
| 207 | Vazife ehlinin yemeğinden sakınmak (1) | 313 | 419–420 |
| 208 | Vazife ehlinin yemeğinden sakınmak (2): galip zan ve para | 300 | 420–421 |
| 209 | Vazife ehlinin yemeğinden sakınmak (3): geçimin düzeni | 305 | 421–422 |
| 210 | Vazife ehlinin yemeğinden sakınmak (4): arazi ve haraç | 315 | 422–424 |
| 211 | Vazife ehlinin yemeğinden sakınmak (5): arazinin alım satımı | 355 | 425–427 |
| 212 | İbadet sanılan bid‘atlar ve kitabın sonu | 174 | 427–428 |
