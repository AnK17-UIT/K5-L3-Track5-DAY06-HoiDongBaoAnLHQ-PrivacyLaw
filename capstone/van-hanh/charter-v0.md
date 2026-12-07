# Charter quản trị dữ liệu CaseCo · v0 · Nhóm Hội Đồng Bảo An LHQ

> Charter này lớn dần qua 13 ngày. Chép các mục đã nộp ở Checkpoint 1 (Ngày 2–5) từ fork Ngày 5, kể cả phần sửa theo phản hồi. Ngày 6 điền mục "Bảo vệ dữ liệu cá nhân". Các mục khác để nguyên dòng "Điền ở Ngày …".

## Phạm vi và mục tiêu

Điền ở Ngày 12.

## Vai trò

Điền ở Ngày 5: chép bảng RACI nhóm làm ở Ngày 2 vào đây (bắt buộc cho Checkpoint 1). Ngày 12 rà lại.

## Glossary & catalog

- Ai sở hữu chương trình catalog (chức danh): …
- Baseline độ phủ "đủ cả ba" (owner, mô tả đã duyệt, dữ liệu cá nhân) trên các dòng catalog, ngày đo (lấy từ `python3 -m labkit`): …
- Mục tiêu sau 90 ngày (số, hạn và một chỉ số chất lượng đi kèm): …
- Quy tắc mô tả do AI viết: …
- Luồng duyệt thuật ngữ (ai đề xuất, ai duyệt, trạng thái nào): …
- Nhịp rà lại catalog và glossary: …
- Chỉ số này có thể bị "làm đẹp" thế nào, và nhóm chặn bằng cách nào: …

## Lineage và chất lượng dữ liệu

Điền ở Ngày 4 (chép từ fork Ngày 4).

> Thay dòng "Điền ở Ngày 4." bằng các ý dưới đây, mỗi ý một gạch đầu dòng, không để lại "…":
>
> - Owner chương trình chất lượng dữ liệu (chức danh): <một chức danh, không phải đơn vị hay Data Engineering>
> - CDE trọng yếu và số quy tắc của mỗi CDE: <từ capstone/chat-luong/quy-tac-cde.md>
> - Mức sự cố 1/2/3 và SLA khoanh vùng: <từ capstone/chat-luong/sla.csv>
> - Quy tắc nào chặn pipeline, quy tắc nào chỉ cảnh báo, và vì sao: <...>
> - Lineage cột và thay đổi nguồn nguy hiểm nhất: <link capstone/chat-luong/lineage-cot.md>
> - Hợp đồng với bên cung cấp: số ngày báo trước khi đổi kiểu hoặc đơn vị: <...>
> - Chi phí một lỗi theo quy tắc 1-10-100 (phòng ngừa, sửa, để lọt): <một ví dụ của CaseCo>
> - Kết quả do trợ lý AI nháp được duyệt thế nào (skill caseco-dq-rule, caseco-dq-incident): <...>
> - Nhịp rà quy tắc và ngưỡng: <...>

## Phân loại, truy cập và vòng đời

Điền ở Ngày 5.

> Thay dòng "Điền ở Ngày 5." bằng các ý dưới đây, mỗi ý một gạch đầu dòng, không để lại "…":
>
> - Bốn lớp dữ liệu của CaseCo và quy tắc xử lý tối thiểu của mỗi lớp (lưu, truyền, chia sẻ, dán vào công cụ AI): <...>
> - Cách lớp nội bộ khớp với phân loại pháp lý (dữ liệu cá nhân cơ bản, nhạy cảm; dữ liệu quan trọng, cốt lõi): <...>
> - Ai duyệt phân loại một trường mới, và trong bao lâu: <...>
> - Mô hình truy cập (RBAC, ABAC hay kết hợp) và một ví dụ điều kiện ABAC: <link ngay-05/ma-tran-truy-cap.csv>
> - Ai duyệt cấp quyền vào dữ liệu Hạn chế, và nhịp rà quyền: <...>
> - Kỹ thuật bảo vệ cho từng lớp khi lưu, khi hiển thị, khi đưa sang phân tích: <...>
> - Khóa token và khóa mã hóa do ai giữ, ở đâu: <...>
> - Lịch lưu giữ, người ký lệnh xóa, cách lưu bằng chứng xóa, và ai được đặt hoặc gỡ lệnh giữ pháp lý: <link ngay-05/lich-luu-giu.csv>
> - Một câu hỏi về căn cứ pháp lý đã gửi Pháp chế và đang chờ trả lời: <...>

## Bảo vệ dữ liệu cá nhân

- Cơ sở pháp lý cho ba hoạt động xử lý chính của CaseCo, theo Luật 91/2025 (Điều 9 hoặc Điều 19): (1) Điều phối đặt xe và chăm sóc khách hàng dựa trên thực hiện thỏa thuận với khách hàng (Điều 19 khoản 1 điểm d); (2) Lưu hóa đơn và chứng từ thanh toán trên hệ thống kế toán dựa trên quy định pháp luật khác (Điều 19 khoản 1 điểm đ — Luật Kế toán 88/2015 Điều 41); (3) Tiếp thị SMS, chạy đối tượng quảng cáo, phân tích hành vi và huấn luyện mô hình gợi ý điểm đến dựa trên sự đồng ý tách riêng theo từng mục đích (Điều 9). Không được chia sẻ dữ liệu sang đối tác bên thứ ba hoặc xuất Excel ra ngoài khi chưa có cơ sở pháp lý riêng.
- Cách xin, lưu bằng chứng và cho rút lại sự đồng ý (theo từng mục đích, không mặc định): Mỗi mục đích một ô chọn để trống (không tick sẵn, không gộp nhiều mục đích, không ép đồng ý mới cho đặt xe/nhận chuyến), thông báo rõ loại dữ liệu nhạy cảm trước khi đồng ý (Nghị định 356/2025 Điều 6). Hệ thống lưu log append-only gồm ID chủ thể, dấu thời gian, phiên bản thông báo và lựa chọn cụ thể; cho phép rút lại ngay trong Cài đặt ứng dụng (không hiệu lực hồi tố, không bắt gửi đơn giấy).
- Quy trình yêu cầu của chủ thể: kênh nhận, cách xác minh, owner chịu hạn, thời hạn theo Nghị định 356 Điều 5: Tiếp nhận qua nút trong app, email và tổng đài; xác minh danh tính qua phiên đăng nhập hoặc OTP/thông tin định danh trước khi xử lý; đối chiếu đầy đủ 9 hệ thống và bản sao theo lineage trong [ngay-06/ban-do-muc-dich.csv](../../ngay-06/ban-do-muc-dich.csv) (do Trưởng khối Vận hành / Trưởng bộ phận Chăm sóc khách hàng / Trưởng Marketing chịu hạn theo miền dữ liệu, với sự giám sát của Người phụ trách bảo vệ dữ liệu). Thời hạn: phản hồi trong 2 ngày làm việc; thực hiện xem/sửa/cung cấp trong 10 ngày (15 ngày nếu có bên ngoài), rút đồng ý/hạn chế/phản đối trong 15 ngày (20 ngày nếu có bên ngoài), xóa trong 20 ngày (30 ngày nếu có bên ngoài), gia hạn tối đa 1 lần và có log bằng chứng xóa.
- Danh sách các chặng chuyển dữ liệu ra nước ngoài và tình trạng hồ sơ đánh giá: (1) Đồng bộ tệp đối tượng quảng cáo sang nền tảng bên thứ ba ở nước ngoài và sao lưu hằng tuần cơ sở dữ liệu vận hành lên đám mây vùng Singapore; (2) Trong dự án FaceCheck/SafeScore: gửi `anh_khuon_mat`, `anh_cccd` sang API FaceCheck Pte. Ltd. (Singapore), sao lưu hằng đêm kho tài xế sang Singapore, và luồng SDK phân tích bên thứ ba chưa rõ vị trí máy chủ (xếp diện nước ngoài cho tới khi xác minh). Tình trạng: chưa mở chạy thực tế — bắt buộc lập và nộp hồ sơ đánh giá tác động chuyển dữ liệu cá nhân ra nước ngoài (Mẫu 09 kèm hợp đồng xử lý dữ liệu theo Nghị định 356 Điều 18) tới A05 Bộ Công an trong 60 ngày kể từ ngày chuyển đầu tiên (Luật 91 Điều 20).
- DPIA đã làm, kết luận, rủi ro còn lại và người ký: Nhóm đã lập DPIA 6 bước cho tính năng FaceCheck và SafeScore tại [ngay-06/dpia.md](../../ngay-06/dpia.md) cùng bảng rủi ro 8 mục; rủi ro còn lại cao nhất hiện ở mức điểm 4 (`QUYET_DINH_TU_DONG` khi khóa/hạ ưu tiên chuyến và `KHONG_MINH_BACH` về cơ sở pháp lý/đồng ý khi nhận chuyến), đề xuất chỉ chấp nhận có điều kiện hoặc tạm dừng phần chưa đủ điều kiện cho tới khi tắt SDK thu thừa, cắt điều khoản FaceCheck dùng ảnh train model, xin ý kiến Pháp chế và hoàn tất hồ sơ Mẫu 09/10; người ký nghiệp vụ: Trưởng khối Vận hành & Trưởng nhóm Quản lý tài xế cùng Người phụ trách bảo vệ dữ liệu.
- Kỹ thuật tăng cường quyền riêng tư cho dữ liệu chia sẻ, công bố (k, l, ngưỡng gộp tối thiểu): Áp dụng khái quát hóa cột gần định danh theo cấu hình tại [ngay-06/khai-quat.json](../../ngay-06/khai-quat.json), kiểm soát đạt `k`-ẩn danh (`k ≥ 3` với tập 12 dòng và `k ≥ 5` với tập 300 chuyến), kiểm tra `l`-đa dạng (`l ≥ 2`) để chống lộ thuộc tính nhạy cảm ở các nhóm đồng nhất, kết hợp loại bỏ nhóm nhỏ vượt ngưỡng tối đa 5% số dòng và không công bố định danh trực tiếp.
- Nhân sự bảo vệ dữ liệu cá nhân và người nhận báo cáo vi phạm: Người phụ trách bảo vệ dữ liệu (DPO) là đầu mối tiếp nhận báo cáo sự cố, phối hợp với Trưởng khối Vận hành và Trưởng nhóm Quản lý tài xế kích hoạt quy trình ứng phó: bên xử lý báo ngay cho CaseCo, CaseCo lập biên bản, thông báo cơ quan chuyên trách (A05) theo Mẫu 08 (Nghị định 356 Điều 28) và thông báo trực tiếp tới chủ thể bị ảnh hưởng chậm nhất trong 72 giờ kể từ khi phát hiện nếu liên quan dữ liệu vị trí hoặc sinh trắc học (Nghị định 356 Điều 29), lưu hồ sơ vi phạm tối thiểu 5 năm sau khi khắc phục.

> Thay dòng "Điền ở Ngày 6." bằng các ý dưới đây, mỗi ý một gạch đầu dòng, không để lại "…":
>
> - Cơ sở pháp lý cho ba hoạt động xử lý chính của CaseCo, theo Luật 91/2025 (Điều 9 hoặc Điều 19): <...>
> - Cách xin, lưu bằng chứng và cho rút lại sự đồng ý (theo từng mục đích, không mặc định): <...>
> - Quy trình yêu cầu của chủ thể: kênh nhận, cách xác minh, owner chịu hạn, thời hạn theo Nghị định 356 Điều 5: <link ngay-06/ban-do-muc-dich.csv>
> - Danh sách các chặng chuyển dữ liệu ra nước ngoài và tình trạng hồ sơ đánh giá: <...>
> - DPIA đã làm, kết luận, rủi ro còn lại và người ký: <link ngay-06/dpia.md>
> - Kỹ thuật tăng cường quyền riêng tư cho dữ liệu chia sẻ, công bố (k, l, ngưỡng gộp tối thiểu): <link ngay-06/khai-quat.json>
> - Nhân sự bảo vệ dữ liệu cá nhân và người nhận báo cáo vi phạm: <...>
