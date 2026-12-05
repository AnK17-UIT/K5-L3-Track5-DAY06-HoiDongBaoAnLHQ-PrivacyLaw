#!/usr/bin/env python3
"""Chu trình 3 · k-ẩn danh và l-đa dạng.

Đọc quy tắc khái quát trong ngay-06/khai-quat.json, áp lên du-lieu/bang-12.csv (bảng trên slide) hoặc
du-lieu/chuyen-di-cong-bo.csv (300 chuyến, phần mở rộng), rồi in: k (nhóm nhỏ nhất), l (số giá trị nhạy cảm khác nhau
ít nhất trong một nhóm), số dòng phải bỏ, và các nhóm vi phạm. Ghi bảng đã khái quát ra ket-qua/.

Quy tắc cho từng cột gần định danh:
  "giu"                         giữ nguyên
  "bo"                          bỏ cột (mọi dòng thành "*")
  {"khoang": 10}                tuổi theo khoảng 10 năm: 30–39
  {"khoang": 10, "tren": 60}    như trên, và gộp mọi tuổi từ 60 thành "60+"
  {"vung": true}                quận thành vùng theo du-lieu/vung-quan.csv
"bo_nhom_nho": true bỏ những dòng thuộc nhóm nhỏ hơn k; "bo_toi_da": 0.05 là tỷ lệ dòng được bỏ tối đa.

Cách dùng: python3 scripts/kiem_an_danh.py [--tap 12|300]"""
import argparse
import csv
import json
import sys
from collections import defaultdict

from _chung import GOC, doc, utf8

TAP = {"12": ("du-lieu/bang-12.csv", "diem_den"), "300": ("du-lieu/chuyen-di-cong-bo.csv", "loai_diem_den")}
QI = ["tuoi", "quan", "gioi_tinh"]


def ap_dung(v, cot, quy_tac, vung):
    if quy_tac == "giu":
        return v
    if quy_tac == "bo":
        return "*"
    if isinstance(quy_tac, dict) and "khoang" in quy_tac and cot == "tuoi":
        w = int(quy_tac["khoang"]); t = int(v)
        tren = quy_tac.get("tren")
        if tren is not None and t >= int(tren):
            return f"{int(tren)}+"
        lo = t // w * w
        return f"{lo}–{lo + w - 1}"
    if isinstance(quy_tac, dict) and quy_tac.get("vung") and cot == "quan":
        return vung.get(v, "Khác")
    raise ValueError(f"quy tắc không hợp lệ cho {cot}: {quy_tac!r}")


def main():
    utf8()
    ap = argparse.ArgumentParser()
    ap.add_argument("--tap", choices=list(TAP), default=None, help="12 hoặc 300; mặc định lấy từ khai-quat.json")
    a = ap.parse_args()
    try:
        cfg = json.loads((GOC / "ngay-06/khai-quat.json").read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        print(f"✗ ngay-06/khai-quat.json không đọc được: {e}"); return 1
    tap = a.tap or str(cfg.get("tap", "12"))
    tep, nhay = TAP[tap]
    k_muc, l_muc = int(cfg.get("k", 3)), int(cfg.get("l", 1))
    bo_max = float(cfg.get("bo_toi_da", 0.05))
    qt = cfg.get("cot", {})
    vung = {r["quan"]: r["vung"] for r in doc("du-lieu/vung-quan.csv")}
    rows = doc(tep)
    try:
        for r in rows:
            r["_nhom"] = tuple(ap_dung(r[c], c, qt.get(c, "giu"), vung) for c in QI)
    except (ValueError, KeyError) as e:
        print(f"✗ {e}"); return 1
    nhom = defaultdict(list)
    for r in rows:
        nhom[r["_nhom"]].append(r)
    bo = []
    if cfg.get("bo_nhom_nho"):
        for g, rs in list(nhom.items()):
            if len(rs) < k_muc:
                bo += rs; del nhom[g]
    if not nhom:
        print("✗ Không còn dòng nào sau khi bỏ nhóm nhỏ."); return 1
    k = min(len(v) for v in nhom.values())
    l = min(len({r[nhay] for r in v}) for v in nhom.values())
    ty_le_bo = len(bo) / len(rows)
    print(f"Tập {tep}: {len(rows)} dòng · {len(nhom)} nhóm · k = {k} · l = {l} · bỏ {len(bo)} dòng ({ty_le_bo:.1%})")
    print(f"Mục tiêu trong khai-quat.json: k ≥ {k_muc}, l ≥ {l_muc}, bỏ không quá {bo_max:.0%} số dòng\n")
    xau = [(g, v) for g, v in nhom.items() if len(v) < k_muc or len({r[nhay] for r in v}) < l_muc]
    for g, v in sorted(xau, key=lambda x: len(x[1]))[:12]:
        gt = sorted({r[nhay] for r in v})
        ly_do = []
        if len(v) < k_muc:
            ly_do.append(f"chỉ {len(v)} người")
        if len(gt) < l_muc:
            ly_do.append(f"chỉ {len(gt)} giá trị nhạy cảm: {', '.join(gt)}")
        print(f"  ✗ {' · '.join(g)}: {'; '.join(ly_do)}")
    if len(xau) > 12:
        print(f"  … và {len(xau) - 12} nhóm khác")
    out = GOC / "ket-qua" / f"cong-bo-{tap}.csv"
    out.parent.mkdir(exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(QI + [nhay])
        for g, v in nhom.items():
            for r in v:
                w.writerow(list(g) + [r[nhay]])
    dat = k >= k_muc and l >= l_muc and ty_le_bo <= bo_max
    if ty_le_bo > bo_max:
        print(f"  ✗ bỏ {ty_le_bo:.1%} số dòng, quá {bo_max:.0%}: bảng công bố mất quá nhiều thông tin")
    print(f"\n{'ĐẠT' if dat else 'CHƯA ĐẠT'} · đã ghi {out.relative_to(GOC)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
