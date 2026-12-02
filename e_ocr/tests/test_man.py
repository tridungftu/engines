"""MAN: CoreGia SDK 2.8.0, máy giả và quét tĩnh mô phỏng Core; chỉ DEMO."""
import json
from pathlib import Path
import re

import pytest
from kho_tri_thuc_sdk.thu import CoreGia
from e_ocr import chay, quan_tri
from ngan_demo import GOI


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


def test_phieu_man_tai_nguyen_va_khong_doi_nang_luc():
    p = json.loads((GOI / "engine.json").read_text(encoding="utf-8"))
    assert p["phien_ban"] == "1.1.0"
    assert p["tuong_thich"]["sdk"] == ">=2.7.0 <3.0.0"
    assert {t["ma"]: t["thoi_han_giay"] for t in p["thao_tac_quan_tri"]} == {
        "kiem_hot_folder": 15, "kiem_tesseract": 15}
    man = p["giao_dien_quan_tri"]
    assert man["diem_vao"] == "ui/index.js" and man["quyen"] == "admin"
    assert set(man["tai_nguyen"]) == {t.relative_to(GOI).as_posix() for t in (GOI / "ui").iterdir()}
    tong = 0
    for ten in man["tai_nguyen"]:
        raw = (GOI / ten).read_bytes()
        tong += len(raw)
        assert len(raw) <= 512 * 1024 and not quet_man(ten, raw.decode("utf-8")), ten
        for nhap in re.findall(r"\bfrom\s+['\"](.+?)['\"]", raw.decode("utf-8")):
            assert (Path(ten).parent / nhap).as_posix() in man["tai_nguyen"]
    assert tong <= 4 * 1024 * 1024
    assert not (GOI / "KHAI-SDK-2.1.json").exists()
    assert (GOI.parents[1] / "LUU-TRU/MAN/KHAI-SDK-2.1.json").is_file()
    assert {n["ma"] for n in p["nang_luc"]} == {
        "ocr.doc_tai_lieu@1", "ocr.doc_van_ban@1", "ocr.xuat_word@1"}


@pytest.mark.parametrize("ma", ["kiem_hot_folder", "kiem_tesseract"])
def test_nguon_qua_han_khong_bao_kiem_dat(monkeypatch, ma):
    from kho_tri_thuc_sdk.engine import LoiNghiepVu
    def qua_han(*a, **kw):
        if ma == "kiem_hot_folder":
            raise TimeoutError("DEMO-duong-dan-rieng")
        raise LoiNghiepVu("TESSERACT_QUA_THOI_HAN", "Bộ đọc không trả lời kịp thời hạn.")
    if ma == "kiem_hot_folder":
        monkeypatch.setattr(quan_tri, "BackendABBYY", qua_han)
        dau_vao = {"abbyy": {"thu_muc_vao": "C:/DEMO/nhan", "thu_muc_ra": "C:/DEMO/tra"}}
        ma_loi = "HOT_FOLDER_KHONG_TRUY_CAP"
    else:
        monkeypatch.setattr(quan_tri, "_kiem_bo_doc", qua_han)
        dau_vao = {"tesseract": {"ngon_ngu": "vie+eng"}}
        ma_loi = "TESSERACT_QUA_THOI_HAN"
    core = CoreGia(chay.app)
    kq = core.chay_thao_tac(chay.app.ma, ma, dau_vao)
    assert kq["trang_thai"] == "XONG" and kq["ket_qua"] == {"dat": False, "ma": ma_loi}
    assert "DEMO-duong-dan-rieng" not in json.dumps(kq)
    assert all(core.xem_ngan(chay.app.ma, b["bang"]) == [] for b in chay.app.phieu["ngan_du_lieu"])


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
