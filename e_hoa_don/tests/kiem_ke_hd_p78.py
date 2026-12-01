"""Sinh bảng băm NGUON rồi kiểm kê HD-P78 sau cùng, không sửa mã runtime."""

import argparse
from hashlib import sha256
from importlib.metadata import version
import json
from pathlib import Path
import platform

ENGINE = Path(__file__).resolve().parents[1]
GOI = ENGINE / "goi/e_hoa_don"
MOC = "## Kiểm kê cuối HD-P78 — 1.2.0, 01/12/2026"


def sinh(ket_thuc):
    nguon = GOI / "NGUON.md"
    text = nguon.read_text(encoding="utf-8").split(MOC, 1)[0].rstrip()
    rows = []
    for f in sorted(GOI.rglob("*")):
        if not f.is_file() or f == nguon:
            continue
        raw = f.read_bytes()
        lf = raw.replace(b"\r\n", b"\n") if f.suffix in {".py", ".md", ".json", ".xml", ".lock", ".txt"} else raw
        rows.append(f"| `{f.relative_to(GOI).as_posix()}` | {len(raw)} | `{sha256(raw).hexdigest()}` | `{sha256(lf).hexdigest()}` |")
    text += "\n\n" + MOC + "\n\nTính sau mọi thay đổi gói; không tự băm NGUON.md. Cột LF chỉ chuẩn hóa CRLF của tệp văn bản. Không có bytecode/symlink/dependency mới trong gói. Kiểm kê ngoài gói có băm NGUON và bằng chứng PDF/PNG ở docs/anh-hd-p78/kiem_ke.json. Đã kiểm bằng Core giả (CoreGia).\n\n| Tệp trong gói | Bytes | SHA-256 bytes thực | SHA-256 chuẩn LF |\n|---|---:|---|---|\n" + "\n".join(rows) + "\n"
    nguon.write_text(text, encoding="utf-8", newline="\n")
    inventory = ENGINE / "docs/anh-hd-p78/kiem_ke.json"
    paths = [f for folder in (GOI, ENGINE / "tests/demo/hd-p78", ENGINE / "docs/nguon-hd-p78", ENGINE / "docs/anh-dl-4", inventory.parent)
             for f in folder.rglob("*") if f.is_file() and f != inventory]
    paths += [ENGINE / f for f in ("docs/VIEC.md", "docs/HD-P78-PROFILE.md", "tests/test_hd_p78.py", "tests/test_dl_4.py", "tests/tao_mau_hd_p78.py", "tests/xuat_bang_chung_hd_p78.py", "tests/kiem_ke_hd_p78.py", "tests/demo/dap-an.json")]
    result = {
        "lat": "HD-P78", "phien_ban_engine": "1.2.0", "ngay": "2026-12-01",
        "bat_dau": "2026-12-01T10:02:00+07:00", "ket_thuc": ket_thuc,
        "luot_sua": {"bat_dau": "2026-12-01T10:41:00+07:00", "ket_thuc": ket_thuc},
        "moi_truong": {"python": platform.python_version(), **{k: version(k) for k in ("kho_tri_thuc_sdk", "pytest", "pypdfium2", "Pillow")}},
        "kiem_bang": "Core giả (CoreGia)", "chu_ky_so": "CHUA_KIEM", "hoa_don_that": "CHUA_CHAY",
        "xsd_cong_bo": "CHUA_TAI_DUOC_KHONG_KIEM_XSD", "linux": "CHUA_CHAY_INTERPRETER",
        "quy_tac": "Băm bytes thực; không tự băm kiem_ke.json. Đường dẫn tương đối với e_hoa_don/.",
        "tep": [{"ten": f.relative_to(ENGINE).as_posix(), "bytes": f.stat().st_size, "sha256": sha256(f.read_bytes()).hexdigest()} for f in sorted(set(paths))],
    }
    inventory.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"Đã sinh bảng băm gói và kiểm kê {len(result['tep'])} tệp; không tự băm kiểm kê.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--ket-thuc", required=True)
    sinh(parser.parse_args().ket_thuc)
