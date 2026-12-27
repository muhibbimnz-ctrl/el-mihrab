# Akaid ve fıkıh kitabı şerh komutu

> **Bağlayıcı:** Mukaddimeye "hoca görmedi, hocaya danışın, yapay zekâ ile yapıldı" gibi sözler ve açık sorular yazılmaz; açık yer kendi dipnotunda belirtilir. Kural: `KOMUT-MUKADDIME.md`.

Önce `KOMUT.md` okunur: satır biçimi, ölçü ve doğruluk kuralları oradaki gibidir. Bu dosya akaid, fıkıh ve bundan sonraki bütün yeni kitapların ek kurallarıdır (24 Aralık 2026, kullanıcı kararı). Örnek kitap: `berahin1.txt`–`berahin3.txt`.

## Sıra (her seferinde tek kitap)
1. `berahin` Ümmü’l-berâhîn: **bitti, yayında**
2. `gaye` Metnü’l-Gāye (Şâfiî fıkhı): **bitti, yayında**
3. `nurizah` Nûru’l-îzâh (Hanefî fıkhı): **bitti, yayında**
4. `bhidaye` Bidâyetü’l-hidâye (Gazzâlî, âdâb): **bitti, yayında**

Muhtasarü’l-Ahdarî bitti (26 Aralık 2026); Aşmâviyye, el-Mürşidü’l-muîn, Nazmü’l-Âcurrûmiyye ve Şerhu’l-Ezheriyye `KOMUT-RUMUZLU.md` ile yazılıyor. `hnahv` ve `mirkat` öbür oturumun işidir, dokunulmaz.

## Ezberden yazılmaz
- Hüküm, sebep, delil, ihtilaf, tarif ve nisbet **yalnız açılıp okunan sayfadan** yazılır. Hafızadan bilgi eklenmez.
- Kaynağı bulunamayan bilgi yazılmaz; “kaynağı bulunamadı” listesine konur ve raporda söylenir.
- Çalışma sırası: önce o babın şerh sayfaları okunur ve `kaynak/<kitap>-serh-notlar.txt` dosyasına sayfa numarasıyla not alınır, **sonra** yazılır.
- Kendi izahımız yalnız dil, benzetme ve gündelik misalde olur; bunlar yeni hüküm bildirmez.
- **Dipnotsuz `k:`, `kd:`, `dk:` paragrafı olmaz** (kullanıcı kararı). Bir paragraf ya `[^n]` taşır ya da başında `**İzah:**` yazar. “İzah” içinde hüküm, rivayet, tarih ve nisbet bulunmaz. Dipnotlu paragrafta bugüne dair söz varsa o da `**İzah:**` ile ayrılır.
- Arama önizlemesi kaynak sayılmaz: dipnot verilen sayfa **açılıp okunur**. Dipnot, cümlenin söylediğini gerçekten taşımalıdır.
- Bitirmeden önce `python3 tools/medreseler/dipnot.py <kitap>` çalıştırılır; çıktısı boş olmalıdır.

## Dipnot
```
k: Yüzü yıkamak farzdır; sınırı saç bitiminden çene altına kadardır.[^1] Sık sakalın altına su ulaştırmak gerekmez.[^2]
ky: Hısnî, Kifâyetü’l-ahyâr, s. 23 | yüzün sınırı
ky: Şirbînî, el-İknâ‘, 1/41 | sık sakalın hükmü
```
(Yukarıdaki sayfa numaraları örnektir.)
- `[^n]` şerhin içine yazılır, öbeğin sonundaki `ky:` satırları sırayla 1, 2, 3 diye numaralanır. Okuyucu altta “Dipnotlar” kutusunu görür.
- Her öbekte numara 1’den başlar; numara sayısı `ky:` sayısına eşit olmalı, derleyici denetler.
- Hüküm bildiren her cümlenin dipnotu olur. Başka kitaptan nakil varsa “… naklen” denir. Çağdaş eser olduğu belirtilir.
- Kullanılan baskı `kaynak/<kitap>-notlar.txt` dosyasına yazılır.

## Dil
- Uzun ve açıklayıcı, ama akıcı ve güzel bir Türkçe. Cümleler birbirine bağlansın; madde madde kuru bilgi yığılmasın.
- Hocasının karşısında oturan talebeye anlatır gibi, “sen” diye. Önce mesele, sonra hüküm, sonra sebebi, sonra gündelik bir misal.
- Terim ilk geçtiği yerde açılır. Tercüme tam ve düzgün Türkçedir. Süslü ama boş söz, şablon cümle, tekrar yok.
- Her kelime şerh edilmez; kapalı terim, hükmün sebebi, delil, ihtilaf ve yanlış anlaşılacak yer şerh edilir.

## Fıkıhta ayrıca
- Kitabın mezhebinde **mu‘temed** görüş kaynağıyla verilir; metin ondan ayrılıyorsa söylenir.
- Okuyucunun çoğu Hanefîdir: Hanefî mezhebi ayrılıyorsa kısaca ve **Hanefî kitabından** dipnotla yazılır.
- Âyet `or:`, hadis `hd:` ile doğrulanır. Bugün uygulanmayan hükümler (kölelik, had gibi) tarihî bağlamıyla ve sakin bir dille anlatılır.

## Öteki şartlar
- Latin harfli okunuş yok. Bitince baştan sona satır satır bir kere okunur; okunmayan ünite “okundu” denmez.
- Kitap ayrı dalda yazılır, birkaç ünitede bir kaydedilir. Onaysız `main`’e konmaz. Yayın: `?v=` ve `sw.js` sürümü yükseltilir, `main` ve `kadem`’e gönderilir.
- **Hadis kitabında konu ünitesi:** hadis hadis değil konu konu yazılır; usul ve biçim `DEVAM-BULUG.md` > “Konu üniteleri”ndedir (kullanıcı kararı, 25 Aralık 2026).
