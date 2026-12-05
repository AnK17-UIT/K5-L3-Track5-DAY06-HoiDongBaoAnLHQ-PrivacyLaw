#!/usr/bin/env python3
"""Chu trình 1 · Đọc ngay-06/co-so-phap-ly.csv và in kết luận của nhóm cho 8 việc CaseCo muốn làm.

Script chỉ soát giá trị và tính nhất quán; đúng hay sai về luật do giảng viên chữa theo đáp án.
Cách dùng: python3 scripts/kiem_co_so.py"""
import sys

from _chung import CO_SO, NGUYEN_TAC, doc, tach, utf8


def main():
    utf8()
    hd = {r["ma"]: r["hoat_dong"] for r in doc("du-lieu/hoat-dong-xu-ly.csv")}
    rows = {r["ma"]: r for r in doc("ngay-06/co-so-phap-ly.csv")}
    loi = 0
    print("| Mã | Việc | Kết luận | Cơ sở | Nguyên tắc |\n|---|---|---|---|---|")
    for ma, viec in hd.items():
        r = rows.get(ma, {})
        kl, cs, nt = r.get("ket_luan", "").upper(), r.get("co_so", "").upper(), tach(r.get("nguyen_tac", "").upper())
        print(f"| {ma} | {viec[:58]} | {kl or '—'} | {cs or '—'} | {', '.join(nt) or '—'} |")
    print()
    for ma in hd:
        r = rows.get(ma)
        if not r:
            print(f"✗ {ma}: chưa có dòng"); loi += 1; continue
        kl, cs = r.get("ket_luan", "").upper(), r.get("co_so", "").upper()
        nt = tach(r.get("nguyen_tac", "").upper())
        if kl not in ("DUOC", "KHONG"):
            print(f"✗ {ma}: ket_luan phải là DUOC hoặc KHONG"); loi += 1
        if cs not in CO_SO:
            print(f"✗ {ma}: co_so '{cs}' không thuộc {', '.join(CO_SO)}"); loi += 1
        if kl == "DUOC" and cs == "KHONG_CO":
            print(f"✗ {ma}: kết luận DUOC nhưng không có cơ sở pháp lý"); loi += 1
        if [x for x in nt if x not in NGUYEN_TAC]:
            print(f"✗ {ma}: nguyên tắc lạ {[x for x in nt if x not in NGUYEN_TAC]}; dùng {', '.join(sorted(NGUYEN_TAC))}"); loi += 1
        if not nt:
            print(f"✗ {ma}: ghi ít nhất một nguyên tắc liên quan"); loi += 1
        if len(r.get("ly_do", "")) < 15:
            print(f"✗ {ma}: ly_do quá ngắn; viết một câu vì sao"); loi += 1
        if kl == "KHONG" and cs == "DONG_Y":
            print(f"! {ma}: KHONG nhưng ghi DONG_Y: ý nhóm là “cần xin đồng ý riêng”? Ghi rõ trong ly_do")
    if loi:
        print(f"\n{loi} lỗi.")
        return 1
    print("Đủ 8 dòng, giá trị hợp lệ. Mang ra chữa với cả lớp.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
