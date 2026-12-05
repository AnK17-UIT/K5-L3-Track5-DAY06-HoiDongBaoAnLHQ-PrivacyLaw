# Handout 16 · Chu trình và Lab 6 từng bước

Mọi bài hôm nay là sửa một file trong `ngay-06/` rồi chạy một script. Mã viết hoa (như `THOA_THUAN`) phải chép đúng.

## Mã dùng chung

**Cơ sở pháp lý (`co_so`)**

| Mã | Nghĩa | Căn cứ |
|---|---|---|
| `DONG_Y` | Sự đồng ý của chủ thể: tự nguyện, biết rõ, từng mục đích, rõ ràng, rút lại được | Luật 91/2025, Điều 9 |
| `BAO_VE_TINH_MANG` | Bảo vệ tính mạng, sức khỏe, quyền lợi trong tình huống khẩn cấp | Điều 19 khoản 1 điểm d điểm a |
| `KHAN_CAP_AN_NINH` | Tình trạng khẩn cấp, an ninh quốc gia, phòng chống tội phạm | Điều 19 khoản 1 điểm b |
| `CO_QUAN_NHA_NUOC` | Hoạt động của cơ quan nhà nước theo luật | Điều 19 khoản 1 điểm c |
| `THOA_THUAN` | Thực hiện thỏa thuận của chủ thể với tổ chức, theo luật | Điều 19 khoản 1 |
| `LUAT_KHAC` | Trường hợp khác theo quy định của pháp luật (ví dụ lưu chứng từ kế toán) | Điều 19 khoản 1 điểm đ |
| `KHONG_CO` | Không có cơ sở | |

**Nguyên tắc (`nguyen_tac`, nhiều mã nối bằng `;`):** `DUNG_MUC_DICH`, `TOI_THIEU`, `CHINH_XAC`, `LUU_CO_THOI_HAN`, `AN_TOAN`, `TRACH_NHIEM` (Luật 91/2025, Điều 3).

## Chu trình 1 · Cơ sở pháp lý và đồng ý (12 phút)

Mở `ngay-06/co-so-phap-ly.csv`. Với mỗi việc H1–H8: `ket_luan` (`DUOC` hoặc `KHONG`), `co_so`, `nguyen_tac`, `ly_do` (một câu).

```bash
python3 scripts/kiem_co_so.py
```

Khi kết luận `KHONG` vì thiếu đồng ý, ghi `co_so` là `DONG_Y` (cơ sở lẽ ra cần) hoặc `KHONG_CO`, và nói rõ trong `ly_do`.

**Phần đồng ý (5 phút).** H2 và H3 hỏng vì *đồng ý* chứ không vì thiếu cơ sở. Đọc bốn màn hình trong `du-lieu/man-hinh-dong-y.md`, chấm từng màn hình vào `ngay-06/dong-y.csv`, mỗi ô `co` hoặc `khong`:

| Cột | Đạt khi |
|---|---|
| `tu_nguyen` | từ chối không bị mất dịch vụ không liên quan |
| `tung_muc_dich` | mỗi mục đích một lần đồng ý, không gộp |
| `biet_ro` | trước khi đồng ý được biết loại dữ liệu, mục đích, bên nhận, cách rút |
| `khang_dinh` | có hành động rõ ràng (tick, bấm); im lặng, ô bật sẵn, "tiếp tục dùng" không tính |
| `rut_duoc` | rút lại dễ như lúc cho |

`hop_le` là `co` chỉ khi cả năm ô là `co`. Căn cứ: Luật 91/2025, Điều 9 (khoản 2: tự nguyện, biết rõ; khoản 4: từng mục đích, không ép kèm, im lặng không là đồng ý); Nghị định 356/2025, Điều 6 (cấm mặc định đồng ý; dữ liệu nhạy cảm phải báo trước); Luật 91 Điều 10 (rút đồng ý).

```bash
python3 scripts/kiem_dong_y.py
```

## Chu trình 2 · Yêu cầu của chủ thể (7 phút)

Mở `ngay-06/ban-do-muc-dich.csv`. Với mỗi hệ thống trong `du-lieu/he-thong.csv`:

| Cột | Giá trị |
|---|---|
| `muc_dich` | một hoặc nhiều mã, nối bằng `;`: `DICH_VU`, `CSKH`, `TIEP_THI`, `KE_TOAN`, `PHAN_TICH`, `HUAN_LUYEN`, `SAO_LUU`, `AN_TOAN`, `KHAC` |
| `co_so` | mã cơ sở pháp lý ở trên |
| `giu_theo_luat` | `co` nếu luật khác buộc giữ dù khách đòi xóa; `khong` nếu không |
| `can_cu_giu` | văn bản và điều, khi `giu_theo_luat` là `co` |

```bash
python3 scripts/kiem_yeu_cau.py
python3 scripts/kiem_yeu_cau.py --chi-tiet Y02
```

Script tính hạn theo **Nghị định 356/2025, Điều 5**:

| Yêu cầu | Phản hồi | Thực hiện | Nếu bên xử lý, bên thứ ba phải cùng làm |
|---|---|---|---|
| Rút đồng ý, hạn chế, phản đối | 2 ngày làm việc | 15 ngày | 20 ngày |
| Xem, sửa, cung cấp | 2 ngày làm việc | 10 ngày | 15 ngày |
| Xóa | 2 ngày làm việc | 20 ngày | 30 ngày |

Mỗi loại được gia hạn tối đa một lần, phải báo lý do cho khách. Script tính ngày thực hiện theo ngày lịch kể từ ngày nhận.

Script đi theo `du-lieu/lineage.csv`: nếu dữ liệu chảy tới một nơi bản đồ chưa có, nó in dòng `!`. Thêm nơi đó vào bản đồ: bản sao nằm ngoài lineage thì không xóa tới.

## Chu trình 3 · k-ẩn danh (7 phút)

Mở `ngay-06/khai-quat.json`, sửa phần `cot`:

```json
"cot": { "tuoi": {"khoang": 10}, "quan": "giu", "gioi_tinh": "giu" }
```

| Quy tắc | Kết quả |
|---|---|
| `"giu"` | giữ nguyên |
| `"bo"` | bỏ cột |
| `{"khoang": 10}` | tuổi theo khoảng 10 năm (`30–39`); thêm `"tren": 60` để gộp `60+` |
| `{"vung": true}` | quận thành vùng theo `du-lieu/vung-quan.csv` |

```bash
python3 scripts/kiem_an_danh.py
```

**k** là số người trong nhóm nhỏ nhất. **l** là số giá trị nhạy cảm khác nhau ít nhất trong một nhóm: l = 1 nghĩa là có nhóm mà ai cũng cùng một điểm đến, biết nhóm là biết điểm đến.

**Mở rộng nếu xong sớm:** đổi `"tap": "300"`, `"k": 5`, `"l": 2`, `"bo_nhom_nho": true`. Mục tiêu: đạt k và l mà bỏ không quá 5% số dòng.

## Lab 6 · DPIA (50 phút)

Đọc `du-lieu/mo-ta-tinh-nang.md` và `du-lieu/sdk-thu-thap.csv` trước. Đọc cả phần "Ghi chú vận hành" và trích điều khoản nhà cung cấp.

**Bước 1 · Luồng dữ liệu** · `ngay-06/luong-du-lieu.csv`

| Cột | Ví dụ |
|---|---|
| `buoc` | `A1` (FaceCheck), `B1` (SafeScore), `C1` (vận hành) |
| `tu`, `den` | tên ngắn tự đặt: `app_tai_xe`, `kho_tai_xe`, `facecheck_sg`… |
| `truong` | tên trường trong `du-lieu/danh-muc-truong.csv`, nối bằng `;` |
| `vi_tri_den` | `VN` hoặc `NUOC_NGOAI` (chưa rõ thì coi là nước ngoài và ghi chú) |
| `ben_nhan` | `CASECO`, `BEN_XU_LY` (làm thay CaseCo theo hợp đồng), `BEN_THU_BA` |

**Bước 2 · Mục đích và cơ sở** · `ngay-06/muc-dich.csv`: mỗi mục đích một dòng (`P1`, `P2`…), `co_so`, `truong_can`, `can_cu`. Đọc kỹ đặc tả: có mục đích được nhắc qua một câu.

**Bước 3 · Cần thiết** · `ngay-06/dpia.md` mục 3, 4, 5. Máy in "Thu thập nhưng không mục đích nào cần": đó là danh sách trường vi phạm tối thiểu hóa.

**Bước 4–5 · Rủi ro và biện pháp** · `ngay-06/rui-ro.csv`

| Cột | Giá trị |
|---|---|
| `loai` | `LO_LOT`, `SAI_MUC_DICH`, `QUYET_DINH_TU_DONG`, `CHUYEN_NUOC_NGOAI`, `THU_THUA`, `KHONG_MINH_BACH`, `LUU_QUA_HAN`, `SAI_SOT` |
| `kha_nang`, `muc_hai` | 1 (thấp), 2, 3 (cao); điểm = tích |
| `bien_phap`, `owner` | bắt buộc khi điểm ≥ 4; owner là chức danh nghiệp vụ |
| `kha_nang_sau`, `muc_hai_sau` | điểm sau biện pháp; không được lớn hơn trước |

**Bước 6 · Kết luận** · `ngay-06/dpia.md` mục 6: `CHAP_NHAN`, `CHAP_NHAN_CO_DIEU_KIEN` hoặc `DUNG`, điều kiện, người ký.

```bash
python3 scripts/kiem_dpia.py
```

Sơ đồ luồng ở `ket-qua/dpia-tom-tat.md`. Dòng `!` là gợi ý của máy (ví dụ "có chặng ra nước ngoài nhưng chưa có rủi ro CHUYEN_NUOC_NGOAI"); dòng `✗` là lỗi phải sửa.

Câu hỏi để thảo luận trong nhóm: nếu tài xế không đồng ý quét mặt thì không nhận được chuyến, sự đồng ý đó có tự nguyện không? Nếu không, mục đích này dựa trên cơ sở nào?

### Bổ sung · Khi dữ liệu sinh trắc bị lộ

`dpia.md` mục 5 có dòng kế hoạch xử lý vi phạm. Nghị định 356:

| Việc | Hạn, mẫu | Căn cứ |
|---|---|---|
| Báo chủ thể bị ảnh hưởng (vị trí, sinh trắc) | 72 giờ kể từ khi phát hiện | Điều 29.1.a |
| Thông báo cơ quan chuyên trách | Mẫu 08: tính chất vụ việc, loại và số lượng dữ liệu, đầu mối, hậu quả, biện pháp | Điều 28 |
| Lưu hồ sơ vi phạm | Ít nhất 5 năm sau khi khắc phục | Điều 29.1.c |

Bên xử lý (FaceCheck) phải báo bên kiểm soát (CaseCo) để CaseCo kịp hạn. `kiem_dpia` cảnh báo nếu luồng có dữ liệu nhạy cảm mà mục 5 chưa có "72 giờ".

### Bổ sung · Mỗi thiếu sót trong DPIA có một khung phạt

Nghị định 330/2026, mức cho tổ chức (cá nhân bằng 1/2). Theo bản tóm tắt toàn văn; đối chiếu bản ký trước khi trích dẫn.

| Thiếu sót | Điều | Khung |
|---|---|---|
| Không có đồng ý hợp lệ, gộp đồng ý | 43 | 30–50 triệu |
| Im lặng coi là đồng ý; xử lý sau yêu cầu dừng | 43 | 50–70 triệu |
| Trễ hạn thực hiện yêu cầu của chủ thể | 44 | 30–40 triệu |
| Không thông báo vi phạm; báo sau 72 giờ | 54 | 20–40 / 40–60 triệu |
| Không lập, nộp hồ sơ DPIA | 55 | 20–30 triệu, buộc dừng xử lý |
| Chuyển ra nước ngoài thiếu hồ sơ / thiếu hợp đồng | 56 | 30–50 / 50–100 triệu |
| Nhận diện mặt tự động để lập hồ sơ, không đồng ý | 71 | 30–50 triệu |

### Câu hỏi debrief

1. CaseCo đề xuất: "FaceCheck là startup dưới 5 năm, được miễn DPIA theo Nghị định 356 Điều 41." Đúng hay sai, vì sao?
2. Nếu FaceCheck phát hiện lộ vector khuôn mặt lúc 22h thứ Sáu, CaseCo phải báo tài xế trước lúc nào?
3. DPIA đạt có đủ để đưa FaceCheck vào chạy theo Luật Trí tuệ nhân tạo 134/2025 không?

