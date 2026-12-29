#!/bin/sh
# Làm trọn một tập từ kịch bản tới MP4: sh xuong/lam-tap.sh <thư mục tập> <thư mục tạm> <ra.mp4>
# Cần chạy trước một lần: cài VieNeu (cong-cu/vieneu/scripts/install.sh) và npm install trong xuong/may.
set -e
P="$1"; T="$2"; PY="${PY:-$HOME/.vieneu-tts/venv/bin/python}"
python3 xuong/tach.py "$P" "$T"
[ -f "$T/giong.json" ] || { VIENEU_DIR=cong-cu/vieneu/scripts GIONG=giong-ke "$PY" xuong/doc.py "$T"; python3 xuong/tach.py "$P" "$T"; }
node xuong/may/bang.mjs "$P" "$T/phim.json" "$T/bang.json"
python3 xuong/goi-am.py "$P" "$T"; cp "$P/am.json" "$T/"
"$PY" xuong/am.py "$T" "$T/phim.wav"
node xuong/may/quay.mjs "$P" "$T/phim.json" "$T/khung"
sh xuong/ghep.sh "$T/khung" "$T/phim.wav" "$3"
