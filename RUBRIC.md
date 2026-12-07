# Cách chấm · Ngày 6

## Ba lỗi bị trừ ở mọi bài

1. **Owner là Data Engineering, IT hay một phòng ban.** Owner trong `rui-ro.csv` và người ký DPIA là chức danh nghiệp vụ; Data Engineering và IT là custodian.
2. **Sửa dữ liệu trong `du-lieu/`.** Sửa đặc tả, danh sách hệ thống hay yêu cầu của khách để số đẹp là che lỗi. Đối với Lab 6, sửa bài trong `ngay-06/`. Đối với capstone, cập nhật các tệp trong `capstone/` theo [hướng dẫn nộp bài](SUBMISSION.md).
3. **Dùng một sự đồng ý chung cho nhiều mục đích.** Mỗi mục đích một dòng, một cơ sở pháp lý.

## Lab 6 (nhóm, 100 điểm)

| Tiêu chí | Điểm | Đủ điểm khi |
|---|---:|---|
| Cơ sở pháp lý và đồng ý (chu trình 1) | 15 | 10 điểm: kết luận khớp đáp án ở ít nhất 7/8 việc, cơ sở và nguyên tắc đúng, lý do một câu rõ. 5 điểm: đánh giá đúng cả 4 màn hình A–D và gọi đúng điều kiện hỏng của từng màn hình không hợp lệ |
| Yêu cầu của chủ thể (chu trình 2) | 15 | Bản đồ có mọi hệ thống, kể cả bản sao lineage cho thấy; hệ thống giữ theo luật có căn cứ; trả lời đúng câu Y02 trong `lab-6.md` |
| k-ẩn danh (chu trình 3) | 10 | Bảng 12 dòng đạt k ≥ 3; gọi tên nhóm vẫn lộ và vì sao |
| DPIA · luồng dữ liệu | 10 | Tìm đủ hai chặng ra nước ngoài có trong đặc tả (API nhận diện, sao lưu) và đánh dấu SDK chưa rõ nơi lưu; trường trên mũi tên khớp đặc tả |
| DPIA · mục đích và cơ sở | 15 | Tách đủ mục đích, kể cả hai mục đích không có trong thỏa thuận ban đầu; không dựa vào đồng ý của tài xế khi đồng ý không tự nguyện |
| DPIA · cần thiết | 10 | Xử lý trường thu thừa; đề xuất cách ít xâm phạm hơn cho quét mặt và GPS |
| DPIA · rủi ro và biện pháp | 15 | Ít nhất 5 rủi ro đúng loại; biện pháp giảm được điểm; owner là chức danh |
| DPIA · kết luận | 10 | Kết luận khớp rủi ro còn lại; điều kiện cụ thể; có người ký |

Mỗi tiêu chí (và mỗi phần của chu trình 1) chấm đủ, nửa hoặc 0. `python3 -m labkit` chỉ soát hình thức.

## Capstone (nhóm)

Bản nháp DPIA cho một tính năng tự chọn và mục "Bảo vệ dữ liệu cá nhân" của Charter, chấm trong phần bài tập liên tục (15% điểm khóa học, chung với các ngày khác). Hai phần này sẽ được dùng lại trong Checkpoint 2 (Ngày 10): DPIA thành một nửa đánh giá tác động AI.

## Phiếu ra lớp (cá nhân, trên giấy)

Một câu, 0, 1 hoặc 2 điểm.
