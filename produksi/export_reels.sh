#!/bin/bash
# Gabung video raw + audio mix -> MP4 siap upload TikTok/Reels/Shorts (1080x1920, H.264 high, AAC).
# Pakai: ./export_reels.sh day16
set -e; cd "$(dirname "$0")"; n=$1
ffmpeg -y -loglevel error -i hasil/${n}_raw.mp4 -i hasil/${n}_mix.wav -map 0:v -map 1:a -c:v libx264 -preset slow -crf 18 -profile:v high -pix_fmt yuv420p -r 30 \
  -c:a aac -b:a 192k -ar 44100 -shortest -movflags +faststart hasil/${n}_final.mp4
ffprobe -v error -show_entries format=duration,size -of compact hasil/${n}_final.mp4
