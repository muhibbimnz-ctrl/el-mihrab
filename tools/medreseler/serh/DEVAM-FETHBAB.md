# Fethu bâbi'l-inâye (fethbab) — nerede kalındı

Dal: `claude/sira-fethbab`. Üç cilt; cilt bitip iki defa okununca `main`'e yayınlanır, yarım cilt yayınlanmaz.

## Dosyalar (`tools/medreseler/kaynak/fethbab/`)
- `metin-<cilt>.txt`: Şâmile 1141'den kurulan Arapça (`metin-kur.py`); `%%` en-Nukāye, öbür satırlar şerh. Elle değiştirilmez; düzeltme `metin-duzelt.txt`'ye yazılır.
- `unite/C-NNN.txt`: üniteler (biçim `kur.py` başında). Arapça `a: > son kelimeler` ile gelir.
- `kur.py` (derleme; şerh parantezleri en-Nukāye ile kelime kelime karşılaştırılır, her dipnot ibaresi sayfasında aranır) → `fark.py` (OpenITI kopyasıyla fark; açıklanmayan 0 olmalı) → `../../fethbab_pdf.py`.
- `terimler.txt`, `notlar.txt` (nüsha farkları, sorular), `kaynak.json` (dipnot adları).

## Metin alma
`shamela_open_many` book 1141, sayfa no = basılı sayfa − 5 (1. cilt), 8'erli, `_save_result_to_file:true`; sonra `al.py` benzeri betikle `$KAY/sm/NNNN.json`. Neşrin dipnotları `field:"footnotes"`.

## Nüshalar
Şâmile 1141, OpenITI ShamAY0033181, archive.org `fathbab3inaya` ve `fath_bab_inayah`: dördü de aynı neşirdir (Dârü'l-Erkam, Beyrut 1418/1997). Bağımsız şahit: neşrin dipnotlarındaki yazma ve eski baskı farkları; hutbe için Kefevî, Ketâib 3/391–392.

## Durum
Aşağıdaki çizelge her kayıtta güncellenir.
