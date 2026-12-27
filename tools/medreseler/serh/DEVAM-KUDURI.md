# Muhtasarü'l-Kudûrî: devam notu

Dal: `claude/sira-kuduri`. Kurallar: `KOMUT-RUMUZLU.md`, `KOMUT-FIKIH.md`, `SERH-DILI.md`. Bitmeden `main`'e konmaz.
Metin yaklaşık 42.300 kelimedir; <!--SAY-->42.614 kelimesi derlendi (500 ünite, 3865 dipnot, hata 0, fark 0)<!--/SAY-->. `basi` 50 yapıldı; yeterlidir, bir daha değişmez.

## Yeni oturumda ilk işler (sırayla)
1. `git checkout claude/sira-kuduri`; betikler depo `/home/claude/el-mihrab` içinde, kaynaklar `/home/claude/kay` içinde diye yazılmıştır.
2. `python3 tools/medreseler/kaynak/kuduri-indir.py /home/claude/kay` (kud, lub, cev, hid, rad; 1 dk, sınandı).
3. `python3 tools/medreseler/kaynak/kuduri-tashih.py 105 471` (Tashîh; siteden doğrudan iner, 1–2 dk; basılı sayfa = Şâmile + 15; 471'den sonrası yoktur, geçilmez).
4. `python3 tools/medreseler/kaynak/kuduri-ek.py /home/claude/kay` (ek kaynakların anılan sayfaları; birkaç saniye).
5. `bash tools/medreseler/kaynak/kuduri-dr.sh` → hata 0, fark 0 görülmeden yeni ünite yazılmaz.

## Araçlar (`tools/medreseler/kaynak/`)
- `kuduri-oku.py lub 2/54 2/70`: sayfaları okur (lub, cev, hid, rad). `kuduri-tas.py 239 245`: Tashîh.
- `kuduri-hadis.sh "harekesiz ibare" …` (ه, ي ile; depo kökünden), âyet için `or:` satırında mushaf imlası.
- `kuduri-bahis.sh` (bir bahsin bütün kaynağı + A metni + nüsha farkı tek dosyada; içinde `kuduri-paket.py`), `kuduri-dizin.py lub|cev|hid|tas` (başlık sayfaları), `kuduri-ibare.py` (bulunamayan ibareye en yakını gösterir; dr içinde çalışır).
- `kuduri-dr.sh`: derle ve denetle. `kuduri-pdf.sh` (artık KULLANILMAZ: kök js dosyalarını geri alır; doğrudan `pdf_serh.py` çalıştırılır): PDF ve küçük sayfa görüntüleri (/tmp/pg), geçici kayıtları kendisi geri alır. `kuduri-bosluk.py`: yarısı boş sayfalar. `kuduri-tel.py <üniteindex 0'dan> 0 4 cikti.png`: telefon.
- A metni: `kud.txt` içinde `كتاب الرهن` … ; `~~` birleştirilir, `ms123` işaretleri silinir. B metni Lübâb'ın üst metnidir.
- `kuduri-unite/00.txt` mukaddimedir.

## Ünite dosyasının biçimi
En kolay yol: `kuduri-unite/136.txt`'yi örnek al. `p: > son kelimeler` metni imleçten oraya kadar yerleştirir; bir öbekte `p:` ile `t:` sayısı eşit olmalıdır. Öbekte anılan her `[[x c/s]]` için aynı öbekte bir `N x c/s | ne alındı | sayfadaki ibare` bulunur; ibare harekesizdir (أ→ا, ى→ي, ة→ه) ve sayfadaki kelimelerle başlar (baştaki و, ل ayrı sayılmaz). `k:`, `kd:`, `dk:`, `ms:` satırında en az bir kaynak bulunur.

## Durum
| Bahis | Ünite | Yazıldı | Arapça–tercüme okuması | Türkçe okuma |
|---|---|---|---|---|
| Abdest, gusül | 1–5 | evet | evet | evet |
| Sular, kuyu, artık | 6–10 | evet | evet | evet |
| Teyemmüm, mest | 11–14 | evet | evet | evet |
| Hayız, nifas, necâset, istincâ | 15–22 | evet | evet | evet |
| Vakitler, ezan, şartlar | 23–30 | evet | evet | evet |
| Sıfatü's-salât, cemaat, hades | 31–45 | evet | evet | evet |
| Kazâ, mekruh vakitler, nâfile, sehiv, hasta, tilâvet | 46–57 | evet | evet | evet |
| Yolcu, cuma, bayram, küsûf, istiskā, terâvih, havf, cenaze, şehîd, Kâbe | 58–73 | evet | evet | evet |
| Zekât, öşür, fitre | 74–84 | evet | evet | evet |
| Oruç, itikâf | 85–92 | evet | evet | evet |
| Hac (bütünü) | 93–115 | evet | evet | evet |
| Büyû', ribâ, selem, sarf | 116–138 | evet | evet | evet |
| Rehn | 139–143 | evet | evet | evet |
| Hacr | 144–148 | evet | evet | evet |
| İkrar | 149–155 | evet | evet | evet |
| İcâre | 156–166 | evet | evet | evet |
| Şüf’a | 167–175 | evet | evet | evet |
| Şirket | 176–181 | evet | evet | evet |
| Mudârabe | 182–186 | evet | evet | evet |
| Vekâlet | 187–194 | evet | evet | evet |
| Kefâlet ve Havâle | 195–202 | evet | evet | evet |
| Sulh | 203–209 | evet | evet | evet |
| Hibe ve Vakıf | 210–219 | evet | evet | evet |
| Gasb, Vedîa ve Âriyet | 220–227 | evet | evet | evet |
| Lakît, Lukata, Hunsâ, Mefkūd, İbâk, İhyâ-i mevât, Me'zûn | 228–238 | evet | evet | evet |
| Müzâraa ve Müsâkāt | 239–242 | evet | evet | evet |
| Nikâh | 243–264 | evet | evet | evet |
| Radâ' ve Talâk | 265–283 | evet | evet | evet |
| Ric'at, Îlâ, Hul' | 284–294 | evet | evet | evet |
| Zıhâr, Liân, İddet | 295–309 | evet | evet | evet |
| Nafakāt, Hadâne, Itâk, Tedbîr, İstîlâd, Mükâteb, Velâ | 310–336 | evet | evet | evet |
| Cinâyât, Diyât, Kasâme, Meâkıl | 337–354 | evet | evet | evet |
| Hudûd, İçki, Kazf, Serika | 355–378 | evet | evet | evet |
| İçkiler, Av-Zebâih, Kurban | 379–392 | evet | evet | evet |
| Eymân (yemin) | 393–405 | evet | evet | evet |
| Da'vâ (dava) | 406–420 | evet | evet | evet |
| Şehâdât, Rücû', Edebü'l-kādî, Kısmet, İkrâh | 421–455 | evet | evet | evet |
| Siyer, Buğât | 456–477 | evet | evet | evet |
| Hazr ve İbâha, Vesâyâ | 478–490 | evet | evet | evet |
| Ferâiz | 491–500 | evet | evet | evet |

**Kalınan yer: <!--YER-->kitap tamamlandı ve yayına hazırlandı (27 Aralık 2026)<!--/YER-->.** Kalan bahislerin sırası A ile Lübâb'da aynıdır; sayfaları `kuduri-dizin.py` verir. 139'dan sonra okuma biçimi: Lübâb tam; Hidâye ve Cevhere'nin her meselesinin baş kısmı (gerekince sayfası tam); Tashîh'in açıklamaları tam. Metin `kaynak/kuduri.txt`'ye bâb bâb eklenir.
Mukaddime (`00.txt`) yazıldı; kaynakları `kaynak/mukaddime-kaynaklari.md`. Notlar: `kaynak/kuduri-notlar.txt`. Hocaya sorulacak 28 madde kaynaklardan araştırıldı ve ünitelere yazıldı (27 Aralık 2026): `SORULAR-COZUM.md`. Hoca kitabı görmedi.
Kayıt, KELSIZ, RUMUZLU, PDF, README yapıldı.

## Mizanpaj notu
Metin öbeği en çok 60–65 kelime olsun; uzunu PDF'te kutuyu sayfaya böler ve boşluk bırakır. Her `bs:` öbeğinin kendi `p:` ve `t:` satırı olmalıdır; aynı öbekte bir sayfa için tek `N` satırı yazılır. `hd:` için adı `medreseler.js` > `HDA`'da bulunan kitap seçilir.

## Boy (kullanıcı kararı, 26 Aralık 2026)
Kitabın TAMAMI ilk 14 ünitenin genişliğinde yazılır; muamelât ve ukûbât bahisleri dahil hiçbir yer kısaltılmaz. Boy tekrar sorulmaz. Ünite sayısı artınca `kaynak.json` > `basi` büyütülür (en çok 10 dosya; 450 ünite için 50).

PDF'te Arapça parçanın tercümesinden ayrılması 26 Aralık'ta düzeltildi (yalnız kuduri için; `pdf_serh.py`). Son basım 2668 sayfadır; bütün sayfaların küçük görüntüsüne, şüpheli olanlara yakından bakıldı (27 Aralık 2026). Tek satırlık kutularda sayfa dibinde bölünen işaret `pdf_serh.py` içinde düzeltildi. Telefon görünümü `dene.py` ile 500 ünitede ölçüldü, birkaçına gözle bakıldı. Cevhere hac ve büyû'da (birkaç sayfa dışında) okunmadı. Birinci okuma (Arapça–tercüme) 1–500 ünitede yapıldı, bulunanlar düzeltildi. İkinci okuma (yalnız Türkçe): <!--O2-->1–500 yapıldı (27 Aralık 2026)<!--/O2-->.
