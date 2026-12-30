# DEVAM: İşârâtü'l-merâm min ibârâti'l-İmâm (anahtar `isarat`, raf `akaid`, dal `claude/sira-isarat`)

Kemâleddîn Ahmed b. Hasan el-Beyâzî (Beyâzîzâde), ö. 1098/1687. Parantez içi: el-Usûlü'l-münîfe; dışı: şerh. Kitap yarımken yayınlanmaz.

## Durum
- Metin kuruldu, plan çıktı: 68 ünite, 85389 kelime.
- **Sahibi ilk üniteyi onayladı (29 Aralık 2026): "Süper durmadan yaz."** Kalan üniteler durmadan yazılır, ara rapor verilmez, onay sorulmaz.
- Yazılan ünite: 68 / 68.
- `isarat-unite/00.txt` şimdilik yalnız rumuz tablosudur; mukaddime kitap bitince yazılır.
- **Mukaddime için sahibinin isteği (29 Aralık 2026):** nüsha farklılıklarını, hangi nüshanın (rumuzun) ne ve kimin olduğunu mukaddimede belirt; mukaddimeyi biraz uzun ve izahlı yaz, ama EN SON yaz. "Bitene kadar yaz, durmak yok."
- Uygulama kaydı (medreseler.js, medreseler-veri.js) kitap bitince yapılır. Telefon görüntüsü `dene.py isarat --sahte DIZIN` ile alınır: DIZIN/medreseler.js içinde `k==='cem'` geçen yerlere isarat da eklenir (IKR, KELSIZ, RUMUZLU, IST, tnb, kaynak notu).

## Yeni oturumda
**Sıradaki iş: aşağıdaki listede işaretsiz ilk ünite.**  Sahibinin tam komutu: `KOMUT-ISARAT.md`. Örnek alınacak üniteler: 01, 19, 20. Onay alınmıştır; durmadan 68'e kadar yazılır.
1. Dal: `git fetch origin claude/sira-isarat && git checkout claude/sira-isarat`.
2. Hazırlık (bir kez): `bash tools/medreseler/kaynak/isarat-yardim/hazirla.sh <scratchpad>`; baskıları, kaynakları, araçları `/home/claude/kay` ve `/home/claude/b`ye kurar. Betik parça parça denenmiş komutlardan toplandı, bütünü yeni makinede denenmedi; takılan satır elle yürütülür. Sonra OCR arka planda: `python3 -W ignore /home/claude/kay/ocr.py alm` ve `… teb` (çıktı `almo`, `tebo`).
3. Ortam: `S=<scratchpad>; export PYTHONPATH=$S/py CHROME=/opt/pw-browsers/chromium KAY=/home/claude/kay; B=/home/claude/b`.

Komutlar:
- `$B/m 21`: ünite metni, İlmiyye farkları, muhakkik notları. `$B/syf 106 107`: baskı sayfaları `/tmp/i/x.png`.
- `$B/a "anahtar|ibare|adet|önce|sonra" …`: kaynakta arar; `$B/a "kes|s 4/234"`: sayfayı basar. İbarede `|` olmaz; bilinmeyen anahtara “ANAHTAR YOK” yazar (`alm` değil `almo`). `$B/h "ibare|adet|önce|sonra"`: hadis kitapları.
- `$B/ay 112:1 …`: âyetin mushaf yazısı; `$B/aay "harekesiz ibare"`: âyet arar. `or:` lafzı buradan alınır.
- `$B/kur 40`: الله imlâsını düzeltir, yeni kaynağı rumuz tablosuna ekler, denetler: hata 0, fark 0 olmalı.
- `$B/deg 21 <<'E'` … `eski ⇒ yeni` satırları … `E`: ünitede düzeltme. `$B/kayit 21`: işaretler, kaydeder, dala gönderir.
- `$B/anahtar key rumuz "Ad" 0|1`: yeni kaynak (1 = tek cilt). Şâmile'den sayfa: `isarat-samila.py key kitapno sayfa`; yeni anahtar için önce `/home/claude/kay/key.txt` içine `#META#Header#End#`. Sayfayı bulmak: shamela_find_scoped, book_ids.
- PDF (12 sn): `python3 -W ignore tools/medreseler/isarat-pdf.py isarat "İşârâtü’l-merâm min ibârâti’l-İmâm" "إشارات المرام من عبارات الإمام" "Kemâleddîn Ahmed b. Hasan el-Beyâzî"`; levha: `$B/tabla ilk son çıktı.png`. Kitap 1850 sayfa, 27 MB kadar olacak; 25 MB'ı geçerse bölünür.
- Telefon: `$S/tel.py` (`$S/sahte/ek.js` içindeki ünite sayısı, `#o-isarat-N` adresi değiştirilir).

Yazım kuralları:
- Satırlar: `## Arapça | Türkçe`, `g:` giriş, `bs:` başlık, `p:` Arapça (en çok 60 kelime), `t:` tercüme (öbeğin ikinci ve sonraki çiftleri `t: ¶ …`), `k:` izah, `kd:` ihtilaf, `dk:` nüsha notu (üçü de dipnotsuz olmaz), `mh:` el-Mihrâb izahı (ünitede en çok 1–2), `or: sûre:âyet | harfi harfine | izah`, `hd: kitap | ibare | izah`, `tb:` tablo, `oz:` 3–6, `al: soru | cevap` en az 5, `s: soru | doğru | 3 yanlış || izah` en az 6, `w:` ıstılah.
- Dipnot: `[[anahtar 1/13|ne alındı|sayfadaki harekesiz ibare]]`; aynı başlık içinde kısası `[[anahtar 1/13]]`. Tek ciltlilerde `[[hlb 102|…|…]]`. mkl `2/353` biçimindedir. `bhr`ın sayfası yoktur, sayfayla gösterilemez.
- Bir p/t çiftinde Arapça `(` sayısı ile Türkçe `{` sayısı eşittir; parantez iki `p:` satırına yayılmaz. "RENK NN a b": a Arapça, b Türkçe.
- Tebsıra (`tebo`): `a` aracının gösterdiği sayfadan 3 çıkarılır (650'den sonra 6).
- "METİN FARKI x → y" kaynağın dizgi hatasıysa `isarat-duzelt.txt`ye `sayfa| eski => yeni # sebep` eklenir ve `python3 -I tools/medreseler/kaynak/isarat-metin.py kur` çalıştırılır.
- et-Teysîr, Ebû Hafs en-Nesefî'nindir (anahtar `tys`, Şâmile 2063); müellif 40, 66, 112, 116, 136. satırların (isarat.txt) ünitelerinde yine anar. Beyzâvî tefsiri `beyz` (23588).

Görüntü denetimi: 1. ünitenin bütün PDF ve telefon görüntüsüne bakıldı; 15–18'in ve 480–515. sayfaların PDF levhalarına bakıldı. Kalanına (2–14, 20'nin sonu; telefonda 2 ve sonrası) kitap bitince bakılacak. Baskı görüntüsüne s. 106'ya kadar şüpheli yerlerde bakıldı.

Mukaddime için kaynak yerleri: hul 1/181–182, zir 1/112, almo 3, ned 251, cev 2/265, kes 1/7–8, bez 3, ker 122, msr 314, mek 86. 1097 yılı yalnız İlmiyye neşrinin 5. sayfasında. Elli meseleyi Zebîdî de nakleder; Sübkî 13, Şeyhzâde 40, Beyâzî 50 sayar. "ا" rumuzu Mısır kütüphanesindeki 224 numaralı yazmadır (baskı s. 72, 96, 101 dipnotları).

Hâlâ bulunamayan kitaplar `isarat-notlar.txt`dedir; kitabın kendi şerhi bulunamadı.

## Nüshalar
- hal: Halebî (esas). ilm: İlmiyye, ayrı dizgi. Zemzem ve Ezheriyye .bok dosyaları Halebî ile harfi harfine aynıdır (85.918 kelimede 0 fark); ayrı nüsha sayılmaz. usm: el-Usûlü'l-münîfe.
- Halebî PDF'inde sayfa numarası baskınınkiyle aynıdır. Tebsıra (tebo) dipnotunda baskının sayfası yazılır; PDF sayfası I. ciltte +3, II. ciltte +6'dır.
- Köşeli parantez: 32/33. ünitede sınırı aşar; 41 ve 63'te tek kalan var; yazarken baskıya bakılır.
- Matbu şerh keramet ve istidrac faslında biter; el-Usûlü'l-münîfe'nin sonraki fasılları ve hâtimesi şerhte yoktur.

## Plan (68 ünite)
| Ünite | Kelime | Durum |
|---|---|---|
| 1. Şârihin hutbesi; İmâm-ı A‘zam’ın eserleri ve onlardan gelen rivayet (Halebî 18–25) | 1388 | yazıldı |
| 2. Kitabın tertibi, hamd ve salât (Halebî 25–28) | 645 | yazıldı |
| 3. Fıkh-ı ekber: ilmin tarifi, adı, şerefi ve mevzuu (Halebî 28–32) | 1182 | yazıldı |
| 4. Kelâm ilmiyle meşgul olmanın hükmü ve yasaklama rivayetleri (Halebî 32–37) | 1438 | yazıldı |
| 5. İlim ve cehil; hakkı bâtıldan ayırmamanın üç zararı (Halebî 37–42) | 1435 | yazıldı |
| 6. Ehl-i sünnet adı ve sünnete bağlılık (Halebî 42–47) | 1226 | yazıldı |
| 7. Selefin kelâmı zemmetmesi ve yetmiş üç fırka hadisi (Halebî 47–53) | 1571 | yazıldı |
| 8. Mâtürîdîlerle Eş‘arîler arasındaki elli mesele (Halebî 53–56) | 1036 | yazıldı |
| 9. Cibrîl hadisi: şehadet, meleklere, kitaplara ve peygamberlere iman (Halebî 57–61) | 1377 | yazıldı |
| 10. Âhirete ve kadere iman; İslâm’ın esasları ve ihsan (Halebî 61–66) | 1561 | yazıldı |
| 11. Kıyametin vakti ve Cibrîl’in dini öğretmesi (Halebî 66–69) | 949 | yazıldı |
| 12. Tevhidin aslı, kader, hesap ve mîzan (Halebî 69–74) | 1515 | yazıldı |
| 13. Aklın yeri: Allah’ı bilmenin vücûbu (Halebî 74–79) | 1341 | yazıldı |
| 14. Aklı hüccet saymayanların delilleri ve cevapları (Halebî 79–82) | 882 | yazıldı |
| 15. Sâni‘in varlığının birinci ve ikinci delili (Halebî 82–87) | 1267 | yazıldı |
| 16. Âlemin hudûsu ve filozofların şüpheleri (Halebî 87–91) | 1173 | yazıldı |
| 17. Sâni‘in varlığının üçüncü ve dördüncü delili (Halebî 91–94) | 931 | yazıldı |
| 18. Vücûd zâtın aynıdır; cevher-i ferd ve heyûlâ (Halebî 94–98) | 1185 | yazıldı |
| 19. Allah’a iman ve Resûl’ü tasdik akılla vâciptir: birinci delil (Halebî 98–102) | 1137 | yazıldı |
| 20. İkinci delil, hidayetin çeşitleri ve müşkil meselede yapılacak iş (Halebî 102–106) | 1241 | yazıldı |
| 21. Allah’ın birliği; cisim, araz ve had olmaktan tenzih (Halebî 107–110) | 1056 | yazıldı |
| 22. Yaratılmışa benzememek, bekā, hulûl ve ittihadın reddi, “şey” sözü (Halebî 110–114) | 1275 | yazıldı |
| 23. Allah’ın isimleri ezelîdir; zâtında hâdis bulunmaz (Halebî 114–117) | 1010 | yazıldı |
| 24. Sübûtî sıfatlar zâta zâittir: isbat delilleri (Halebî 117–121) | 1161 | yazıldı |
| 25. Sıfatları nefyedenlerin delilleri; sıfatların sayısı (Halebî 121–125) | 1120 | yazıldı |
| 26. İlim sıfatı (Halebî 125–130) | 1608 | yazıldı |
| 27. Kudret sıfatı (Halebî 130–135) | 1522 | yazıldı |
| 28. Sıfatların bekāsı; basar, sem‘ ve kelâm (Halebî 135–141) | 1148 | yazıldı |
| 29. Kelâm hakkındaki ihtilafın aslı; sıfatların zâta dayanması (Halebî 141–147) | 1244 | yazıldı |
| 30. Sıfatların zâta muhtaçlığı; Mücessime ve Müşebbihe’nin hükmü (Halebî 147–150) | 800 | yazıldı |
| 31. İrade sıfatı: mânâsı ve ezelîliği (Halebî 150–155) | 1290 | yazıldı |
| 32. İrade emirden ayrıdır: birinci ve ikinci vecih (Halebî 155–160) | 1306 | yazıldı |
| 33. İrade rızâdan ayrıdır: öbür vecihler (Halebî 160–166) | 1674 | yazıldı |
| 34. Kelâm sıfatı: Kur’ân Allah’ın kelâmıdır, mahlûk değildir (Halebî 167–176) | 1348 | yazıldı |
| 35. Kelâm hakkında muhaliflerin ikinci, üçüncü ve dördüncü vechi (Halebî 176–181) | 1500 | yazıldı |
| 36. Hz. Mûsâ ile konuşma; âyetlerin fazileti (Halebî 181–185) | 1216 | yazıldı |
| 37. Müteşâbih sıfatlar: keyfiyetsiz iman ve icmâlî te’vil (Halebî 186–190) | 1265 | yazıldı |
| 38. Müteşâbihlerin Farsça söylenmesi ve kudretle te’vil edilmemesi (Halebî 190–196) | 1309 | yazıldı |
| 39. Mekân ve cihetten tenzih; câriye hadisi (Halebî 196–201) | 1492 | yazıldı |
| 40. Rü’yetin cevazı ve vukuu (Halebî 201–205) | 1038 | yazıldı |
| 41. Rü’yeti inkâr edenlerin delilleri; rüyada görme (Halebî 206–211) | 1356 | yazıldı |
| 42. Fiilî sıfatlar ve tekvîn (Halebî 212–217) | 1349 | yazıldı |
| 43. Tekvînin kadîmliği ve ona yapılan itirazlar (Halebî 217–223) | 1527 | yazıldı |
| 44. Tekvînin hususiyetleri: fazl, adl, hidayet ve idlâl (Halebî 223–228) | 1423 | yazıldı |
| 45. Allah’a hiçbir şey vâcip değildir; aslah meselesi (Halebî 228–232) | 1264 | yazıldı |
| 46. Tevfik, hızlân ve şeytanın musallat edilmesi (Halebî 232–235) | 752 | yazıldı |
| 47. Rızık ve ecel: birinci delil (Halebî 235–237) | 744 | yazıldı |
| 48. Rızık ve ecelin takdiri; kesb (Halebî 237–241) | 1264 | yazıldı |
| 49. İstitâat fiille beraberdir (Halebî 242–245) | 911 | yazıldı |
| 50. İstitâatin delilleri ve itirazların cevabı (Halebî 245–248) | 1040 | yazıldı |
| 51. Güç yetirilemeyen şeyle teklif câiz değildir (Halebî 248–252) | 1411 | yazıldı |
| 52. Kulun fiilleri Allah’ın yaratmasıyladır: mezhepler (Halebî 252–257) | 1478 | yazıldı |
| 53. Cebir ile kader arasındaki yol: kesb (Halebî 257–261) | 1246 | yazıldı |
| 54. Dört mukaddime; amellerin üç kısmı (Halebî 261–265) | 1255 | yazıldı |
| 55. Kazâ, kader ve meşîetin umûmu: naklî deliller (Halebî 265–271) | 1561 | yazıldı |
| 56. Mu‘tezile’nin âyetleri te’vili ve İbn Mes‘ûd hadisi (Halebî 271–274) | 1122 | yazıldı |
| 57. Kaderiyye hakkındaki hadisler (Halebî 274–279) | 1488 | yazıldı |
| 58. Levh-i mahfûz ve kalemin yazması (Halebî 279–283) | 1377 | yazıldı |
| 59. “Çalışın” hadisi ve amelin faydası (Halebî 284–288) | 1126 | yazıldı |
| 60. Kaderiyye’nin aklî delilleri; dileme âyetleri (Halebî 288–292) | 1057 | yazıldı |
| 61. Kaderiyye’nin şüphelerine cevap: isyan, had ve hikmet (Halebî 293–299) | 1313 | yazıldı |
| 62. Kulun fiilini zorunlu bildiği iddiası; ilim ve irade (Halebî 299–304) | 1194 | yazıldı |
| 63. Ebû Yûsuf rivayeti; te’vil edenin hükmü (Halebî 304–311) | 1376 | yazıldı |
| 64. Peygamberlik, mucize ve ayın yarılması (Halebî 311–316) | 1204 | yazıldı |
| 65. Mi‘rac ve Hz. Peygamber’in nübüvvetinin isbatı (Halebî 316–322) | 1306 | yazıldı |
| 66. Peygamberlerin ismeti (Halebî 322–331) | 1816 | yazıldı |
| 67. Nesih; dinin birliği ve şeriatların farklılığı (Halebî 331–337) | 1681 | yazıldı |
| 68. Keramet ve istidrac (Halebî 338–339) | 886 | yazıldı |

## Kitap bitince: durum
- Birinci okuma (Arapça ile tercüme cümle cümle, iki rengin sınırı): 1–68 bitti.
- İkinci okuma (yalnız Türkçe): 1–68 bitti. Takılan cümleler düzeltildi; yazım birliği: rubûbiyyet, ulûhiyyet, Rüstüğfenî, İbnü’l-Hümâm.
- PDF sayfaları (1728) ve 68 ünitenin telefon görüntüsü: bakıldı, bozukluk kalmadı.
- Mukaddime yazıldı (müellif, beş eser ve nisbeti, medrese, altı yazma ve sahipleri, nüsha farkları). Kitap kaydı, KELSIZ, RUMUZLU, PDF, README yapıldı.
- **Yayınlandı:** v1258, main `bd2a9364` (30 Aralık 2026). Canlı site kontrol edildi: ders verisi ve PDF depodakiyle aynı, sayfa hatası yok. Kitap bitti.
