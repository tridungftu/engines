"""TX-19, chỉ dùng bảng DEMO qua CoreGia."""
from copy import deepcopy
from io import BytesIO
import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

import pytest
from kho_tri_thuc_sdk.thu import CoreGia

from e_trich_xuat.chay import tao_app
from e_trich_xuat.doc_excel import KIEM, THIEU_DAN_CHUNG, X
from e_trich_xuat.xuat import MIME_EXCEL, cac_sheet, write_xlsx
from mau_tx3 import PHIEU, VD


MA = "trich.doc_excel_ket_qua@1"
BANG = PHIEU["chay_thu_demo"][-1]["dau_vao"]["bang_trich_xuat"]
TS = {k: VD["tham_so"][k] for k in ("bo_tham_so_json", "bam_bo_tham_so")}


def ghi(ds):
    f = BytesIO()
    write_xlsx(f, ds)
    return f.getvalue()


def nap(raw, ts=TS, loi=None):
    core = CoreGia()
    tep = core.them_tep("DEMO.xlsx", raw, MIME_EXCEL)
    kq = core.chay_thu(tao_app(), MA, {"loai": "tep", "tep": tep}, deepcopy(ts))
    if loi:
        assert kq["loi"]["ma"] == loi, kq
        assert "DEMO" not in kq["loi"]["thong_diep"]
        return
    assert kq["trang_thai"] == "XONG", kq
    t = kq["ket_qua"]["truong"]
    pb = json.loads(core.doc_tep(t["tep_json"]["tep_id"]))
    b = pb["bang_trich_xuat"]
    assert all(t[k] == v for k, v in b["tom_tat"].items())
    return b, core.doc_tep(t["tep_excel"]["tep_id"])


def test_vong_tron():
    nl = {n["ma"]: n for n in PHIEU["nang_luc"]}
    assert nl[MA]["truong_ra"] == nl["trich.xuat_ket_qua@1"]["truong_ra"]
    b, raw = nap(ghi(cac_sheet(BANG)), {"bo_tham_so_json": TS["bo_tham_so_json"]})
    KIEM.validate({"loai": "bang_trich_xuat", "bang_trich_xuat": b})
    assert b["nguon"]["nguon"] == "nap_excel"
    assert b["bang"] == [dict(r, phan_hoi_ai=None) for r in BANG["bang"]]
    assert nap(raw)[0] == b


@pytest.mark.parametrize("ten,gia_tri", [
    ("DEMO-luu-lai-openpyxl.xlsx", "DEMO-001"),
    ("DEMO-sua-gia-tri-openpyxl.xlsx", "DEMO-002"),
])
def test_luu_lai_bang_phan_mem_bang_tinh(ten, gia_tri):
    mau = Path(__file__).parent / "du_lieu_tx19" / ten
    goc, _ = nap(ghi(cac_sheet(BANG)))
    next(r for r in goc["bang"] if r["ma"] == "TT-01")["gia_tri"] = gia_tri
    b, raw = nap(mau.read_bytes())
    assert b["phien_ban_engine"].startswith("e_trich_xuat ")
    assert b == dict(goc, phien_ban_engine=b["phien_ban_engine"])
    assert nap(raw)[0] == b


def test_sua_va_thieu_dan_chung():
    ds = cac_sheet(BANG)
    ds["Kết quả"]["rows"][1][3] = "000123"
    ds["Kết quả"]["rows"][2][3] = "2.000.000 VND"
    ds["Dẫn chứng"]["rows"] = ds["Dẫn chứng"]["rows"][:1]
    b, raw = nap(ghi(ds))
    assert [r["gia_tri"] for r in b["bang"]] == ["000123", "2.000.000 VND"]
    assert all(r["can_soat"] and r["ly_do"] == [THIEU_DAN_CHUNG] for r in b["bang"])
    assert b["tom_tat"] == dict(so_tham_so=2, so_can_soat=2, co_can_cu=False)
    assert nap(raw)[0] == b


@pytest.mark.parametrize("trang,hang,cot,v,ma", [
    ("Kết quả", 0, 0, "DEMO", "SAI_TIEU_DE"),
    ("Dẫn chứng", 0, 2, "DEMO", "SAI_TIEU_DE"),
    ("Kết quả", 1, 0, "TT-03", "MA_LA"),
    ("Kết quả", 2, 0, "TT-01", "TRUNG_MA"),
    ("Kết quả", 1, 1, "DEMO", "SAI_THAM_SO"),
    ("Kết quả", 1, 2, "ngay", "SAI_THAM_SO"),
    ("Kết quả", 1, 7, "Có", "SAI_CAN_SOAT"),
    ("Kết quả", 2, 3, "1.000.000 USD", "SAI_TIEN_TE"),
    ("Kết quả", 2, 3, '{"so":1000000,"tien_te":"CHF"}', "SAI_TIEN_TE"),
    ("Dẫn chứng", 1, 0, "DEMO", "SAI_DAN_CHUNG"),
])
def test_tu_choi(trang, hang, cot, v, ma):
    ds = cac_sheet(BANG)
    ds[trang]["rows"][hang][cot] = v
    nap(ghi(ds), loi="EXCEL_" + ma)


def test_thieu_sheet_bam_va_tran_dong():
    ds = cac_sheet(BANG)
    raw = ghi(ds)
    nap(raw, {}, "THIEU_BO_THAM_SO")
    nap(raw, dict(TS, bam_bo_tham_so="DEMO"), "SAI_BAM_BO_THAM_SO")
    ds["DEMO"] = ds.pop("Kết quả")
    nap(ghi(ds), loi="EXCEL_SAI_SHEET")
    ds = cac_sheet(BANG)
    ds["Dẫn chứng"]["rows"].extend([["DEMO"]] * 2000)
    nap(ghi(ds), loi="VUOT_GIOI_HAN")


def sua_zip(sua):
    with ZipFile(BytesIO(ghi(cac_sheet(BANG)))) as z:
        ds = {k: z.read(k) for k in z.namelist()}
    sua(ds)
    f = BytesIO()
    with ZipFile(f, "w", ZIP_DEFLATED) as z:
        for k, v in ds.items():
            z.writestr(k, v)
    return f.getvalue()


def test_xml_va_zip():
    k = "xl/worksheets/sheet1.xml"
    def cong_thuc(ds):
        ds[k] = ds[k].replace(b"<is>", b"<f>1+1</f><is>", 1)
    def dtd(ds):
        ds[k] = ds[k].replace(b"<worksheet", b'<!DOCTYPE worksheet [<!ENTITY a "DEMO">]><worksheet')
    nap(sua_zip(cong_thuc), loi="EXCEL_CO_CONG_THUC")
    nap(sua_zip(dtd), loi="EXCEL_XML_KHONG_AN_TOAN")
    nap(sua_zip(lambda ds: ds.update(bom=b"0" * (50 * 1024**2))), loi="VUOT_GIOI_HAN")


def test_chuoi_chung():
    def sua(ds):
        k = "xl/worksheets/sheet1.xml"
        ds[k] = ds[k].replace(b't="inlineStr"><is><t xml:space="preserve">DEMO-001</t></is>',
                              b't="s"><v>0</v>', 1)
        ds["xl/sharedStrings.xml"] = (
            f'<sst xmlns="{X[1:-1]}"><si><r><t>00</t></r><r><t>02</t></r></si></sst>').encode()
    assert nap(sua_zip(sua))[0]["bang"][0]["gia_tri"] == "0002"


def test_o_so_o_luoc_va_hang_trong_cuoi():
    from xml.etree import ElementTree as ET

    def sua(ds):
        k = "xl/worksheets/sheet1.xml"
        cay = ET.fromstring(ds[k])
        bang = cay.find(X + "sheetData")
        hang = bang[1]
        hang.set("ht", "20")
        hang.remove(hang.find(f"{X}c[@r='G2']"))
        o = hang.find(f"{X}c[@r='D2']")
        o.clear()
        o.attrib.update(r="D2", t="n", s="2")
        ET.SubElement(o, X + "v").text = "123456789012345"
        cuoi = ET.SubElement(bang, X + "row", r="4")
        ET.SubElement(cuoi, X + "c", r="A4", t="s", s="2")
        ET.SubElement(bang, X + "row", r="5")
        ds[k] = ET.tostring(cay)

    b, _ = nap(sua_zip(sua))
    assert b["bang"][0]["gia_tri"] == "123456789012345"
    assert b["bang"][0]["ghi_chu"] is None
