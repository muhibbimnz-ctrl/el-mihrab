seq $1 $2 | xargs -P4 -I{} sh -c 'n=$(printf %03d {}); echo "{} $(grep -E "^(k|kd|dk|ms|mh):" minhactalib-unite/$n.txt|sed "s/\[\[[^]]*\]\]//g"|wc -w) $(python3 minhactalib-bicim.py {} 2>&1 | head -5)"' | sort -n | awk '$2<300||NF>2' &
timeout 110 bash minhactalib-dr.sh | grep -av 'kaynak farkı' | cut -c1-330 | head -30
wait
