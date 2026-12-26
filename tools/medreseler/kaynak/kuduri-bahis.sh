# Bir bahsin bütün kaynağını tek dosyaya yazar: kuduri-bahis.sh "A başı" "A sonu" lub1 lub2 hid1 hid2 cev1 cev2 tas1 tas2 [hidsınır cevsınır]
cd /home/claude/el-mihrab; K=tools/medreseler/kaynak; S=/tmp/kud-bahis.txt
python3 $K/kuduri-paket.py $S "lub $3 $4" "hid $5 $6 ${11:-330}" "cev $7 $8 ${12:-170}" "tas $9 ${10}"
{ echo; echo ==== A; python3 $K/kuduri-dizin.py A "$1" "$2"; echo ==== FARK; python3 $K/kuduri-nusha.py "$1" "$2" $3 $4 | sed 's/^\(replace\|insert\|delete\) | //'; } >> $S; wc -m $S
