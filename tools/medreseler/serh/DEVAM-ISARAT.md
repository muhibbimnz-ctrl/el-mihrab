# DEVAM: İşârâtü'l-merâm min ibârâti'l-İmâm (anahtar `isarat`, raf `akaid`, dal `claude/sira-isarat`)

Kemâleddîn Ahmed b. Hasan el-Beyâzî (Beyâzîzâde), ö. 1098/1687. Parantez içi: el-Usûlü'l-münîfe; dışı: şerh. Kitap yarımken yayınlanmaz.

## Durum
- Metin kuruldu, plan çıktı: 68 ünite, 85389 kelime.
- **Sahibi ilk üniteyi onayladı (29 Aralık 2026): "Süper durmadan yaz."** Kalan üniteler durmadan yazılır, ara rapor verilmez, onay sorulmaz.
- Yazılan ünite: 18 / 68.
- `isarat-unite/00.txt` şimdilik yalnız rumuz tablosudur; mukaddime kitap bitince yazılır.
- **Mukaddime için sahibinin isteği (29 Aralık 2026):** nüsha farklılıklarını, hangi nüshanın (rumuzun) ne ve kimin olduğunu mukaddimede belirt; mukaddimeyi biraz uzun ve izahlı yaz, ama EN SON yaz. "Bitene kadar yaz, durmak yok."
- Uygulama kaydı (medreseler.js, medreseler-veri.js) kitap bitince yapılır. Telefon görüntüsü `dene.py isarat --sahte DIZIN` ile alınır: DIZIN/medreseler.js içinde `k==='cem'` geçen yerlere isarat da eklenir (IKR, KELSIZ, RUMUZLU, IST, tnb, kaynak notu).

## Yeni oturumda
1. `export KAY=…/kay CHROME=/opt/pw-browsers/chromium`; `apt-get install unar mdbtools`; `pip install playwright pikepdf pymupdf`; Amiri: npm `@fontsource/amiri` → `/tmp/amiri/package`.
2. Baskılar: `isarat-metin.py indir`, sonra `isarat-metin.py kaynak` (hlb, ilb, usm). Şerh kaynakları: `isarat-indir.py`; Şâmile'den tek sayfa: `isarat-samila.py`.
3. Ünite metnini görmek: `python3 -I isarat-metin.py 2`. Arama: `isarat-ara.py "ker|ibare|3|100|500"`, sayfa: `"ker|h 1/44"`. İbarede `|` kullanılmaz.
4. Ünite `kaynak/isarat-unite/NN.txt`; örnek 01. Asıl metin tercümede `{ }` içine alınır, `(` ile `{` sayısı eşit olur. Öbek en çok 60 kelime.
5. Denetim: `isarat-kur.py` (hata 0), `isarat-serh.py --fark` (fark 0), `isarat-pdf.py isarat "<ad>" "<Arapça>" "<müellif>"`.
6. Metin düzeltmesi `isarat-duzelt.txt`ye, farklar `isarat-notlar.txt`ye yazılır.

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
| 19. Allah’a iman ve Resûl’ü tasdik akılla vâciptir: birinci delil (Halebî 98–102) | 1137 |  |
| 20. İkinci delil, hidayetin çeşitleri ve müşkil meselede yapılacak iş (Halebî 102–106) | 1241 |  |
| 21. Allah’ın birliği; cisim, araz ve had olmaktan tenzih (Halebî 107–110) | 1056 |  |
| 22. Yaratılmışa benzememek, bekā, hulûl ve ittihadın reddi, “şey” sözü (Halebî 110–114) | 1275 |  |
| 23. Allah’ın isimleri ezelîdir; zâtında hâdis bulunmaz (Halebî 114–117) | 1010 |  |
| 24. Sübûtî sıfatlar zâta zâittir: isbat delilleri (Halebî 117–121) | 1161 |  |
| 25. Sıfatları nefyedenlerin delilleri; sıfatların sayısı (Halebî 121–125) | 1120 |  |
| 26. İlim sıfatı (Halebî 125–130) | 1608 |  |
| 27. Kudret sıfatı (Halebî 130–135) | 1522 |  |
| 28. Sıfatların bekāsı; basar, sem‘ ve kelâm (Halebî 135–141) | 1148 |  |
| 29. Kelâm hakkındaki ihtilafın aslı; sıfatların zâta dayanması (Halebî 141–147) | 1244 |  |
| 30. Sıfatların zâta muhtaçlığı; Mücessime ve Müşebbihe’nin hükmü (Halebî 147–150) | 800 |  |
| 31. İrade sıfatı: mânâsı ve ezelîliği (Halebî 150–155) | 1290 |  |
| 32. İrade emirden ayrıdır: birinci ve ikinci vecih (Halebî 155–160) | 1306 |  |
| 33. İrade rızâdan ayrıdır: öbür vecihler (Halebî 160–166) | 1674 |  |
| 34. Kelâm sıfatı: Kur’ân Allah’ın kelâmıdır, mahlûk değildir (Halebî 167–176) | 1348 |  |
| 35. Kelâm hakkında muhaliflerin ikinci, üçüncü ve dördüncü vechi (Halebî 176–181) | 1500 |  |
| 36. Hz. Mûsâ ile konuşma; âyetlerin fazileti (Halebî 181–185) | 1216 |  |
| 37. Müteşâbih sıfatlar: keyfiyetsiz iman ve icmâlî te’vil (Halebî 186–190) | 1265 |  |
| 38. Müteşâbihlerin Farsça söylenmesi ve kudretle te’vil edilmemesi (Halebî 190–196) | 1309 |  |
| 39. Mekân ve cihetten tenzih; câriye hadisi (Halebî 196–201) | 1492 |  |
| 40. Rü’yetin cevazı ve vukuu (Halebî 201–205) | 1038 |  |
| 41. Rü’yeti inkâr edenlerin delilleri; rüyada görme (Halebî 206–211) | 1356 |  |
| 42. Fiilî sıfatlar ve tekvîn (Halebî 212–217) | 1349 |  |
| 43. Tekvînin kadîmliği ve ona yapılan itirazlar (Halebî 217–223) | 1527 |  |
| 44. Tekvînin hususiyetleri: fazl, adl, hidayet ve idlâl (Halebî 223–228) | 1423 |  |
| 45. Allah’a hiçbir şey vâcip değildir; aslah meselesi (Halebî 228–232) | 1264 |  |
| 46. Tevfik, hızlân ve şeytanın musallat edilmesi (Halebî 232–235) | 752 |  |
| 47. Rızık ve ecel: birinci delil (Halebî 235–237) | 744 |  |
| 48. Rızık ve ecelin takdiri; kesb (Halebî 237–241) | 1264 |  |
| 49. İstitâat fiille beraberdir (Halebî 242–245) | 911 |  |
| 50. İstitâatin delilleri ve itirazların cevabı (Halebî 245–248) | 1040 |  |
| 51. Güç yetirilemeyen şeyle teklif câiz değildir (Halebî 248–252) | 1411 |  |
| 52. Kulun fiilleri Allah’ın yaratmasıyladır: mezhepler (Halebî 252–257) | 1478 |  |
| 53. Cebir ile kader arasındaki yol: kesb (Halebî 257–261) | 1246 |  |
| 54. Dört mukaddime; amellerin üç kısmı (Halebî 261–265) | 1255 |  |
| 55. Kazâ, kader ve meşîetin umûmu: naklî deliller (Halebî 265–271) | 1561 |  |
| 56. Mu‘tezile’nin âyetleri te’vili ve İbn Mes‘ûd hadisi (Halebî 271–274) | 1122 |  |
| 57. Kaderiyye hakkındaki hadisler (Halebî 274–279) | 1488 |  |
| 58. Levh-i mahfûz ve kalemin yazması (Halebî 279–283) | 1377 |  |
| 59. “Çalışın” hadisi ve amelin faydası (Halebî 284–288) | 1126 |  |
| 60. Kaderiyye’nin aklî delilleri; dileme âyetleri (Halebî 288–292) | 1057 |  |
| 61. Kaderiyye’nin şüphelerine cevap: isyan, had ve hikmet (Halebî 293–299) | 1313 |  |
| 62. Kulun fiilini zorunlu bildiği iddiası; ilim ve irade (Halebî 299–304) | 1194 |  |
| 63. Ebû Yûsuf rivayeti; te’vil edenin hükmü (Halebî 304–311) | 1376 |  |
| 64. Peygamberlik, mucize ve ayın yarılması (Halebî 311–316) | 1204 |  |
| 65. Mi‘rac ve Hz. Peygamber’in nübüvvetinin isbatı (Halebî 316–322) | 1306 |  |
| 66. Peygamberlerin ismeti (Halebî 322–331) | 1816 |  |
| 67. Nesih; dinin birliği ve şeriatların farklılığı (Halebî 331–337) | 1681 |  |
| 68. Keramet ve istidrac (Halebî 338–339) | 886 |  |
