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


**Yayın:** 1. PDF cildi (Tahâret, 33 ünite, 1/31–174) iki defa okundu, bütün PDF sayfalarına ve telefon ekranına bakıldı, 26 Aralık 2026'da `main`'e yayınlandı.

**Sıradaki (27.12.2026):** Birinci basılı cilt (1-001…1-254, beş PDF cildi) okundu ve yayımlandı. İkinci basılı ciltte 2-001…2-141 yazıldı (Nikâh → satış kitabının sonu, 2/388); hiçbiri **henüz okunmadı**. Yapılacaklar: (1) 2-142'den, Kitâbü'ş-Şüf‘a'dan (2/389) yazmaya devam, 2/570'e kadar; (2) `pdf-cilt.txt`teki her cilt için iki okuma (`parca.py ilk son` döker; `durum.py 2 ilk son gün.ay` işler), sonra yayın; (3) üçüncü basılı cilt. 3. ciltte yazmaya başlamadan ayraçlar: `onbak2.py 3 3` ile bakılır, `duz.py 3` ile düzeltilir.
Yeni betikler: `sira.py cilt sayfa` (yazılmamış şerh paragrafları, numaralı), `hs.py cilt ilk son` (el-Hidâye sayfaları), `imla.py cilt` (yazım birliği; ünite yazdıktan sonra), `kars.py` (çeviri uzunluk oranı), `onbak.py`/`onbak2.py`/`gor.py`/`duz.py`/`ham.py` (ayraç ve dizgi düzeltmeleri, `metin-duzelt.txt`ye yazar), `kaydet.sh "ileti"` (derle, kaydet, gönder), `yayin.py <main ağacı> <kaç PDF cildi> "açıklama"` (yayın dosyalarını günceller; PDF için `KOK` ve `CHROME=/opt/pw-browsers/chromium` verilir), `kucuk.py` (PDF sayfalarını küçültüp dizer). Sayfa sınırı paragrafı birleştirir: başlık yeni sayfanın başındaysa önceki `a:` `> son kelimeler` ile biter.

## Yeni oturumda kurulum
`yardimci/` klasörü: `sm-1.tar.gz` (1/6–260 sayfaları) `$KAY` içine açılır; **açmadan `metin-kur.py` çalıştırma**, metni eksik sayfalarla yeniden kurar. `al.py` Şâmile çıktılarını `sm`'ye alır, `hq.py` hadis arar (`kitap|ibare` satırları), `sa` fıkıh kitaplarında arar, `met.py cilt ilk son` metni döker, `kurf` derleyip farka bakar, `oku.py` okuma dökümü, `ek.py` neşrin yazma farkları, `sayfa.sh`/`kirpik.py` PDF, `tel.py` telefon görüntüsü. Betiklerde yollar `/home/claude/kay` ve `/home/claude/el-mihrab`dır.

Bir ünite yaklaşık 700–1700 Arapça kelimedir; kitabın tamamı 537 bin kelime (nâşir başlıkları dahil).

## Yeni cilt yayını
Son `main` alınır; `medreseler-veri.js` (OKU, SERH = derlenmiş kelime/47, KEL = Arapça kelime, `TEF.fethbab` listesine cilt adı, kitap açıklaması), `medrese.js` rafındaki ünite sayısı ve "(1. cilt)" yazısı, `medreseler.html` ve `sw.js` `?v=`, `node tools/arama/uret.js`, README; `kontrol.py`, `dene.py fethbab`.
Kaynak klasörü (KAY) her yeni oturumda yeniden indirilir: OpenITI adresleri `kaynak-adres.txt`.
Test sorusu: bu düzende (`TEF`) zaten yoktur; derleyicide kapatma gerekmedi, öbür kitaplar etkilenmedi.
