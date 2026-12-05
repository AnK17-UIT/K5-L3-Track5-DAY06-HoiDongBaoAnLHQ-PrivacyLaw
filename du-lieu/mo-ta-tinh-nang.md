# Đặc tả tính năng: FaceCheck và SafeScore cho tài xế

> Tài liệu của nhóm sản phẩm CaseCo, bản 0.9, gửi hội đồng dữ liệu để làm DPIA. CaseCo và mọi chi tiết là hư cấu.

## Vì sao làm

Quý 3/2026 có 41 vụ "cho mượn tài khoản tài xế" bị phát hiện, và 3 khiếu nại hành khách về lái xe nguy hiểm. Ban điều hành muốn chặn tài khoản bị mượn và thưởng cho tài xế lái an toàn.

## Phần A · FaceCheck (đầu mỗi ca)

1. Khi tài xế bật trạng thái nhận chuyến, app chụp một ảnh khuôn mặt.
2. App gửi ảnh và ảnh căn cước đã lưu từ lúc tuyển (`anh_cccd`) tới API của **FaceCheck Pte. Ltd.**, máy chủ đặt tại **Singapore**.
3. FaceCheck trả về `vector_khuon_mat` và `ket_qua_khop` (khớp, không khớp, điểm tin cậy).
4. CaseCo lưu ảnh, vector, kết quả và thời điểm quét trong kho tài xế (máy chủ tại TP.HCM).
5. Không khớp 2 lần liên tiếp: tài khoản tạm khóa tự động, tài xế phải lên văn phòng.

Trích điều khoản của FaceCheck: *"Nhà cung cấp lưu ảnh đầu vào tối đa 90 ngày và có thể sử dụng ảnh đã ẩn danh hóa để cải thiện mô hình."*

## Phần B · SafeScore (liên tục)

1. App ghi `toa_do_gps`, `toc_do` mỗi giây và `gia_toc` 50 lần mỗi giây khi app đang mở, kể cả khi tài xế không chở khách.
2. Dữ liệu đẩy về kho tài xế mỗi 5 phút.
3. Mô hình tính `diem_an_toan` hằng tuần (phanh gấp, tăng tốc gấp, quá tốc độ).
4. Điểm dùng để đặt `muc_uu_tien` xếp chuyến: điểm thấp thì nhận ít cuốc hơn.
5. Bộ phận Thưởng và kỷ luật tài xế được xem điểm để xét thưởng tháng và kỷ luật.

## Ghi chú vận hành (từ đội hạ tầng)

- Kho tài xế được sao lưu hằng đêm sang dịch vụ đám mây, vùng Singapore.
- App tài xế dùng một SDK phân tích của bên thứ ba; cấu hình mặc định của SDK đang bật (xem `sdk-thu-thap.csv`).
- Ảnh và dữ liệu GPS hiện chưa có thời hạn lưu.
