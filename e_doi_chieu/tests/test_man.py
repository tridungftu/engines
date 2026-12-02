"""MAN: đã kiểm bằng Core giả (CoreGia), không thay kiểm mã của Core thật."""
import hashlib
import json
from pathlib import Path
import re

import pytest
from kho_tri_thuc_sdk.engine import LoiDuongTruyen
from kho_tri_thuc_sdk.thu import CoreGia
from test_dc0 import chay

app = chay.app

GOI = Path(app.thu_muc_goi)

def quet_man(ten, nguon):
    """Mô phỏng bảo thủ các nhóm luật Core D/E, không thay thế review Core.

    Kiểm cả chuỗi, chuẩn hóa escape/thuộc tính; cố ý cấm mọi primitive mạng
    trong màn này vì mọi dữ liệu phải đi qua sdk. Không thực thi mã quét.
    """
    s = re.sub(r"\\u([0-9a-fA-F]{4})|\\x([0-9a-fA-F]{2})",
               lambda m: chr(int(m[1] or m[2], 16)), nguon)
    s = re.sub(r"\[\s*(['\"])([a-zA-Z_$][\w$]*)\1\s*\]", r".\2", s).replace("?.", ".")
    if ten.endswith(".css"):
        cam = r"@import|url\s*\(|expression\s*\(|behavior\s*:|-moz-binding"
    else:
        cam = (r"\b(?:eval|Function|setTimeout|setInterval)\s*\(\s*['\"]|\beval\s*\(|\bFunction\s*\(|"
               r"\.(?:innerHTML|outerHTML)\b|\b(?:insertAdjacentHTML|DOMParser|createContextualFragment)\b|"
               r"\b(?:fetch|XMLHttpRequest|WebSocket|EventSource)\b|sendBeacon|postMessage|"
               r"\b(?:localStorage|sessionStorage)\b|document\s*\.\s*(?:cookie|write)\b|"
               r"createElement\s*\(\s*['\"](?:script|style)['\"]|<\s*(?:script|style)\b|"
               r"javascript\s*:|\bimport\s*(?:\(\s*)?['\"](?:[a-z]+:|//)")
    return re.search(cam, s, re.I) is not None


def test_phieu_man_tai_nguyen_va_quet_tinh():
    phieu = json.loads((GOI / "engine.json").read_text(encoding="utf-8"))
    assert phieu["phien_ban"] == "0.10.0"
    assert phieu["tuong_thich"]["sdk"] == ">=2.7.0 <3.0.0"
    assert phieu["thao_tac_quan_tri"] == []
    man = phieu["giao_dien_quan_tri"]
    assert man["diem_vao"] == "ui/index.js" and man["quyen"] == "admin"
    assert set(man["tai_nguyen"]) == {"ui/index.js", "ui/cau_hinh.js", "ui/loi_ocr.js", "ui/quan_tri.css"}
    tong = 0
    for ten in man["tai_nguyen"]:
        raw = (GOI / ten).read_bytes()
        tong += len(raw)
        assert len(raw) <= 512 * 1024
        assert not quet_man(ten, raw.decode("utf-8")), ten
        for nhap in re.findall(r"\bfrom\s+['\"](.+?)['\"]", raw.decode("utf-8")):
            assert (Path(ten).parent / nhap).as_posix() in man["tai_nguyen"]
    assert tong <= 4 * 1024 * 1024
    assert "export async function hienThi" in (GOI / man["diem_vao"]).read_text(encoding="utf-8")


def test_ban_khai_luu_tru_nguyen_bytes_va_thanh_phan_cho_core():
    assert not (GOI / "KHAI-SDK-2.1.json").exists()
    luu = GOI.parents[1] / "LUU-TRU/MAN/KHAI-SDK-2.1.json"
    assert hashlib.sha256(luu.read_bytes()).hexdigest() == "b75e655661fe9928dfe028a45b87e1b59224220c620a9a0f8b9ff1032b6e9142"
    for ten in ["ket_qua.js", "soan_quy_tac.js"]:
        assert (GOI / "ui" / ten).is_file()
        assert "ui/" + ten not in app.phieu["giao_dien_quan_tri"]["tai_nguyen"]


@pytest.mark.parametrize("ma", ["duyet_loi_ocr", "de_xuat_loi_ocr", "xac_nhan"])
def test_khong_mo_cua_ghi_khi_thieu_cong_tin_cay(ma):
    # CoreGia chỉ xác thực thao tác được khai, không có quyền từ payload.
    with pytest.raises(LoiDuongTruyen) as exc:
        CoreGia(app).chay_thao_tac(app.ma, ma, {"quyen": ["admin_core"]})
    assert exc.value.ma == "THAO_TAC_KHONG_KHAI"

@pytest.mark.parametrize("ten,nguon", [
    ("x.js", "eval('DEMO')"), ("x.js", "new Function('DEMO')"),
    ("x.js", "el['innerHTML'] = du_lieu"), ("x.js", r"el.inn\u0065rHTML = du_lieu"),
    ("x.js", "fetch('https://demo.invalid')"), ("x.js", "document.createElement('style')"),
    ("x.js", "setTimeout('DEMO', 1)"), ("x.js", "import('https://demo.invalid/man.js')"),
    ("x.css", "@import 'https://demo.invalid/x.css'"),
    ("x.css", "body{background:url(https://demo.invalid/x.png)}"),
])
def test_quet_tinh_tu_choi_cac_nhom_vi_pham_core(ten, nguon):
    assert quet_man(ten, nguon)
