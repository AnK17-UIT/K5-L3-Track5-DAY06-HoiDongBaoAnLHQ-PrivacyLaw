#!/usr/bin/env python3
"""Lab 6 · DPIA cho FaceCheck và SafeScore.

Đọc bốn file nhóm viết trong ngay-06/:
  luong-du-lieu.csv  (bước 1)  mỗi mũi tên của luồng dữ liệu: từ đâu, tới đâu, trường nào, ở Việt Nam hay nước ngoài
  muc-dich.csv       (bước 2)  mỗi mục đích một dòng: cơ sở pháp lý, trường cần
  rui-ro.csv         (bước 4–5) mỗi rủi ro cho tài xế: khả năng × mức hại, biện pháp, owner, điểm sau biện pháp
  dpia.md            (bước 3, 6) câu trả lời về sự cần thiết và kết luận có chữ ký

In ra những gì máy tính được: dữ liệu nhạy cảm đi đâu, chặng nào ra nước ngoài, trường thu thập mà không mục đích nào cần
(bước 3), điểm rủi ro trước và sau biện pháp, và những chỗ thiếu nhất quán. Ghi ket-qua/dpia-tom-tat.md kèm sơ đồ Mermaid.
Máy không chấm luật: đúng hay sai do hội đồng (giảng viên) đọc.

Cách dùng: python3 scripts/kiem_dpia.py"""
import re
import sys
from pathlib import Path

from _chung import CO_SO, GOC, doc, la_custodian, tach, utf8

VI_TRI = {"VN", "NUOC_NGOAI"}
BEN = {"CASECO", "BEN_XU_LY", "BEN_THU_BA"}
LOAI_RR = {
    "LO_LOT": "dữ liệu bị lộ, mất",
    "SAI_MUC_DICH": "dùng cho mục đích khác",
    "QUYET_DINH_TU_DONG": "quyết định tự động bất lợi, sai",
    "CHUYEN_NUOC_NGOAI": "chuyển ra nước ngoài",
    "THU_THUA": "thu nhiều hơn cần",
    "KHONG_MINH_BACH": "người có dữ liệu không biết, không khiếu nại được",
    "LUU_QUA_HAN": "lưu quá thời hạn",
    "SAI_SOT": "dữ liệu sai, không sửa được",
}
KET_LUAN = {"CHAP_NHAN", "CHAP_NHAN_CO_DIEU_KIEN", "DUNG"}


def so(v):
    try:
        n = int(v)
        return n if 1 <= n <= 3 else None
    except (TypeError, ValueError):
        return None


def main():
    utf8()
    loi, canh_bao, thay = [], [], []
    dm = {r["truong"]: r for r in doc("du-lieu/danh-muc-truong.csv")}
    sdk = {r["truong"]: r for r in doc("du-lieu/sdk-thu-thap.csv")}
    luong = doc("ngay-06/luong-du-lieu.csv")
    md = doc("ngay-06/muc-dich.csv")
    rr = doc("ngay-06/rui-ro.csv")
    dpia = (GOC / "ngay-06/dpia.md").read_text(encoding="utf-8")

    # ---- bước 1 · luồng
    if len(luong) < 4:
        loi.append(f"luong-du-lieu.csv mới có {len(luong)} mũi tên; luồng trong đặc tả có ít nhất 6")
    di_ra_ngoai, truong_luong = [], set()
    for i, r in enumerate(luong, 1):
        tr = tach(r.get("truong"))
        la = [t for t in tr if t not in dm]
        if la:
            loi.append(f"luồng dòng {i}: trường không có trong danh mục: {', '.join(la)}")
        if r.get("vi_tri_den", "").upper() not in VI_TRI:
            loi.append(f"luồng dòng {i}: vi_tri_den phải là VN hoặc NUOC_NGOAI")
        if r.get("ben_nhan", "").upper() not in BEN:
            loi.append(f"luồng dòng {i}: ben_nhan phải là CASECO, BEN_XU_LY hoặc BEN_THU_BA")
        truong_luong |= set(tr)
        if r.get("vi_tri_den", "").upper() == "NUOC_NGOAI":
            nc = [t for t in tr if dm.get(t, {}).get("dlcn") == "nhay_cam"]
            di_ra_ngoai.append((r.get("tu", "?"), r.get("den", "?"), tr, nc))
    nhay = sorted(t for t in truong_luong if dm.get(t, {}).get("dlcn") == "nhay_cam")
    thay.append(f"Dữ liệu nhạy cảm trong luồng: {', '.join(nhay) or 'không có'}")
    for tu, den, tr, nc in di_ra_ngoai:
        thay.append(f"Ra nước ngoài: {tu} → {den} ({len(tr)} trường{', nhạy cảm: ' + ', '.join(nc) if nc else ''})")
    if di_ra_ngoai:
        thay.append("  → cần hồ sơ đánh giá tác động chuyển dữ liệu cá nhân ra nước ngoài (báo cáo Mẫu số 09, nộp kèm Mẫu 01a/01b; Nghị định 356/2025, Điều 18), gửi cơ quan chuyên trách của Bộ Công an (A05) trong 60 ngày kể từ ngày đầu tiên chuyển (Luật 91, Điều 20)")

    # ---- bước 2 · mục đích
    if len(md) < 2:
        loi.append("muc-dich.csv cần ít nhất 2 mục đích (đặc tả có nhiều hơn một)")
    can = set()
    for r in md:
        cs = r.get("co_so", "").upper()
        if cs not in CO_SO:
            loi.append(f"mục đích {r.get('ma', '?')}: co_so '{cs}' không thuộc {', '.join(CO_SO)}")
        elif cs == "KHONG_CO":
            canh_bao.append(f"mục đích {r.get('ma')}: KHONG_CO cơ sở pháp lý → phần này không được làm; ghi vào kết luận")
        elif cs == "DONG_Y":
            canh_bao.append(f"mục đích {r.get('ma')}: dựa vào đồng ý của tài xế. Nếu không đồng ý thì không nhận được chuyến, đồng ý đó có tự nguyện không?")
        tr = tach(r.get("truong_can"))
        la = [t for t in tr if t not in dm]
        if la:
            loi.append(f"mục đích {r.get('ma')}: trường không có trong danh mục: {', '.join(la)}")
        if not tr:
            loi.append(f"mục đích {r.get('ma')}: ghi truong_can")
        if len(r.get("can_cu", "")) < 6:
            loi.append(f"mục đích {r.get('ma')}: ghi căn cứ (văn bản, điều)")
        can |= set(tr)
    thieu = sorted(can - truong_luong)
    if thieu:
        canh_bao.append(f"mục đích cần {', '.join(thieu)} nhưng luồng không có: vẽ thiếu mũi tên, hoặc mục đích ghi thừa")

    # ---- bước 3 · cần thiết (máy chỉ tính phần tối thiểu hóa)
    thu = truong_luong | set(sdk)
    thua = sorted(thu - can)
    thay.append(f"Thu thập nhưng không mục đích nào cần (tối thiểu hóa): {', '.join(thua) or 'không có'}")

    # ---- bước 4–5 · rủi ro
    if len(rr) < 5:
        loi.append(f"rui-ro.csv mới có {len(rr)} rủi ro; cần ít nhất 5")
    co_loai = set()
    bang = []
    for r in rr:
        ma = r.get("ma", "?")
        l = r.get("loai", "").upper()
        if l not in LOAI_RR:
            loi.append(f"rủi ro {ma}: loai '{l}' không thuộc {', '.join(LOAI_RR)}")
        co_loai.add(l)
        kn, mh = so(r.get("kha_nang")), so(r.get("muc_hai"))
        if kn is None or mh is None:
            loi.append(f"rủi ro {ma}: kha_nang, muc_hai phải là 1, 2 hoặc 3"); continue
        d = kn * mh
        bp, ow = r.get("bien_phap", ""), r.get("owner", "")
        kn2, mh2 = so(r.get("kha_nang_sau")), so(r.get("muc_hai_sau"))
        d2 = kn2 * mh2 if kn2 and mh2 else None
        if d >= 4:
            if len(bp) < 8:
                loi.append(f"rủi ro {ma}: điểm {d} ≥ 4 phải có biện pháp")
            if not ow:
                loi.append(f"rủi ro {ma}: điểm {d} ≥ 4 phải có owner")
            if d2 is None:
                loi.append(f"rủi ro {ma}: ghi kha_nang_sau, muc_hai_sau (1–3) sau biện pháp")
        if ow and la_custodian(ow):
            loi.append(f"rủi ro {ma}: owner '{ow}' là custodian; owner phải là chức danh nghiệp vụ")
        if d2 is not None and d2 > d:
            loi.append(f"rủi ro {ma}: điểm sau biện pháp ({d2}) lớn hơn trước ({d})")
        bang.append((ma, l, d, d2, r.get("rui_ro", "")))
    if di_ra_ngoai and "CHUYEN_NUOC_NGOAI" not in co_loai:
        canh_bao.append("luồng có chặng ra nước ngoài nhưng bảng rủi ro chưa có loại CHUYEN_NUOC_NGOAI")
    if nhay and "LO_LOT" not in co_loai:
        canh_bao.append("luồng có dữ liệu nhạy cảm nhưng chưa có rủi ro LO_LOT")
    if "muc_uu_tien" in truong_luong and "QUYET_DINH_TU_DONG" not in co_loai:
        canh_bao.append("điểm an toàn quyết định mức ưu tiên xếp chuyến nhưng chưa có rủi ro QUYET_DINH_TU_DONG")
    if thua and "THU_THUA" not in co_loai:
        canh_bao.append("có trường thu thừa nhưng chưa có rủi ro THU_THUA")

    # ---- bước 3, 6 · dpia.md
    dong = [d for d in dpia.splitlines() if not d.lstrip().startswith(">")]
    trong = sum(d.count("…") for d in dong)
    if trong:
        loi.append(f"dpia.md còn {trong} chỗ “…” chưa điền")
    if nhay and not re.search(r"72\s*giờ", dpia.split("## 5", 1)[-1].split("## 6", 1)[0]):
        canh_bao.append("luồng có dữ liệu sinh trắc/vị trí nhưng mục 5 chưa nêu hạn 72 giờ báo tài xế khi lộ dữ liệu (Nghị định 356, Điều 29)")
    m = re.search(r"\*\*Kết luận:\*\*\s*([A-Z_]+)", dpia)
    kl = m.group(1) if m else ""
    if kl not in KET_LUAN:
        loi.append(f"dpia.md: dòng **Kết luận:** phải là một trong {', '.join(sorted(KET_LUAN))}")
    con_lai = max([b[3] for b in bang if b[3] is not None], default=0)
    if kl == "CHAP_NHAN" and con_lai >= 6:
        canh_bao.append(f"kết luận CHAP_NHAN nhưng còn rủi ro điểm {con_lai} sau biện pháp")

    # ---- in
    print("## Máy tính được\n")
    for t in thay:
        print("- " + t)
    if bang:
        print("\n| Rủi ro | Loại | Trước | Sau |\n|---|---|---:|---:|")
        for ma, l, d, d2, ten in sorted(bang, key=lambda x: -x[2]):
            print(f"| {ma} · {ten[:50]} | {l} | {d} | {'' if d2 is None else d2} |")
        print(f"\nRủi ro còn lại cao nhất: {con_lai} · kết luận của nhóm: {kl or '—'}")
    for c in canh_bao:
        print("! " + c)
    for x in loi:
        print("✗ " + x)

    # ---- tóm tắt + sơ đồ
    out = GOC / "ket-qua" / "dpia-tom-tat.md"
    out.parent.mkdir(exist_ok=True)
    nut = {}

    def id_(t):
        return nut.setdefault(t, f"n{len(nut)}")
    mm = ["flowchart LR"]
    for r in luong:
        a_, b_ = r.get("tu", "?"), r.get("den", "?")
        nc = any(dm.get(t, {}).get("dlcn") == "nhay_cam" for t in tach(r.get("truong")))
        nhan = ", ".join(tach(r.get("truong")))[:60]
        mui = "==>" if r.get("vi_tri_den", "").upper() == "NUOC_NGOAI" else "-->"
        mm.append(f'    {id_(a_)}["{a_}"] {mui}|"{nhan}{" ⚠" if nc else ""}"| {id_(b_)}["{b_}"]')
    out.write_text("# Tóm tắt DPIA (máy sinh)\n\n```mermaid\n" + "\n".join(mm) + "\n```\n\nMũi tên đậm: ra nước ngoài · ⚠: có dữ liệu nhạy cảm\n\n"
                   + "\n".join("- " + t for t in thay) + "\n", encoding="utf-8")
    print(f"\nĐã ghi {out.relative_to(GOC)}")
    if loi:
        print(f"{len(loi)} lỗi.")
        return 1
    print("Không còn lỗi hình thức. Mang DPIA tới hội đồng (giảng viên).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
