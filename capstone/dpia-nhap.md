# DPIA nháp · Gộp hồ sơ tài xế trùng tại CaseCo

## 1 · Mô tả

Một tài xế có thể có hai mã sau khi đăng ký lại. CaseCo cần nhận diện các bản ghi nghi trùng để ghép lịch sử chuyến đúng người và tránh trả tiền nhầm. Phạm vi lấy từ golden record tài xế trong catalog Day03. CaseCo kiểm soát cả ba nguồn nội bộ.

## 2 · Luồng dữ liệu

| Từ | Tới | Trường | Vị trí | Bên nhận |
|---|---|---|---|---|
| Ứng dụng và kho hồ sơ | Hàng chờ đối soát | Mã tài xế, tên chuẩn hóa, điện thoại, biển số | Cần xác nhận vùng lưu | Steward dữ liệu tài xế |
| Hệ thống thanh toán | Màn hình xác minh hạn chế quyền | Mã tài xế, cờ khác biệt tài khoản nhận tiền | Cần xác nhận vùng lưu | Người duyệt tài chính |
| Hàng chờ đã duyệt | Bảng ánh xạ mã | Mã cũ, mã chính, ngày gộp | Cần xác nhận vùng lưu và vùng sao lưu | Vận hành CaseCo |

## 3 · Mục đích và cơ sở pháp lý

| Mục đích | Căn cứ đề xuất | Trường cần |
|---|---|---|
| Liên kết đúng người với chuyến đã thực hiện | Điều 19 khoản 1 điểm d, đối chiếu phạm vi thỏa thuận vận hành | Mã, tên, số liên lạc hoặc biển số để kiểm tra |
| Trả tiền đúng tài xế | Cùng căn cứ thực hiện thỏa thuận chi trả, cần xác nhận với Tài chính | Cặp mã, cờ tài khoản khác biệt, kết quả duyệt |

## 4 · Cần thiết

Phiếu đối soát chỉ cần cờ chênh lệch tài khoản. Hiển thị toàn bộ số tài khoản hoặc bản chụp căn cước cho mọi người duyệt sẽ thu thừa. Dùng liên kết mã có thể đảo ngược để giữ nguyên chứng từ và lịch sử đã khóa sổ.

## 5 · Rủi ro cho người có dữ liệu

| Rủi ro | Khả năng | Mức hại | Biện pháp dự kiến | Owner | Điểm sau dự kiến |
|---|---:|---:|---|---|---:|
| Hai người trùng tên bị ghép, chuyến ghi sai người | 2 | 3 | Đối chiếu thêm điện thoại hoặc biển số, lưu căn cứ duyệt và cho tách lại | Trưởng nhóm Quản lý tài xế | 3 |
| Đổi nhầm tài khoản làm mất khoản chi trả | 2 | 3 | Tạm giữ đúng khoản nghi vấn, xác minh hai bước, yêu cầu Tài chính duyệt và cho tài xế khiếu nại | Trưởng khối Tài chính | 3 |
| Người đọc phiếu thấy thông tin ngân hàng | 2 | 2 | Chỉ hiển thị cờ lệch cho vận hành, giới hạn quyền tài chính và ghi nhật ký truy cập | Trưởng khối Tài chính | 2 |

## 6 · Kết luận

Đề xuất chấp nhận có điều kiện cho thử nghiệm trên bản sao giới hạn quyền. Trước khi gộp thật, thử hoàn tác một ca ghép sai, kiểm tra quyền xem tài khoản và chốt vùng lưu, hạn xóa phiếu. Người ký đề xuất là Trưởng nhóm Quản lý tài xế (cùng Trưởng khối Tài chính cho phần tài khoản nhận tiền) — đã đối chiếu thống nhất với Charter Ngày 6, bảng RACI và phân loại dữ liệu (không giao Owner cho IT/Data Engineering).
