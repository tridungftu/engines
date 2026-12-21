"""TX-20 — định vị lại theo nguyên văn, chỉ dùng dữ liệu DEMO."""

import hashlib
import json
from pathlib import Path

import pytest

from e_trich_xuat.kiem_tra import kiem_o, trich_dan_dung
from mau_tx3 import ai_demo, chuan_bi_demo


LOI = "Trích dẫn không khớp nguyên văn hoặc chỉ số Unicode."


def test_hd_demo_01():
    thu_muc = Path(__file__).with_name("du_lieu_tx20")
    vb = (thu_muc / "HD-DEMO-01-van-ban.txt").read_text(encoding="utf-8")
    assert hashlib.sha256(vb.encode()).hexdigest() == (
        "e169224bb8b369be17290faae2493259629d4c8f0318be2ff72104eaec79465c")
    data = json.loads((thu_muc / "HD-DEMO-01-ai-tra-loi.json").read_text(encoding="utf-8"))["du_lieu"]
    assert len(data) == 37
    so_cau = 0
    for ma, o in data.items():
        kq = kiem_o(o, {"nguon_doc": "docx", "van_ban": vb}, [])
        assert not kq["ly_do"], ma
        assert kq["gia_tri"] == o["gia_tri"]
        if ma == "TC-01":
            assert kq["gia_tri"] == "DEMO-HD-01"
        for goc, moi in zip(o["trich_dan"], kq["dan_chung"], strict=True):
            assert not trich_dan_dung(goc, vb)
            assert trich_dan_dung(moi, vb)
            assert moi["cau"] == goc["cau"]
            assert moi["bat_dau"] == vb.index(goc["cau"])
            so_cau += 1
    assert so_cau == 41


def kiem(vb, cau, **moc):
    o = {"gia_tri": cau, "ghi_chu": None, "trich_dan": [{"cau": cau, **moc}]}
    return kiem_o(o, {"nguon_doc": "docx", "van_ban": vb}, [])


@pytest.mark.parametrize("moc", [{}, {"bat_dau": -1}, {"ket_thuc": 999},
                                {"bat_dau": "0", "ket_thuc": 1.5}])
def test_duy_nhat(moc):
    kq = kiem("😀 DEMO", "DEMO", **moc)
    assert not kq["ly_do"] and kq["dan_chung"][0]["bat_dau"] == 2


@pytest.mark.parametrize("moc,dau", [(1, 0), (5, 6), (3, None), (True, None), ("5", None), (None, None)])
def test_lap(moc, dau):
    kq = kiem("DEMO, DEMO", "DEMO", **({} if moc is None else {"bat_dau": moc}))
    if dau is None:
        assert LOI in kq["ly_do"] and kq["gia_tri"] is None
    else:
        assert kq["dan_chung"][0]["bat_dau"] == dau and not kq["ly_do"]


@pytest.mark.parametrize("cau", ["Bịa", "ánh DEMO", "Anh DEMO", "Ánh  DEMO", "A\u0301nh DEMO", ""])
def test_khong_tim_mo(cau):
    kq = kiem("Ánh DEMO", cau)
    assert LOI in kq["ly_do"] and not kq["dan_chung"]


def test_tach_trang_ocr():
    tl = {"nguon_doc": "tesseract", "van_ban": "Mã DEMO\fHợp đồng",
          "trang": [{"so": i, "khoi": [{"van_ban": t, "hop": [i, 10, 90, 30]}]}
                    for i, t in enumerate(["Mã DEMO", "Hợp đồng"], 1)]}
    o = {"gia_tri": "DEMO", "ghi_chu": None,
         "trich_dan": [{"cau": "DEMO\fHợp đồng", "bat_dau": 0}]}
    kq = kiem_o(o, tl, [])
    assert not kq["ly_do"]
    assert [(q["cau"], q["vi_tri"]["so_trang"], q["vi_tri"]["hop"]) for q in kq["dan_chung"]] == [
        ("DEMO", 1, [1, 10, 90, 30]), ("Hợp đồng", 2, [2, 10, 90, 30])]


def test_canh_bao_chung_va_phan_hoi_goc():
    core, app, req = chuan_bi_demo()
    ai = ai_demo(req)

    def chay():
        return core.chay_thu(app, "trich.hau_kiem@1", ai)["ket_qua"]["bang_trich_xuat"]

    dung = chay()
    assert dung["canh_bao"] == ["Chưa phân trang Word; vị trí theo đoạn/Điều/Khoản."]
    for o in ai["tra_loi_ai"]["du_lieu"].values():
        o["trich_dan"][0]["bat_dau"] = -1
    moi = chay()
    assert len(moi["canh_bao"]) == 2
    assert moi["canh_bao"][1].startswith("Đã tự định vị lại 2 câu")
    for a, b in zip(dung["bang"], moi["bang"], strict=True):
        assert not b["can_soat"] and not b["ly_do"]
        assert b["phan_hoi_ai"]["trich_dan"][0]["bat_dau"] == -1
        assert b["dan_chung"] == a["dan_chung"]
        assert a["dan_chung"][0]["bat_dau"] == a["phan_hoi_ai"]["trich_dan"][0]["bat_dau"]


def test_chong_nhau_va_gia_tri_khong_co_trong_cau():
    assert LOI in kiem("aaaa", "aaa")["ly_do"]
    assert kiem("aaaa", "aaa", bat_dau=9)["dan_chung"][0]["bat_dau"] == 1
    o = {"gia_tri": "DEMO", "ghi_chu": None, "trich_dan": [{"cau": "Hợp đồng"}]}
    kq = kiem_o(o, {"nguon_doc": "docx", "van_ban": "Hợp đồng DEMO"}, [])
    assert kq["gia_tri"] is None
    assert kq["ly_do"] == ["Giá trị không có nguyên văn trong trích dẫn đã kiểm."]
