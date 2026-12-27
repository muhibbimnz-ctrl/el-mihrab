# Fıkıh kitabı komutu: tercüme, şerh, dil

> **Bağlayıcı:** Mukaddimeye "hoca görmedi, hocaya danışın, yapay zekâ ile yapıldı" gibi sözler ve açık sorular yazılmaz; açık yer kendi dipnotunda belirtilir. Kural: `KOMUT-MUKADDIME.md`.

Kullanıcının isteği (26 Aralık 2026): “Bir fıkıh kitabı nasıl tercüme edilir, şerh nasıl yazılır, dili nasıl olur; hepsi mükemmel olsun, ona göre yapalım.” Ölçü, Tefsîrü’l-Celâleyn çalışmasıdır. İlk uygulandığı kitap Muhtasarü’l-Ahdarî’dir; örnek için `kaynak/ahdari-unite/` klasörüne bakılır.

Satır biçimi `KOMUT.md`’dedir, dil `SERH-DILI.md`’ye göredir. Bu üç dosya birbirini tamamlar; çelişirse bu dosya geçerlidir.

> **Kopyalanacak kısa komut**
> el-Mihrâb deposunda `tools/medreseler/serh/KOMUT-FIKIH.md` ve `SERH-DILI.md` dosyalarını oku. `<KİTAP>` adlı fıkıh kitabını baştan sona bu kurallarla hazırla: önce metnin tamamını iki nüshadan kur, sonra kitabın bir şerhini baştan sona oku, ardından bütün metni eksiksiz tercüme et ve her meseleyi hükmü, sebebi, delili, istisnası ve mezhepte itimat edilen görüşüyle, dipnotlu olarak şerh et. Açıp okumadığın sayfadan hüküm yazma. Bitince baştan sona oku, denetimlerden geçir, PDF’ini yap ve yayınla.

## 1. Yazmadan önce
1. **Metin.** En az iki nüsha karşılaştırılır; biri şerhin içindeki metindir. Harekeli tam metin `kaynak/<kitap>.txt`’ye konur, düzeltmeler ve nüsha farkları `kaynak/<kitap>-notlar.txt`’ye yazılır. Fark hükmü değiştiriyorsa derste söylenir.
2. **Ana şerh.** Kitabın kendi şerhi baştan sona okunur. İkinci bir şerh karşılaştırma için okunur.
3. **Mezhebin itimat edilen kitapları.** İhtilaflı ve şüpheli meseleler bunlarda aranır. Mezheplere göre:
   - Hanefî: el-Hidâye, Merâkı’l-felâh, Reddü’l-muhtâr
   - Mâlikî: es-Semerü’d-dânî, Bulgatü’s-sâlik, Hâşiyetü’d-Desûkî
   - Şâfiî: Kifâyetü’l-ahyâr, el-İknâ‘, Muğni’l-muhtâc
   - Hanbelî: er-Ravzu’l-mürbi‘, Keşşâfü’l-kınâ‘
4. **Ders planı.** Metin, her biri tek konuyu işleyen ünitelere bölünür. Bir ünitede 2–5 öbek bulunur. Metnin sırası bozulmaz.

## 2. Tercüme
- **Eksiksizdir.** Metindeki her kayıt, istisna ve “veya” tercümede de bulunur. Fıkıhta bir kaydın düşmesi hükmü değiştirir.
- **Türkçe düşünülerek yazılır.** Arapça cümle düzeni taşınmaz. Uzun cümle bölünür; bölerken şart ile cevabı birbirinden koparılmaz.
- **Zorunlu ekleme köşeli ayraçla gösterilir:** “[başka bir elbise] bulamazsa”. Açıklama tercümeye katılmaz, şerhe yazılır.
- **Zamirin yeri doldurulur.** “Onu yıkar” yerine “necis olan yeri yıkar” denir.
- **Hüküm kelimelerinin karşılığı sabittir** ve hiçbir yerde yumuşatılmaz veya ağırlaştırılmaz:

| Arapça | Türkçe |
|---|---|
| فرض، فريضة | farz |
| يجب، واجب | vâciptir; gerekir |
| سنة | sünnet |
| فضيلة، مستحب، مندوب | fazilet; müstehap; mendup (hangisi yazılıysa) |
| يجوز، لا بأس | câizdir; sakınca yoktur |
| يكره | mekruhtur |
| لا يجوز، لا يحل، يحرم | câiz değildir; helâl değildir; haramdır |
| بطل، صح | bâtıl olur; sahih olur |
| لا شيء عليه | ona bir şey gerekmez |
| أعاد في الوقت | vakit içinde iade eder |
| أعاد أبدا | vakit çıksa da iade eder |
| قطع، تمادى | namazı bozup çıkar; namazına devam eder |

- **Bir terim, kitap boyunca tek karşılıkla verilir.** Yerleşmiş terim (necâset, teyemmüm, mesbûk) olduğu gibi bırakılır ve ilk geçtiği yerde açıklanır. Uydurma karşılık konmaz.
- Mezhep terimi o mezhebin mânâsıyla açıklanır. Mâlikîde “farz” ile “vâcip” aynı şeydir; Hanefîde ayrıdır. Okuyucunun yanılacağı böyle yerler ilk geçtiğinde söylenir.

## 3. Şerh
Her mesele şu sırayla açılır; hepsinin her paragrafta bulunması şart değildir, sırası bozulmaz:

1. **Mesele:** Metnin sözü neyi anlatıyor? Kapalı terimin lugat ve ıstılah mânâsı verilir.
2. **Hüküm ve sınırı:** Kime, ne zaman, hangi miktarda?
3. **Sebep (illet):** Hüküm neden böyledir?
4. **Delil:** Âyet `or:`, hadis `hd:` ile verilir ve depodan doğrulanır. Hadisin hükme nasıl delil olduğu söylenir.
5. **İstisna ve kayıt:** Metnin söylemediği şart buraya yazılır.
6. **Mezhepte itimat edilen görüş:** Metin bundan ayrılıyorsa açıkça “metin böyle diyor, mezhepte itimat edilen görüş şudur” denir.
7. **Hanefî mezhebi:** Kitap başka mezheptense ve hüküm ayrılıyorsa bir iki cümleyle, Hanefî kitabından dipnotla yazılır. Hangi mezhebin doğru olduğu tartışılmaz.

Ek kurallar:
- Şerh tercümeyi tekrar etmez. Talebenin bilmediği bir şey söylemiyorsa o cümle silinir.
- Birbirine benzeyen iki hüküm yan yana gelince fark söylenir (kablî secde ile ba‘dî secde, farz ile sünnetin unutulması gibi).
- Çok hâlli mesele tabloyla verilir.
- Misal, meseleyi anlamak için lâzımsa bir cümleyle verilir: “Dört rek‘atlı farzda üçüncü rek‘atte olan kişi…”.
- Şerhler ayrılıyorsa görüş sahibiyle birlikte yazılır; tercih bizden yapılmaz.
- Tekfir, had, kölelik, kadın halleri gibi konular sakin ve edepli bir dille, âlimlerin koyduğu kayıtlarla anlatılır.
- Kitap fetva yerine geçmez. Hastalık, vesvese, boşama gibi kişiye göre değişen meselelerde ehil bir hocaya sorulması hatırlatılır; bu söz her derste tekrarlanmaz.

## 4. Dil
Ağırbaşlı ders kitabı dili kullanılır: üçüncü şahıs, tam ve birbirine bağlı cümleler. Şunlar yazılmaz: “sen” hitabı (metnin kendisi öyle konuşuyorsa tercümede kalır), hikâye, slogan, okura soru, süslü başlık, şiirimsi son cümle, “çok önemli” gibi boş söz. Kalın yazı yalnız terimdedir. Latin harfli Arapça okunuş yoktur.

Örnek:
- **Yanlış:** “Abdestte acele etme! Suyu israf etmek sana yakışmaz, bir avuç yeter.”
- **Kuru:** “Suyu az kullanmak müstehaptır.”
- **Doğru:** “Az sudan maksat, uzvu yıkamaya yeten miktarla yetinmektir; suyun uzuv üzerinde akması yine şarttır. Bu sebeple belirli bir ölçü konmamıştır: insanların uzuvları ve alışkanlıkları farklıdır.”

## 5. Dipnot
- Hüküm, sebep, delil, ihtilaf ve nisbet **yalnız açılıp okunan sayfadan** yazılır. Hafızadan bilgi eklenmez; kaynağı bulunamayan söz yazılmaz.
- Her `k:`, `kd:`, `dk:` paragrafı en az bir dipnot taşır. Kaynak notunda sayfada geçen Arapça ibare de yazılır; kur betiği ibareyi o sayfada arar.
- Dipnot, bağlandığı cümleyi gerçekten taşır. İbarenin sayfada bulunması yetmez, mânâsı da o olmalıdır.

## 6. Ünitenin sonu
`oz:` 3–6 madde (yalnız hükümler), `al:` en az 3 temrin (hâl verilir, hüküm istenir), `s:` en az 4 soru (tek doğru cevap; yanlış şıklar inandırıcı ama kesin yanlış).

## 7. Denetim ve yayın
1. Birkaç ünitede bir derlenir (`<kitap>-kur.py`, `serh.py <kitap> --fark`) ve geliştirme dalına gönderilir. Metin farkı sıfır olmalıdır.
2. **İki okuma.** Birincisinde Arapça ile tercüme cümle cümle karşılaştırılır. İkincisinde yalnız Türkçe okunur; takılan, uzayan, tekrar eden cümle düzeltilir. Okunmayan ünite “okundu” denmez.
3. `dipnot.py` (çıktısı boş), `kayit.py`, `pdf_serh.py`, `dene.py`, `tools/kontrol.py`.
4. Yayın: `?v=` ve `sw.js` sürümü son `main`’e göre artırılır, sonra canlı sitede bakılır.
5. Raporda ünite, dipnot ve sayfa sayısı, nüsha farkları ve **hocaya sorulacaklar** yazılır. Bu okumanın hoca okuması olmadığı söylenir.

## 8. Limit
Her sohbette bir kitap. Alt çalışan açılmaz. Şerh bir kere okunur ve sayfa notu alınır, aynı sayfa yeniden açılmaz. Metin betikle yerleştirilir (`p: > son kelimeler`), elle yeniden yazılmaz.
