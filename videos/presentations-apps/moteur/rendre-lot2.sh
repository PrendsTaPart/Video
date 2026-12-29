#!/bin/bash
# rendre-lot2.sh <slug>... : prépare et rend un jeu du lot 2 (fil 9:16, Story 9:16, YouTube 16:9, couverture, miniature, sous-titres).
# W = dossier de travail, O = dossier de sortie. PREP=0 saute la préparation déjà faite. Rien n'est publié.
set -e; cd "$(dirname "$0")"; W=${W:-/tmp/lot2/work}; O=${O:-/tmp/lot2/sorties}; mkdir -p "$W" "$O"
for s in "$@"; do
  [ "${PREP:-1}" = 0 ] || python3 prep.py "$W" "pub:$s" "story:$s"
  D="$O/$s"; mkdir -p "$D"
  node rendu.js "$W/$s-pub" v "$D/couverture-tiktok-1080x1920.jpg" --mini 1.6
  node rendu.js "$W/$s-pub" h "$D/miniature-youtube-1280x720.jpg" --mini 1.6
  node rendu.js "$W/$s-pub" v "$D/pub-tiktok-1080x1920.mp4" --debut "$D/couverture-tiktok-1080x1920.jpg" &
  node rendu.js "$W/$s-story" v "$D/story-1080x1920.mp4" --debut "$D/couverture-tiktok-1080x1920.jpg" && node rendu.js "$W/$s-pub" h "$D/youtube-1920x1080.mp4" & wait
  cp "$W/$s-pub/sous-titres-fr.srt" "$D/sous-titres-pub-fr.srt"; cp "$W/$s-story/sous-titres-fr.srt" "$D/sous-titres-story-fr.srt"; cp "$W/$s-pub/icone.png" "$D/icone.png"
  echo "RENDU $s"
done
