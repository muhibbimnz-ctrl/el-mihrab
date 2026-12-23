# Tek kitap: eksik parçalar ve denetim komutu

On iki hazır kitap (metin + tercüme + şerh + çalışma kitabı) `birlestir.py` ile tek kitaba çevrildi. **Yeniden yazma.** Var olan şerh, kaide, tablo, temrin ve soru aynen kalır. Sen yalnız `tools/medreseler/tek/<kitap>.txt` dosyasını yazarsın.

## Oku
`python3 tools/medreseler/tek/goster.py <kitap> 0-3 --et` üniteleri düz metin döker. Birleştir ve denetle: `python3 tools/medreseler/birlestir.py <kitap> --esleme --fark`. Dosya biçimi `birlestir.py` başındaki açıklamadadır.

## Her ünite için yazacakların (`@@ <ünite>` altında)
- `m:` ve `q:` yalnız otomatik eşleme yanlışsa: paragraf veya soru başka ünitenin konusuysa düzelt. Metnin hiçbir paragrafı ve sorusu dışarıda kalmaz.
- `g:` 1–2 kısa paragraf ünite girişi: konu nedir, önceki üniteye nasıl bağlanır. Hedef maddelerini tekrar etme.
- `oz:` 3–5 özet maddesi; yalnız o ünitenin şerhinde geçen bilgiden.
- `w: b.p | كلمة = mânâ; كلمة = mânâ` metindeki zor kelimeler, metindeki harekesiyle. Ünite başına toplam 6–14 kelime; paragrafların çoğuna dağıt. Kelime o paragrafta geçmelidir. Mânânın içinde noktalı virgülden sonra Arapça harf gelmesin.
- `h: b.p | metin` yalnız harekesiz kitaplarda (ajurrumiyye, katr): paragrafın tamamı, tam ve doğru harekeli. Harfler kaynakla aynı kalır (derleyici denetler). Âyetler mushaf harekesiyle.
- Deneme ünitelerinde (metinsiz) yalnız `oz:`.

## Düzeltmeler (`@@ duzelt` altında)
Okurken gördüğün **açık** yanlışı düzelt: `tr 0.4 | eski | yeni` gibi (metin, tr, serh, not, baslik, cal, soru, unite, giris, tanitim). Eski parça kısa ve o yerde tek olsun.
- **Latin harfli okunuş olmayacak**: “nasara yansuru”, “ef‘ale yuf‘ilu if‘âlen”, “darabtu” gibi okunuşlar harekeli Arapçasıyla değiştirilir. Terimler (muzâri‘, ism-i fâil), bâb adları (Nasara bâbı, İf‘âl) ve kitap/kişi adları okunuş sayılmaz, kalır.
- Hareke, tercüme, kaide, i‘râb, çekim, soru cevabı ve imlâ yanlışları. Bir sorunun iki doğru cevabı varsa şıkkı değiştir.
- “Kontrol bekliyor” (`kt:`) notları: güvenilir kaynaktan doğrulayabildiğin (Şâmile araçları varsa onlarla) kesinleşir ve nota gerek kalmıyorsa metni kesin hâle getir; doğrulanamayan aynen kalır. Âlime atıf da böyle.
- Uygulamanın eski düzenini anlatan sözler (“altındaki Şerh kutusunu aç”, “çalışma kitabında”) tek kitaba uydurulur.
- Emin olmadığın yeri değiştirme; raporda yaz.

## Kurallar
- Üslup: “sen” diye hitap eden, sade, kısa cümle. Boş övgü sözü yok. İmlâ: Kur’an, i‘râb, kaide, mânâ.
- Çekimi elle türetme; gerekirse `python3 tools/medreseler/cekim.py goster <tip> <kök>` ile bak.
- **Yalnız kendi `<kitap>.txt` dosyan** ve `tools/medreseler/kaynak/<kitap>-denetim-N.txt`. Başka dosyaya dokunma, git komutu yok. `birlestir.py` yalnız kendi kitabınla çalıştırılır; `--veri` ve `hepsi` kullanma.
- Kitabı ünite ünite işle ve her birkaç ünitede bir dosyaya ekleyip derle; yarıda kalırsan yapılan kaybolmasın.

## 1. kontrol
Kitabın bütün ünitelerini (`--et` ile) baştan sona oku. Okumadığın üniteyi “okudum” deme; raporda hangi ünitelerin okunduğunu yaz.

## 2. kontrol (hoca gözü)
Kitabı hazırlamamış ayrı bir çalışan okur: hareke, tercüme, kaide, i‘râb, soru, imlâ. Her yanlış `tools/medreseler/kaynak/<kitap>-denetim-N.txt` dosyasına bir satır yazılır: `yer | yanlış | doğrusu | kaynağı`. Düzeltme `tek/<kitap>.txt` > `@@ duzelt` içine (veya kendi yazılan satırın yerine) işlenir ve kitap yeniden derlenir.

Bilinen imlâ yanlışı: deneme ünitesi adlarında ek uyumu (“İzhâr’in”, “Zurûf’in”, “Âcurrûmiyye’in”, “Katru’n-nedâ’in”) → `unite <no> | eski | yeni` ile düzelt.
