# es-Süllem: kaldığımız yer

**Safha:** yayında (sw v1287). Sahibi onayladı: ad “müravnak”, vefat 983/1575. Canlı sitede kontrol edildi, iki reklam görseli gönderildi (depoda değil). İş bitti.

## Kararlar (sahibi onayladı)
- Esas metin Mâhir Osman neşri. Kitabın adı **müravnak**. Sitedeki fazla beyit dışarıda. 88–93. beyitler şekillere dağıtıldı. Ayrılan terimlerde *Talîmü'l-mantık* esas.
- Yazılanlar: farklar, bulunamayanlar, beyit sayımı, vefat tarihi `kaynak/sullem-notlar.txt`'de.

## Derleme (depo kökünden; KAY = Şâmile sayfalarının klasörü, oturumla silinir, yeniden indirilir)
`KAY=… python3 tools/medreseler/kaynak/sullem-kur.py`; sonra `sullem-serh.py`, `sullem-site.py <deneme>`, `sullem-goruntu.py`, `sullem-pdf.py`; hepsi `CIKTI=<deneme>/data/medreseler` ile.

## Yayın onayında sahibine sorulacaklar
- Sitede kayıtlı ad “münevrak”tan “müravnak”a çevrilsin mi?
- Vefat tarihi 983/1575 kalsın mı, 953 ihtilafı yazılsın mı?

## §14 okumaları
- 1–3: 16 ünite ve mukaddime Arapça–Türkçe okundu; kıyas, aks, tenâkuz misalleri ve cetveller denetlendi. 11. ünitedeki yanlış atıf (117 → 113. beyit) düzeltildi.
- 4: 144 beyit Mâhir'in kutularıyla karşılaştırıldı (30, 42, 54, 100, 111 düzeltildi; 25 notlarda). Vezin: çözülemeyen tek mısra 3 (araç kusuru). 428 dipnotun ibaresi derlemede kendi sayfasında arandı, hata 0.
- 5: PDF 238 sayfa, hepsine bakıldı. Sayfa sınırında kesilen harekeler ve bölünen «(ج ب)» düzeltildi.
- 6: 16 ünite 390, 820, 1440'ta taşmıyor. ukudcuman, tmantik, mirkat'tan seçilen ünitelerin içeriği sullem'li ve sullem'siz aynı. `kontrol.py`: sorun yok.
- 7: `tools/arama/uret.js`'e sullem'e mahsus cümle kondu; sayfa yayında üretilecek.

## Yayında yapılacaklar
`sullem-serh.py`, `sullem-site.py --yaz`, `sullem-pdf.py` (CIKTI'sız); `calismalar.js` Mantık rafı; `node tools/arama/uret.js`; `tools/medrese/ana-veri.mjs`; `medreseler.html`'de `?v=`; `sw.js` sürümü; README.
