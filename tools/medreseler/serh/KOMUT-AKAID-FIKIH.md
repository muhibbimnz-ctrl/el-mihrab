# Akaid ve fıkıh kitabı şerh komutu (dal: umm-berahin)

Önce `KOMUT.md` okunur: satır biçimi, doğruluk ve üslup kuralları oradaki gibidir. Bu dosya yalnız **kaynağı yerinde gösterilen** kitapların ek kurallarıdır (24 Aralık 2026, kullanıcı kararı). Sarf, nahiv ve mantık kitapları eski usulde kalır.

## Sıra (her seferinde tek kitap)
1. `berahin` Ümmü’l-berâhîn (akaid, Eş‘arî)
2. `gaye` Metnü’l-Gāye (Şâfiî fıkhı)
3. `nurizah` Nûru’l-îzâh (Hanefî fıkhı; metin ayrıca bulunup hazırlanacak)

Mâlikî kitapları (Ahdarî, Aşmâviyye) şimdilik durur. `hnahv` ve `mirkat` öbür oturumun işidir, dokunulmaz.

## Şerh nasıl yazılır
- Kitabın **kendi şerhi** esastır. Yazmadan önce ilgili bahis o şerhten okunur.
- Her kelime şerh edilmez. Şerh; mânâsı kapalı terime, hükmün sebebine, delile, ihtilafa ve yanlış anlaşılacak yere yazılır. Gerisini tercüme taşır.
- Sıra: ne diyor → niçin böyle → gündelik misal → delil → kim ayrılıyor → sık hata.
- Tercüme tam ve düzgün Türkçedir; terim ilk geçtiği yerde açılır.

## Kaynak: `ky:` satırı
```
ky: Eser, sayfa | bu öbekte ondan ne alındı
```
- Okuyucuya “Kaynak” başlığıyla gösterilir (ekran ve PDF).
- Yalnız **gözle okunan sayfa** yazılır. Başka kitaptan naklediliyorsa “naklen” denir. Atıfsız paragraf bizim izahımızdır.
- Fıkıhta her hüküm öbeğinde en az bir `ky:` bulunur; mezhep içindeki mu‘temed görüş ve öteki mezheplerin ayrıldığı yer kendi kaynağıyla verilir.
- Kullanılan baskı `kaynak/<kitap>-notlar.txt` dosyasına yazılır.

## Öteki şartlar
- Latin harfli okunuş yok, “sen” hitabı, tek kontrol, `or:` ve `hd:` derleyicide doğrulanır.
- Eş‘arî ve Mâtürîdî ayrıldığında ikisi de sakin bir dille söylenir; okuyucunun çoğu Hanefî-Mâtürîdî’dir.
- Onaysız `main`’e konmaz.
