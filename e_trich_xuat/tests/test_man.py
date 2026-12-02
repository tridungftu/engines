"""MAN: đã kiểm bằng Core giả (CoreGia), E1 thật và nguồn lỗi giả; chỉ DEMO."""
import base64
import copy
import hashlib
import json
from pathlib import Path
import re

import pytest
from kho_tri_thuc_sdk.engine import LoiNghiepVu, kiem_phieu
from kho_tri_thuc_sdk.thu import CoreGia

from e_trich_xuat.chay import tao_app
from e_trich_xuat import soan_bo
from e_trich_xuat.tham_so import doc_bo
from test_soan_bo_ts_tx import excel, nhap

GOI = Path(__file__).resolve().parents[1] / "goi/e_trich_xuat"


@pytest.mark.parametrize("lenh", ["nhap_excel", "kiem_bo", "doc_bo"])
def test_ba_lenh_qua_thao_tac_that_khop_ham_cu_khong_ghi_cau_hinh(lenh):
    app = tao_app()
    core = CoreGia(app)
    ch = {"ngan_sach_token_vao_toi_da": 24000}
    core.dat_cau_hinh(app.ma, ch)
    truoc = core.duong_truyen(app.ma).doc_cau_hinh()
    mau = nhap()
    vao = {"lenh": lenh}
    if lenh == "doc_bo":
        vao["tham_so"] = mau["tham_so"]
    else:
        vao["bo"] = mau["bo"]
    if lenh == "nhap_excel":
        vao["tep_base64"] = base64.b64encode(excel()).decode("ascii")
    cu = copy.deepcopy(vao)
    kq = core.chay_thao_tac(app.ma, "soan_bo_tham_so", vao)
    assert kq["trang_thai"] == "XONG", kq
    assert kq["ket_qua"]["dat"]
    assert kq["ket_qua"]["tham_so"] == mau["tham_so"]
    doc_bo(kq["ket_qua"]["tham_so"])
    assert vao == cu
    assert core.duong_truyen(app.ma).doc_cau_hinh() == truoc
    assert core.xem_ngan(app.ma, "bo_tham_so") == []


@pytest.mark.parametrize("vao", [
    {"lenh": "DEMO_KHONG_HIEN"},
    {"lenh": "doc_bo", "tham_so": {}},
    {"lenh": "nhap_excel", "bo": {"module": "DEMO_KHONG_HIEN"}},
    {"lenh": "kiem_bo", "bo": {}},
])
def test_du_lieu_loi_khong_bao_dat_khong_lo_noi_dung(vao):
    app = tao_app()
    kq = CoreGia(app).chay_thao_tac(app.ma, "soan_bo_tham_so", vao)
    assert kq["trang_thai"] == "XONG" and kq["ket_qua"]["dat"] is False
    assert "tham_so" not in kq["ket_qua"] and kq["ket_qua"]["loi"]
    assert "DEMO_KHONG_HIEN" not in json.dumps(kq, ensure_ascii=False)


@pytest.mark.parametrize("loi", [RuntimeError("DEMO_KHONG_HIEN"), TimeoutError("DEMO_KHONG_HIEN")], ids=["loi-nguon", "qua-han-nguon"])
def test_nguon_e1_gia_loi_hoac_qua_han_khong_thanh_cong_gia(monkeypatch, loi):
    # E1 là bộ kiểm thuần, không có dịch vụ ngoài. Giả nguồn ném timeout;
    # việc cắt sau 30 giây thuộc Core thật, không được CoreGia mô phỏng.
    def nguon_gia(*a, **kw):
        raise loi
    monkeypatch.setattr(soan_bo.e1, "doc_danh_muc", nguon_gia)
    app = tao_app()
    vao = {"lenh": "nhap_excel", "bo": {"module": "module_demo", "loai_hop_dong": "DEMO", "phien_ban_bo": "demo-1"},
           "tep_base64": base64.b64encode(b"DEMO").decode()}
    kq = CoreGia(app).chay_thao_tac(app.ma, "soan_bo_tham_so", vao)
    assert kq["trang_thai"] == "LOI" and kq["loi"]["ma"] == "ENGINE_LOI_XU_LY", kq
    assert kq["ket_qua"] is None
    assert "DEMO_KHONG_HIEN" not in json.dumps(kq, ensure_ascii=False)


@pytest.mark.parametrize("vao,ma,status", [
    ([], "YEU_CAU_KHONG_HOP_LE", 400),
    ({"x": float("nan")}, "YEU_CAU_KHONG_HOP_LE", 400),
    ({"x": "đ" * 32768}, "VUOT_GIOI_HAN_KICH_THUOC", 413),
    ({"x": "a" * 65536}, "VUOT_GIOI_HAN_KICH_THUOC", 413),
])
def test_core_chan_dau_vao_sai_va_vuot_64_kib_truoc_handler(vao, ma, status, monkeypatch):
    monkeypatch.setattr(soan_bo, "ham_thao_tac", lambda *_: pytest.fail("Không được tới handler."))
    app = tao_app()
    with pytest.raises(LoiNghiepVu) as exc:
        CoreGia(app).chay_thao_tac(app.ma, "soan_bo_tham_so", vao)
    assert (exc.value.ma, exc.value.http_status) == (ma, status)


def test_dung_64_kib_duoc_nhan_vuot_mot_byte_bi_tu_choi(monkeypatch):
    app = tao_app()
    vao = {"x": "đ" * 32763 + "a"}
    assert len(json.dumps(vao, ensure_ascii=False).encode()) == 65536
    monkeypatch.setattr(soan_bo, "ham_thao_tac", lambda tac: {"dat": True, "so_ky_tu": len(tac.dau_vao["x"])})
    core = CoreGia(app)
    assert core.chay_thao_tac(app.ma, "soan_bo_tham_so", vao)["trang_thai"] == "XONG"
    with pytest.raises(LoiNghiepVu) as exc:
        core.chay_thao_tac(app.ma, "soan_bo_tham_so", {"x": vao["x"] + "a"})
    assert exc.value.ma == "VUOT_GIOI_HAN_KICH_THUOC"


def test_core_chan_ket_qua_vuot_256_kib(monkeypatch):
    monkeypatch.setattr(soan_bo, "ham_thao_tac", lambda *_: {"x": "đ" * 131072})
    app = tao_app()
    kq = CoreGia(app).chay_thao_tac(app.ma, "soan_bo_tham_so", {})
    assert kq["trang_thai"] == "LOI" and kq["loi"]["ma"] == "KET_QUA_SAI_KHAI_BAO"


def quet_man(ten, nguon):
    """Quét bảo thủ theo mẫu AI-15; không gọi hàm nội bộ SDK/Core."""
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
    phieu = json.loads((GOI / "engine.json").read_text(encoding="utf-8"))
    assert kiem_phieu(phieu, GOI) == []
    assert phieu["phien_ban"] == "0.6.0"
    assert phieu["tuong_thich"]["sdk"] == ">=2.7.0 <3.0.0"
    assert phieu["thao_tac_quan_tri"] == [{"ma": "soan_bo_tham_so", "ten": "Nhập và kiểm bộ tham số E1", "thoi_han_giay": 30}]
    man = phieu["giao_dien_quan_tri"]
    assert man == {"diem_vao": "ui/index.js", "quyen": "admin", "tai_nguyen": ["ui/index.js", "ui/cau_hinh.js", "ui/quan_tri.css"]}
    assert "ui/soan_bo_tham_so.js" not in man["tai_nguyen"]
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
    ("x.css", "@import 'https://demo.invalid/x.css'"), ("x.css", "body{background:url(x.png)}"),
])
def test_quet_tinh_tu_choi_nhom_cam(ten, nguon):
    assert quet_man(ten, nguon)


def test_kiem_ke_anh_man_khop_bytes():
    goc = GOI.parents[1] / "docs/anh-man"
    ke = json.loads((goc / "kiem_ke.json").read_text(encoding="utf-8"))
    assert ke["phien_ban"] == tao_app().phien_ban and ke["la_demo"] is True
    assert {t["duong_dan"] for t in ke["tep"]} == {p.name for p in goc.iterdir() if p.suffix in (".png", ".html", ".js", ".css")}
    assert {"MAN-rong.png", "MAN-hep.png"} <= {t["duong_dan"] for t in ke["tep"]}
    for t in ke["tep"]:
        raw = (goc / t["duong_dan"]).read_bytes()
        assert len(raw) == t["bytes"] and hashlib.sha256(raw).hexdigest() == t["sha256"]
