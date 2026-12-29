#!/bin/sh
# Ghép khung hình và tiếng thành MP4 dọc 1080×1920: sh xuong/ghep.sh <thư mục khung> <tiếng.wav> <ra.mp4>
set -e
ffmpeg -v error -y -framerate 30 -pattern_type glob -i "$1/*.jpg" -i "$2" -vf "scale=out_range=tv:out_color_matrix=bt709,format=yuv420p" -colorspace bt709 -color_primaries bt709 -color_trc bt709 \
 -c:v libx264 -preset veryfast -crf 22 -c:a aac -b:a 192k -movflags +faststart -metadata comment="Giong doc AI; hinh, nhac, tieng dong tao bang ma" -shortest "$3"
