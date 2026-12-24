# Sıradaki iş: beş yeni kitap (Dünya Medreseleri)

el-Mihrâb (GitHub: muhibbimnz-ctrl/el-mihrab). Çalışma dalı: **bes-kitap** (yoksa son `main`'den aç). `main`'e doğrudan bir şey konmaz.
Örnek düzey: Mîzân, Münşaib, Nahv-i Mîr, Şerhu Mieti âmil ve Cemâlü'l-Kur'ân şerhleri. Yeniler onlardan daha iyi olmalı.

## Önce oku (yalnız bunlar)
1. Bu dosya ve `tools/medreseler/serh/BES-DEVAM.md` (varsa: biten ve kalan işler; biten iş yeniden yapılmaz).
2. `tools/medreseler/serh/KOMUT.md`: biçim, ölçü, doğruluk kuralları.
3. Üslup için `serh/munsaib4.txt`, `mizan3.txt`, `nmir2.txt`. Mantık kitaplarında da biçim aynıdır.
Depo baştan incelenmez. Araçlar: `serh.py`, `cekim.py`, `hint.py`, `pdf_serh.py`, `dene.py`.

## Kitaplar (bu sırayla)
| | Anahtar | Kitap | Dil | Nerede okunur | En az şerh |
|---|---|---|---|---|---|
| 1 | penc | Penc Genc: kelimenin yedi kısmı ve i‘lâl (müellifi ihtilaflı) | Farsça | Deobend 1 | 14.000 kelime |
| 2 | tmantik | Teysîrü'l-mantık (Abdullah Gengûhî) | Urduca | Deobend 1, Ders-i Nizâmî 2 | 10.000 |
| 3 | siga | İlmü's-sîga (İnâyet Ahmed Kâkûrevî, ö. 1279/1863) | Farsça | Deobend, Ders-i Nizâmî ve Pondok 2 | 16.000 |
| 4 | hnahv | Hidâyetü'n-nahv (müellifi ihtilaflı) | Arapça | Deobend ve Ders-i Nizâmî 2, Kum–Necef 1 | 18.000 |
| 5 | mirkat | el-Mirkāt (Fazl-ı İmâm el-Hayrâbâdî) | Arapça | Deobend ve Ders-i Nizâmî 2 | 14.000 |

- Başlamadan `medreseler-veri.js` > `SERH` listesine bak; kitap orada varsa atla.
- **Teysîrü'l-mantık'ta telif şartı:** önce müellifin vefat yılını iki ayrı kaynaktan doğrula. Vefatının üzerinden yetmiş yıl geçmemişse veya yıl bulunamazsa metni konmaz, `TELIF`'e eklenir; yerine **Sarf-ı Mîr** (`sarfmir`, Seyyid Şerîf el-Cürcânî, ö. 816/1413, Farsça, Pondok 1; en az 12.000 kelime) yazılır.
- Ötekilerin de müellif ve vefatını doğrula. Müellifi ihtilaflı kitapta ihtilafı kaynağıyla anlat, birini kesinmiş gibi yazma.

## Metin
- `medreseler-veri.js` > `DIS` listesindeki ve `K` kaydında `p` bağı olan taranmış baskılardan başla. Penc Genc taraması: archive.org `20230719_20230719_0530`. Teysîrü'l-mantık'ın Farsça tercümesi: `abu-abdurahman-kurdi-f_barid_20180209_1823`; Urduca aslını ayrıca ara.
- Kabuktan archive.org kapalı olabilir. O zaman bulut tarayıcıyla `https://archive.org/download/KİMLİK/page/n5_w1500.jpg` biçiminde sayfa sayfa aç.
- Mümkünse ikinci nüshayla karşılaştır. Yeni baskının tahkiki, dipnotu, önsözü, hâşiyesi ve tercümesi alınmaz. Hiçbir cümle atlanmaz; okunamayan yer uydurulmaz, işaretlenir.
- Metin `tools/medreseler/kaynak/<kitap>.txt` olarak saklanır. Dizgi hatası metinde baştan düzeltilir, okuyucuya “dizgi hatası” notu yazılmaz; nüsha farkları `kaynak/<kitap>-notlar.txt` dosyasına gider.

## Dayanılacak şerhler
- **penc, siga (sarfmir):** Radî, Şerhu'ş-Şâfiye (Şâmile); Merâhu'l-ervâh ve Dikunkuz şerhi (uygulamada `merah`); Teftâzânî'nin İzzî şerhi (`serhizzi`).
- **hnahv:** Molla Câmî, Radî'nin Kâfiye şerhi, İbn Akîl; tertibi Kâfiye'ninkidir.
- **tmantik, mirkat:** Îsâgūcî ve eski şerhleri, Kutbî (Kutbüddîn er-Râzî), Tehzîbü'l-mantık şerhleri.
- Yalnız gözünle okuduğun yere atıf koy. Ulaşamadığın şerhi ulaşmış gibi yazma; girişte ve özette söyle.

## Yazım
- Hiç bilmeyen, hocasız açınca anlasın; bilen de istifade etsin. Açıklama geniş olsun ama tekrar olmasın.
- Her öbekte: harekeli asıl metin (Farsça ve Urduca kitapta aslı), tercüme, zor kelimeler, klasik şerhten nakil, sade izah, gündelik misal, kaide ve istisna, sık hata, âyet misali, gereken yerde tablo.
- **Latin harfli okunuş hiçbir yerde olmaz**, tercümenin içinde de: misal Türkçe mânâsı ve harekeli Arapçasıyla verilir, «ضَرَبَ زَيْدٌ» gibi.
- Baştan sona “sen” hitabı.
- Ünite sonunda 3–6 özet, 4–6 temrin, 5–8 soru; her sorunun tek doğru cevabı olsun.
- Mukaddime kendiliğinden gelir, yazılmaz.

## Kitaba göre
- **penc:** Maksûd, İzzî ve Merâh'taki dersi tekrar etme, bağlantı ver. Her i‘lâl kaidesi aslı, işlemi, sebebi ve sonucuyla gösterilsin; en az bir misal ve varsa istisna olsun. Hint ve Osmanlı terimlerini tabloyla karşılaştır.
- **siga:** Penc Genc'ten sonra okunduğunu gözet; bâbların hususiyetlerini misalle ver. Çekimler `cekim.py` ile üretilir, elle yazılmaz.
- **hnahv:** Âcurrûmiyye, Katr ve Kâfiye'deki yerine bağla; Kâfiye'den ayrıldığı yerleri tabloyla göster. Her ünitede en az bir tam i‘râb.
- **tmantik, mirkat:** her terimi önce gündelik misalle aç, sonra tarif et. Kıyas şekillerini tabloyla ver; geçerli ve geçersiz misali ayır. Mirkāt'ta Teysîr'i ve Îsâgūcî'yi tekrar etme, terim farklarını göster.

## Çalışma düzeni
- En çok **iki** alt çalışan aynı anda; her çalışana bir kitap. Limit çabuk bitmesin.
- **Tek kontrol yeterli:** kitabı yazan, bitince baştan sona bir kere okur ve düzeltir. İkinci kontrol yapılmaz (KOMUT.md'deki “iki kontrol” şartının yerine geçer). Okunmayan ünite “okundu” denmez.
- Her birkaç ünitede derle (`serh.py <kitap> --fark`), kaydet, `bes-kitap` dalına gönder. `BES-DEVAM.md` dosyasında kitap ve ünite olarak bitenleri işaretle.
- Arada onay sorma. Limit yaklaşırsa biteni ve kalanı yaz; yarım kitabı bitmiş gösterme.
- Başka oturumların işini ezme.

## Her kitap bitince
- `medreseler-veri.js`: `SERH`, `OKU`, `KEL`, gerekiyorsa `K`; `medrese.js`: `CALISMALAR` rafı; `medreseler.js`: Farsça kitap için `FAR` kümesi, Urduca için dil.
- PDF: `pdf_serh.py`; birkaç sayfasına gözle bak, 25 MB altında kalsın.
- `dene.py`: 390×844, 820×1180, 1180×820, 1440×900; gündüz ve gece. Tasarım değişmez. Kitaplar uygulama paketine girmez.

## Beş kitap bitince
1. Son `main`'i al, birleştir; `?v=` numaralarını (`medreseler.html` ve `sw.js` aynı olsun) ve `sw.js` sürümünü yükselt, README'ye not düş, `bes-kitap` dalına gönder.
2. Özet tablo: kitap başına ünite, şerh kelimesi, âyet, temrin, soru, PDF sayfası. Kullanılan şerhler, okunmayan ünite varsa hangileri, hocaya sorulacaklar.
3. Yayın için kullanıcıdan onay iste; onaydan önce `main`'e koyma.
4. Bu dosyayı sıradaki beş kitap için aynı kapsamda yenile. Adaylar: el-Kudûrî, Nûru'l-îzâh, Fusûl-i Ekberî, Sarf-ı Mîr; metni uygulamada hazır olanlar: el-Aşmâviyye, el-Ahdarî, Ümmü'l-berâhîn, Mütemmimetü'l-Âcurrûmiyye, Metnü'l-Gāye. Sonra Pondok, Pesantren, Ezher, Mahzara, Karaviyyîn, Nedve, Kum–Necef; en son Doğu ve Karadeniz'in ikinci basamağı.
