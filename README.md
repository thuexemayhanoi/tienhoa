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
| `xuong/` | Tách kịch bản, đọc lời, canh cảnh, đặt tiếng, ghép phim |
| `xuong/may/` | Máy quay 3D, đạo diễn cảnh, chữ trên hình |
| `ghi-chu/loai-cho-muon.md` | Loài cho mượn của tập 6–10 và nguồn |
| `ghi-chu/canva-va-youtube.md` | Canva Pro làm được gì, luật YouTube cần nhớ |

## Làm một tập

```sh
sh cong-cu/vieneu/scripts/install.sh --with-asr --asr-model small      # cài một lần
(cd xuong/may && npm install)                                          # cài một lần
sh xuong/lam-tap.sh phim/tap-02-ho-ly /tmp/t02 "Tap 2.mp4"             # kịch bản -> đọc lời -> đặt tiếng -> quay -> ghép
```

Từng bước nằm trong `xuong/lam-tap.sh`. Sửa vài câu rồi chạy lại thì chỉ câu đổi mới đọc lại (xóa `giong.json` trong thư mục tạm trước), sửa vài cảnh thì xóa khung của cảnh đó rồi chạy lại.
Máy 2 nhân không có card hình: đọc lời một tập khoảng 10 phút, quay khoảng 15–25 phút. Phim 24 hình một giây.
Tệp tiếng và MP4 không để trong repo vì nặng.

### Đạo diễn một cảnh

Mỗi cảnh là một dòng trong `phim/tap-XX-…/canh.js`, `xuong/may/dao-dien.js` lo phần còn lại:

```js
{b:'BC05',                                                     // bối cảnh trong kho, hoặc ['#trời','#chân trời','#đất']
 v:[['SV11', 0,.92,.25, .8, 0, 'vaoT nhun@.2', {ic:[['?',.35]]}]],  // diễn viên: mã, x, y, z, cỡ, quay, động tác @lúc, biểu tượng
 c:'toan:0 / gan:0:.85@.4',                                    // máy quay: kiểu : theo diễn viên số mấy : độ lấp @lúc cắt
 h:'bui rung@.3 chop@.3', ten:['HỒ LY','CHÍN ĐUÔI']}           // hiệu ứng; tên quái vật hiện to
```

Con vật dở dang (cáo năm đuôi, dê đuôi rắn, chó ba đầu…) nằm trong `tai-san/kho/lai.js`. Thẻ giấy lấy thẳng từ cột nhãn của kịch bản. Tiếng động đặt tự động theo động tác bằng `xuong/goi-am.py`; muốn thêm bớt riêng thì viết `am-rieng.json` trong thư mục tập.
Xem thử nhanh: `node xuong/may/quay.mjs <tập> <phim.json> /tmp/xem --w 360 --mau 2 --canh 5-9`.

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
