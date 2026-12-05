"""Hàm dùng chung cho các script Lab 6 (chỉ thư viện chuẩn Python)."""
import csv
import re
import sys
from pathlib import Path

GOC = Path(__file__).resolve().parent.parent

CO_SO = {
    "DONG_Y": "Sự đồng ý của chủ thể (Luật 91/2025, Điều 9)",
    "BAO_VE_TINH_MANG": "Bảo vệ tính mạng, sức khỏe, quyền lợi trong tình huống khẩn cấp (Điều 19.1.a)",
    "KHAN_CAP_AN_NINH": "Khẩn cấp, an ninh quốc gia, phòng chống tội phạm (Điều 19.1.b)",
    "CO_QUAN_NHA_NUOC": "Hoạt động của cơ quan nhà nước (Điều 19.1.c)",
    "THOA_THUAN": "Thực hiện thỏa thuận của chủ thể với tổ chức (Điều 19.1.d)",
    "LUAT_KHAC": "Trường hợp khác theo quy định của pháp luật (Điều 19.1.đ)",
    "KHONG_CO": "Không có cơ sở pháp lý",
}
NGUYEN_TAC = {"DUNG_MUC_DICH", "TOI_THIEU", "CHINH_XAC", "LUU_CO_THOI_HAN", "AN_TOAN", "TRACH_NHIEM"}
CUSTODIAN = re.compile(r"\b(data engineering|it|phòng it|kỹ thuật|ky thuat|hạ tầng|team data)\b", re.I)


def utf8():
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass


def doc(rel):
    p = GOC / rel if not Path(rel).is_absolute() else Path(rel)
    with open(p, encoding="utf-8-sig", newline="") as f:
        return [{k.strip(): (v or "").strip() for k, v in r.items() if k} for r in csv.DictReader(f)]


def tach(s):
    return [x.strip() for x in (s or "").split(";") if x.strip()]


def la_custodian(owner):
    return bool(CUSTODIAN.search(owner or ""))
