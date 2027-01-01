# Teshîl: yazım kılavuzu (komut: tools/medreseler/serh/KOMUT-TESHIL.md; önce o okunur)
Her çağrıda `export KAY=<kaynak klasörü>`. Kaynak yoksa: `teshilt-ara.py indir`; metin dosyaları depodadır, yeniden kurulmaz.
1. `teshilt-oku.py 2 1 40 -n` : metin satırları, sayfalardaki muhakkik dipnotları (sal cilt/sayfa), nüsha farkları (`şüpheli` olan basılı sayfadan bakılır).
2. `teshilt-yama.py 2` : hareke ve metin düzeltmesi (yazılışı dosyanın başında). `{…}` tefsir edilen âyet lafzı, `﴿…﴾` başka âyet; ikisi de derlemede Verş mushafından yazılır. `{=…}` `﴿=…﴾` başka kıraat, olduğu gibi kalır. `{#…}` lugat maddesi. Okunan satırların `~` işareti en sonda `a-b§~` ile kalkar.
3. `teshilt-ara.py "aty|ibare|adet|önce|sonra"` kaynak; `teshilt-hadis.py "*|ibare"` sitedeki numaralı hadisler.
4. `unite/SSS-NNN.txt` yazılır (biçim `teshilt-kur.py` başında); `teshilt-kur.py 002-001` ile 0 hata görülür; argümansız çalıştırma derler ve metin farkını sayar (bilerek yapılan her değişiklik `notlar/SSS.txt`'de `eski → yeni`).
Terimler `terimler.txt`'den. Üslup örneği `unite/000-002.txt`, `unite/001-001.txt`.
Lafzı başka kıraatten ayrılan kelimede meâle `[[H: Hafs rivayetinde …]]` dipnotu konur.
