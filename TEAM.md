# TEAM · Track 5 · Day 06

- **Tên nhóm** Hội Đồng Bảo An LHQ
- **Lớp**
- **Nhóm đọc chéo DPIA của chúng tôi**

## Thành viên

Trên fork công khai, dùng tên GitHub và để trống họ tên, MSSV. Ghi phần việc ở Lab 6 và capstone Ngày 6 vào cột Phân công.

| STT | Tên GitHub | Họ và tên | MSSV | Phân công |
|---:|---|---|---|---|
| 1 | AnK17-UIT | | | Đánh giá 8 tình huống trong `co-so-phap-ly.csv`, giải thích Y02 và làm `khai-quat.json`. Với DPIA, lập `muc-dich.csv`, đối chiếu với luồng dữ liệu của Jay-Daniel rồi viết `dpia.md`. Phụ trách bản nháp `capstone/dpia-nhap.md`. |
| 2 | Jay-Daniel | | | Đánh giá 4 màn hình trong `dong-y.csv`, lập `ban-do-muc-dich.csv` và kiểm tra lineage. Với DPIA, lập `luong-du-lieu.csv` và `rui-ro.csv`, gửi kết quả rủi ro còn lại cho AnK17-UIT để chốt kết luận. Phụ trách mục bảo vệ dữ liệu cá nhân trong Charter và chạy `labkit` trước khi nộp. |

## Vai trong ba chu trình và Lab 6

Vai đổi sau mỗi chu trình: **Người gõ** (sửa file CSV, JSON, Markdown), **Người đọc** (đọc to đặc tả và yêu cầu, giữ giờ, đối chiếu luật trên slide), **Người chạy** (chạy script, ghi kết quả vào `ngay-06/lab-6.md`).

| Phần | Người gõ | Người đọc | Người chạy |
|---|---|---|---|
| Chu trình 1 · cơ sở pháp lý | AnK17-UIT | Jay-Daniel | Jay-Daniel |
| Chu trình 2 · yêu cầu của chủ thể | Jay-Daniel | AnK17-UIT | AnK17-UIT |
| Chu trình 3 · k-ẩn danh | AnK17-UIT | Jay-Daniel | Jay-Daniel |
| Lab 6 | Jay-Daniel (luồng, rủi ro) và AnK17-UIT (mục đích, DPIA) | AnK17-UIT | Jay-Daniel |

## INDIVIDUAL

Mỗi bạn sao chép mục dưới đây và ghi một việc cụ thể mình đã làm cùng một điều mình học được.

### @Jay-Daniel

- Việc đã làm: Đánh giá 4 màn hình đồng ý trong `ngay-06/dong-y.csv`, lập bản đồ mục đích cho 9 hệ thống kèm bản sao `file_excel_doi_tac` từ lineage trong `ngay-06/ban-do-muc-dich.csv`, vẽ luồng dữ liệu 8 chặng (bắt đủ 3 chặng `NUOC_NGOAI` gồm FaceCheck Singapore, sao lưu Singapore và SDK chưa rõ máy chủ) trong `ngay-06/luong-du-lieu.csv`, lập 8 rủi ro kèm biện pháp và owner nghiệp vụ trong `ngay-06/rui-ro.csv`, và hoàn thiện mục "Bảo vệ dữ liệu cá nhân" trong `capstone/van-hanh/charter-v0.md`.
- Điều học được: Đồng ý chỉ hợp lệ khi đủ cả 5 điều kiện và tách riêng từng mục đích (không ép buộc như màn hình C hay tick sẵn như màn hình D); khi tính toán xử lý yêu cầu xóa (Y02) bắt buộc phải truy vết qua data lineage để không bỏ sót bản sao ẩn ngoài danh mục chính thức và phân biệt rõ Owner nghiệp vụ với Custodian kỹ thuật.

### @AnK17-UIT

- Việc đã làm: Đánh giá H1–H8, đối chiếu Y02, kiểm tra bảng 12 dòng, lập bảng mục đích và tổng hợp DPIA từ kết quả luồng và rủi ro. Soạn DPIA capstone về gộp hồ sơ tài xế trùng.
- Điều học được: Trong bảng 12 chuyến, dù mỗi nhóm có ba người, điểm đến vẫn lộ khi cả ba chuyến trong nhóm đến cùng một bệnh viện.
