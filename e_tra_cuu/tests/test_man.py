"""MAN: đã kiểm bằng Core giả (CoreGia), chỉ dữ liệu DEMO."""
from copy import deepcopy
import json
from pathlib import Path
import re

import pytest
from kho_tri_thuc_sdk.engine import LoiNghiepVu
from kho_tri_thuc_sdk.thu import CoreGia

from e_tra_cuu import chay
from test_tc_9 import du_lieu

GOI = Path(chay.app.thu_muc_goi)
MA = "ghi_bai_do_demo"


def test_thao_tac_tao_gui_lai_cap_nhat_va_cas():
    core = CoreGia(chay.app)
    cau_hinh_cu = core.duong_truyen(chay.app.ma).doc_cau_hinh()
    data = du_lieu(core)
    tao = core.chay_thao_tac(chay.app.ma, MA, {"ma_dot":"DEMO-MAN", "gia_tri":data})
    assert tao["trang_thai"] == "XONG", tao
    ban = tao["ket_qua"]["ket_qua"][0]
    assert ban["da_tao"] is True and ban["row_version"] == 1
    lap = core.chay_thao_tac(chay.app.ma, MA, {"ma_dot":"DEMO-MAN", "gia_tri":data})
    assert lap["ket_qua"]["ket_qua"][0]["da_tao"] is False
    assert len(core.xem_ngan(chay.app.ma, "dot_kiem")) == 1
    moi = deepcopy(data)
    moi["chi_so"]["tra_loi_dung"]["tu_so"] = 10
    dau_vao = {"cac_dot":[{"ma_dot":"DEMO-MAN", "gia_tri":moi, "row_version":1}]}
    sua = core.chay_thao_tac(chay.app.ma, MA, dau_vao)
    assert sua["trang_thai"] == "XONG", sua
    assert sua["ket_qua"]["ket_qua"][0]["row_version"] == 2
    lech = core.chay_thao_tac(chay.app.ma, MA, dau_vao)
    assert lech["trang_thai"] == "LOI" and lech["loi"]["ma"] == "NGAN_XUNG_DOT"
    assert core.xem_ngan(chay.app.ma, "dot_kiem")[0]["phap_nhan_id"] == "pn-demo"
    assert core.duong_truyen(chay.app.ma).doc_cau_hinh() == cau_hinh_cu


@pytest.mark.parametrize("dau_vao", [{}, {"phap_nhan_id":"DEMO-Q"}, {"cac_dot":[]},
    {"ma_dot":"THAT", "gia_tri":{}}, {"cac_dot":None}])
def test_tu_choi_sai_du_lieu_khong_ghi(dau_vao):
    core = CoreGia(chay.app)
    kq = core.chay_thao_tac(chay.app.ma, MA, dau_vao)
    assert kq["trang_thai"] == "LOI" and kq["loi"]["ma"] == "TC_BAI_DO_KHONG_HOP_LE"
    assert core.xem_ngan(chay.app.ma, "dot_kiem") == []


class CoreKhongPhapNhan(CoreGia):
    def giao_viec(self, *args, **kwargs):
        return super().giao_viec(*args, **{**kwargs, "phap_nhan_id":None})


def test_thieu_ngu_canh_core_khong_lay_phap_nhan_tu_payload():
    core = CoreKhongPhapNhan(chay.app)
    kq = core.chay_thao_tac(chay.app.ma, MA, {"ma_dot":"DEMO-MAN", "gia_tri":du_lieu(core)})
    assert kq["trang_thai"] == "LOI" and kq["loi"]["ma"] == "TC_THIEU_NGU_CANH"
    assert core.xem_ngan(chay.app.ma, "dot_kiem") == []


def test_loi_dich_vu_gia_khong_lo_noi_dung(monkeypatch):
    def loi(*args, **kwargs):
        raise RuntimeError("DEMO-noi-dung-khong-hien")
    monkeypatch.setattr(chay, "ghi_bai_do_demo", loi)
    core = CoreGia(chay.app)
    kq = core.chay_thao_tac(chay.app.ma, MA, {"ma_dot":"DEMO-MAN", "gia_tri":du_lieu(core)})
    assert kq["trang_thai"] == "LOI" and kq["loi"]["ma"] == "ENGINE_LOI_XU_LY"
    assert "DEMO-noi-dung-khong-hien" not in json.dumps(kq)
    assert core.xem_ngan(chay.app.ma, "dot_kiem") == []


def test_qua_han_bang_dich_vu_gia_khong_bao_thanh_cong(monkeypatch):
    # Đồng hồ và dịch vụ giả: không chờ 10 giây, không chạm máy/dịch vụ thật.
    dong_ho = iter([0, 11])
    monkeypatch.setattr(chay, "monotonic", lambda: next(dong_ho))
    monkeypatch.setattr(chay, "ghi_bai_do_demo", lambda *args, **kwargs: [])
    core = CoreGia(chay.app)
    kq = core.chay_thao_tac(chay.app.ma, MA, {"ma_dot":"DEMO-MAN", "gia_tri":du_lieu(core)})
    assert kq["trang_thai"] == "LOI" and kq["loi"]["ma"] == "QUA_THOI_HAN", kq
    assert core.xem_ngan(chay.app.ma, "dot_kiem") == []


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


def test_manifest_tai_nguyen_va_quet_tinh():
    phieu = chay.app.phieu
    assert phieu["phien_ban"] == "0.3.0"
    assert phieu["tuong_thich"]["sdk"] == ">=2.7.0 <3.0.0"
    assert phieu["thao_tac_quan_tri"] == [{"ma":MA,"ten":"Ghi bài đo DEMO","thoi_han_giay":10}]
    man = phieu["giao_dien_quan_tri"]
    assert man["diem_vao"] == "ui/index.js" and man["quyen"] == "admin"
    assert set(man["tai_nguyen"]) == {p.relative_to(GOI).as_posix() for p in (GOI/"ui").glob("*")}
    tong = 0
    for ten in man["tai_nguyen"]:
        raw = (GOI/ten).read_bytes()
        tong += len(raw)
        assert len(raw) <= 512*1024 and not quet_man(ten, raw.decode("utf-8")), ten
        for nhap in re.findall(r"\bfrom\s+['\"](.+?)['\"]", raw.decode("utf-8")):
            assert (Path(ten).parent/nhap).as_posix() in man["tai_nguyen"]
    assert tong <= 4*1024*1024
    assert not (GOI/"KHAI-SDK-2.1.json").exists()
    assert (GOI.parents[1]/"LUU-TRU/MAN/KHAI-SDK-2.1.json").is_file()


@pytest.mark.parametrize("ten,nguon", [
    ("x.js", "eval('DEMO')"), ("x.js", "new Function('DEMO')"),
    ("x.js", "el['innerHTML'] = du_lieu"), ("x.js", r"el.inn\u0065rHTML = du_lieu"),
    ("x.js", "fetch('https://demo.invalid')"), ("x.js", "document.createElement('style')"),
    ("x.js", "setTimeout('DEMO', 1)"), ("x.js", "import('https://demo.invalid/man.js')"),
    ("x.css", "@import 'https://demo.invalid/x.css'"),
    ("x.css", "body{background:url(https://demo.invalid/x.png)}"),
])
def test_quet_tinh_tu_choi_vi_pham(ten, nguon):
    assert quet_man(ten, nguon)
