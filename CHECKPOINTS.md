# Các chặng và điểm tự kiểm · Ngày 6

Mỗi chặng có một điểm kiểm tra. Chưa qua điểm kiểm tra thì gọi giảng viên trước khi sang chặng sau; hết giờ thì vẫn chữa theo đáp án.

| Giờ | Chặng | Ra được | Điểm kiểm tra |
|---|---|---|---|
| 0:10–0:30 | Chu trình 1 · Cơ sở pháp lý và đồng ý | `ngay-06/co-so-phap-ly.csv` đủ 8 việc; `ngay-06/dong-y.csv` đủ 4 màn hình A–D | `kiem_co_so.py` in `Đủ 8 dòng, giá trị hợp lệ`; `kiem_dong_y.py` in `Đủ 4 màn hình` |
| 0:30–0:50 | Chu trình 2 · Yêu cầu của chủ thể | `ngay-06/ban-do-muc-dich.csv` cho mọi hệ thống, kể cả bản sao lineage cho thấy | `python3 scripts/kiem_yeu_cau.py` in bảng 8 yêu cầu, không còn dòng `!` về bản sao |
| 0:50–1:10 | Chu trình 3 · k-ẩn danh | `ngay-06/khai-quat.json` cho bảng 12 dòng | `python3 scripts/kiem_an_danh.py` in `ĐẠT` với k ≥ 3 |
| 1:20–1:28 | Lab 6 · Bước 1 · Luồng dữ liệu | `ngay-06/luong-du-lieu.csv` ít nhất 6 mũi tên | `kiem_dpia.py` liệt kê được các chặng ra nước ngoài |
| 1:28–1:36 | Lab 6 · Bước 2 · Mục đích và cơ sở | `ngay-06/muc-dich.csv` mỗi mục đích một dòng | Không còn lỗi về `co_so`, `truong_can`, `can_cu` |
| 1:36–1:44 | Lab 6 · Bước 3 · Cần thiết | `ngay-06/dpia.md` mục 3, 4, 5 | Dòng "Thu thập nhưng không mục đích nào cần" đã được trả lời trong mục 3 |
| 1:44–1:56 | Lab 6 · Bước 4 · Rủi ro | `ngay-06/rui-ro.csv` ít nhất 5 rủi ro | Không còn dòng `!` về loại rủi ro còn thiếu |
| 1:56–2:04 | Lab 6 · Bước 5 · Biện pháp | Mọi rủi ro điểm ≥ 4 có biện pháp, owner, điểm sau | Không còn lỗi `điểm ≥ 4 phải có …` |
| 2:04–2:10 | Lab 6 · Bước 6 · Kết luận | `ngay-06/dpia.md` mục 6 có kết luận và người ký; `ngay-06/lab-6.md` | `python3 -m labkit` in `Sẵn sàng nộp` |
| 2:10–2:45 | Capstone | `capstone/dpia-nhap.md`; mục "Bảo vệ dữ liệu cá nhân" trong Charter | `python3 -m labkit --capstone` |
