"""AI-15: đã kiểm bằng Core giả (CoreGia) và HTTP DEMO loopback trên SDK mới."""
from datetime import datetime
import json
from pathlib import Path
import re
import socket
import threading
import time

import pytest
from kho_tri_thuc_sdk.thu import CoreGia

from e_hoi_ai.chay import app
from e_hoi_ai.chon_model import CAC_API
from e_hoi_ai import quan_tri
from local_gia import LocalGia

GOI = Path(app.thu_muc_goi)
CAC_THAO_TAC = ("kiem_ket_noi", "lay_danh_sach_model")


@pytest.mark.parametrize("ma", CAC_THAO_TAC)
def test_dang_ky_thao_tac_metadata_va_cas_khong_doi_cau_hinh(ma):
    core = CoreGia(app)
    with LocalGia() as may:
        ch = {"local_ai": {"url": may.url, "timeout_giay": 60, "tat_suy_nghi": True}, "quy_tac_model": [
            {"mau_ma_prompt": "demo.*", "uu_tien": "model-demo", "du_phong": ["model-cu-demo"]}]}
        core.dat_cau_hinh(app.ma, ch)
        kq = core.chay_thao_tac(app.ma, ma, {})
        assert kq["trang_thai"] == "XONG", kq
        gt = kq["ket_qua"]
        assert gt["ket_noi"] is True and gt["models"] == [{"id_model": "model-demo", "kha_dung": True}]
        assert datetime.fromisoformat(gt["kiem_luc"]).tzinfo is not None
        cu = core.xem_ngan(app.ma, "model_phat_hien")[0]["row_version"]
        may.models = []
        core.gay_xung_dot_ngan("model_phat_hien", so_lan=1)
        rong = core.chay_thao_tac(app.ma, ma, {})
        assert rong["ket_qua"]["ket_noi"] is True and rong["ket_qua"]["models"] == []
        ban = core.xem_ngan(app.ma, "model_phat_hien")[0]
        assert ban["row_version"] > cu and ban["kha_dung"] is False
        assert core.duong_truyen(app.ma).doc_cau_hinh()["cau_hinh"] == ch
        assert may.so_luot_hoi == 0 and all(m == "GET" for m, _ in may.luot)


@pytest.mark.parametrize("ma", CAC_THAO_TAC)
def test_khong_ket_noi_duoc_tra_ket_qua_am_khong_lo_phan_hoi(ma):
    # Giữ socket chưa listen để có cổng loopback chắc chắn không phục vụ HTTP.
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        url = f"http://127.0.0.1:{s.getsockname()[1]}"
        kq = CoreGia(app).chay_thao_tac(app.ma, ma, {"url": url, "timeout_giay": 0.02})
    assert kq["trang_thai"] == "XONG" and kq["ket_qua"]["ket_noi"] is False
    assert kq["ket_qua"]["models"] == []
    assert "Không kết nối được" in kq["ket_qua"]["thong_diep"]


@pytest.mark.parametrize("ma", CAC_THAO_TAC)
def test_get_qua_thoi_han_khong_gui_prompt_va_khong_thanh_cong_gia(ma):
    with LocalGia() as may:
        may.khi_nhan = lambda *_: threading.Event().wait(0.1)
        bat_dau = time.monotonic()
        kq = CoreGia(app).chay_thao_tac(app.ma, ma, {"url": may.url, "timeout_giay": 0.02})
        assert time.monotonic() - bat_dau < 5
        assert kq["trang_thai"] == "XONG" and kq["ket_qua"]["ket_noi"] is False
        assert may.so_luot_hoi == 0 and len(may.luot) == 4


def test_ngan_sach_toan_luot_kiem_khong_nhan_4_lan_5_giay():
    with LocalGia() as may:
        may.khi_nhan = lambda *_: threading.Event().wait(5)
        bat_dau = time.monotonic()
        kq = CoreGia(app).chay_thao_tac(app.ma, "kiem_ket_noi", {"url": may.url, "timeout_giay": 5})
        assert time.monotonic() - bat_dau < 5
        assert kq["trang_thai"] == "LOI" and kq["loi"]["ma"] == "QUA_THOI_HAN"
        assert may.so_luot_hoi == 0


def test_tim_may_ai_qua_cua_that_chi_dia_chi_da_biet(monkeypatch):
    goc = quan_tri.BoPhatHienModel.phat_hien
    da_kiem = []
    def phat_hien(bo, ch, **kw):
        da_kiem.append(ch["url"])
        if ch["url"] in {"http://127.0.0.1:11434", "http://127.0.0.1:1234"}:
            return None  # Không chạm dịch vụ thật trên cổng mặc định của máy kiểm.
        return goc(bo, ch, **kw)
    monkeypatch.setattr(quan_tri.BoPhatHienModel, "phat_hien", phat_hien)
    with LocalGia() as may:
        core = CoreGia(app)
        core.dat_cau_hinh(app.ma, {"local_ai": {"url": may.url, "timeout_giay": 60}})
        tim = core.chay_thao_tac(app.ma, "tim_may_ai", {"danh_sach_url": [may.url]})
        assert tim["trang_thai"] == "XONG", tim
        assert tim["ket_qua"]["so_da_kiem"] == 3
        assert tim["ket_qua"]["danh_sach"][0]["url"] == may.url
        assert tim["ket_qua"]["danh_sach"][0]["models"][0]["id_model"] == "model-demo"
        assert set(da_kiem) == {may.url, "http://127.0.0.1:11434", "http://127.0.0.1:1234"}
        assert core.xem_ngan(app.ma, "model_phat_hien") == []
        assert may.so_luot_hoi == 0 and all(m == "GET" for m, _ in may.luot)


@pytest.mark.parametrize("tinh_huong", ["rong", "loi", "timeout"])
def test_tim_may_http_gia_rong_loi_va_timeout_khong_thanh_cong_gia(monkeypatch, tinh_huong):
    goc = quan_tri.BoPhatHienModel.phat_hien
    with LocalGia() as may:
        if tinh_huong == "rong":
            may.models = []
        elif tinh_huong == "loi":
            may.phan_hoi_get = {api[1]: (500, b"DEMO-PHAN-HOI-KHONG-HIEN") for api in CAC_API}
        else:
            may.khi_nhan = lambda *_: threading.Event().wait(1.2)
        monkeypatch.setattr(quan_tri.BoPhatHienModel, "phat_hien",
                            lambda bo, ch, **kw: goc(bo, ch, **kw) if ch["url"] == may.url else None)
        bat_dau = time.monotonic()
        kq = CoreGia(app).chay_thao_tac(app.ma, "tim_may_ai", {"danh_sach_url": [may.url]})
        assert time.monotonic() - bat_dau < 30
        assert kq["trang_thai"] == "XONG", kq
        ds = kq["ket_qua"]["danh_sach"]
        if tinh_huong == "rong":
            assert len(ds) == 1 and ds[0]["ket_noi"] is True and ds[0]["models"] == []
        else:
            assert ds == []
        assert "DEMO-PHAN-HOI" not in json.dumps(kq)
        assert may.so_luot_hoi == 0 and all(m == "GET" for m, _ in may.luot)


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


def test_phieu_tai_nguyen_va_quet_tinh_mo_phong_core():
    phieu = json.loads((GOI / "engine.json").read_text(encoding="utf-8"))
    assert phieu["phien_ban"] == "0.15.0" and phieu["tuong_thich"]["sdk"] == ">=2.7.0 <3.0.0"
    assert {t["ma"]: t["thoi_han_giay"] for t in phieu["thao_tac_quan_tri"]} == {
        "kiem_ket_noi": 5, "lay_danh_sach_model": 5, "tim_may_ai": 30}
    man = phieu["giao_dien_quan_tri"]
    assert man["diem_vao"] == "ui/index.js" and man["quyen"] == "admin"
    assert set(man["tai_nguyen"]) == {p.relative_to(GOI).as_posix() for p in (GOI / "ui").glob("*")}
    tong = 0
    for ten in man["tai_nguyen"]:
        raw = (GOI / ten).read_bytes()
        tong += len(raw)
        assert len(raw) <= 512 * 1024 and not quet_man(ten, raw.decode("utf-8")), ten
        for nhap in re.findall(r"\bfrom\s+['\"](.+?)['\"]", raw.decode("utf-8")):
            assert (Path(ten).parent / nhap).as_posix() in man["tai_nguyen"]
    assert tong <= 4 * 1024 * 1024
    assert "export async function hienThi" in (GOI / man["diem_vao"]).read_text(encoding="utf-8")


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
