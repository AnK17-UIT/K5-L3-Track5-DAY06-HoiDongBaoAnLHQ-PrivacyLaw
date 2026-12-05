#!/usr/bin/env python3
"""Chu trình 2 · Yêu cầu của chủ thể dữ liệu.

Đọc ngay-06/ban-do-muc-dich.csv (nhóm viết: mỗi hệ thống giữ dữ liệu cho mục đích nào, giữ theo luật hay không),
du-lieu/he-thong.csv, du-lieu/lineage.csv và 8 yêu cầu trong du-lieu/yeu-cau-chu-the.csv. In với mỗi yêu cầu:
hạn phản hồi, hạn thực hiện, đúng hạn hay trễ, hệ thống phải xử lý, phần giữ lại vì luật, và bản sao lineage cho thấy
mà bản đồ chưa có. Bản sao nhóm tự thêm vào bản đồ (không có trong he-thong.csv) được coi là ở bên ngoài.

Thời hạn theo Nghị định 356/2025/NĐ-CP, Điều 5: phản hồi trong 2 ngày làm việc; thực hiện trong 15 ngày (rút đồng ý,
hạn chế, phản đối; 20 ngày nếu bên xử lý, bên thứ ba phải cùng làm), 10 ngày (xem, sửa, cung cấp; 15 ngày) hoặc
20 ngày (xóa; 30 ngày). Ngày thực hiện tính theo ngày lịch kể từ ngày nhận.

Cách dùng: python3 scripts/kiem_yeu_cau.py [--ngay 2026-12-08] [--chi-tiet Y02]"""
import argparse
import datetime as dt
import sys

from _chung import doc, tach, utf8

MUC_DICH = {"DICH_VU", "CSKH", "TIEP_THI", "KE_TOAN", "PHAN_TICH", "HUAN_LUYEN", "SAO_LUU", "AN_TOAN", "KHAC"}
HAN = {  # loại: (ngày thực hiện, ngày nếu có bên ngoài)
    "RUT_DONG_Y": (15, 20), "HAN_CHE": (15, 20), "PHAN_DOI": (15, 20),
    "XEM": (10, 15), "SUA": (10, 15), "CUNG_CAP": (10, 15), "XOA": (20, 30),
}


def ngay(s):
    return dt.date.fromisoformat(s) if s else None


def cong_ngay_lam_viec(d, n, nghi):
    while n:
        d += dt.timedelta(days=1)
        if d.weekday() < 5 and d not in nghi:
            n -= 1
    return d


def con_chau(goc, canh):
    thay, xep = set(), [goc]
    while xep:
        x = xep.pop()
        for a, b in canh:
            if a == x and b not in thay:
                thay.add(b); xep.append(b)
    return thay


def main():
    utf8()
    ap = argparse.ArgumentParser()
    ap.add_argument("--ngay", default="2026-12-08", help="ngày xét trễ hạn cho yêu cầu chưa xong (mặc định 2026-12-08)")
    ap.add_argument("--chi-tiet", default="", help="mã yêu cầu cần in đầy đủ danh sách hệ thống")
    a = ap.parse_args()
    hom_nay = ngay(a.ngay)
    nghi = {ngay(r["ngay"]) for r in doc("du-lieu/ngay-nghi.csv")}
    hts = {r["he_thong"]: r for r in doc("du-lieu/he-thong.csv")}
    canh = [(r["tu"], r["den"]) for r in doc("du-lieu/lineage.csv")]
    bd = {r["he_thong"]: r for r in doc("ngay-06/ban-do-muc-dich.csv")}

    loi = 0
    for h in hts:
        r = bd.get(h)
        if not r or not tach(r.get("muc_dich")):
            print(f"✗ ban-do-muc-dich.csv: chưa ghi mục đích cho {h}"); loi += 1; continue
        la = [m for m in tach(r["muc_dich"].upper()) if m not in MUC_DICH]
        if la:
            print(f"✗ {h}: mục đích lạ {la}; dùng {', '.join(sorted(MUC_DICH))}"); loi += 1
        if r.get("giu_theo_luat", "").lower() not in ("co", "khong"):
            print(f"✗ {h}: giu_theo_luat phải là co hoặc khong"); loi += 1
        elif r["giu_theo_luat"].lower() == "co" and not r.get("can_cu_giu"):
            print(f"✗ {h}: giữ theo luật thì ghi căn cứ (văn bản, điều)"); loi += 1
    if loi:
        print(f"\n{loi} lỗi trong bản đồ. Sửa rồi chạy lại.")
        return 1

    tat_ca = set(hts) | {b for _, b in canh} | {a_ for a_, _ in canh}
    mo_coi = sorted(tat_ca - set(bd))
    if mo_coi:
        print("! Lineage có nơi chứa dữ liệu mà bản đồ chưa có: " + ", ".join(mo_coi))
        print("  Yêu cầu xóa hay rút đồng ý sẽ không chạm tới đó. Hỏi: ai tạo bản sao này, nó ở đâu?\n")

    def md(h):
        return set(tach(bd[h]["muc_dich"].upper())) if h in bd else set()

    print("| Mã | Loại | Phạm vi | Hạn phản hồi | Hạn thực hiện | Tình trạng | Hệ thống xử lý | Giữ vì luật |")
    print("|---|---|---|---|---|---|---|---|")
    chi_tiet = {}
    for y in doc("du-lieu/yeu-cau-chu-the.csv"):
        loai, pv = y["loai"], y["pham_vi"]
        nhan = ngay(y["ngay_nhan"])
        if loai in ("RUT_DONG_Y", "HAN_CHE", "PHAN_DOI"):
            xu_ly = {h for h in bd if pv.upper() in md(h)}
            giu = set()
        elif loai == "SUA":
            xu_ly = {h for h in hts if pv in tach(hts[h]["du_lieu_khach"])}
            giu = set()
        else:  # XEM, CUNG_CAP, XOA: mọi nơi giữ dữ liệu của khách
            xu_ly = set(bd)
            giu = {h for h in xu_ly if bd[h].get("giu_theo_luat", "").lower() == "co"} if loai == "XOA" else set()
            xu_ly -= giu
        # bản sao phía sau trong lineage mà bản đồ không có
        sot = set()
        for h in list(xu_ly):
            sot |= {c for c in con_chau(h, canh) if c not in bd}
        # nơi không có trong he-thong.csv (bản sao nhóm tự thêm) coi là bên ngoài cho tới khi xác minh
        ngoai = any(hts.get(h, {}).get("ben", "KHONG_RO") != "CASECO" for h in xu_ly)
        han_ph = cong_ngay_lam_viec(nhan, 2, nghi)
        n_th = HAN[loai][1 if ngoai else 0]
        han_th = nhan + dt.timedelta(days=n_th)
        ph, xong = ngay(y["ngay_phan_hoi"]), ngay(y["ngay_hoan_thanh"])
        tt = []
        if not ph:
            tt.append("CHƯA PHẢN HỒI" + (" · TRỄ" if hom_nay > han_ph else ""))
        elif ph > han_ph:
            tt.append(f"phản hồi trễ {(ph - han_ph).days} ngày")
        if not xong:
            tt.append("CHƯA XONG" + (" · TRỄ" if hom_nay > han_th else f" · còn {(han_th - hom_nay).days} ngày"))
        elif xong > han_th:
            tt.append(f"xong trễ {(xong - han_th).days} ngày")
        if sot:
            tt.append("bỏ sót " + ", ".join(sorted(sot)))
        tinh = "; ".join(tt) or "đúng hạn"
        print(f"| {y['ma']} | {loai} | {pv} | {han_ph:%d/%m} | {han_th:%d/%m} ({n_th} ngày) | {tinh} | {len(xu_ly)} | {', '.join(sorted(giu)) or '—'} |")
        chi_tiet[y["ma"]] = (xu_ly, giu, sot)
    if a.chi_tiet and a.chi_tiet in chi_tiet:
        x, g, s = chi_tiet[a.chi_tiet]
        print(f"\n{a.chi_tiet} · phải xử lý: {', '.join(sorted(x))}")
        print(f"{a.chi_tiet} · giữ vì luật (ngừng dùng cho mục đích khác): {', '.join(sorted(g)) or 'không'}")
        print(f"{a.chi_tiet} · bản sao bản đồ chưa có: {', '.join(sorted(s)) or 'không'}")
    print(f"\nTrễ tính đến {hom_nay:%d/%m/%Y}. Ngày làm việc bỏ thứ Bảy, Chủ nhật và ngày trong du-lieu/ngay-nghi.csv.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
