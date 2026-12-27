# Fethu bâbi'l-inâye (fethbab) — nerede kalındı

Dal: `claude/sira-fethbab`. Üç cilt; cilt bitip iki defa okununca `main`'e yayınlanır, yarım cilt yayınlanmaz.

## Dosyalar (`tools/medreseler/kaynak/fethbab/`)
- `metin-<cilt>.txt`: Şâmile 1141'den kurulan Arapça (`metin-kur.py`); `%%` en-Nukāye, öbür satırlar şerh. Elle değiştirilmez; düzeltme `metin-duzelt.txt`'ye yazılır.
- `unite/C-NNN.txt`: üniteler (biçim `kur.py` başında). Arapça `a: > son kelimeler` ile gelir.
- `kur.py` (derleme; şerh parantezleri en-Nukāye ile kelime kelime karşılaştırılır, her dipnot ibaresi sayfasında aranır) → `fark.py` (OpenITI kopyasıyla fark; açıklanmayan 0 olmalı) → `../../fethbab_pdf.py`.
- `terimler.txt`, `notlar.txt` (nüsha farkları, sorular), `kaynak.json` (dipnot adları).

## Metin alma
Üç cildin bütün sayfaları `indir.py` ile indirildi ve `yardimci/sm-1.tar.gz` içinde saklandı; yeniden indirme gerekmez. `metin-kur.py` sitedeki hemze hatasını (`يجزاء`) kendisi düzeltir. Nâşirin eklediği ayraç "PARANTEZ METİNDE YOK" diye çıkar; `ayrac2.py cilt/sayfa 'ayraç içinin başı'` düzeltmeyi `metin-duzelt.txt`'ye yazar.

## Nüshalar
Şâmile 1141, OpenITI ShamAY0033181, archive.org `fathbab3inaya` ve `fath_bab_inayah`: dördü de aynı neşirdir (Dârü'l-Erkam, Beyrut 1418/1997). Bağımsız şahit: neşrin dipnotlarındaki yazma ve eski baskı farkları; hutbe için Kefevî, Ketâib 3/391–392.

## Durum

| Ünite | Konu | Sayfa | Yazıldı | Birinci okuma | İkinci okuma |
|---|---|---|---|---|---|
| 1-001 | Ali el-Kārî'nin mukaddimesi | 1/31–35 | evet | yapıldı (26.12) | yapıldı (26.12) |
| 1-002 | en-Nukāye'nin hutbesi | 1/35–40 | evet | yapıldı (26.12) | yapıldı (26.12) |
| 1-003 | Abdestin farzları | 1/41–46 | evet | yapıldı (26.12) | yapıldı (26.12) |
| 1-004 | Sünnetler: besmele, eller, misvak | 1/46–49 | evet | yapıldı (26.12) | yapıldı (26.12) |
| 1-005 | Mazmaza, hilâlleme, teslîs | 1/50–53 | evet | yapıldı (26.12) | yapıldı (26.12) |
| 1-006 | Mesh, niyet, tertip, vilâ, müstehaplar | 1/53–57 | evet | yapıldı (26.12) | yapıldı (26.12) |
| 1-007 | Edepler, mekruhlar, abdesti bozan çıkışlar | 1/58–62 | evet | yapıldı (26.12) | yapıldı (26.12) |
| 1-008 | Kusma, uyku, bayılma | 1/62–68 | evet | yapıldı (26.12) | yapıldı (26.12) |
| 1-009 | Kahkaha, dokunma | 1/68–71 | evet | yapıldı (26.12) | yapıldı (26.12) |
| 1-010 | Guslün farzları ve sünnetleri | 1/71–75 | evet | yapıldı (26.12) | yapıldı (26.12) |
| 1-011 | Guslü gerektirenler, sünnet gusüller | 1/75–81 | evet | yapıldı (26.12) | yapıldı (26.12) |
| 1-012 | Suların kısımları | 1/81–87 | evet | yapıldı (26.12) | yapıldı (26.12) |
| 1-013 | Suda ölen canlı, sıkılmış ve kullanılmış su | 1/87–90 | evet | yapıldı (26.12) | yapıldı (26.12) |
| 1-014 | Tabaklama; ölü hayvanın parçaları | 1/90–94 | evet | yapıldı (26.12) | yapıldı (26.12) |
| 1-015 | Kuyunun boşaltılması | 1/95–98 | evet | yapıldı (26.12) | yapıldı (26.12) |
| 1-016 | Kuyuya düşenler, necis sayılma vakti | 1/98–101 | evet | yapıldı (26.12) | yapıldı (26.12) |
| 1-017 | Temiz ve necis artık | 1/101–104 | evet | yapıldı (26.12) | yapıldı (26.12) |
| 1-018 | Mekruh ve şüpheli artık, ter | 1/104–108 | evet | yapıldı (26.12) | yapıldı (26.12) |
| 1-019 | Teyemmüm: mahiyeti ve özürler | 1/108–112 | evet | yapıldı (26.12) | yapıldı (26.12) |
| 1-020 | Teyemmümün yapılışı, neyle ve niyeti | 1/112–116 | evet | yapıldı (26.12) | yapıldı (26.12) |
| 1-021 | Teyemmümün vakti, bozulması, suyun aranması | 1/116–121 | evet | yapıldı (26.12) | yapıldı (26.12) |
| 1-022 | Mestler üzerine mesh | 1/121–124 | evet | yapıldı (26.12) | yapıldı (26.12) |
| 1-023 | Meshin şartı, sargı, sarık | 1/124–128 | evet | yapıldı (26.12) | yapıldı (26.12) |
| 1-024 | Meshin süresi, bozulması, yırtık | 1/128–132 | evet | yapıldı (26.12) | yapıldı (26.12) |
| 1-025 | Hayız: tarif, süre, temizlik | 1/132–138 | evet | yapıldı (26.12) | yapıldı (26.12) |
| 1-026 | Hayızlının sakınacakları | 1/138–143 | evet | yapıldı (26.12) | yapıldı (26.12) |
| 1-027 | Hayzın kesilmesi, nifas | 1/143–146 | evet | yapıldı (26.12) | yapıldı (26.12) |
| 1-028 | İstihâza ve özür sahipleri | 1/146–150 | evet | yapıldı (26.12) | yapıldı (26.12) |
| 1-029 | Necâsetin giderilmesi, meni | 1/151–155 | evet | yapıldı (26.12) | yapıldı (26.12) |
| 1-030 | Mest, yer; hafif ve ağır necâset | 1/156–162 | evet | yapıldı (26.12) | yapıldı (26.12) |
| 1-031 | Affedilen miktar, öteki temizlenmeler | 1/162–165 | evet | yapıldı (26.12) | yapıldı (26.12) |
| 1-032 | İstincâ | 1/165–170 | evet | yapıldı (26.12) | yapıldı (26.12) |
| 1-033 | Kıble ve helâ âdâbı | 1/170–174 | evet | yapıldı (26.12) | yapıldı (26.12) |
| 1-034 | Namaz vakitleri: sabah ve öğle | 1/175–179 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-035 | İkindi, akşam, yatsı, vitir; cem | 1/179–184 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-036 | Müstehap vakitler | 1/184–188 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-037 | Üç vakit; hutbe sırasında namaz | 1/188–192 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-038 | Nâfilenin mekruh olduğu vakitler; vaktin sonunda ehil olan | 1/192–197 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-039 | Ezan: meşruiyeti, hükmü, vakti | 1/198–202 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-040 | Ezan ve kāmetin okunuşu | 1/202–206 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-041 | İcabet, tesvîb, geçmiş namaz, mekruhlar | 1/206–211 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-042 | Namazın şartları | 1/212–215 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-043 | Avretin sınırları | 1/215–219 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-044 | Kıble, elbise bulamayan, niyet | 1/220–224 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-045 | Namazın kılınışı: tahrîme, kıyam ve kıraat farzı | 1/225–227 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-046 | Rükû, secde, son oturuş ve namazdan çıkış | 1/227–231 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-047 | Namazın vâcipleri: Fâtiha, sûre, tertip, ilk oturuş, teşehhüt, selâm | 1/231–234 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-048 | Vâcipler: rükünleri tam yapmak, açıktan ve gizli okumak | 1/234–237 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-049 | Sünnetler: iftitah tekbiri ve elleri kaldırmak | 1/237–241 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-050 | Arapçadan başka dille kıraat, okuma hataları ve elleri bağlamak | 1/241–243 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-051 | Sübhâneke, istiâze ve besmelenin yeri | 1/244–246 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-052 | Besmele: Kur’an’dan oluşu ve gizli okunması | 1/246–250 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-053 | Besmelenin gizliliği, Fâtiha ve âmin | 1/250–252 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-054 | Rükû | 1/253–255 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-055 | Rükûdan kalkış ve ellerin kaldırılması | 1/255–258 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-056 | Secdeye varış ve secdenin şekli | 1/258–260 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-057 | Secde edilecek yer, kadının secdesi ve secdeden kalkış | 1/260–264 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-058 | İlk oturuş ve teşehhüt | 1/264–267 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-059 | Son oturuş: salavat, dua ve selâm | 1/267–270 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-060 | Açıktan ve gizli okuma | 1/270–273 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-061 | Sünnet olan kıraat miktarı | 1/273–274 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-062 | İmama uyanın kıraati | 1/274–278 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-063 | Cemaatle namazın hükmü | 1/278–280 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-064 | İmamlığa en lâyık olan | 1/280–282 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-065 | İmamlığı mekruh olanlar ve kadınların cemaati | 1/282–284 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-066 | Kimin kime uyacağı: uyulması câiz olanlar | 1/285–286 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-067 | Uyulması câiz olmayanlar | 1/286–289 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-068 | İmamın namazı uzatmaması ve safların düzeni | 1/289–291 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-069 | Kadının erkekle aynı hizada durması | 1/291–294 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-070 | Namazda abdesti bozulanın hâli | 1/294–297 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-071 | Binaya engel olan hâller ve on iki mesele | 1/297–299 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-072 | Namazı bozan söz ve selâm | 1/299–302 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-073 | İnleme, ağlama, öksürük, cevap ve imama hatırlatma | 1/302–304 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-074 | Namazı bozan işler: necis yere secde, dünya duası, yeme ve çok amel | 1/304–305 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-075 | Namazın mekruhları: huşûa aykırı hâller | 1/305–307 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-076 | Namazın mekruhları: secde yeri, kollar, saç ve elbise | 1/307–310 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-077 | Namazın mekruhları: imamın yeri, saf ve suretler | 1/310–312 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-078 | Elbise, baş açıklığı, sayma ve mescide dair hükümler | 1/312–315 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-079 | Namaz kılanın önünden geçmek ve sütre | 1/315–318 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-080 | Vitir namazının vâcipliği ve üç rek‘at oluşu | 1/318–321 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-081 | Vitirde kunut | 1/321–324 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-082 | Vitirde kıraat ve sabah namazında kunut | 1/324–327 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-083 | Müekked sünnetler | 1/327–329 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-084 | Müstehap nâfileler ve kuşluk namazı | 1/329–331 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-085 | Nâfilede rek‘at sayısı, kıyamın uzatılması ve şükür secdesi | 1/331–334 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-086 | Başlanan nâfilenin lâzım olması ve kıraatin terki | 1/334–337 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-087 | Binek üzerinde ve oturarak nâfile | 1/337–340 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-088 | Teravih namazı | 1/340–344 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-089 | Güneş ve ay tutulması namazı | 1/344–347 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-090 | Yağmur duası | 1/347–351 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-091 | Cemaate yetişmek için farzı kesmek | 1/351–354 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-092 | Sünnetlerin terki ve kazâsı | 1/354–356 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-093 | Kaçırılan namazların kazâsı ve tertip | 1/357–362 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-094 | Sehiv secdesinin hükmü ve yapılışı | 1/362–365 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-095 | Sehiv secdesini gerektiren şeyler | 1/365–367 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-096 | Oturuşu unutmak ve fazla rek‘at | 1/367–370 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-097 | Namazda şüphe | 1/370–372 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-098 | Tilâvet secdesinin hükmü ve yapılışı | 1/372–375 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-099 | On dört secde âyeti | 1/375–378 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-100 | Secde âyetini işitmek ve namazda okumak | 1/378–382 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-101 | Secde âyetinin tekrarı | 1/382–384 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-102 | Hastanın namazı | 1/384–388 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-103 | Yolculuğun tarifi ve mesafesi | 1/388–391 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-104 | Dört rek‘atlı farzı kısaltmak | 1/391–394 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-105 | Yolcunun ikameti ve namazı tamamlaması | 1/394–396 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-106 | Yolcu ile mukimin birbirine uyması ve vatanın kısımları | 1/396–399 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-107 | Cumanın farzlığı ve vâciplik şartları | 1/399–401 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-108 | Cumanın edasının şartları: şehir ve çevresi | 1/401–404 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-109 | Sultan, vakit ve hutbe | 1/404–407 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-110 | Cemaat, umumi izin ve cuma günü öğle | 1/407–411 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-111 | Cuma ezanı, hutbeyi dinlemek ve hutbenin yapılışı | 1/411–415 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-112 | Bayram namazı ve ramazan bayramında yapılması mendup olanlar | 1/415–419 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-113 | Bayram namazının şartları, vakti ve tekbirleri | 1/419–424 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-114 | Bayram namazının ertelenmesi ve kurban bayramı | 1/424–425 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-115 | Teşrik tekbiri | 1/425–427 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-116 | Ölüm hâlindeki kimseye yapılacaklar | 1/427–429 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-117 | Ölünün yıkanması | 1/429–432 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-118 | Hanût ve kefen | 1/432–437 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-119 | Cenaze namazının farzlığı ve kılınışı | 1/437–440 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-120 | Sevabı bağışlamak ve cenaze tekbirlerinin sayısı | 1/440–443 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-121 | Elleri kaldırmak ve imamın duracağı yer | 1/443–445 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-122 | Cenaze namazını kimin kıldıracağı ve tekrarı | 1/445–447 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-123 | Mescitte ve hazır bulunmayan ölü üzerine cenaze namazı | 1/447–449 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-124 | Cenazeyi taşımak ve arkasından yürümek | 1/449–452 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-125 | Defin: lahid, kabre indirmek ve kabrin şekli | 1/452–455 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-126 | Kabri kapatmak, toprak örtmek ve taziye | 1/455–459 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-127 | Şehit: tarifi, kefeni ve namazı | 1/459–463 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-128 | Yıkanan şehitler, bâğî ve kendini öldüren | 1/463–465 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-129 | Korku namazı | 1/465–470 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-130 | Kâbe’nin içinde, üstünde ve çevresinde namaz | 1/470–474 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-131 | Zekâtın mânâsı ve farzlığı | 1/474–475 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-132 | Zekât kime ve hangi malda farzdır | 1/475–479 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-133 | Ele geçmesi umulmayan mal ve zekâtta niyet | 1/479–481 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-134 | Develerin zekâtı ve zekât mektupları | 1/482–486 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-135 | Yüz yirmiden sonra deve zekâtı | 1/486–488 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-136 | Sığırların zekâtı | 1/488–491 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-137 | Koyun ve keçilerin zekâtı | 1/491–492 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-138 | Atların zekâtı | 1/492–495 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-139 | Otlama, küçük hayvanlar ve alınacak orta mal | 1/495–497 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-140 | Altın ve gümüşün nisabı | 1/497–501 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-141 | Altın ve gümüşte verilecek miktar, karışık maden ve ticaret malı | 1/501–504 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-142 | Zekâtta kıymet vermek; malın helâk olması | 1/504–506 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-143 | Yıl içinde kazanılan mal, altın ile gümüşün birleştirilmesi | 1/506–508 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-144 | Zekâtın önceden verilmesi, ortak sürü, zekâtın zorla alınması | 1/508–510 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-145 | Âşir: yol üzerindeki vergi görevlisi | 1/510–512 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-146 | Harbîden alınan; içki, emanet ve ikinci geçiş | 1/512–513 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-147 | Madenler | 1/513–516 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-148 | İnci, anber, taşlar ve defineler | 1/516–519 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-149 | Balın öşrü | 1/519–521 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-150 | Toprak ürünlerinin öşrü | 1/521–524 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-151 | Öşür ve haraç suları, öşür ve haraç arazileri | 1/524–526 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-152 | Haracın çeşitleri, düşmesi ve kalması | 1/526–529 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-153 | Zekâtın verileceği yerler: kalpleri ısındırılanlar | 1/529–531 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-154 | Fakir, miskin, görevli, mükâteb, borçlu, Allah yolunda olan ve yolcu | 1/531–535 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-155 | Zekâtı mülk ettirmek; yakınlara, eşe ve köleye vermek | 1/535–537 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-156 | Zengine ve Hâşimoğullarına zekât verilmemesi; dilenmenin hükmü | 1/538–540 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-157 | Zimmîye sadaka; zekâtı yanlış kimseye vermek | 1/540–542 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-158 | Fakire ne kadar verileceği ve zekâtın başka beldeye götürülmesi | 1/542–543 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-159 | Fıtır sadakasının miktarı: buğdayda yarım sâ | 1/544–548 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-160 | Sâın ölçüsü | 1/548–549 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-161 | Fıtır sadakası kime vâciptir | 1/550–550 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-162 | Fitrenin kimler için verileceği | 1/550–554 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-163 | Fitrenin vakti | 1/554–555 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-164 | Orucun farz oluşu, tanımı ve çeşitleri | 1/556–557 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-165 | Oruçta niyetin vakti | 1/557–560 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-166 | Niyetin nasıl olacağı | 1/560–561 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-167 | Şek gününde oruç | 1/561–564 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-168 | Hilalin görülmesi ve şahitlik | 1/564–567 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-169 | Bir yerde görülen hilalin başka yerleri bağlaması | 1/567–567 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-170 | Kaza ile kefâreti gerektirenler | 1/568–570 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-171 | Yalnız kazayı gerektirenler | 1/570–572 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-172 | Unutarak yemek, ihtilam ve hacamat | 1/572–575 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-173 | Cünüplük, bakmak, toz ve diş arasındaki kırıntı | 1/575–577 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-174 | Oruçluya mekruh olan ve olmayan şeyler | 1/577–579 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-175 | Sahur, iftar ve orucu müstehap olan günler | 1/579–581 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-176 | Orucu haram ve mekruh olan günler | 1/581–582 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-177 | Oruç tutmamayı mubah kılan mâzeretler | 1/582–585 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-178 | Oruç borcuyla ölen; fidye vasiyeti; başkasının yerine oruç | 1/585–587 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-179 | Başlanan nafile oruç ve yasak günlerde oruç adamak | 1/587–590 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-180 | Ziyafet mâzereti; günün kalanını oruçlu gibi geçirmek; delilik ve bayılma | 1/590–592 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-181 | İtikâf: hükmü, yeri ve orucun şart olması | 1/592–594 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-182 | İtikâfın en azı ve Kadir gecesi | 1/594–595 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-183 | İtikâfta mescitten çıkmak | 1/595–597 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-184 | İtikâfı bozan; kadının itikâfı; itikâf adamak | 1/597–599 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-185 | Hac: mânası, farz oluşu; hür, Müslüman ve mükellef olmak | 1/600–601 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-186 | Haccın farz olması için sıhhat, azık ve binek | 1/601–604 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-187 | Yol emniyeti; kadının mahremi | 1/604–606 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-188 | Haccın ömürde bir defa ve hemen farz olması; çocuğun ve kölenin ihramı | 1/606–608 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-189 | Haccın farzları ve vâcipleri | 1/608–611 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-190 | Haccın sünnetleri; metinde sayılmayan vâcipler | 1/611–615 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-191 | Hac ayları; umrenin hükmü ve vakti | 1/615–618 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-192 | Mîkatlar: nerede ihrama girilir | 1/618–620 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-193 | Mîkatı ihramsız geçmek; mîkatın içinde ve Mekke’de oturanın ihram yeri | 1/620–623 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-194 | İhrama hazırlık: temizlik, elbise, koku ve namaz | 1/623–626 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-195 | Niyet ve telbiye | 1/626–629 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-196 | İhramın yasakları: ilişki, günah, çekişme ve av | 1/629–631 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-197 | İhramlının yüzünü ve başını örtmesi; saç, sakal ve tıraş | 1/631–632 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-198 | İhramlının giyemeyeceği elbise | 1/632–634 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-199 | İhramlıya mubah olanlar; telbiyeyi çok getirmek | 1/634–637 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-200 | Mekke’ye ve Mescid-i Harâm’a giriş | 1/637–639 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-201 | Hacerülesved’i selamlamak | 1/639–642 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-202 | Kudûm tavafı ve Hatîm | 1/642–643 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-203 | Tavafta remel, ıztıbâ ve dua | 1/643–646 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-204 | Rüknülyemânî; tavaf namazı | 1/646–649 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-205 | Safâ ile Merve arasında sa‘y | 1/649–651 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-206 | Mekke’de ihramlı kalmak; hutbeler; Mina’ya çıkış | 1/651–653 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-207 | Arafat’ta öğle ile ikindiyi birleştirmek ve vakfe | 1/653–655 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-208 | Vakfenin vakti ve yeten miktarı | 1/655–656 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-209 | Müzdelife’de akşam ile yatsı | 1/656–659 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-210 | Müzdelife vakfesi | 1/659–660 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-211 | Akabe cemresini taşlamak | 1/660–662 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-212 | Bayram günü taşlamanın vakti; kurban, tıraş ve ihramdan çıkış | 1/662–664 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-213 | Ziyaret tavafı | 1/664–665 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-214 | Teşrik günlerinde taşlama ve Mina’da kalmak | 1/665–667 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-215 | Muhassab’a inmek ve vedâ tavafı | 1/667–670 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-216 | Mültezem ve Mescid-i Harâm’dan ayrılış | 1/670–671 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-217 | Hacda kadınlara ait hükümler | 1/671–672 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-218 | Haccı kaçıran; kurbanlığa gerdanlık takmak | 1/672–673 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-219 | Kırân: hangi hac daha faziletlidir? | 1/673–676 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-220 | Kırânın delilleri; rivayetleri birleştirmek | 1/676–678 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-221 | Kırânın yapılışı; bir tavaf mı, iki tavaf mı? | 1/678–680 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-222 | Kırân kurbanı ve bulamayanın orucu | 1/680–682 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-223 | Temettû haccı | 1/682–684 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-224 | Hedy sürerek temettû | 1/684–685 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-225 | Mekkelinin haccı; temettûun şartları | 1/685–687 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-226 | Bozulan nüsükü sürdürmek; iki nüsüke birden ihram | 1/687–688 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-227 | Cinayetler: koku ve yağ sürünmek | 1/688–690 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-228 | Dikişli giymek ve baş örtmek | 1/690–692 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-229 | Tıraş olmak ve tırnak kesmek | 1/692–694 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-230 | Tavafta abdestsizlik; vâcibi bırakmak ve sırayı bozmak | 1/694–696 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-231 | “Sakıncası yok” hadisi; farz tavafı eksik yahut cünüp yapmak | 1/696–697 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-232 | Sadaka gerektiren cinayetler | 1/697–699 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-233 | Mâzeretle işlenen cinayetin fidyesi | 1/699–700 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-234 | İhramda cinsî münasebet | 1/700–703 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-235 | Avret açık, ters ve binekli tavaf | 1/703–704 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-236 | Av cezası: kimlere, hangi hayvan için gerekir | 1/704–705 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-237 | Av cezasının ödenmesi: hedy, yiyecek, oruç | 1/705–707 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-238 | Avı göstermenin delili; “denk” ne demektir | 1/707–709 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-239 | Avı yaralamak, yumurtasını kırmak; Harem avı | 1/709–710 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-240 | Harem’in ağacı ve otu | 1/710–714 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-241 | Bit ve çekirge; öldürülmesinde ceza olmayanlar | 1/714–718 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-242 | Evcil hayvan kesmek; ihramlının av eti yemesi | 1/718–721 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-243 | Harem’e avla girmek; avı salmak ve satmak | 1/721–723 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-244 | İki ihramlının avı; kırân yapanın cezası; ihramlının kestiği av | 1/723–725 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-245 | Medine avı; Mekke ile Medine’nin fazileti | 1/725–726 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-246 | İhsâr: sebepleri | 1/726–727 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-247 | İhsârda hedy göndermek ve ihramdan çıkmak | 1/727–729 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-248 | İhsârdan sonra kaza; ihsârın kalkması | 1/729–730 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-249 | Bedel hac | 1/731–732 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-250 | Sevap bağışlamak; bedel haccın şartları | 1/732–734 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-251 | Bedel hacda kurbanlar, tazmin ve yolda ölüm | 1/734–737 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-252 | Hedy: hangi hayvan, nerede, ne zaman; etinin yenmesi | 1/737–739 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-253 | Hedye binmek, sağmak; yolda helâk olan yahut kusurlanan hedy | 1/739–741 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 1-254 | Vakfe günü hakkında şahitlik; yürüyerek hac adağı | 1/741–743 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-001 | Nikâh: mânâsı ve hükmü | 2/3–5 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-002 | Akdin sözleri: icap ve kabul | 2/5–6 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-003 | Nikâhta şahitler | 2/6–10 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-004 | Nikâhlanması haram olanlar: nesep, sıhriyet ve süt | 2/10–13 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-005 | Hürmet-i musâhere: zina, dokunma ve bakma | 2/13–15 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-006 | Bir arada nikâhlanamayan kadınlar | 2/16–18 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-007 | Ehl-i kitap, cariye ve ihramlı kadınla nikâh | 2/18–22 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-008 | Zinadan hamile kadının nikâhı; şigār | 2/22–24 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-009 | Sahih olmayan nikâhlar | 2/24–27 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-010 | Müt‘a ve süreli nikâh | 2/27–29 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-011 | Velîler ve denkler: hür kadının kendi nikâhı | 2/30–32 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-012 | Ergin kızın izni | 2/32–35 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-013 | Kızın sözü ve küçüklerin nikâhı | 2/35–39 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-014 | Velîlerin sırası | 2/39–42 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-015 | Denklik: nesep | 2/42–45 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-016 | Denklik: Müslümanlık, hürlük, dindarlık, mal ve meslek | 2/45–48 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-017 | Fudûlînin nikâhı ve tek kişinin akdetmesi | 2/48–50 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-018 | Mehrin en azı | 2/51–52 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-019 | Mehrin tamamı ve sahih halvet | 2/52–55 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-020 | Zifaftan önce boşama: yarım mehir ve müt‘a | 2/55–57 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-021 | Mehir anılmadan yahut geçersiz mehirle nikâh | 2/57–59 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-022 | Kesin olmayan ve şarta bağlanan mehir | 2/59–61 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-023 | Fâsit nikâh ve mehr-i mislin ölçüsü | 2/61–63 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-024 | Mehre kefil olmak; peşin ve ertelenmiş mehir | 2/63–65 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-025 | Gönderilen hediye ve çeyiz | 2/66–66 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-026 | Kölenin ve cariyenin nikâhı | 2/66–68 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-027 | Azat edilen cariyenin muhayyerliği | 2/69–70 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-028 | Azil ve oğlun cariyesi | 2/70–72 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-029 | Kâfirlerin nikâhı | 2/72–74 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-030 | Eşlerden birinin Müslüman olması | 2/74–76 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-031 | Hicret eden kadının nikâhı | 2/76–77 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-032 | Eşlerin dinden dönmesi; dörtten fazla kadınla evliyken Müslüman olmak | 2/77–79 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-033 | Kasm: eşler arasında geceleri bölüştürmek | 2/79–82 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-034 | Süt emmenin haram kılması: miktar ve süre | 2/83–85 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-035 | Süt emmeyle kimlerin haram olduğu | 2/85–87 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-036 | Talâkın mânâsı ve kimin talâkının vâki olduğu | 2/88–91 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-037 | Talâkın sünnete uygun olanı ve bid‘at olanı | 2/91–93 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-038 | Üç talâkı bir arada vermek; hayızda boşayanın dönmesi | 2/93–95 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-039 | Talâkın sayısı kadına göredir | 2/95–96 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-040 | Sarih talâk lafızları | 2/96–98 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-041 | Talâkı kadının bir kısmına izafe etmek; talâkın bir kısmı ve sınır bildirmek | 2/98–100 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-042 | Talâkı yere ve zamana izafe etmek | 2/100–102 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-043 | Boşamamaya bağlanan talâk; “gün” sözü | 2/102–104 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-044 | Zifaftan önce üç talâk; sayı ve parmakla işaret | 2/104–107 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-045 | Talâkı şiddet ve büyüklükle vasıflamak | 2/107–108 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-046 | Kinaye lafızlar | 2/108–111 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-047 | Tefvîz: talâkı kadına yahut başkasına bırakmak | 2/111–113 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-048 | “Seç” ve “işin elindedir” sözleri | 2/113–116 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-049 | Dilemeye bağlanan talâk | 2/116–118 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-050 | Talâkı şarta bağlamak: mülk yahut mülke izafe | 2/118–120 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-051 | Bağlama lafızları; mülkün kalkması; “her … -dıkça” | 2/120–122 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-052 | Şartta ihtilaf; hayız, oruç, doğum ve iki şart | 2/122–124 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-053 | Üçü derhal vermenin bağlamayı bozması; “inşallah” demek | 2/124–125 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-054 | Ölüm hastasının talâkı | 2/125–129 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-055 | Ric‘at: boşanan karısına dönmek | 2/129–132 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-056 | Üç talâktan sonra helâl olma; tahlil | 2/132–136 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-057 | Îlâ: karısına yaklaşmamaya yemin | 2/137–139 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-058 | Süreli ve süresiz îlâ; dille dönüş; “sen bana haramsın” | 2/139–142 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-059 | Hul‘: bedel karşılığı ayrılma | 2/142–145 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-060 | Mal karşılığı talâk; hul‘un hükümleri | 2/145–147 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-061 | Zıhar | 2/147–150 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-062 | Zıhar kefâreti: köle azadı, oruç, yemek yedirmek | 2/150–154 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-063 | Liân: şartları, sıfatı ve ayrılık | 2/154–158 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-064 | Liândan kaçınma, liânın düştüğü yerler, çocuğu reddetme | 2/158–161 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-065 | İnnîn, iğdiş ve kusur sebebiyle ayrılma | 2/162–166 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-066 | İddet: üç hayız, üç ay | 2/166–170 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-067 | İddet: ölüm, cariye ve hamile | 2/170–173 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-068 | İddet: hastanın karısı, hayızdan kesilen, iki iddetin birleşmesi | 2/173–176 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-069 | İhdâd (yas) ve iddetliye dünürlük | 2/176–179 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-070 | İddet bekleyenin evi ve yolculukta iddet | 2/179–181 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-071 | Hadâne: çocuğun bakımı kimindir | 2/181–184 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-072 | Hadâne: erkekler, müddet ve yolculuk | 2/184–187 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-073 | Nesebin sabit olması | 2/187–191 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-074 | Nafaka: kime vâcip olur, ne kadardır | 2/191–194 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-075 | Nafaka: hizmetçi, kocanın âcizliği, geçmiş nafaka | 2/194–198 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-076 | Mesken; gaip kocanın karısına nafaka | 2/198–200 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-077 | Bâin boşanmışın nafakası: Fâtıma bint Kays hadisi | 2/200–203 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-078 | Çocukların nafakası ve emzirme | 2/203–205 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-079 | Usulün ve mahrem akrabanın nafakası | 2/205–208 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-080 | Din farkı, gaip oğulun malı, geçen nafaka | 2/208–212 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-081 | Azat etmek: mânâsı, fazileti ve sarih lafızları | 2/213–215 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-082 | Azat etmek: kinâye lafızlar ve mahrem akrabaya mâlik olmak | 2/215–219 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-083 | Hamlin tâbi oluşu; kölenin bir kısmını azat etmek | 2/219–222 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-084 | Kapalı azat etme ve kura | 2/222–225 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-085 | Azatlığa yemin ve mal karşılığı azat etmek | 2/225–227 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-086 | Tedbîr: ölümden sonra azat etmek | 2/227–230 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-087 | İstîlâd: ümmüveled ve hükümleri | 2/230–234 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-088 | Velâ | 2/234–238 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-089 | Kitabet: mânâsı, akdi ve bedeli | 2/239–242 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-090 | Mükâtebin tasarrufları, âcizliği ve ölümü | 2/242–245 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-091 | Yeminin mânâsı ve üç çeşidi | 2/246–250 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-092 | Yemin lafızları: isimler, sıfatlar ve bağlama | 2/250–253 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-093 | Yemin sayılmayan sözler, yemin harfleri ve istisna | 2/253–255 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-094 | Yemin kefâreti ve helâli haram kılmak | 2/255–260 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-095 | Girmemeye ve oturmamaya yemin | 2/260–264 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-096 | Çıkmamaya, gelmeye ve izne yemin | 2/264–268 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-097 | Yemekte ve içmekte yemin | 2/268–272 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-098 | Hayatla kayıtlanan yeminler, yakın vakit ve katık | 2/272–275 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-099 | Yemekte vasıf ve cins; öğün vakitleri | 2/275–277 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-100 | Niyet, bağlı kalmanın mümkün olması ve süs eşyası | 2/277–280 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-101 | Uyumak, oturmak ve Kâbe’ye yürümek üzerine yemin | 2/280–282 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-102 | Oruç, namaz, doğum, borç ödeme ve koklama üzerine yemin | 2/282–286 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-103 | Konuşmamaya yemin; vekilin işi | 2/286–289 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-104 | Konuşmanın sınırı, gün ve gece, izafet ve vakitler | 2/289–291 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-105 | İlk ve son köle, müjde, kefâret niyeti ve “için” harfi | 2/291–296 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-106 | Satış: mânâsı, meşruiyeti ve lafızları | 2/296–298 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-107 | Îcaptan dönme, akdin bağlayıcılığı ve meclis muhayyerliği | 2/298–301 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-108 | Satılanı ve semeni bilmek; yığın ve arşınla satış | 2/301–304 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-109 | Başağındaki buğdayı ve ağacındaki meyveyi satmak | 2/304–308 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-110 | Şart muhayyerliği: müddeti ve mülke tesiri | 2/308–312 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-111 | Muhayyerliğin kullanılması, düşmesi ve tayin muhayyerliği | 2/312–314 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-112 | Görme muhayyerliği | 2/314–319 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-113 | Ayıp muhayyerliği: ayıbın mânâsı ve ayıp sayılanlar | 2/319–323 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-114 | Geri vermenin mümkün olmaması: eksikliği istemek | 2/323–326 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-115 | Ayıp davası, ayıba rızâ ve iki malın birinde ayıp | 2/326–329 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-116 | Ayıptan berî olma şartı ve sütü biriktirilen hayvan | 2/329–331 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-117 | Bâtıl ve fâsit satış; mülk edinilmeyen ve aldanma bulunan şeyler | 2/331–334 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-118 | Müzâbene, muhâkale, arâyâ ve dokunmakla satış | 2/334–336 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-119 | Otlak, arı, insan ve domuz parçaları, meyte derisi, üst kat | 2/336–339 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-120 | Sattığını daha ucuza geri almak ve kapla tartma | 2/339–342 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-121 | Akdin gerektirmediği şart ve belirsiz vade | 2/342–344 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-122 | Fâsit satışın hükümleri; ölçülenin yeniden ölçülmesi | 2/344–347 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-123 | Mekruh satışlar ve yakınları birbirinden ayırmak | 2/347–350 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-124 | Artırmayla satış ve vefâ satışı | 2/350–351 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-125 | İkāle | 2/351–353 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-126 | Tevliye ve murâbaha | 2/353–355 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-127 | Ribânın mânâsı ve haramlığının delilleri | 2/355–358 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-128 | Ribânın illeti: miktar ve cins | 2/358–359 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-129 | Fazlalık ile vadenin haram olduğu yerler; hayvanla et | 2/359–362 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-130 | Un, yaş hurma, üzüm ve ıslatılmış buğday | 2/362–364 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-131 | Etler, sütler, sirkeler, ekmek ve susam | 2/364–367 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-132 | Efendi ile kölesi ve dârülharpte harbî ile ribâ | 2/367–367 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-133 | Menkulü teslim almadan satmak; semende tasarruf ve vade | 2/368–370 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-134 | Satışa kendiliğinden giren şeyler | 2/370–372 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-135 | Fudûlînin satışı | 2/373–375 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-136 | Selem: meşruluğu ve hangi mallarda olduğu | 2/375–377 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-137 | Selemin sahih olmadığı mallar | 2/377–379 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-138 | Selemin şartları | 2/379–382 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-139 | Selemde borç, tasarruf ve istisnâ‘ | 2/382–384 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-140 | Köpek satışı, zimmî ve saçılan dirhem | 2/384–386 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-141 | Sarf | 2/386–388 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-142 | Şüf‘anın mânâsı ve sahipleri | 2/389–391 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-143 | Şüf‘anın istenmesi | 2/391–394 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-144 | Şüf‘ada hüküm, semen ve ihtilaf | 2/394–396 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-145 | Şüf‘anın bulunduğu ve bulunmadığı yerler | 2/396–398 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-146 | Şüf‘ayı bâtıl kılan şeyler | 2/398–400 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-147 | Kısmetin mânâsı ve taksim eden | 2/400–402 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-148 | Kimin isteğiyle ve neyin taksim edildiği | 2/402–404 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-149 | Mirasın taksimi, keyfiyet ve fesih | 2/404–406 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-150 | Menfaatin nöbetle taksimi | 2/406–408 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-151 | Hibenin mânâsı, sözleri ve teslim almak | 2/409–410 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-152 | Yaygın payın ve bitişik olanın hibesi | 2/410–412 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-153 | Hibede kimin teslim alacağı ve iki kişiye hibe | 2/412–413 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-154 | Hibeden dönmek ve engelleri | 2/413–417 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-155 | Umrâ, rukbâ ve sadaka | 2/417–420 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-156 | İcârenin mânâsı ve menfaatin bilinmesi | 2/421–422 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-157 | Ücretin ne zaman lâzım olduğu | 2/422–426 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-158 | İcâresi câiz olanların kuralları | 2/426–429 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-159 | İcâreyi bozan şeyler ve müddet | 2/429–432 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-160 | Hamam, hacamat ve sütanne ücreti | 2/432–434 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-161 | İbadet karşılığı ücret | 2/434–436 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-162 | Günah karşılığı ücret, yaygın pay ve değirmenci ölçeği | 2/436–439 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-163 | Ortak işçi ve hususi işçi | 2/439–442 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-164 | İcârenin ayıp, muhayyerlik ve özürle feshi | 2/442–444 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-165 | İcârenin ölümle bozulması ve gelecek zamana izafe | 2/444–447 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-166 | Âriyetin mânâsı, lafızları ve emanet oluşu | 2/448–450 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-167 | Âriyeti başkasına vermek ve geri vermek | 2/451–454 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-168 | Araziyi bina, ağaç ve ekin için âriyet vermek | 2/454–455 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-169 | Vedîanın mânâsı ve korunması | 2/456–458 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-170 | Vedîada haddi aşmak, karışmak ve ortak emanet | 2/458–461 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-171 | Gasbın mânâsı ve taşınmazda gasp | 2/462–464 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-172 | Gaspın hükmü, ödeme ve elde edilen kazanç | 2/464–467 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-173 | Gasbedileni değiştirmek ve yırtmak | 2/467–469 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-174 | Gasbedilen araziye bina, boyama, ziyadeler ve menfaatler | 2/469–473 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-175 | Rehnin mânâsı, meşruluğu ve teslimi | 2/474–476 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-176 | Helâk olan rehnin ödenmesi | 2/476–478 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-177 | Rehni korumak, getirmek ve masrafı | 2/478–481 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-178 | Yaygın payın rehni ve neyin karşılığında rehin sahih olur | 2/481–483 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-179 | Rehnin âdil kimseye bırakılması ve satışına vekil | 2/483–485 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-180 | Rehinde tasarruf: Satmak, azat etmek, âriyet vermek | 2/485–488 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-181 | Rehin vermek için âriyet almak ve rehinde cinâyet | 2/488–490 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-182 | Rehnin artışı, değiştirilmesi ve borç bittikten sonra helâki | 2/490–492 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-183 | Kefâletin mânâsı ve nefis kefâletinin kurulması | 2/493–496 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-184 | Nefis kefâletinin hükmü ve sona ermesi | 2/496–498 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-185 | Mala kefâlet: Sahih olması, şarta bağlanması ve hükmü | 2/499–501 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-186 | Kefilin sulhu ve kefâletin sahih olmadığı yerler | 2/501–503 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-187 | Kitabet bedeli, uhde, halâs, haraç ve nevâib | 2/503–505 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-188 | Köleye kefâlet, derek kefilinin davası ve îne satışı | 2/505–507 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-189 | Havâlenin mânâsı, şartları ve borcun geçmesi | 2/508–510 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-190 | Mutlak ve kayıtlı havâle, süftece | 2/510–511 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-191 | Vekâletin mânâsı, meşruluğu, şartı ve davaya vekil kılmak | 2/512–514 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-192 | Akdin hakları kime döner | 2/514–516 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-193 | Satış ve satın almada vekilin tasarrufu | 2/516–518 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-194 | İki vekil, satın almaya emirde bilinmezlik ve ihtilaf | 2/518–522 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-195 | Davaya ve teslim almaya vekil, vekili azletmek | 2/522–524 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-196 | Vekâletin bâtıl olması | 2/524–525 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-197 | Şirketin çeşitleri ve müfâvada şirketi | 2/526–528 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-198 | İnân şirketi, sermaye ve ortağın yetkileri | 2/529–531 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-199 | Sanat ve vücûh şirketleri | 2/532–533 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-200 | Şirketin sahih olmadığı yerler, bâtıl olması ve zekât | 2/534–535 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-201 | Mudârebenin mânâsı, meşruluğu ve hükmü | 2/536–539 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-202 | Mudârebenin şartları ve mudâribin yetkileri | 2/539–541 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-203 | Mudâribin yapamayacakları, nafakası ve başkasına mudârebe vermesi | 2/541–543 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-204 | Mudârebenin bâtıl olması, tasfiyesi ve ihtilaf | 2/543–545 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-205 | Müzâraanın mânâsı ve sıhhatindeki ihtilaf | 2/546–549 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-206 | Müzâraanın şartları ve çeşitleri | 2/549–551 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-207 | Müzâraanın fâsit olması, bâtıl olması ve masrafı | 2/551–553 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-208 | Müsâkāt: ağacı bakıma vermek | 2/554–556 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-209 | Ölü toprağın tarifi ve ihyâ ile mülk edinilmesi | 2/557–559 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-210 | Kuyunun, pınarın, kanalın ve ağacın harîmi | 2/559–560 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-211 | Şirb ve şefe hakkı, nehirleri temizlemek | 2/560–563 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-212 | Şirbde dava, taksim ve tasarruf | 2/563–564 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-213 | Vakfın mânâsı, bağlayıcılığı ve asılları | 2/565–567 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-214 | Vakıfta pay, gelir, velâyet, değiştirme ve ebedîlik şartları | 2/567–569 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-215 | Menkul malın vakfı | 2/569–571 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 2-216 | Vakfın korunması, imarı, eskiyeni ve kiraya verilmesi | 2/571–572 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-001 | Kerâhiyetin mânâsı ve yemenin hükümleri | 3/3–5 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-002 | Altın ve gümüşün kullanılması | 3/5–7 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-003 | Altın çivi ve diş, demir ve taş yüzük, giyinmenin hükmü | 3/7–9 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-004 | İpek giymenin hükmü | 3/9–12 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-005 | Bakmanın hükümleri: avretin sınırı | 3/12–16 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-006 | Eşlerin birbirine bakması, dokunma, azil | 3/16–18 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-007 | İstibrâ ve iki kız kardeş cariye | 3/18–20 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-008 | Öpme, kucaklaşma, musafaha ve eğilme | 3/20–22 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-009 | Bazı satışlar, hayvanları iğdiş etmek, cariyenin yolculuğu | 3/22–23 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-010 | Oyun ve şarkı: tavla, satranç, eğlence | 3/23–25 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-011 | Karaborsacılık ve fiyat koymak | 3/25–27 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-012 | Muâmelelerde ve dinî işlerde haberin kabulü | 3/27–28 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-013 | Mushafın süslenmesi, mescide giriş, gayrimüslimi ziyaret | 3/28–30 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-014 | Dua lafızları, tedavi, münkerden sakındırma, hamam | 3/30–31 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-015 | Kabir, hilâl, gebelik ve ilim öğrenmek | 3/31–33 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-016 | Kazanç, harcama ve dilenme | 3/33–35 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-017 | Zikrin yeri, sahte vecd ve zalimlerin hediyesi | 3/35–37 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-018 | Fıtrat sünnetleri, yarış ve atıcılık | 3/37–39 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-019 | Elbise renkleri ve sarık | 3/39–41 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-020 | Kur’an okuma âdabı, gıybet ve yalan | 3/41–43 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-021 | Selâm ve aksırana dua | 3/43–43 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-022 | Şarap ve tılâ | 3/44–46 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-023 | Helâl içecekler ve fetva | 3/46–50 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-024 | Şarabın sirkeye dönüşmesi, kaplar ve şarap tortusu | 3/50–53 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-025 | Boğazlamanın yeri ve kesilen damarlar | 3/54–56 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-026 | Kesim aletleri ve kesimin mekruhları | 3/56–58 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-027 | Kesen kimsede aranan şartlar | 3/59–60 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-028 | Besmeleyi terk etmek | 3/60–62 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-029 | Besmeleye başka söz eklemek, nahr ve zebh | 3/62–64 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-030 | Yabanileşen hayvan ve ana karnındaki yavru | 3/64–65 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-031 | Yırtıcılar, haşerat, eşek ve at eti | 3/66–67 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-032 | Sırtlan, Arap tavşanı ve deniz hayvanları | 3/67–70 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-033 | Karga, keler, tavşan ve pislik yiyen hayvan | 3/70–72 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-034 | Kurbanın mahiyeti, ortaklık ve vâcip olması | 3/73–74 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-035 | Kurban kesmenin vakti | 3/74–76 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-036 | Kurbanlık hayvan ve ortaklardan birinin ölmesi | 3/76–78 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-037 | Kurban eti, derisi ve kesenin değişmesi | 3/78–80 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-038 | Av hayvanıyla avlanmanın şartları | 3/81–83 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-039 | Av hayvanının eğitilmesi ve ok atmak | 3/83–85 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-040 | Ava diri yetişmek ve ağırlıkla ölen av | 3/85–87 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-041 | Kışkırtma, kesilen uzuv ve iki avcı | 3/87–88 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-042 | Buluntu çocuk: alınması, hürriyeti ve nesebi | 3/89–92 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-043 | Buluntu çocuğun malı ve bulanın yetkisi | 3/92–92 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-044 | Buluntu mal: emanet olması ve şahit tutmak | 3/93–94 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-045 | Buluntu malın ilan edilmesi | 3/94–96 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-046 | Sahibinin gelmesi ve buluntuya harcanan nafaka | 3/96–97 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-047 | Alâmetle teslim, faydalanma ve hayvan bulmak | 3/97–99 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-048 | Kaçak kölenin geri getirilmesi | 3/99–102 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-049 | Mefkūd | 3/103–105 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-050 | Kadılığın şartları, fısk ve rüşvet | 3/106–108 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-051 | Kadılığı istemek ve üstlenmek | 3/108–111 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-052 | Görevi devralmak, yetim malı ve kadının bilgisi | 3/111–112 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-053 | Mahkeme yeri, hediye ve davet | 3/112–114 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-054 | İki hasma eşit davranmak | 3/114–115 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-055 | Borçlunun hapsedilmesi | 3/115–117 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-056 | Kadının kadıya yazısı | 3/117–119 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-057 | Kadının kadılığı ve yerine vekil bırakmak | 3/119–120 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-058 | İçtihada açık meselede hüküm | 3/120–122 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-059 | Yalancı şahitlikle verilen hüküm | 3/122–123 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-060 | Gāib aleyhine hüküm | 3/123–124 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-061 | Hakem tayini | 3/124–125 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-062 | Yakını lehine hüküm, haber ve kadının sözü | 3/125–127 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-063 | Şahitliğin mahiyeti ve gerekliliği | 3/128–129 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-064 | Şahitlerin sayısı | 3/129–131 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-065 | Adalet ve şahitlerin tezkiyesi | 3/131–133 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-066 | Görmeden şahitlik: işitme, yazı ve elde bulundurma | 3/133–135 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-067 | Şahitliği kabul edilenler | 3/135–137 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-068 | Sünnetsiz, hadım, veled-i zina ve memurlar; âmâ, köle ve iftiracı | 3/138–139 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-069 | Töhmet ve fısk sebebiyle reddedilenler | 3/139–142 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-070 | Şahitleri cerhetmek | 3/142–143 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-071 | Şahitliğin davaya uyması ve şahitlerin birbirine uyması | 3/143–145 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-072 | Miras davasında şahitlik | 3/145–145 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-073 | Şahitlik üzerine şahitlik | 3/146–147 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-074 | Yalancı şahit | 3/147–148 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-075 | Şahitlikten dönmek | 3/148–150 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-076 | Fer‘, tezkiye eden, yemin ve kısas şahitlerinin dönmesi | 3/150–151 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-077 | İkrarın mahiyeti ve şartları | 3/152–153 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-078 | Miktarı kapalı ikrarlar | 3/153–154 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-079 | Borç, emanet ve sayı bildiren sözler | 3/154–156 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-080 | Kap ve ekler, ana karnındaki çocuk, muhayyerlik | 3/156–157 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-081 | İkrarda istisna | 3/157–158 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-082 | Hastanın ikrarı | 3/158–160 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-083 | Nesep ikrarı ve ortak borçta ikrar | 3/160–161 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-084 | Davanın tarifi ve sıhhat şartları | 3/162–164 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-085 | Soru, beyyine ve yeminden kaçınma | 3/164–166 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-086 | Yemin verdirilmeyen davalar | 3/166–167 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-087 | Hazır beyyine, kefil ve hasmın yanında bulunma | 3/167–168 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-088 | Yeminin şekli ve ağırlaştırılması | 3/168–169 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-089 | Yeminin konusu, fidyesi ve hakkını ele geçirme | 3/169–171 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-090 | Alıcı ile satıcının karşılıklı yemini | 3/171–173 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-091 | Malın helâkinden sonra ve icârede ihtilaf | 3/173–175 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-092 | Ev eşyasında ihtilaf ve davanın elden savılması | 3/175–176 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-093 | Elinde bulunduranla dışarıdakinin beyyinesi | 3/176–177 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-094 | Nikâh ve satın alma davalarında iki beyyine | 3/177–179 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-095 | Evin hepsi ile yarısı ve yavrulama davası | 3/179–180 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-096 | Elin kime ait olduğu | 3/180–181 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-097 | Satılan cariyenin çocuğunda nesep davası | 3/182–183 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-098 | Kocasının ölüm haberiyle evlenen kadının çocuğu | 3/183–184 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-099 | Sulhun mahiyeti ve cevazı | 3/185–185 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-100 | İkrarla sulh: satış ve icâre gibi olması | 3/185–187 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-101 | Susma ve inkârla sulh | 3/187–188 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-102 | Sulh yapılabilen ve yapılamayan davalar | 3/188–190 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-103 | Vekilin ve fuzûlînin sulhu | 3/190–191 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-104 | Borçtan sulh | 3/191–193 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-105 | Haddin mahiyeti ve zinanın tarifi | 3/194–195 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-106 | Zinanın şahitlikle sabit olması | 3/195–196 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-107 | Zinanın ikrarla sabit olması ve Mâiz hadisi | 3/196–198 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-108 | Dört ikrar şartına itirazlar ve cevapları | 3/198–200 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-109 | İkrar edene telkin ve ikrardan dönme | 3/200–201 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-110 | Muhsan ve ihsanın şartları | 3/201–203 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-111 | Recmin yapılışı | 3/203–206 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-112 | Muhsan olmayanın haddi: değnek | 3/206–208 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-113 | Köleye ve kadına had uygulanması | 3/208–210 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-114 | Değnekle recmin ve sürgünün bir araya getirilmemesi | 3/210–212 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-115 | Hastaya ve hamileye had | 3/212–213 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-116 | Haddi düşüren şüpheler | 3/213–215 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-117 | Şüphe sayılmayan zanlar ve zifaf edilen yabancı kadın | 3/215–216 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-118 | Halifenin durumu ve dârülharpte işlenen zina | 3/216–217 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-119 | Mahremle akit, ücretle zina ve livata | 3/217–218 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-120 | Kazfin tarifi, kazfedilenin ihsanı ve tarizle kazif | 3/219–220 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-121 | Nesebi nefyederek kazif ve haddin miktarı | 3/220–221 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-122 | Kazif haddini isteme hakkı ve bunda galip olan hak | 3/221–223 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-123 | Karşılıklı kazif ve kazif sayılmayan sözler | 3/223–225 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-124 | İçki haddini gerektiren hâller | 3/225–227 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-125 | İçki haddinin miktarı | 3/227–228 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-126 | İçki haddini gerektirmeyen hâller ve üzerinden zaman geçen hadler | 3/228–229 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-127 | İçki haddinde kokunun bulunması şartı | 3/229–230 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-128 | Zaman aşımının ölçüsü ve hadlerin birbirine girmesi | 3/231–231 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-129 | Ta‘zîrin mahiyeti, miktarı ve şiddeti | 3/232–234 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-130 | Ta‘zîri gerektiren ve gerektirmeyen sözler | 3/234–235 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-131 | Had ve ta‘zîrden ölenin hükmü | 3/235–236 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-132 | Hırsızlığın tarifi ve şartları | 3/237–237 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-133 | Hırsızlıkta nisabın miktarı hakkında deliller | 3/237–239 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-134 | Hırsızlığın ikrar ve şahitlikle sabit olması | 3/239–240 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-135 | Birkaç kişinin birlikte çalması | 3/240–241 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-136 | Değersiz ve aslı mübah şeylerin çalınması | 3/241–242 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-137 | Çabuk bozulan yiyecekler ve ağaçtaki meyve | 3/242–243 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-138 | İçkiler, çalgı aletleri, haç ve mescit kapısı | 3/243–243 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-139 | Mushaf, hür çocuk, köle, defter ve köpek | 3/243–244 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-140 | Hıyanet, yağma ve âriyeti inkâr | 3/244–245 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-141 | Kefen soyucunun hükmü | 3/245–245 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-142 | Kamu malı, ortak mal, alacağın dengi ve ikinci defa çalınan mal | 3/245–246 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-143 | Akraba, eş ve efendi malından çalma | 3/246–247 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-144 | Mükâteb, ev sahibi, ganimet, hamam ve girilmesine izin verilen ev | 3/247–248 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-145 | Malın evden çıkarılması ve hırzın bozulması | 3/248–249 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-146 | Yankesicilik, deve katarından çalma ve bekçiyle korunan mal | 3/249–250 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-147 | El kesmeyi gerektiren diğer alma şekilleri | 3/250–250 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-148 | El kesmenin yapılışı | 3/250–251 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-149 | Üçüncü hırsızlıkta hüküm: karşı görüşün delilleri | 3/251–252 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-150 | Üçüncü hırsızlıkta bizim delilimiz: Hz. Ali’nin görüşü | 3/252–253 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-151 | Mal sahibinin davacı olması şartı | 3/254–254 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-152 | El kesme ile tazminin birleşmemesi | 3/254–255 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-153 | Yol kesme ve şartları | 3/255–256 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-154 | Yol kesenlerin cezası ve âyetin hâllere dağıtılması | 3/256–257 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-155 | Yol kesmede beş hâl | 3/257–257 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-156 | Cihadın mahiyeti ve hükmü | 3/258–259 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-157 | Farz-ı kifâye oluşunun delilleri ve savaş emrinin safhaları | 3/259–260 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-158 | Cihadla mükellef olmayanlar, İslâm’a ve cizyeye davet | 3/260–261 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-159 | Savaşta kullanılan vasıtalar ve aralarında Müslüman bulunması | 3/261–262 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-160 | Davet hakkındaki hadisler ve davetin hükmü | 3/262–264 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-161 | Ağaç ve ekinin kesilmesi, ahde vefa | 3/264–264 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-162 | Ganimetten çalma ve uzuv kesme yasağı | 3/264–265 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-163 | Savaşta öldürülmeyecek olanlar | 3/265–266 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-164 | Mushafın ve kadının sefere çıkarılması, savaş masrafı | 3/266–268 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-165 | Düşmanla sulh yapılması ve mal karşılığı sulh | 3/268–269 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-166 | Sulhu bozma, hıyanet ve mürtedle sulh | 3/269–269 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-167 | Harp ehline silah satışı ve sulhta geri verme şartı | 3/269–270 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-168 | Eman vermenin sahih olması ve geçersiz emanlar | 3/270–271 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-169 | Çocuğun, kölenin ve delinin emanı | 3/271–272 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-170 | Kahren fethedilen toprakların hükmü | 3/272–274 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-171 | Esirler hakkında imamın muhayyerliği | 3/274–275 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-172 | Esirleri karşılıksız bırakma ve fidye | 3/275–277 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-173 | Hayvanların yakılması ve ganimetin harp ülkesinde bölünmesi | 3/277–278 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-174 | Harp ülkesinde ganimetten faydalanmak | 3/278–279 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-175 | Harp ülkesinde Müslüman olanın canı ve malı | 3/279–280 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-176 | Süvari ile yayanın payı | 3/280–283 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-177 | Birden çok atı olanın payı | 3/283–284 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-178 | Payda muteber olan vakit ve pay verilmeyenler | 3/284–284 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-179 | Ganimetin beşte birinin bölünmesi | 3/284–285 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-180 | Şâfiî’nin bölüşü, akıncıların aldığı ve nefel | 3/285–286 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-181 | Seleb ve kimin hakkı olduğu | 3/286–287 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-182 | Selebin nefel olduğunun delilleri | 3/287–289 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-183 | Kâfirlerin mal ele geçirmesi | 3/289–290 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-184 | Mülk edinilemeyenler ve malını bulan | 3/290–291 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-185 | Düşmandan geri alınan mal hakkında hadisler | 3/291–292 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-186 | Düşman kölesinin İslâm’a girip bize gelmesi | 3/292–293 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-187 | Harp ülkesinde tâcir, İslâm ülkesinde emanlı | 3/293–294 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-188 | Sulhla konulan cizye | 3/294–295 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-189 | Cizyenin miktarları | 3/295–296 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-190 | Cizye kimlerden alınır | 3/296–297 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-191 | Cizye konulmayanlar: Arap putperesti ve mürted | 3/297–298 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-192 | Cizyeden muaf olanlar | 3/298–298 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-193 | Cizyenin düşmesi ve tedâhülü | 3/298–299 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-194 | Mabetler ve Arap Yarımadası | 3/299–300 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-195 | Zimmînin ayırt edilmesi ve ahdinin bozulması | 3/300–301 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-196 | Cizye ile haracın sarf yeri ve beytülmâlin çeşitleri | 3/301–302 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-197 | Mürtede İslâm’ın arz edilmesi | 3/302–303 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-198 | Mürtedin mülkü, borçları ve tasarrufları | 3/303–305 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-199 | İrtidad eden kadının hükmü | 3/305–307 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-200 | Çocuğun ve sarhoşun irtidadı ile İslâm’ı | 3/307–308 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-201 | Küfre götüren hâller, sihirbaz ve kâhin | 3/308–309 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-202 | İsyancıların davet edilmesi | 3/309–311 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-203 | İsyancılarla savaş | 3/311–313 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-204 | İsyancı ile âdilin birbirini öldürmesi | 3/313–314 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-205 | Cinayetin tarifi ve kasten öldürme | 3/314–315 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-206 | Kısasın vâcip olması ve velinin hakkı | 3/315–317 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-207 | Kısastan sulh ve af âyetinin tefsiri | 3/317–317 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-208 | Kasta benzer öldürme | 3/317–319 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-209 | Kasta benzer öldürmenin gereği ve yanlışlıkla öldürme | 3/319–320 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-210 | Sebep olarak öldürme ve mirastan mahrumiyet | 3/320–321 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-211 | Kısasta noksanlıklar ve hürün köleye karşılık öldürülmesi | 3/321–322 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-212 | Müslümanın zimmîye karşılık öldürülmesi | 3/322–324 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-213 | Ubeydullah b. Ömer kıssası ve “kâfir” sözünün mânâsı | 3/324–326 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-214 | Köle, evlât, evlâdın kölesi ve mükâteb sebebiyle kısas | 3/326–328 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-215 | Kısasın mirasla düşmesi ve ancak kılıçla yapılması | 3/328–329 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-216 | Küçük velinin beklenmesi ve savaşta Müslümanı öldürmek | 3/329–330 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-217 | Birkaç sebeple ölüm ve silah çekeni öldürmek | 3/330–331 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-218 | Evi gözetleyen, malını savunan ve boğarak öldüren | 3/331–333 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-219 | Candan aşağısında kısas | 3/333–334 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-220 | Câife, dil, zeker; sünnetçinin hatası ve tedip | 3/334–336 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-221 | Kesenin uzvunun kusurlu olması ve uzuvların karşılığı | 3/336–336 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-222 | Kısasın düşmesi: ölüm, af ve sulh | 3/336–338 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-223 | Bir kişiye karşılık topluluğun öldürülmesi ve tersi | 3/338–339 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-224 | El kesmede ortaklık, kölenin ikrarı ve iki kişiyi delen ok | 3/339–340 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-225 | Kesmeyi affedenin ölmesi ve kısasın cana geçmesi | 3/340–341 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-226 | Kısasın vârislere sabit olması ve atış hâlinin itibarı | 3/341–342 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-227 | Diyetin tarifi ve miktarı | 3/343–345 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-228 | Kasta benzer öldürmede ağırlaştırılmış diyet | 3/345–347 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-229 | Yanlışlık diyeti ve kefâret | 3/347–348 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-230 | Kadının diyeti | 3/348–349 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-231 | Zimmînin diyeti: ihtilaf ve karşı tarafın delilleri | 3/349–350 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-232 | Zimmînin diyetinde delillerimiz | 3/350–352 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-233 | Tam diyet gereken uzuvlar: burun | 3/352–354 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-234 | Haşefe, akıl ve duyular | 3/354–355 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-235 | Dil, sakal ve saç | 3/355–356 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-236 | Çift uzuvlar, göz kapakları, parmaklar ve dişler | 3/356–358 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-237 | Dişlerin eşitliği ve faydası giden uzuv | 3/358–358 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-238 | Baş yaraları | 3/358–360 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-239 | Hükûmet-i adl, fazla parmak ve çocuğun uzuvları | 3/360–362 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-240 | Yara iyileşmeden kısas alınmaması ve mükellef olmayanın kastı | 3/362–362 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-241 | Cenin için gurre | 3/362–364 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-242 | Ceninin diyeti, mirası ve kasten düşürme | 3/364–366 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-243 | Yolda yapılan çıkıntılar | 3/366–367 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-244 | Yolda yapılanın yol açtığı ölüm | 3/367–369 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-245 | Kuyuda açlıktan ölen, telef olan hayvan ve mescitte yapılanlar | 3/369–370 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-246 | Yola eğilmiş duvar | 3/370–371 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-247 | Satılan, komşuya eğilen ve ortak duvar | 3/371–372 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-248 | Hayvanın verdiği zarar: binen | 3/372–374 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-249 | Yolda pisleme, taş sıçratma, süren ve çeken; atlıların çarpışması | 3/374–376 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-250 | Salıverilen köpek, kuş ve kaçan hayvan | 3/376–378 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-251 | Hayvanı dürten ve hayvanın gözü | 3/378–379 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-252 | Kölenin cinayeti: vermek yahut fidye | 3/379–380 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-253 | Kölenin diyeti ve ona karşı cinayet | 3/380–382 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-254 | Müdebber ile ümmüveledin cinayeti | 3/382–383 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-255 | Gasbedilen çocuk ve çocuğa emanet | 3/383–384 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-256 | Kasâmenin tarifi ve delilleri | 3/384–387 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-257 | Kasâmenin gerekme şartları | 3/387–388 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-258 | Elli kişinin yemini ve diyetle hükmetmek | 3/388–390 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-259 | Yeminin tekrarı, yeminden kaçınma ve hayvan üzerinde bulunan ölü | 3/390–391 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-260 | İki köy arasında ve evde bulunan ölü | 3/391–392 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-261 | Gemi, çarşı, mescit, yol ve sahrada bulunan ölü | 3/392–393 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-262 | Yemin edenin öldüreni söylemesi, şahitlik ve kadının kasâmesi | 3/393–394 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-263 | Âkıle: divan ehli | 3/394–396 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-264 | Divan ehlinden olmayanın âkılesi ve alınacak miktar | 3/396–397 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-265 | Kabile yetmezse, azatlının ve Arap olmayanların âkılesi | 3/397–398 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-266 | Âkılesi olmayan ve âkılenin yüklenmediği diyetler | 3/398–400 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-267 | İkrahın tarifi, şartları ve zorla yapılan satış | 3/400–401 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-268 | Zorla satılanın mülkiyeti, zorla şarap içmek ve ölü hayvan yemek | 3/401–403 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-269 | Küfrü açığa vurmaya zorlanmak | 3/403–404 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-270 | Zorla mal telef etmek ve öldürmek | 3/404–406 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-271 | Zorla yapılan nikâh, boşama, azat, nezir ve İslâm’a girme | 3/406–407 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-272 | Hacrin tarifi, sebepleri ve kölenin ikrarı | 3/408–409 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-273 | Sefih, fâsık ve borçlunun hacredilmesi | 3/409–411 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-274 | İki imama göre sefihin hacredilmesi | 3/411–412 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-275 | Reşid olmadan bulûğa erene malının verilmesi | 3/412–413 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-276 | Borçlunun hapsi, malının satılması ve iflas | 3/413–414 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-277 | Bulûğ | 3/414–415 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-278 | Köleye ticaret izni | 3/416–417 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-279 | İzinli kölenin yapabilecekleri | 3/417–418 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-280 | İzinli kölenin borçları | 3/418–419 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-281 | İzinli kölenin hacredilmesi | 3/419–421 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-282 | Borca batmış izinli köle ile efendisi | 3/421–422 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-283 | Çocuğun tasarrufu ve velisi | 3/422–423 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-284 | Vasiyetin tarifi ve hükmü | 3/424–424 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-285 | Karnındaki çocuk ve zimmî için vasiyet | 3/424–425 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-286 | Üçte bir, vâris ve katil | 3/425–426 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-287 | Çocuğun vasiyeti, borç ve kabul | 3/426–427 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-288 | Vasiyetten dönmek | 3/427–428 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-289 | Hastanın hibesi ve ikrarı | 3/428–429 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-290 | Vasiyetler toplanınca sıra | 3/429–429 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-291 | Hac vasiyeti | 3/429–430 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-292 | Üçte biri aşan vasiyetlerin bölünmesi | 3/430–431 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-293 | Cüz ve sehim vasiyeti | 3/431–432 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-294 | Oğlun payı, hastanın tasarrufu | 3/432–433 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-295 | Komşuya ve kayın hısımına vasiyet | 3/433–434 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-296 | Damat, ehil, âl ve akraba | 3/434–435 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-297 | Çocuklara, oğullara ve mevlâlara vasiyet | 3/435–436 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-298 | Kölenin hizmeti ve evde oturma vasiyeti | 3/436–437 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-299 | Ölümle vasiyetin sonu; meyve ve gelir | 3/437–438 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-300 | Yün, yavru, süt; zimmînin vasiyeti | 3/438–438 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-301 | Allah yoluna, mescide ve âlimlere vasiyet | 3/438–439 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-302 | Vasî tayini, kabul ve red | 3/439–440 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-303 | Kölesi, âciz ve emin vasî | 3/440–441 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-304 | İki vasî | 3/441–441 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-305 | Vasînin vasîsi, yetimin malında alım satım | 3/441–442 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-306 | Yetim malını işletmek | 3/442–443 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-307 | Hünsânın tarifi ve belirmesi | 3/444–444 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-308 | Müşkil hünsânın namazı ve hâlleri | 3/444–445 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-309 | Hünsânın cenazesi ve mirası | 3/445–446 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-310 | Dilsizin yazısı ve işareti | 3/446–447 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-311 | Dilsize had, dili tutulan | 3/447–447 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-312 | Murdarla karışık koyunlar | 3/447–448 | evet | yapıldı (27.12) | yapıldı (27.12) |
| 3-313 | Kitabın hâtimesi | 3/448–448 | evet | yapıldı (27.12) | yapıldı (27.12) |


**Yayın:** 1. PDF cildi (Tahâret, 33 ünite, 1/31–174) iki defa okundu, bütün PDF sayfalarına ve telefon ekranına bakıldı, 26 Aralık 2026'da `main`'e yayınlandı.

**Sıradaki (27.12.2026):** 3-204’e (3/313) kadar yazıldı, iki okuması yapıldı, 14 PDF cildi yayımlandı. Kalan: 3-205’ten (3/314, Kitâbü'l-Cinâyât) itibaren; PDF 15 = cinâyâttan kitabın sonuna (s. 314–448). Her cilt iki okumadan sonra yayımlanır; `pdf-cilt.txt`in son satırındaki 3-999 o ciltin son ünitesiyle değiştirilir. Yazılmamış paragraflar: `sira.py 3 <son sayfa>`.
Yeni betikler: `sira.py cilt sayfa` (yazılmamış şerh paragrafları, numaralı), `hs.py cilt ilk son` (el-Hidâye sayfaları), `imla.py cilt` (yazım birliği; ünite yazdıktan sonra), `kars.py` (çeviri uzunluk oranı), `onbak.py`/`onbak2.py`/`gor.py`/`duz.py`/`ham.py` (ayraç ve dizgi düzeltmeleri, `metin-duzelt.txt`ye yazar), `kaydet.sh "ileti"` (derle, kaydet, gönder), `yayin.py <main ağacı> <kaç PDF cildi> "açıklama"` (yayın dosyalarını günceller; PDF için `KOK` ve `CHROME=/opt/pw-browsers/chromium` verilir), `kucuk.py` (PDF sayfalarını küçültüp dizer). Sayfa sınırı paragrafı birleştirir: başlık yeni sayfanın başındaysa önceki `a:` `> son kelimeler` ile biter.

## Yeni oturumda kurulum
`yardimci/` klasörü: `sm-1.tar.gz` (1/6–260 sayfaları) `$KAY` içine açılır; **açmadan `metin-kur.py` çalıştırma**, metni eksik sayfalarla yeniden kurar. `al.py` Şâmile çıktılarını `sm`'ye alır, `hq.py` hadis arar (`kitap|ibare` satırları), `sa` fıkıh kitaplarında arar, `met.py cilt ilk son` metni döker, `kurf` derleyip farka bakar, `oku.py` okuma dökümü, `ek.py` neşrin yazma farkları, `sayfa.sh`/`kirpik.py` PDF, `tel.py` telefon görüntüsü. Betiklerde yollar `/home/claude/kay` ve `/home/claude/el-mihrab`dır.

Bir ünite yaklaşık 700–1700 Arapça kelimedir; kitabın tamamı 537 bin kelime (nâşir başlıkları dahil).

## Yeni cilt yayını
Son `main` alınır; `medreseler-veri.js` (OKU, SERH = derlenmiş kelime/47, KEL = Arapça kelime, `TEF.fethbab` listesine cilt adı, kitap açıklaması), `medrese.js` rafındaki ünite sayısı ve "(1. cilt)" yazısı, `medreseler.html` ve `sw.js` `?v=`, `node tools/arama/uret.js`, README; `kontrol.py`, `dene.py fethbab`.
Kaynak klasörü (KAY) her yeni oturumda yeniden indirilir: OpenITI adresleri `kaynak-adres.txt`.
Test sorusu: bu düzende (`TEF`) zaten yoktur; derleyicide kapatma gerekmedi, öbür kitaplar etkilenmedi.
