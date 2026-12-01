"""HD-P78: oracle literal DEMO; đường XML/ZIP/XLSX/PDF thật qua CoreGia."""

from copy import deepcopy
from decimal import Decimal, localcontext
from hashlib import sha256
import io
import json
from pathlib import Path
import re
import zipfile

import pytest

from kho_tri_thuc_sdk.engine import LoiNghiepVu
from kho_tri_thuc_sdk.thu import CoreGia
from e_hoa_don import __version__
from e_hoa_don.chay import app
from e_hoa_don.doc import doc_xml
from e_hoa_don.dung_pdf import dung_mot_xml
from e_hoa_don.hoa_don_xml import (
    PROFILE_TT78, TT78_DOCUMENT_SHA256, doc_ban_xem_xml, doc_goi_hoa_don_zip, doc_hoa_don_xml, ra_json,
)
from e_hoa_don.zip import doc_zip
from test_dl_4 import pages_pdf
from test_hd_7 import doc_xlsx

GOI = Path(__file__).resolve().parents[1] / "goi/e_hoa_don"
MAU = Path(__file__).resolve().parent / "demo/hd-p78"
# Đáp án viết từ dữ kiện DEMO, không sinh bằng bộ đọc.
DAU = {
    "PBan": "2.1.0", "THDon": "HÓA ĐƠN GIÁ TRỊ GIA TĂNG DEMO",
    "KHMSHDon": "1", "KHHDon": "C26TDM", "SHDon": "0000456", "NLap": "2026-10-30",
    "DVTTe": "VND", "HTTToan": "Chuyển khoản DEMO", "MSTTCGP": "0100000099", "TGia": None,
    "NBan/Ten": "Công ty DEMO Ánh Dương", "NBan/MST": "0100000001",
    "NBan/DChi": "Số 1 đường DEMO, phường DEMO, Hà Nội",
    "NMua/Ten": "Công ty DEMO Bình Minh", "NMua/MST": "0100000002",
    "NMua/DChi": "Số 2 đường DEMO, phường DEMO, Đà Nẵng",
    "MCCQT": "00000000000000000000000000000000DE", "DLQRCode": "DEMO-QR-KHONG-DUNG-THANH-TOAN",
}
DONG = {
    "STT": "1", "TChat": "1", "MHHDVu": "DEMO-01", "THHDVu": "Dịch vụ tư vấn DEMO",
    "DVTinh": "Gói", "SLuong": "0002.000000", "DGia": "500000.000000",
    "TLCKhau": "0.0000", "STCKhau": "0.000000", "ThTien": "001000000.000000", "TSuat": "10%",
}
TIEN_CHU = "Một triệu một trăm nghìn đồng DEMO"
CAC_CA = (
    # tên, net, tax, total, tiền bằng chữ, số dòng
    ("co-ma", "001000000.000000", "000100000.000000", "001100000.000000", TIEN_CHU, 1),
    ("khong-ma", "1000000.000000", "100000.000000", "1100000.000000", TIEN_CHU, 1),
    ("nhieu-thue", "1200000.000000", "110000.000000", "1310000.000000", "Một triệu ba trăm mười nghìn đồng DEMO", 2),
    ("chiet-khau", "900000.000000", "90000.000000", "990000.000000", "Chín trăm chín mươi nghìn đồng DEMO", 1),
    ("ngoai-te", "11.000000", "1.100000", "12.100000", "Mười hai đô la Mỹ và mười cent DEMO", 1),
    ("thay-the", "1000000.000000", "100000.000000", "1100000.000000", TIEN_CHU, 1),
    ("dieu-chinh", "1000000.000000", "100000.000000", "1100000.000000", TIEN_CHU, 1),
    ("phien-ban-moi", "1000000.000000", "100000.000000", "1100000.000000", TIEN_CHU, 1),
)


def raw_mau(ten="co-ma"):
    return (MAU / f"tt78-{ten}-DEMO.xml").read_bytes()


def fields(fs):
    return {f.name: (f.duy_nhat.lexeme if f.duy_nhat and f.duy_nhat.state == "TEXT" else None) for f in fs}


def zip_demo(entries):
    data = io.BytesIO()
    with zipfile.ZipFile(data, "w", compression=zipfile.ZIP_DEFLATED) as z:
        for ten, raw in entries:
            z.writestr(ten, raw)
    return data.getvalue()


def chay(core, nl, data):
    result = core.chay_thu(app, "hoa_don." + nl, data)
    assert result["trang_thai"] == "XONG", result
    return result["ket_qua"]


def doc(core, raw, zip=False):
    ref = core.them_tep("nguon-DEMO.zip" if zip else "nguon-DEMO.xml", raw,
                        "application/zip" if zip else "application/xml")
    data = {"loai": "tep", "tep": ref}
    return chay(core, "doc_zip@1" if zip else "doc_xml@2", data), data


@pytest.mark.parametrize("ten,net,tax,total,chu,n", CAC_CA)
def test_oracle_literal_va_bon_nang_luc(ten, net, tax, total, chu, n):
    raw = raw_mau(ten)
    dto = doc_hoa_don_xml(raw)
    assert dto.shape == "SUPPORTED_SUBSET" and dto.source_profile_ref == PROFILE_TT78
    assert dto.native_fiscal_status == "UNKNOWN" and dto.business_promotion == "NOT_PERFORMED"
    assert dto.canonical_identity is None and dto.semantic_digest is None
    dau, dong = dict(DAU), dict(DONG)
    if ten != "co-ma":
        dong.update(SLuong="2.000000", ThTien="1000000.000000")
    if ten == "khong-ma":
        dau.update(KHHDon="K26TDM", MCCQT=None, DLQRCode=None)
    if ten == "phien-ban-moi":
        dau["PBan"] = "2.1.1"
    if ten == "ngoai-te":
        dau.update(DVTTe="USD", TGia="25000.00")
        dong.update(DGia="5.500000", ThTien="11.000000")
    if ten == "chiet-khau":
        dong.update(TLCKhau="10.0000", STCKhau="100000.000000", ThTien="900000.000000")
    assert fields(dto.header_fields) == dau
    assert fields(dto.lines[0].fields) == dong
    assert dto.lines[0].quantity.exact_text == dong["SLuong"]
    assert dto.lines[0].quantity.exact_value == Decimal("2.000000")
    assert dto.lines[0].unit_price.exact_text == dong["DGia"]
    assert dto.lines[0].source_amount.exact_text == dong["ThTien"]
    assert len(dto.lines) == n
    if ten == "nhieu-thue":
        assert fields(dto.lines[1].fields) == {
            "STT": "2", "TChat": "1", "MHHDVu": "DEMO-02", "THHDVu": "Hàng hóa DEMO thuế năm phần trăm",
            "DVTinh": "Cái", "SLuong": "1", "DGia": "200000", "ThTien": "200000", "TSuat": "5%",
            "TLCKhau": None, "STCKhau": None,
        }
        assert [(c.rate, c.net_amount.exact_text, c.tax_amount.exact_text) for c in dto.money.tax_components] == [
            ("10%", "1000000.000000", "100000.000000"), ("5%", "200000", "10000")]
    else:
        assert [(c.rate, c.net_amount.exact_text, c.tax_amount.exact_text) for c in dto.money.tax_components] == [("10%", net, tax)]
    assert [dto.money.net_amount.exact_text, dto.money.tax_amount.exact_text, dto.money.total_amount.exact_text] == [net, tax, total]
    assert fields(dto.money.fields)["TgTTTBChu"] == chu
    if ten in {"thay-the", "dieu-chinh"}:
        r, = dto.relations.items
        assert (r.relation_type, r.original_model, r.original_series, r.original_number, r.original_date) == (
            "THAY_THE" if ten == "thay-the" else "DIEU_CHINH", "1", "C26TDM", "0000123", "2026-10-20")
    else:
        assert dto.relations.state == "ABSENT" and not dto.relations.items
    assert not any(i.code == "MONEY_TOTAL_CONFLICT" for i in dto.issues)
    core = CoreGia()
    read, source = doc(core, raw)
    t = read["truong"]
    assert set(t) == {x["ma"] for x in app.phieu["nang_luc"][0]["truong_ra"]}
    assert t["so_hoa_don"] == "0000456" and t["ngay_lap"] == "2026-10-30" and t["so_dong"] == n
    assert "TT78_SIGNATURE_UNCHECKED" in t["canh_bao"] and "Chưa kiểm chữ ký số" in t["canh_bao"]
    tien_chieu = ("1000000.000000", "100000.000000", "1100000.000000") if ten == "co-ma" else (net, tax, total)
    for k, v in zip(("tien_truoc_thue", "tien_thue", "tong_thanh_toan"), tien_chieu):
        assert t[k] == {"so": v, "tien_te": dau["DVTTe"]}
    assert ("TT78_NUMBER_NONCANONICAL" in t["canh_bao"]) == (ten == "co-ma")
    report = json.loads(core.doc_tep(t["chi_tiet_nguon"]["tep_id"]))
    assert report["chi_tiet_nguon"] == ra_json(dto)
    wb = chay(core, "bang_ke_xlsx@1", read)["truong"]
    sheets, _ = doc_xlsx(core.doc_tep(wb["bang_ke"]["tep_id"]))
    assert sheets[0][1][4:14] == ["1", dau["KHHDon"], "0000456", "30/10/2026", "0100000001", "0100000002", net, tax, total, dau["DVTTe"]]
    pdf = chay(core, "dung_pdf@1", source)["tep"]
    text = "\n".join(pages_pdf(core.doc_tep(pdf["tep_id"])))
    for tag in ("NBan/Ten", "NBan/DChi", "NMua/Ten", "NMua/DChi"):
        assert dau[tag] in text
    assert chu in text and "Chưa kiểm chữ ký số" in text
    if ten == "co-ma":
        assert "2,000000" in text and "1.000.000,000000" in text
        assert "0.002,000000" not in text and "001.000.000,000000" not in text
    assert ("Mã CQT: " + DAU["MCCQT"] in text) == (ten != "khong-ma")
    zipped, zip_source = doc(core, zip_demo([("TT78-DEMO.xml", raw)]), zip=True)
    assert zipped["truong"]["so_doc_duoc"] == 1
    zip_report = json.loads(core.doc_tep(zipped["truong"]["chi_tiet_nguon"]["tep_id"]))
    assert zip_report["danh_sach_tep"][0]["chi_tiet_nguon"]["source_profile_ref"] == PROFILE_TT78
    assert chay(core, "bang_ke_xlsx@1", zipped)["truong"]["so_hoa_don"] == 1
    zip_pdf = chay(core, "dung_pdf@1", zip_source)["tep"]
    with zipfile.ZipFile(io.BytesIO(core.doc_tep(zip_pdf["tep_id"]))) as z:
        inventory = json.loads(z.read("danh-sach.json"))
        assert inventory["danh_sach_tep"][0]["trang_thai"] == "dung_duoc"


def test_khoi_khong_doc_dem_co_dinh_khong_chen_noi_dung():
    raw = raw_mau().replace(b"</NDHDon>", b'<NCC><Ten>DEMO-KHONG-DOC</Ten><x:A xmlns:x="urn:DEMO"/></NCC></NDHDon>')
    dto = doc_hoa_don_xml(raw)
    assert dto.shape == "SUPPORTED_SUBSET"
    for code, n in (("TT78_SIGNATURE_IGNORED", 13), ("TT78_EXTENSION_IGNORED", 5), ("TT78_UNKNOWN_IGNORED", 3)):
        i, = (x for x in dto.issues if x.code == code)
        assert i.severity == "WARNING" and i.message == f"Đã bỏ qua {n} phần tử trong khối không đọc; số đếm gồm cả gốc khối."
    s = json.dumps(ra_json(dto), ensure_ascii=False)
    assert "DEMO-KHONG-DOC" not in s and "REVNTw==" not in s and "DEMO-SIGNATURE" not in s
    # Không dùng descendant search: tên lồng trong khối lạ không trở thành tên bán.
    assert fields(dto.header_fields)["NBan/Ten"] == DAU["NBan/Ten"]
    no_sig = re.sub(rb"<DSCKS>.*?</DSCKS>", b"", raw, flags=re.S)
    assert "TT78_SIGNATURE_UNCHECKED" in {i.code for i in doc_hoa_don_xml(no_sig).issues}


@pytest.mark.parametrize("attack,ma", [
    (lambda x: x.replace(b"<HDon>", b'<!DOCTYPE HDon [<!ENTITY DEMO "DEMO">]><HDon>'), "HD_XML_NGOAI_PROFILE"),
    (lambda x: x.replace(b"<HDon>", b'<!DOCTYPE HDon SYSTEM "https://example.invalid/DEMO"><HDon>'), "HD_XML_NGOAI_PROFILE"),
    (lambda x: x.replace(b"<HDon>", b'<!ENTITY DEMO "DEMO"><HDon>'), "HD_XML_KHONG_DOC_DUOC"),
    (lambda x: x.replace(b"UTF-8", b"ISO-8859-1"), "HD_XML_NGOAI_PROFILE"),
    (lambda x: x.decode().encode("utf-16"), "HD_XML_NGOAI_PROFILE"),
    (lambda x: x.replace(b"</HDon>", b""), "HD_XML_KHONG_DOC_DUOC"),
    (lambda x: x.replace(b"2.1.0", b"9.9.9"), "HD_XML_NGOAI_PROFILE"),
    (lambda x: x.replace(b"<HDon>", b'<HDon xmlns="urn:DEMO:khong-ho-tro">'), "HD_XML_NGOAI_PROFILE"),
])
def test_an_toan_tu_choi_cung_loi_qua_xml_pdf_zip(attack, ma):
    raw = attack(raw_mau())
    for action in (lambda: doc_xml(raw, tep_xml={"tep_id": "DEMO"}), lambda: dung_mot_xml(raw)):
        with pytest.raises(LoiNghiepVu) as e:
            action()
        assert e.value.ma == ma
    core = CoreGia()
    read, _ = doc(core, zip_demo([("loi-DEMO.xml", raw)]), zip=True)
    assert read["truong"]["so_doc_duoc"] == 0


def test_tong_mau_thuan_khong_tinh_lai_giu_zero_va_decimal():
    raw = raw_mau().replace(b"001100000.000000", b"000000009.123456")
    with localcontext() as ctx:
        ctx.prec = 2
        dto = doc_hoa_don_xml(raw)
    assert dto.money.total_amount.exact_text == "000000009.123456"
    assert all(i.severity == "WARNING" for i in dto.issues if i.code == "MONEY_TOTAL_CONFLICT")
    assert any(i.code == "MONEY_TOTAL_CONFLICT" for i in dto.issues)
    t, _ = doc_xml(raw, tep_xml={"tep_id": "DEMO"})
    assert t["tong_thanh_toan"] == {"so": "9.123456", "tien_te": "VND"}
    assert t["can_kiem_tra"]


def test_zip_tron_demo_cu_tt78_va_hong():
    raw = zip_demo([("cu-DEMO.xml", (GOI / "demo/hoa-don-DEMO.xml").read_bytes()),
                    ("TT78-DEMO.xml", raw_mau()), ("hong-DEMO.xml", b"<HDon>")])
    core = CoreGia()
    read, source = doc(core, raw, zip=True)
    t = read["truong"]
    assert (t["so_tep"], t["so_doc_duoc"], t["so_loi"], t["so_khong_ho_tro"], t["da_doc_het"]) == (3, 2, 1, 0, False)
    assert chay(core, "bang_ke_xlsx@1", read)["truong"]["so_hoa_don"] == 2
    pdf = chay(core, "dung_pdf@1", source)["tep"]
    with zipfile.ZipFile(io.BytesIO(core.doc_tep(pdf["tep_id"]))) as z:
        inventory = json.loads(z.read("danh-sach.json"))["danh_sach_tep"]
        assert [e["trang_thai"] for e in inventory] == ["dung_duoc", "dung_duoc", "loi_doc"]


def test_hoi_quy_byte_demo_cu_va_khai_bao_nang_luc():
    old = json.loads((MAU / "hoi-quy-demo-cu.json").read_text(encoding="utf-8"))
    for name, expected in old.items():
        raw = (GOI / "demo" / name).read_bytes()
        xml = name.endswith(".xml")
        dto = doc_hoa_don_xml(raw) if xml else doc_goi_hoa_don_zip(raw)
        assert sha256(json.dumps(ra_json(dto), ensure_ascii=False, separators=(",", ":")).encode()).hexdigest() == expected["dto"]
        ref = {"tep_id": "tep-DEMO", "ten": name, "mime": "application/xml" if xml else "application/zip", "kich_thuoc": len(raw)}
        _, report = doc_xml(raw, tep_xml=ref) if xml else doc_zip(raw, tep_zip=ref)
        assert sha256(report.replace(f"e_hoa_don {__version__}".encode(), b"e_hoa_don VERSION")).hexdigest() == expected["bao_cao"]
        if xml:
            assert sha256(dung_mot_xml(raw)[1]).hexdigest() == expected["pdf"]
    assert app.phieu["nang_luc"] == json.loads((MAU / "nang-luc-cu.json").read_text(encoding="utf-8"))


def test_bam_demo_va_ban_xem_bat_bien():
    hashes = json.loads((MAU / "bam-mau.json").read_text())
    for name, digest in hashes.items():
        assert sha256((MAU / name).read_bytes()).hexdigest() == digest
    for name in ("tt78-co-ma-DEMO.xml", "tt78-ngoai-te-DEMO.xml"):
        assert (GOI / "demo" / name).read_bytes() == (MAU / name).read_bytes()
    dto, extra = doc_ban_xem_xml(raw_mau())
    before = deepcopy((dto, extra))
    dung_mot_xml(raw_mau())
    assert (dto, extra) == before


def test_chi_mot_mau_ca_bien_co_so_khong_dau():
    # Không áp vào mã định danh (SHDon/MST/MCCQT), vốn phải giữ số 0 đầu.
    the_so = rb"<(SLuong|DGia|ThTien|TThue|TgTCThue|TgTThue|TgTTTBSo|TGia)>([^<]+)</\1>"
    for ten, *_ in CAC_CA:
        values = re.findall(the_so, raw_mau(ten))
        assert any(re.match(rb"-?0[0-9]", value) for _, value in values) == (ten == "co-ma")


def test_schema_tien_cu_va_canh_bao_khong_mat_chuoi_nguon():
    schema = (GOI / "contract/bao_cao_zip.schema.json").read_text(encoding="utf-8")
    pattern = r"^-?(0|[1-9][0-9]{0,17})(\.[0-9]{1,6})?$"
    assert schema.count(json.dumps(pattern)) == 3
    core = CoreGia()
    read, _ = doc(core, zip_demo([("TT78-DEMO.xml", raw_mau())]), zip=True)
    report = json.loads(core.doc_tep(read["truong"]["chi_tiet_nguon"]["tep_id"]))
    entry, = report["danh_sach_tep"]
    for key, source in (("tien_truoc_thue", "001000000.000000"),
                        ("tien_thue", "000100000.000000"), ("tong_thanh_toan", "001100000.000000")):
        assert re.fullmatch(pattern, entry["truong_hoa_don"][key]["so"])
        assert not re.fullmatch(pattern, source)
    detail = entry["chi_tiet_nguon"]
    assert detail["money"]["total_amount"]["exact_text"] == "001100000.000000"
    assert detail["lines"][0]["quantity"]["exact_text"] == "0002.000000"
    warnings = [i for i in detail["issues"] if i["code"] == "TT78_NUMBER_NONCANONICAL"]
    assert warnings and all(i["severity"] == "WARNING" for i in warnings)


@pytest.mark.parametrize("tang", ["doc_xml", "doc_zip", "pdf"])
def test_vuot_tran_dong_khong_cat_ngam(tang):
    raw = raw_mau()
    line = re.search(rb"<HHDVu>.*?</HHDVu>", raw, re.S)[0]
    raw = re.sub(rb"<DSHHDVu>.*?</DSHHDVu>", b"<DSHHDVu>" + line * 1001 + b"</DSHHDVu>", raw, flags=re.S)
    action = (lambda: doc_xml(raw, tep_xml={})) if tang == "doc_xml" else (
        (lambda: doc_zip(zip_demo([("DEMO.xml", raw)]), tep_zip={})) if tang == "doc_zip" else lambda: dung_mot_xml(raw))
    with pytest.raises(LoiNghiepVu) as e:
        action()
    assert e.value.ma == ("HD_ZIP_VUOT_GIOI_HAN" if tang == "doc_zip" else "HD_QUA_NHIEU_DONG_HANG")


@pytest.mark.parametrize("truong,thay", [
    ("TgTTTBSo", b"000000000000000000000.000000"),
    ("TgTTTBSo", b"-0000.000000"),
    ("TgTTTBSo", b"0001000000000000000000.12345678901234567890"),
    ("SLuong", b"0000000000000000000000000002.0000000000"),
])
def test_so_exact_zero_am_va_ngoai_mien(truong, thay):
    raw = re.sub(b"<" + truong.encode() + b">.*?</" + truong.encode() + b">",
                 b"<" + truong.encode() + b">" + thay + b"</" + truong.encode() + b">", raw_mau())
    dto = doc_hoa_don_xml(raw)
    fact = dto.lines[0].quantity if truong == "SLuong" else dto.money.total_amount
    assert fact.exact_text == thay.decode() and fact.exact_value == Decimal(thay.decode())
    core = CoreGia()
    read, _ = doc(core, raw)
    if truong == "TgTTTBSo":
        output = read["truong"]["tong_thanh_toan"]
        if len(thay.split(b".")[1]) > 6:
            assert output is None and "HOADON_MONEY_OVER_DOMAIN" in read["truong"]["canh_bao"]
        else:
            assert output == {"so": "-0.000000" if thay.startswith(b"-") else "0.000000", "tien_te": "VND"}
    wb = chay(core, "bang_ke_xlsx@1", read)["truong"]
    sheets, _ = doc_xlsx(core.doc_tep(wb["bang_ke"]["tep_id"]))
    if truong == "TgTTTBSo":
        assert sheets[0][1][12] == thay.decode()


@pytest.mark.parametrize("tag", ["Ten", "DChi", "MST", "TgTTTBSo", "ThTien"])
def test_scalar_trung_khong_chon_dau_hoac_cuoi(tag):
    raw = raw_mau()
    scalar = re.search(b"<" + tag.encode() + b">.*?</" + tag.encode() + b">", raw)[0]
    raw = raw.replace(scalar, scalar + scalar, 1)
    dto = doc_hoa_don_xml(raw)
    assert dto.shape == "SUPPORTED_SUBSET" and any(i.code == "FIELD_DUPLICATE" for i in dto.issues)
    core = CoreGia()
    read, _ = doc(core, raw)
    assert chay(core, "bang_ke_xlsx@1", read)["truong"]["so_hoa_don"] == 1
    if tag in {"Ten", "DChi", "MST"}:
        assert fields(dto.header_fields)["NBan/" + tag] is None
    elif tag == "TgTTTBSo":
        assert read["truong"]["tong_thanh_toan"] is None


def test_cha_trung_khong_lay_gia_tri_tu_mot_ban():
    raw = raw_mau().replace(b"</NBan>", b"</NBan><NBan/>", 1)
    core = CoreGia()
    read, _ = doc(core, raw)
    assert read["truong"]["ma_so_thue_ban"] is None
    text = "\n".join(pages_pdf(dung_mot_xml(raw)[1]))
    assert DAU["NBan/Ten"] not in text and DAU["NBan/DChi"] not in text


def test_mixed_namespace_khong_alias_va_xlsx_chan_so_gia_mao():
    raw = raw_mau().replace(b"<MST>0100000001</MST>", b'<x:MST xmlns:x="urn:DEMO">0100000001</x:MST>', 1)
    dto = doc_hoa_don_xml(raw)
    assert fields(dto.header_fields)["NBan/MST"] is None
    assert any(i.code == "TT78_UNKNOWN_IGNORED" for i in dto.issues)
    core = CoreGia()
    read, _ = doc(core, raw_mau())
    t = read["truong"]
    report = json.loads(core.doc_tep(t["chi_tiet_nguon"]["tep_id"]))
    report["chi_tiet_nguon"]["money"]["total_amount"]["exact_value"] = "1"
    bad = json.dumps(report, ensure_ascii=False, separators=(",", ":")).encode()
    t["chi_tiet_nguon"] = core.them_tep("gia-mao-DEMO.json", bad, "application/json")
    result = core.chay_thu(app, "hoa_don.bang_ke_xlsx@1", read)
    assert result["trang_thai"] == "LOI" and result["loi"]["ma"] == "HD_BANG_KE_DAU_VAO"


@pytest.mark.parametrize("rate", ["KCT", "KKKNT", "0%", "8%", "KHAC:7%", "KTPVDC"])
def test_thue_suat_giu_ma_nguon_khong_suy_tinh(rate):
    raw = raw_mau().replace(b"10%", rate.encode())
    dto = doc_hoa_don_xml(raw)
    assert dto.money.tax_components[0].rate == rate
    assert fields(dto.lines[0].fields)["TSuat"] == rate
    assert dto.money.tax_amount.exact_text == "000100000.000000"


def test_thong_tin_khong_doc_sau_khong_lam_tran_stack():
    raw = raw_mau().replace(b"</NDHDon>", b"<TTKhac>" + b"<DEMO>" * 1500 + b"</DEMO>" * 1500 + b"</TTKhac></NDHDon>")
    dto = doc_hoa_don_xml(raw)
    warning, = (i for i in dto.issues if i.code == "TT78_EXTENSION_IGNORED")
    assert warning.message == "Đã bỏ qua 1506 phần tử trong khối không đọc; số đếm gồm cả gốc khối."


def test_binding_tai_lieu_cong_bo_va_shape_json_cu():
    ref = GOI.parents[1] / "docs/nguon-hd-p78/phu-luc-qd-1233-2026.docx"
    assert sha256(ref.read_bytes()).hexdigest() == TT78_DOCUMENT_SHA256
    dto = doc_hoa_don_xml(raw_mau())
    assert dto.profile_document_sha256 == TT78_DOCUMENT_SHA256
    old = doc_hoa_don_xml((GOI / "demo/hoa-don-DEMO.xml").read_bytes())
    assert set(ra_json(dto)) == set(ra_json(old))
    assert set(ra_json(dto.money)) == set(ra_json(old.money))
    assert set(ra_json(dto.lines[0])) == set(ra_json(old.lines[0]))


@pytest.mark.parametrize("zip_input", [False, True])
def test_tran_json_tt78_truoc_upload(monkeypatch, zip_input):
    import e_hoa_don.chay as cong
    import e_hoa_don.zip as zip_core
    monkeypatch.setattr(zip_core if zip_input else cong, "JSON_TOI_DA_BYTE", 64)
    core = CoreGia()
    raw = zip_demo([("DEMO.xml", raw_mau())]) if zip_input else raw_mau()
    ref = core.them_tep("DEMO.zip" if zip_input else "DEMO.xml", raw,
                        "application/zip" if zip_input else "application/xml")
    result = core.chay_thu(app, "hoa_don.doc_zip@1" if zip_input else "hoa_don.doc_xml@2", {"loai": "tep", "tep": ref})
    assert result["trang_thai"] == "LOI" and result["ket_qua"] is None
    assert result["loi"]["ma"] == ("HD_ZIP_VUOT_GIOI_HAN" if zip_input else "HD_KET_QUA_QUA_LON")
    assert core.so_lan_ghi["tep"] == 0


def test_ttoan_trung_va_scalar_mixed_khong_chon_ngam():
    raw = raw_mau().replace(b"</TToan>", b"</TToan><TToan/>", 1)
    t, _ = doc_xml(raw, tep_xml={"tep_id": "DEMO"})
    assert all(t[k] is None for k in ("tien_truoc_thue", "tien_thue", "tong_thanh_toan"))
    raw = raw_mau().replace(b"<SHDon>0000456</SHDon>", b"<SHDon>0000<DEMO>456</DEMO></SHDon>")
    t, _ = doc_xml(raw, tep_xml={"tep_id": "DEMO"})
    assert t["so_hoa_don"] is None and "FIELD_MIXED_CONTENT" in t["canh_bao"]
