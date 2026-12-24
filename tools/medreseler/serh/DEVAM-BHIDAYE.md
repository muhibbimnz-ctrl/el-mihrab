# Bidâyetü’l-hidâye: devam çizelgesi (dal: bhidaye)
| Dosya | Konu | Metin (Merâkı’l-ubûdiyye sayfası) | Durum |
|---|---|---|---|
| bhidaye1 | mukaddime, taatlere giriş, uyanma, helâ, istincâ | s. 13–53 | yazıldı, --fark yalnız kalan metni gösterir |
| bhidaye2 | abdest, gusül, teyemmüm, mescide çıkış | s. 54–88 | yazıldı |
| bhidaye3 | mescit, sabah duaları, zikirler | s. 89–118 | yazıldı |
| bhidaye4 | kuşluk, öteki namazlara hazırlık, uyku | s. 119– (119 okundu) | sırada |
| bhidaye5 | namaz, imamlık | | |
| bhidaye6 | cuma, oruç | | |
| bhidaye7 | ikinci kısım: göz, kulak, dil | | |
| bhidaye8 | karın, ferc, el, ayak, kalp günahları, Muâz hadisi | | |
| bhidaye9 | üçüncü kısım: sohbet âdâbı | | |

## Çalışma usulü
- Tarama bulut tarayıcısıyla okunur; bir çağrıda en çok 7 sayfa döner. Resim numarası n = basılı sayfa numarası.
- Metin düzeltmesi `kaynak/bhidaye-duzeltme.txt` dosyasına satır satır yazılır, sonra `python3 tools/medreseler/kaynak/bhidaye-kaynak.py` çalıştırılır.
- Yayın (kayit.py, PDF, ?v, sw.js, main ve kadem) kitap bitince yapılır; bu daldaki data/ çıktısı yarımdır, main’e alınmaz.

## Kaynağı bulunamayanlar
- “Men eâne alâ ma‘siye velev bi-şatri kelime” (M s. 16 n. 1). · “Kötü âlimler” lafzı (M s. 31 n. 32).
- Uyanınca okunan ikinci duanın lafzı (M s. 41 n. 42). · İstincâ sonrası dua (kalbimi nifaktan temizle).
- Ezan duasında “yüksek derece” ve “ey merhametlilerin en merhametlisi” ilaveleri asılsız (M s. 102). · Sabah zikrinde “sekiz köle” lafzı; bulunan “dört” (Irâkī s. 42). · “Ölümü günde yirmi kere anan” (M s. 111 n. 136).
- Abdest dualarının “arşın altında tesbih eder” kısmı. · Uzuv duaları Peygamber’den sabit değil (el-Ezkâr s. 29).

## Zayıf hadisler
- “Hidâyeti artmayan” (Irâkī s. 72). · “En şiddetli azap” (Irâkī s. 8). · Taş hazırlama hadisi (M s. 46 n. 55).
- Boyun meshi hadisi (Irâkī s. 158). · “Kim abdestinde Allah’ı anarsa” (Irâkī s. 159). · Velhân hadisi (Irâkī s. 905). · “Yetmiş namaz” ihtilaflı (Irâkī s. 156). · Güneş suyu hadisi (M s. 71 n. 85).
- Deve sağımı kadar itikâf (M s. 93 n. 116). · Hz. Fâtıma ve Âişe duaları sahih sayılmıştır (Irâkī s. 373).

## Kaldığım yer (24 Aralık 2026)
- Yazılan: 21 ünite, metnin ilk 3.720 kelimesi (toplam 14.211). Sıradaki metin: “فإذا طلعت الشمس وارتفعت قدر رمح” (M s. 119).
- **İkinci okuma hiçbir dosyada yapılmadı.** kayit.py, PDF, X görseli, dene.py ve node --check de yapılmadı; kitap bitince.
- Bölümlemesi bozuk yerler henüz işlenmedi: oruç/namaz arasındaki “والجمعة” kırığı (bhidaye5), dilin “السادس” başlığı (bhidaye7), haset ve riyâ parçaları (bhidaye8). İlk düzeltme: “آداب الخروج إلى المسجد” ayrı ünite yapıldı.
- hd: satırında ء taşıyan ؤ ve ئ harfli kelime seçme; veride sade yazılı, bulunmaz. Arama: `kaynak/hadis-ara.py`.
- Kullanıcı Şâmile dışı bir kaynak istemedi; hadis derecesinde önce Irâkī (21550), yoksa Merâkı’l-ubûdiyye nâşirinin dipnotu verilir ve “nâşirin dipnotu” diye yazılır.
