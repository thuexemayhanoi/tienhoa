# tienhoa

Tiến hoá giả tưởng hài: ném một con vật thật vào chỗ nó không sống nổi, cho nó mượn đồ của loài có thật, món nào cũng có **tác dụng phụ**, cuối cùng nó thành quái vật trong truyền thuyết.

- 10 video dọc 1080×1920, mỗi video 2:00–2:55
- Một người kể, giọng nam, nhanh 5,08 chữ/giây (đúng tốc độ kênh Bi)
- Hài vừa đủ, khoa học có nguồn

## Trong repo có gì

| Thư mục | Nội dung |
|---|---|
| `ma-tran-10-tap.md` | 10 tập, thứ tự làm, tình trạng |
| `phim/tap-XX-…/` | Kịch bản, nguồn dữ kiện, bảng cảnh, phụ đề, SEO của từng tập |
| `tai-san/bang-tai-san-10-tap.csv` | 232 tài sản của 10 tập, mã và tập dùng |
| `tai-san/kho/` | 158 mô hình dựng bằng mã: 60 sinh vật, 9 người, 34 bối cảnh, 35 đạo cụ, 20 hiệu ứng |
| `tai-san/xem/` | Ảnh xem nhanh toàn bộ kho hình |
| `tai-san/am/` | 61 tiếng động, 13 bản nhạc (`tep/`) và mã tạo ra chúng |
| `tai-san/qa.csv` | Điểm kiểm từng tài sản |
| `tai-san/giong-ke/` | Giọng kể của kênh này: Hải Đăng, chủ kênh duyệt 29/12/2026 |
| `tai-san/giong-bi/` | Giọng Bi, chép nguyên từ `bi-video` |
| `cong-cu/` | Bộ đọc giọng, chép nguyên từ `bi-video` |
| `xuong/` | Tách kịch bản, đọc lời, canh cảnh, tiếng động, ghép phim |
| `xuong/may/` | Máy quay 3D: sinh vật, giếng, làng, chữ trên hình |
| `ghi-chu/loai-cho-muon.md` | Loài cho mượn của tập 6–10 và nguồn |
| `ghi-chu/canva-va-youtube.md` | Canva Pro làm được gì, luật YouTube cần nhớ |

## Làm một tập

```sh
sh cong-cu/vieneu/scripts/install.sh --with-asr --asr-model small      # cài một lần
P=phim/tap-01-thuong-luong; T=/tmp/t01
python3 xuong/tach.py $P $T                                            # kịch bản -> lời đọc, seo.json
VIENEU_DIR=cong-cu/vieneu/scripts GIONG=giong-ke ~/.vieneu-tts/venv/bin/python xuong/doc.py $T
python3 xuong/tach.py $P $T                                            # canh cảnh theo giọng thật, ra canh.csv, phu-de.srt
(cd xuong/may && npm install)                                          # cài một lần
node xuong/may/quay.mjs $P $T/phim.json $T/khung --w 1080              # quay hình; xem thử nhanh: --mau 3
cp $P/am.json $T/ && ~/.vieneu-tts/venv/bin/python xuong/am.py $T $T/phim.wav
sh xuong/ghep.sh $T/khung $T/phim.wav "Tap 1.mp4"
```

Diễn xuất và máy quay từng cảnh nằm trong `phim/tap-XX-…/canh.js`, tiếng động trong `am.json`. Hiện mới dựng hình cảnh 1–4 của tập 1; quay riêng bằng `--canh 1-4` và thêm số `4` ở cuối lệnh `am.py`.

Bỏ `GIONG=giong-ke` thì đọc bằng giọng Bi. Sửa vài câu rồi chạy lại: chỉ câu đổi mới đọc lại. Máy 2 nhân đọc một tập mất khoảng 10 phút.
Tệp tiếng và MP4 không để trong repo vì nặng.

## Dùng kho tài sản

```sh
node xuong/may/xem.mjs /tmp/xem SV11,BC05 --w 900 --h 900              # xem vài món; SV, NG, BC, DC, HU hoặc tatca để xem cả nhóm
node xuong/may/xem.mjs /tmp/xem SV --cot 6 --co 330 --to bang.jpg      # ghép thành một tấm
~/.vieneu-tts/venv/bin/python tai-san/am/lam-am.py AT03                # làm lại một tiếng; bỏ mã để làm lại hết
```

Mỗi mô hình lấy qua `KHO[mã].dung()` trong `tai-san/kho/kho.js`: trả về vật thể `g` và hàm `dien(t)` cho nó cử động. Sửa bảng CSV thì giữ nguyên chữ `(ATxxx)` ở tiếng chép từ `bi-video`, vì `lam-am.py` đọc chữ đó.

Trong `qa.csv`, hình chấm bằng mắt trên ảnh đã quay. Âm thanh chỉ chấm bằng máy đo và máy nhận dạng; món ghi "Cần nghe" phải có người nghe rồi mới dùng.

## Cách viết kịch bản

Mỗi cảnh một dòng, ba phần cách nhau bằng `|`: `hình | nhãn trên màn hình ~ dòng nhỏ | lời đọc`.

Khung truyện: rơi xuống → nguy → quầy mượn đồ → 4–5 món, món nào cũng có tác dụng phụ → biến cố → tính tiền → tên quái vật → câu chốt gọi lại trò đùa đầu phim. Khoảng 650–750 chữ.
