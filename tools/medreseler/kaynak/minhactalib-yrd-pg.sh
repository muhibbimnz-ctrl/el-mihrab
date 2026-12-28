# sayfa levhaları: $1 pdf, $2 klasör
rm -rf $2; mkdir -p $2; cd $2; N=$(pdfinfo $1 | awk '/^Pages/{print $2}'); S=$(( (N+59)/60 ))
one(){ a=$(( ($2-1)*60+1 )); b=$(( $2*60 )); d=$(printf d%02d $2); mkdir $d; pdftoppm -r 34 -f $a -l $b -png $1 $d/p; montage $d/p-*.png -tile 10x6 -geometry +3+3 -background '#888' $(printf s%02d.png $2); rm -r $d; }
export -f one; seq 1 $S | xargs -P 4 -I{} bash -c "one $1 {}"; ls s*.png | wc -l
