<p align="center">
  <img src="docs/assets/hero.svg" alt="Quyền riêng tư và luật bảo vệ dữ liệu · Track 5 · Ngày 6" width="100%">
</p>

<p align="center">
  <img alt="Python" src="https://img.shields.io/badge/python-3.9%2B-2e548a?style=flat-square">
  <img alt="Buổi" src="https://img.shields.io/badge/bu%E1%BB%95i-3%20gi%E1%BB%9D-1a3355?style=flat-square">
  <img alt="Dữ liệu" src="https://img.shields.io/badge/data-CaseCo%20gi%E1%BA%A3%20l%E1%BA%ADp-2f8f5b?style=flat-square">
  <img alt="Track" src="https://img.shields.io/badge/AI20K-Track%205%20%C2%B7%20Day%206-667085?style=flat-square">
</p>

<h3 align="center">Dựa trên cơ sở pháp lý nào,<br><em>chúng ta được dùng dữ liệu của người này?</em></h3>

---

> **Ví dụ hư cấu.** CaseCo (công ty vận hành app đặt xe), FaceCheck Pte. Ltd. và mọi người, hệ thống, yêu cầu trong [`du-lieu/`](du-lieu/) là giả lập. Vụ Uber bị phạt 290 triệu EUR (2024) dùng trong buổi học là sự kiện có thật.

Ngày 5 trả lời ai được xem dữ liệu, ở dạng nào. Ngày 6 hỏi câu đứng trước: **có được dùng không, cho mục đích gì**. Nhóm tìm cơ sở pháp lý cho 8 việc CaseCo muốn làm, vẽ bản đồ mục đích của 9 hệ thống để trả lời đúng hạn 8 yêu cầu của khách, làm một bảng công bố đạt k-ẩn danh, rồi làm **DPIA** cho tính năng nhận diện khuôn mặt tài xế và chấm điểm an toàn lái xe. Cuối buổi, mỗi nhóm viết bản nháp DPIA cho một tính năng tự chọn.

**Hình thức:** ba chu trình, Lab 6 và capstone làm theo nhóm. Mỗi chu trình có ba vai, **đổi sau mỗi chu trình**: Người gõ, Người đọc, Người chạy. Phiếu ra lớp làm một mình.

**Dành cho ai:** chỉ cần Python 3.9 trở lên, **không cần cài thư viện**. Mọi bài là sửa file CSV, JSON, Markdown rồi chạy script. Mở [`docs/lab/huong-dan-hoc-vien-ngay-6.html`](docs/lab/huong-dan-hoc-vien-ngay-6.html) bằng trình duyệt để xem việc từng phần. [Xem các chặng và điểm tự kiểm](CHECKPOINTS.md).

**Sau buổi học bạn làm được:**
- chỉ ra một việc xử lý dữ liệu dựa trên **sự đồng ý** (Điều 9) hay một trong **năm trường hợp không cần đồng ý** (Điều 19) của Luật 91/2025/QH15, và nguyên tắc nào bị đụng;
- trả lời một yêu cầu xem, sửa, xóa, rút đồng ý **đúng hạn** theo Nghị định 356/2025/NĐ-CP, và tìm đủ mọi bản sao nhờ lineage;
- nhận ra khi nào dữ liệu **ra nước ngoài** và hồ sơ phải có trước đó;
- làm một bảng đạt **k-ẩn danh** và giải thích vì sao vẫn có thể lộ;
- viết **DPIA**: luồng dữ liệu, mục đích và cơ sở, sự cần thiết, rủi ro cho người, biện pháp, rủi ro còn lại và người ký.

## Trước buổi học

1. Fork repo theo [hướng dẫn nộp bài](SUBMISSION.md), clone fork của nhóm về máy rồi chạy:

```bash
python3 check_setup.py
```

Khi thấy `Sẵn sàng`, máy đã chạy được cả bốn script của lab.

2. Mở fork Ngày 3 (catalog, lineage) và Ngày 5 (phân loại, ma trận, lịch lưu giữ) của nhóm: hôm nay dùng lại.

Trên Windows, chạy trong PowerShell và bật UTF-8 để script in được tiếng Việt; nếu máy dùng lệnh `python`, thay `py` bằng `python`.

```powershell
$env:PYTHONUTF8 = "1"
py check_setup.py
```

## Lịch buổi học (3 giờ)

```mermaid
flowchart LR
    M["0:00 Mở đầu<br/>điều khoản 2 phút"] --> C1["0:10 Chu trình 1<br/>cơ sở pháp lý + đồng ý"]
    C1 --> C2["0:30 Chu trình 2<br/>quyền · ra nước ngoài"]
    C2 --> C3["0:50 Chu trình 3<br/>DPIA · k-ẩn danh"]
    C3 --> L["1:20 Lab 6<br/>DPIA, 50 phút"]
    L --> K["2:10 Capstone<br/>bản nháp DPIA"]
    K --> B["2:45 Bàn giao<br/>phiếu ra lớp"]
```

| Giờ | Phần | Nhóm làm ra |
|---|---|---|
| 0:00–0:10 | Mở đầu: đọc điều khoản app CaseCo trong 2 phút, tìm năm chỗ sai. Bình chọn "Người dùng đã bấm Đồng ý thì công ty làm gì cũng được" | Câu trả lời để so lúc cuối giờ |
| 0:10–0:30 | Chu trình 1 · Nguyên tắc, cơ sở pháp lý và đồng ý: 8 việc CaseCo muốn làm, 4 màn hình đồng ý A–D | [`ngay-06/co-so-phap-ly.csv`](ngay-06/co-so-phap-ly.csv), [`ngay-06/dong-y.csv`](ngay-06/dong-y.csv) |
| 0:30–0:50 | Chu trình 2 · Quyền, chuyển ra nước ngoài, mức phạt: bản đồ mục đích cho 9 hệ thống, 8 yêu cầu của khách | [`ngay-06/ban-do-muc-dich.csv`](ngay-06/ban-do-muc-dich.csv) |
| 0:50–1:10 | Chu trình 3 · DPIA và kỹ thuật tăng cường quyền riêng tư: bảng 12 dòng đạt 3-ẩn danh | [`ngay-06/khai-quat.json`](ngay-06/khai-quat.json) |
| 1:10–1:20 | Nghỉ | |
| 1:20–2:10 | **Lab 6 · DPIA** cho FaceCheck và SafeScore (sáu bước, bảng dưới) | [`ngay-06/dpia.md`](ngay-06/dpia.md) và ba file CSV |
| 2:10–2:45 | **Capstone**: bản nháp DPIA cho một tính năng tự chọn; mục Ngày 6 của Charter | [`capstone/dpia-nhap.md`](capstone/dpia-nhap.md), [`capstone/van-hanh/charter-v0.md`](capstone/van-hanh/charter-v0.md) |
| 2:45–3:00 | Bàn giao: bình chọn lại, phiếu ra lớp | Phiếu giấy |

## Lab 6 · DPIA cho FaceCheck và SafeScore (50 phút)

Đọc [`du-lieu/mo-ta-tinh-nang.md`](du-lieu/mo-ta-tinh-nang.md) (đặc tả của nhóm sản phẩm) và [`du-lieu/sdk-thu-thap.csv`](du-lieu/sdk-thu-thap.csv) (app thật sự thu gì). Mỗi bước điền một file, chạy `python3 scripts/kiem_dpia.py` sau mỗi bước.

| Giờ | Bước | File |
|---|---|---|
| 0–8′ | 1 · Luồng dữ liệu: mỗi mũi tên một dòng, ghi trường, Việt Nam hay nước ngoài, bên nhận | `ngay-06/luong-du-lieu.csv` |
| 8–16′ | 2 · Mục đích và cơ sở: mỗi mục đích một dòng, kể cả mục đích "giấu" trong đặc tả | `ngay-06/muc-dich.csv` |
| 16–24′ | 3 · Cần thiết: máy báo trường thu thừa; nhóm trả lời năm câu hỏi | `ngay-06/dpia.md` mục 3, 4, 5 |
| 24–36′ | 4 · Rủi ro cho tài xế: ít nhất 5, khả năng × mức hại | `ngay-06/rui-ro.csv` |
| 36–44′ | 5 · Biện pháp: mọi rủi ro điểm ≥ 4 có biện pháp, owner, điểm sau | `ngay-06/rui-ro.csv` |
| 44–50′ | 6 · Rủi ro còn lại và chữ ký | `ngay-06/dpia.md` mục 6 |

Máy vẽ sơ đồ luồng vào `ket-qua/dpia-tom-tat.md` (Mermaid, GitHub hiển thị được). Máy **không chấm luật**: kết luận đúng hay sai do giảng viên đọc như một hội đồng dữ liệu.

## Luật chơi

Xem thêm [quy định khi làm bài](RULES.md).

> [!IMPORTANT]
> - **Mỗi mục đích một cơ sở pháp lý.** "Đã có đồng ý" không phủ mục đích chưa nêu.
> - **Căn cứ là văn bản và điều.** Chưa chắc thì viết câu hỏi cho Pháp chế, không đoán.
> - **Owner là chức danh nghiệp vụ.** Data Engineering và IT là custodian.
> - **DPIA được phép kết luận "dừng".** Rủi ro còn lại phải ghi thật, kể cả khi nó làm tính năng chậm lại.
> - Không sửa `du-lieu/`. Không đưa dữ liệu thật vào repo hay vào trợ lý AI.

## Chấm điểm

- **Lab 6 (nhóm, 100 điểm):** Cơ sở pháp lý 15 · Yêu cầu của chủ thể 15 · k-ẩn danh 10 · DPIA 60.
- **Capstone (nhóm):** bản nháp DPIA và mục Ngày 6 của Charter, chấm trong phần bài tập liên tục; sẽ dùng lại ở Checkpoint 2 (Ngày 10).
- **Phiếu ra lớp (cá nhân, trên giấy):** một câu, 0/1/2.
- **Sau buổi (cá nhân, LMS):** [handout 17](docs/handouts/17-phieu-ra-lop-va-bai-ve-nha.md).

Chi tiết: **[`RUBRIC.md`](RUBRIC.md)**.

## Nộp bài

Nhóm làm trên **một fork chung** (tên theo mẫu `K5-L3-Track5-DAY06-TenNhom-PrivacyLaw`), đẩy lên nhánh `main`, mỗi thành viên nộp **link fork** trên LMS. Trước khi đẩy:

```bash
python3 -m labkit              # mốc cuối Lab 6
python3 -m labkit --capstone   # thêm bản nháp DPIA và mục Ngày 6 của Charter
```

## Bản đồ repo

```text
README.md            trang này                     RUBRIC.md          cách chấm điểm
AGENTS.md            dành cho agent đang giúp bạn  SUBMISSION.md      cách nộp và tự kiểm
TEAM.md              phân công, vai từng chu trình CHECKPOINTS.md     đầu ra từng chặng
RULES.md             quy định khi làm bài          check_setup.py     kiểm tra môi trường
docs/lab/            hướng dẫn học viên và đồng hồ Lab 6 (mở bằng trình duyệt)
docs/handouts/       hướng dẫn Lab 6, phiếu ra lớp và bài về nhà
du-lieu/             8 việc xử lý, 9 hệ thống và lineage, 8 yêu cầu của khách, bảng 12 dòng và 300 chuyến, đặc tả FaceCheck/SafeScore
ngay-06/             co-so-phap-ly.csv, dong-y.csv, ban-do-muc-dich.csv, khai-quat.json, luong-du-lieu.csv, muc-dich.csv, rui-ro.csv, dpia.md, lab-6.md
capstone/            dpia-nhap.md · van-hanh/charter-v0.md (mục Ngày 6)
scripts/             kiem_co_so.py · kiem_dong_y.py · kiem_yeu_cau.py · kiem_an_danh.py · kiem_dpia.py
labkit/              python3 -m labkit [--capstone]
ket-qua/             bảng công bố và tóm tắt DPIA do script ghi ra
```

<details>
<summary><b>Lỗi thường gặp</b></summary>

| Triệu chứng | Nguyên nhân | Cách gỡ |
|---|---|---|
| `python3: command not found` | Windows dùng `python` hoặc `py` | chạy `py check_setup.py` |
| Chữ Việt in ra lỗi trên Windows | console không dùng UTF-8 | `$env:PYTHONUTF8 = "1"` |
| `co_so '' không thuộc …` | ô còn trống hoặc gõ sai mã | chép đúng mã: `DONG_Y`, `THOA_THUAN`, `BAO_VE_TINH_MANG`, `KHAN_CAP_AN_NINH`, `CO_QUAN_NHA_NUOC`, `LUAT_KHAC`, `KHONG_CO` |
| Nhiều trường trong một ô | phân cách sai | dùng dấu `;`, ví dụ `toa_do_gps;toc_do` |
| `trường không có trong danh mục` | tên trường gõ sai | chép từ `du-lieu/danh-muc-truong.csv` |
| `Lineage có nơi chứa dữ liệu mà bản đồ chưa có` | có bản sao ngoài danh sách hệ thống | thêm dòng cho nơi đó vào `ban-do-muc-dich.csv` |
| `khai-quat.json không đọc được` | JSON sai cú pháp | kiểm dấu phẩy, ngoặc; `{"khoang": 10}` cho tuổi |

</details>

## Ghi công

Nguyên tắc, sự đồng ý, các trường hợp không cần đồng ý và quyền của chủ thể theo Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15 (hiệu lực 1/1/2026); thời hạn trả lời yêu cầu theo Nghị định 356/2025/NĐ-CP, Điều 5; hồ sơ đánh giá tác động theo Nghị định 356, Điều 18 và 19; mức phạt theo Nghị định 330/2026/NĐ-CP (hiệu lực 19/8/2026). Vụ Uber theo [EDPB (2024)](https://www.edpb.europa.eu/news/dutch-sa-imposes-a-fine-of-290-million-euro-on-uber-because-of-transfers-of-drivers-data-to_en). k-ẩn danh theo Sweeney (2002), l-đa dạng theo Machanavajjhala và cộng sự (2007). Diễn giải ngắn, không chép nguyên văn; đây không phải tư vấn pháp lý. VinUniversity · AI20K · Track 5.

## Góp ý bài lab (30 giây)

Chia sẻ phần hướng dẫn còn khó hiểu qua [form góp ý K5](https://docs.google.com/forms/d/e/1FAIpQLSd8Mh7YkGEn-hnaePgbli4KqJ8-rkzCrFOIjr3YyCcrDs1UHA/viewform?usp=publish-editor), chọn **Track 5**, rồi **L3 · Day06**. Form không yêu cầu email, họ tên hoặc MSSV.
