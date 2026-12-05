#!/usr/bin/env python3
"""Kiểm máy trước buổi Ngày 6: Python, các file của lab, chạy thử bốn script. In "Sẵn sàng" là xong."""
import subprocess
import sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except (AttributeError, ValueError):
    pass
G = Path(__file__).resolve().parent
ok = True
if sys.version_info < (3, 9):
    print(f"✗ Cần Python 3.9 trở lên, máy đang có {sys.version.split()[0]}"); ok = False
else:
    print(f"✓ Python {sys.version.split()[0]}")
for f in ["du-lieu/hoat-dong-xu-ly.csv", "du-lieu/he-thong.csv", "du-lieu/lineage.csv", "du-lieu/yeu-cau-chu-the.csv",
          "du-lieu/bang-12.csv", "du-lieu/chuyen-di-cong-bo.csv", "du-lieu/vung-quan.csv", "du-lieu/danh-muc-truong.csv",
          "du-lieu/sdk-thu-thap.csv", "du-lieu/mo-ta-tinh-nang.md", "ngay-06/co-so-phap-ly.csv", "ngay-06/ban-do-muc-dich.csv",
          "ngay-06/khai-quat.json", "ngay-06/luong-du-lieu.csv", "ngay-06/muc-dich.csv", "ngay-06/rui-ro.csv", "ngay-06/dpia.md"]:
    if not (G / f).exists():
        print(f"✗ Thiếu {f}"); ok = False
for s in ["kiem_co_so.py", "kiem_yeu_cau.py", "kiem_an_danh.py", "kiem_dpia.py"]:
    r = subprocess.run([sys.executable, "-X", "utf8", str(G / "scripts" / s)], cwd=G, capture_output=True, encoding="utf-8")
    if "Traceback" in (r.stdout + r.stderr):
        print(f"✗ scripts/{s} lỗi:\n{r.stderr[-400:]}"); ok = False
    else:
        print(f"✓ scripts/{s} chạy được")
print("\nSẵn sàng" if ok else "\nChưa sẵn sàng: xem các dòng ✗ ở trên.")
sys.exit(0 if ok else 1)
