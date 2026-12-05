#!/usr/bin/env python3
"""Chu trình 1 (phần đồng ý) · Đọc ngay-06/dong-y.csv: nhóm chấm bốn màn hình A–D trong du-lieu/man-hinh-dong-y.md
theo năm điều kiện của một sự đồng ý hợp lệ (Luật 91/2025, Điều 9; Nghị định 356/2025 hướng dẫn cách thể hiện).

  tu_nguyen      tự nguyện: từ chối không bị mất dịch vụ không liên quan, không bị ép
  tung_muc_dich  cho từng mục đích riêng, không gộp nhiều mục đích vào một lần đồng ý
  biet_ro        được thông báo rõ: loại dữ liệu, mục đích, bên nhận, quyền của mình, trước khi đồng ý
  khang_dinh     hành động rõ ràng, khẳng định (tick, bấm); im lặng, ô bật sẵn, "tiếp tục dùng" không phải đồng ý
  rut_duoc       rút lại được, dễ như lúc cho

Mỗi ô ghi `co` hoặc `khong`. `hop_le` là `co` chỉ khi cả năm ô là `co`. Script soát giá trị và tính nhất quán;
đúng hay sai về luật do giảng viên chữa. Cách dùng: python3 scripts/kiem_dong_y.py"""
import sys

from _chung import doc, utf8

DK = ["tu_nguyen", "tung_muc_dich", "biet_ro", "khang_dinh", "rut_duoc"]
MAN_HINH = ["A", "B", "C", "D"]


def main():
    utf8()
    rows = {r.get("man_hinh", "").upper(): r for r in doc("ngay-06/dong-y.csv")}
    loi = 0
    print("| Màn hình | " + " | ".join(DK) + " | Hợp lệ |\n|---|" + "---|" * (len(DK) + 1))
    for m in MAN_HINH:
        r = rows.get(m, {})
        print(f"| {m} | " + " | ".join(r.get(d, "—") or "—" for d in DK) + f" | {r.get('hop_le', '—') or '—'} |")
    print()
    for m in MAN_HINH:
        r = rows.get(m)
        if not r:
            print(f"✗ {m}: chưa có dòng"); loi += 1; continue
        gt = {d: r.get(d, "").lower() for d in DK + ["hop_le"]}
        sai = [d for d, v in gt.items() if v not in ("co", "khong")]
        if sai:
            print(f"✗ {m}: {', '.join(sai)} phải là co hoặc khong"); loi += 1; continue
        du = all(gt[d] == "co" for d in DK)
        if (gt["hop_le"] == "co") != du:
            print(f"✗ {m}: hop_le = {gt['hop_le']} nhưng " + ("đủ năm điều kiện" if du else "có điều kiện là khong")); loi += 1
        if len(r.get("ly_do", "")) < 15:
            print(f"✗ {m}: ly_do quá ngắn; nêu điều kiện hỏng và chi tiết trên màn hình cho thấy điều đó"); loi += 1
    if loi:
        print(f"\n{loi} lỗi.")
        return 1
    print("Đủ 4 màn hình, giá trị nhất quán. Mang ra chữa với cả lớp.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
