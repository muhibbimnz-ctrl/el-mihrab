# Muhtasarü'l-Kudûrî: devam notu

Dal: `claude/sira-kuduri`. Kurallar: `KOMUT-RUMUZLU.md`, `KOMUT-FIKIH.md`, `SERH-DILI.md`. Bitmeden `main`'e konmaz.
Metin yaklaşık 42.300 kelimedir; <!--SAY-->42.614 kelimesi derlendi (500 ünite, 3822 dipnot, hata 0, fark 0)<!--/SAY-->. `basi` 50 yapıldı; yeterlidir, bir daha değişmez.

## Yeni oturumda ilk işler (sırayla)
1. `git checkout claude/sira-kuduri`; betikler depo `/home/claude/el-mihrab` içinde, kaynaklar `/home/claude/kay` içinde diye yazılmıştır.
2. `python3 tools/medreseler/kaynak/kuduri-indir.py /home/claude/kay` (kud, lub, cev, hid, rad; 1 dk, sınandı).
3. `python3 tools/medreseler/kaynak/kuduri-tashih.py 105 471` (Tashîh; siteden doğrudan iner, 1–2 dk; basılı sayfa = Şâmile + 15; 471'den sonrası yoktur, geçilmez).
4. `bash tools/medreseler/kaynak/kuduri-dr.sh` → hata 0, fark 0 görülmeden yeni ünite yazılmaz.

## Araçlar (`tools/medreseler/kaynak/`)
- `kuduri-oku.py lub 2/54 2/70`: sayfaları okur (lub, cev, hid, rad). `kuduri-tas.py 239 245`: Tashîh.
- `kuduri-hadis.sh "harekesiz ibare" …` (ه, ي ile; depo kökünden), âyet için `or:` satırında mushaf imlası.
- `kuduri-bahis.sh` (bir bahsin bütün kaynağı + A metni + nüsha farkı tek dosyada; içinde `kuduri-paket.py`), `kuduri-dizin.py lub|cev|hid|tas` (başlık sayfaları), `kuduri-ibare.py` (bulunamayan ibareye en yakını gösterir; dr içinde çalışır).
- `kuduri-dr.sh`: derle ve denetle. `kuduri-pdf.sh`: PDF ve küçük sayfa görüntüleri (/tmp/pg), geçici kayıtları kendisi geri alır. `kuduri-bosluk.py`: yarısı boş sayfalar. `kuduri-tel.py <üniteindex 0'dan> 0 4 cikti.png`: telefon.
- A metni: `kud.txt` içinde `كتاب الرهن` … ; `~~` birleştirilir, `ms123` işaretleri silinir. B metni Lübâb'ın üst metnidir.
- `kuduri-unite/00.txt` mukaddime taslağıdır.

## Ünite dosyasının biçimi
En kolay yol: `kuduri-unite/136.txt`'yi örnek al. `p: > son kelimeler` metni imleçten oraya kadar yerleştirir; bir öbekte `p:` ile `t:` sayısı eşit olmalıdır. Öbekte anılan her `[[x c/s]]` için aynı öbekte bir `N x c/s | ne alındı | sayfadaki ibare` bulunur; ibare harekesizdir (أ→ا, ى→ي, ة→ه) ve sayfadaki kelimelerle başlar (baştaki و, ل ayrı sayılmaz). `k:`, `kd:`, `dk:`, `ms:` satırında en az bir kaynak bulunur.

## Durum
| Bahis | Ünite | Yazıldı | Arapça–tercüme okuması | Türkçe okuma |
|---|---|---|---|---|
| Abdest, gusül | 1–5 | evet | yazarken yapıldı | hayır |
| Sular, kuyu, artık | 6–10 | evet | yazarken yapıldı | hayır |
| Teyemmüm, mest | 11–14 | evet | yazarken yapıldı | hayır |
| Hayız, nifas, necâset, istincâ | 15–22 | evet | yazarken yapıldı | hayır |
| Vakitler, ezan, şartlar | 23–30 | evet | yazarken yapıldı | hayır |
| Sıfatü's-salât, cemaat, hades | 31–45 | evet | yazarken yapıldı | hayır |
| Kazâ, mekruh vakitler, nâfile, sehiv, hasta, tilâvet | 46–57 | evet | yazarken yapıldı | hayır |
| Yolcu, cuma, bayram, küsûf, istiskā, terâvih, havf, cenaze, şehîd, Kâbe | 58–73 | evet | yazarken yapıldı | hayır |
| Zekât, öşür, fitre | 74–84 | evet | yazarken yapıldı | hayır |
| Oruç, itikâf | 85–92 | evet | yazarken yapıldı | hayır |
| Hac (bütünü) | 93–115 | evet | yazarken yapıldı | hayır |
| Büyû', ribâ, selem, sarf | 116–138 | evet | yazarken yapıldı | hayır |
| Rehn | 139–143 | evet | yazarken yapıldı | hayır |
| Hacr | 144–148 | evet | yazarken yapıldı | hayır |
| İkrar | 149–155 | evet | yazarken yapıldı | hayır |
| İcâre | 156–166 | evet | yazarken yapıldı | hayır |
| Şüf’a | 167–175 | evet | yazarken yapıldı | hayır |
| Şirket | 176–181 | evet | yazarken yapıldı | hayır |
| Mudârabe | 182–186 | evet | yazarken yapıldı | hayır |
| Vekâlet | 187–194 | evet | yazarken yapıldı | hayır |
| Kefâlet ve Havâle | 195–202 | evet | yazarken yapıldı | hayır |
| Sulh | 203–209 | evet | yazarken yapıldı | hayır |
| Hibe ve Vakıf | 210–219 | evet | yazarken yapıldı | hayır |
| Gasb, Vedîa ve Âriyet | 220–227 | evet | yazarken yapıldı | hayır |
| Lakît, Lukata, Hunsâ, Mefkūd, İbâk, İhyâ-i mevât, Me'zûn | 228–238 | evet | yazarken yapıldı | hayır |
| Müzâraa ve Müsâkāt | 239–242 | evet | yazarken yapıldı | hayır |
| Nikâh | 243–264 | evet | yazarken yapıldı | hayır |
| Radâ' ve Talâk | 265–283 | evet | yazarken yapıldı | hayır |
| Ric'at, Îlâ, Hul' | 284–294 | evet | yazarken yapıldı | hayır |
| Zıhâr, Liân, İddet | 295–309 | evet | yazarken yapıldı | hayır |
| Nafakāt, Hadâne, Itâk, Tedbîr, İstîlâd, Mükâteb, Velâ | 310–336 | evet | yazarken yapıldı | hayır |
| Cinâyât, Diyât, Kasâme, Meâkıl | 337–354 | evet | yazarken yapıldı | hayır |
| Hudûd, İçki, Kazf, Serika | 355–378 | evet | yazarken yapıldı | hayır |
| İçkiler, Av-Zebâih, Kurban | 379–392 | evet | yazarken yapıldı | hayır |
| Eymân (yemin) | 393–405 | evet | yazarken yapıldı | hayır |
| Da'vâ (dava) | 406–420 | evet | yazarken yapıldı | hayır |
| Şehâdât, Rücû', Edebü'l-kādî, Kısmet, İkrâh | 421–455 | evet | yazarken yapıldı | hayır |
| Siyer, Buğât | 456–477 | evet | yazarken yapıldı | hayır |
| Hazr ve İbâha, Vesâyâ | 478–490 | evet | yazarken yapıldı | hayır |
| Ferâiz | 491–500 | evet | yazarken yapıldı | hayır |

**Kalınan yer: <!--YER-->bütün üniteler yazıldı; sırada PDF ve telefon bakışı, iki okuma, yayın<!--/YER-->.** Kalan bahislerin sırası A ile Lübâb'da aynıdır; sayfaları `kuduri-dizin.py` verir. 139'dan sonra okuma biçimi: Lübâb tam; Hidâye ve Cevhere'nin her meselesinin baş kısmı (gerekince sayfası tam); Tashîh'in açıklamaları tam. Metin `kaynak/kuduri.txt`'ye bâb bâb eklenir.
Mukaddime (`00.txt`) taslaktır; kitap bitince yazılacak. Notlar ve hocaya sorulacaklar: `kaynak/kuduri-notlar.txt`.
Kayıt, KELSIZ, RUMUZLU, PDF, README, yayın: yapılmadı.

## Mizanpaj notu
Metin öbeği en çok 60–65 kelime olsun; uzunu PDF'te kutuyu sayfaya böler ve boşluk bırakır. Her `bs:` öbeğinin kendi `p:` ve `t:` satırı olmalıdır; aynı öbekte bir sayfa için tek `N` satırı yazılır. `hd:` için adı `medreseler.js` > `HDA`'da bulunan kitap seçilir.

## Boy (kullanıcı kararı, 26 Aralık 2026)
Kitabın TAMAMI ilk 14 ünitenin genişliğinde yazılır; muamelât ve ukûbât bahisleri dahil hiçbir yer kısaltılmaz. Boy tekrar sorulmaz. Ünite sayısı artınca `kaynak.json` > `basi` büyütülür (en çok 10 dosya; 450 ünite için 50).

PDF'te Arapça parçanın tercümesinden ayrılması 26 Aralık'ta düzeltildi (yalnız kuduri için; `pdf_serh.py`). 1–115 bu düzenle basıldı, küçük görüntülerin yalnız bir kısmına bakıldı. 116 ve sonrası için PDF ve telefon görüntüsüne HENÜZ BAKILMADI. Cevhere hac ve büyû'da (birkaç sayfa dışında) okunmadı. Birinci ve ikinci okuma hiçbir ünitede yapılmadı.
