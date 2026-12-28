#!/bin/bash
# rendre-tout.sh <travail> <sortie> <slug>... : rend les deux formats et les miniatures, 3 à la fois
W=$1; O=$2; shift 2; cd "$(dirname "$0")"; mkdir -p $O
un(){ s=$1; f=$2; m=$O/$s; mkdir -p $m
 if [ $f = v ]; then node rendu.js $W/$s v $m/presentation-verticale-1080x1920.mp4; node rendu.js $W/$s v $m/couverture-verticale-1080x1920.jpg --mini 1.2
 else node rendu.js $W/$s h $m/presentation-youtube-1920x1080.mp4; node rendu.js $W/$s h $m/mini.jpg --mini 1.2; convert $m/mini.jpg -resize 1280x720 -quality 92 $m/miniature-youtube-1280x720.jpg; rm $m/mini.jpg; cp $W/$s/sous-titres-fr.srt $m/; fi; }
export -f un; export W O
for s in "$@"; do echo $s v; echo $s h; done | xargs -P 3 -n 2 bash -c 'un $0 $1'
echo FINI
