#!/bin/bash
# niveau-son.sh <video.mp4>... : amène le son à -14 LUFS sans toucher aux images
for p in "$@"; do i=$(ffmpeg -hide_banner -nostats -i "$p" -vn -af ebur128 -f null - 2>&1 | grep -E "^ +I:" | tail -1 | awk '{print $2}')
g=$(python3 -c "print(round(-14-($i),2))"); ffmpeg -y -v error -i "$p" -c:v copy -af "volume=${g}dB,alimiter=limit=0.84:level=false" -c:a aac -b:a 192k -ar 48000 -movflags +faststart "$p.tmp.mp4" && mv "$p.tmp.mp4" "$p"; echo "$(basename "$(dirname "$p")") $i -> gain $g"; done
