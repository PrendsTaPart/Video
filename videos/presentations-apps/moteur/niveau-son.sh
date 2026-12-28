#!/bin/bash
# niveau-son.sh <video.mp4>... : amène le son à -14 LUFS, crête vraie sous -1 dB, sans toucher aux images
mes(){ ffmpeg -hide_banner -nostats -i "$1" -vn -af ebur128=peak=true -f null - 2>&1 | grep -E "^ +(I|Peak):" | tail -2 | awk '{print $2}' | tr '\n' ' '; }
for p in "$@"; do ffprobe -v error "$p" 2>/dev/null || { echo "ILLISIBLE (rendu en cours ?) : $p"; continue; }; read i c <<<"$(mes "$p")"; d="$i/$c"; n=0
for lim in 0.84 0.72 0.62; do [ $(python3 -c "print(int(abs(-14-($i))>.3 or $c>-1))") = 0 ] && break; n=$((n+1))
g=$(python3 -c "print(round(-14-($i),2) if abs(-14-($i))>.15 else 0)"); ffmpeg -y -v error -i "$p" -c:v copy -af "volume=${g}dB,aresample=192000,alimiter=limit=$lim:level=false,aresample=48000" -c:a aac -b:a 192k -ar 48000 -movflags +faststart "$p.tmp.mp4" && mv "$p.tmp.mp4" "$p"; read i c <<<"$(mes "$p")"; done
echo "$(basename "$(dirname "$p")") $(basename "$p") $d -> $i/$c"; done
