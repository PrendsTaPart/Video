#!/bin/bash
# rendre-pubs.sh <travail> <sortie> <slug>... : rend la pub verticale et sa couverture, 3 à la fois
W=$1; O=$2; shift 2; cd "$(dirname "$0")"
un(){ s=$1; m=$O/$s; mkdir -p $m; node rendu.js $W/$s-pub v $m/gameplay-vertical-1080x1920.mp4; node rendu.js $W/$s-pub v $m/couverture-gameplay-1080x1920.jpg --mini 1.6; cp $W/$s-pub/sous-titres-fr.srt $m/sous-titres-gameplay-fr.srt; }
export -f un; export W O
printf '%s\n' "$@" | xargs -P 3 -I{} bash -c 'un {}'
echo FINI
