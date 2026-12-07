# Lab 6 · Hội Đồng Bảo An LHQ

## Chu trình 1 · Cơ sở pháp lý

H7 là tình huống cần đối chiếu khi chữa bài. Nhóm chọn DUOC cho việc điều phối bằng số đếm theo quận, với giả thiết không thể xác định lại cá nhân. THOA_THUAN trong bảng chỉ mô tả nguồn dữ liệu chuyến ban đầu.

H1 và H5 cùng dùng thông tin hành trình. Điểm đón và trả phục vụ chuyến khách đặt. Việc bán hành trình để định phí bảo hiểm vượt phạm vi đó.

Chỉ màn hình B hợp lệ. Ở màn hình C, chọn “Để sau” khiến tài xế mất quyền nhận chuyến, vì vậy thao tác xác nhận thiếu tính tự nguyện.

## Chu trình 2 · Yêu cầu của chủ thể

Kết quả theo ngày tham chiếu 08/12/2026 của script.

| Yêu cầu | Hạn thực hiện | Tình trạng máy in | Đối chiếu |
|---|---|---|---|
| Y02 | 05/12 | phản hồi trễ 3 ngày | Hạn phản hồi 09/11, trả lời 12/11. Hoàn tất 04/12 vẫn kịp hạn thực hiện. |
| Y05 | 12/12 | phản hồi trễ 1 ngày; CHƯA XONG · còn 4 ngày | Trả lời 02/12, sau hạn 01/12. Chưa ghi ngày hoàn tất. |
| Y06 | 23/12 | CHƯA PHẢN HỒI · TRỄ; CHƯA XONG · còn 15 ngày | Đã qua hạn phản hồi 07/12. Cần phối hợp bên gửi SMS và bên nhận tệp quảng cáo. |
| Y08 | 30/12 | CHƯA XONG · còn 22 ngày | Đã trả lời 01/12 trước hạn 02/12, còn chờ xác nhận xóa. |

Lineage cho thấy kho phân tích đã xuất `file_excel_doi_tac` cho đối tác bảo hiểm. Với Y02, cần xử lý tại 9 nơi, kể cả bản Excel. Riêng `he_thong_ke_toan` giữ chứng từ thuộc diện lưu theo Điều 41 Luật Kế toán. Phản hồi cho khách phải nêu rõ loại chứng từ và căn cứ giữ.

## Chu trình 3 · k-ẩn danh

Gộp tuổi theo khoảng 10 năm, giữ nguyên quận và giới tính. Bảng 12 dòng có 4 nhóm, k = 3, l = 1, bỏ 0 dòng. Ba phụ nữ 30–39 tuổi ở Quận 3 đều có điểm đến là Bệnh viện Ung bướu. Người biết một chuyến thuộc nhóm này suy ra được điểm đến.

## Lab 6 · DPIA

Máy đếm 3 chặng theo cấu hình nước ngoài. API và bản sao lưu đều ở Singapore. SDK chưa xác định nơi lưu nên tạm xếp cùng diện để rà soát. Có 6 trường thu thừa theo bảng mục đích đã chọn.

R4 (khóa tài khoản nhầm) và R7 (ép đồng ý để nhận chuyến) cùng còn 4 điểm. Câu hỏi gửi Pháp chế: thỏa thuận hiện tại có cho phép xác minh danh tính bằng sinh trắc học và tài xế có thể dùng phương thức nào khác mà vẫn nhận chuyến?

**Kết luận:** DUNG đối với cấu hình hiện tại.
