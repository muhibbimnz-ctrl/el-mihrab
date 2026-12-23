while read k v; do u=$(awk -F'\t' -v v=$v '$1==v{print $16}' m.csv); curl -sSL -m 200 -o /tmp/ham/$k.txt -w "$k %{http_code} %{size_download}\n" "$u"; done <<X
nmir 0816IbnMuhammadSharifJurjani.Nahw.Shamela0038149-ara1
sluma 0965ShahidThani.RawdaBahiyya.Shia000153Vols-ara1
sluma2 0965ShahidThani.RawdaBahiyya.Zaydiyya0000218-ara1
multeka 1078ShaykhiZadahDamadAfandi.MajmacAnhur.Shamela0006185-ara1
multeka2 1078ShaykhiZadahDamadAfandi.MajmacAnhur.JK007129-ara1
behce 0807Makkudi.SharhCalaAlfiyya.Sham19Y0017719-ara1
sagir 1241IbnMuhammadKhalwatiSawi.BulghatSalik.Shamela0021607-ara1
sagir2 1241IbnMuhammadKhalwatiSawi.BulghatSalik.Sham19Y0150969-ara1
cem 1250IbnMuhammadCattarShafici.HashiyaCalaJamcJawamic.Shamela0021608-ara1
cemg 0826IbnCiraqi.GhaythHamic.Sham19Y0014252-ara1
tedeb 1356MustafaSadiqRafici.TarikhAdabCarab.Shamela0010548-ara1
cakaid 0726CallamaHilli.NaficYawmHashr.Shia004013-ara1
cfikh 0726CallamaHilli.TabsiratMutacallimin.Shia000069-ara1
X
