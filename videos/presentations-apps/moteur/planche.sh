#!/bin/bash
# planche.sh <travail> <slug> <sortie> : contrôle visuel rapide des deux formats
W=$1; s=$2; O=$3; mkdir -p $O
T=$(python3 -c "import json;d=json.load(open('$W/$s/data.json'));print(','.join('%.2f'%(p['t0']+(p['t1']-p['t0'])*.62) for p in d['plans'])+',28.9')")
node rendu.js $W/$s v $O/$s-v --images $T; node rendu.js $W/$s h $O/$s-h --images $T
montage $O/$s-v_*.jpg -tile 14x -geometry 210x+2+2 $O/P_$s-v.jpg; montage $O/$s-h_*.jpg -tile 7x -geometry 420x+2+2 $O/P_$s-h.jpg
convert $O/P_$s-v.jpg $O/P_$s-h.jpg -append $O/P_$s.jpg; rm $O/$s-[vh]_*.jpg $O/P_$s-[vh].jpg
