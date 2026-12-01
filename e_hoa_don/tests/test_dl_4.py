"""DEMO DL-4: kiểm PDF độc lập, chữ tiếng Việt, số nguồn, ZIP và cổng SDK."""

import hashlib
from copy import deepcopy
import importlib.util
import io
import json
from pathlib import Path
import re
import struct
from types import SimpleNamespace
import zipfile
import zlib

import pytest

from kho_tri_thuc_sdk.engine import LoiNghiepVu
from kho_tri_thuc_sdk.thu import CoreGia
from e_hoa_don.chay import app
from e_hoa_don import dung_pdf as dung
from e_hoa_don import pdf_toi_thieu as pdf
from e_hoa_don.hoa_don_xml import doc_hoa_don_xml, doc_ban_xem_xml

NL = "hoa_don.dung_pdf@1"
GOI = Path(__file__).resolve().parents[1] / "goi/e_hoa_don"


def bo_pdf(raw):
    """Oracle xref/trailer/Length độc lập, không dùng bộ ghi để đọc lại."""
    assert raw.startswith(b"%PDF-1.7\n")
    match = re.search(rb"startxref\n(\d+)\n%%EOF\n$", raw)
    assert match
    at = int(match[1])
    rows = raw[at:].splitlines()
    assert rows[0] == b"xref"
    start, n = map(int, rows[1].split())
    assert start == 0 and rows[2] == b"0000000000 65535 f "
    assert int(re.search(rb"/Size (\d+)", raw[at:])[1]) == n
    root = int(re.search(rb"/Root (\d+) 0 R", raw[at:])[1])
    objects, streams = {}, {}
    offsets = [int(line[:10]) for line in rows[3:3 + n - 1]]
    assert len(offsets) == n - 1 and offsets == sorted(offsets)
    for i, (begin, end) in enumerate(zip(offsets, [*offsets[1:], at]), 1):
        head = f"{i} 0 obj\n".encode()
        chunk = raw[begin:end]
        assert chunk.startswith(head) and chunk.endswith(b"\nendobj\n")
        body = chunk[len(head):-8]
        objects[i] = body
        if b"\nstream\n" in body:
            meta, data = body.split(b"\nstream\n", 1)
            size = int(re.search(rb"/Length (\d+)", meta)[1])
            assert data[size:] == b"\nendstream"
            assert b"/Filter /FlateDecode" in meta
            streams[i] = zlib.decompress(data[:size])
    assert b"/Type /Catalog" in objects[root]
    return objects, streams


def pages_pdf(raw):
    objects, streams = bo_pdf(raw)
    fonts = {}
    for obj_id, obj in objects.items():
        if b"/Subtype /Type0 " not in obj:
            continue
        assert b"/Encoding /Identity-H" in obj
        ref = int(re.search(rb"/ToUnicode (\d+) 0 R", obj)[1])
        cmap = {}
        for block in re.findall(rb"\d+ beginbfchar\n(.*?)\nendbfchar", streams[ref], re.S):
            for code, text in re.findall(rb"<([0-9A-F]+)> <([0-9A-F]+)>", block):
                cmap[int(code, 16)] = bytes.fromhex(text.decode()).decode("utf-16-be")
        assert cmap
        fonts[obj_id] = cmap
    pages = []
    for obj in objects.values():
        if b"/Type /Page " not in obj:
            continue
        assert b"/MediaBox [0 0 595.276 841.89]" in obj
        refs = {int(k): fonts[int(v)] for k, v in re.findall(rb"/F(\d) (\d+) 0 R", obj)}
        content = streams[int(re.search(rb"/Contents (\d+) 0 R", obj)[1])]
        lines = []
        for f, encoded in re.findall(rb"BT /F(\d).*?Tm <([0-9A-F]+)> Tj ET", content):
            chars = bytes.fromhex(encoded.decode())
            lines.append("".join(refs[int(f)][int.from_bytes(chars[i:i+2], "big")]
                                 for i in range(0, len(chars), 2)))
        pages.append("\n".join(lines))
    count = int(re.search(rb"/Count (\d+)", objects[2])[1])
    assert count == len(pages)
    return pages


def chu_bang_cong_cu(raw):
    # Khi không có công cụ ngoài, oracle ToUnicode/luồng ở trên vẫn luôn chạy.
    if importlib.util.find_spec("pypdfium2") is not None:
        import pypdfium2
        with pypdfium2.PdfDocument(raw) as doc:
            texts = []
            for i in range(len(doc)):
                page = doc[i]
                text = page.get_textpage()
                texts.append(text.get_text_range())
                text.close()
                page.close()
        return "\n".join(texts)
    if importlib.util.find_spec("pdfminer") is not None:
        from pdfminer.high_level import extract_text
        return extract_text(io.BytesIO(raw))
    return "\n".join(pages_pdf(raw))


def them_truong(raw):
    return (raw.decode("utf-8")
            .replace("<NBan>", "<NBan><Ten>Công ty DEMO Ánh Dương</Ten><DChi>Hà Nội DEMO</DChi>")
            .replace("<NMua>", "<NMua><Ten>Công ty DEMO Bình Minh</Ten><DChi>Đà Nẵng DEMO</DChi>")
            .replace("<TToan>", "<TToan><TgTTTBChu>Một triệu một trăm nghìn đồng DEMO</TgTTTBChu>")
            .replace("</TTChung>", "<MTCuu>DEMO-0000123</MTCuu><MaTraCuu>DEMO-TRA-CUU</MaTraCuu></TTChung>")
            .replace("</HDon>", "<MCCQT>DEMO-CQT-0001</MCCQT></HDon>").encode("utf-8"))


def nhieu_dong(raw, n, ten=None):
    row = re.search(rb"<HHDVu>.*?</HHDVu>", raw, re.S)[0]
    if ten is not None:
        row = re.sub(rb"<THHDVu>.*?</THHDVu>", b"<THHDVu>" + ten.encode("utf-8") + b"</THHDVu>", row)
    rows = b"".join(row.replace(b"<STT>1</STT>", f"<STT>{i:04}</STT>".encode()) for i in range(1, n+1))
    return re.sub(rb"<DSHHDVu>.*?</DSHHDVu>", b"<DSHHDVu>" + rows + b"</DSHHDVu>", raw, flags=re.S)


def goi_zip(entries):
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", compression=zipfile.ZIP_DEFLATED) as z:
        for name, data in entries:
            z.writestr(name, data)
    return buffer.getvalue()


def chay(raw, mime="application/xml"):
    core = CoreGia()
    tep = core.them_tep("nguon-DEMO.xml", raw, mime)
    kq = core.chay_thu(app, NL, {"loai": "tep", "tep": tep})
    assert kq["trang_thai"] == "XONG", kq
    out = kq["ket_qua"]
    assert out["loai"] == "tep" and out["tep"]["tep_id"] != tep["tep_id"]
    return out["tep"], core.doc_tep(out["tep"]["tep_id"])


@pytest.mark.parametrize("mime", dung.MIME_XML)
def test_xml_pdf_xref_chu_viet_so_nguon(xml_demo, mime):
    raw = them_truong(xml_demo)
    tep, data = chay(raw, mime)
    assert tep["ten"] == "1C26TAA-0000123.pdf" and tep["mime"] == "application/pdf"
    assert tep["kich_thuoc"] == len(data)
    pages = pages_pdf(data)
    assert len(pages) == 1
    for text in ("\n".join(pages), chu_bang_cong_cu(data)):
        for value in (pdf.DAI_DAU, "0000123", "0100000001", "0100000002", "1.100.000",
                      "1.000.000", "100.000", "VND", "30/10/2026", "C26TAA", "Đơn giá",
                      "Công ty DEMO Ánh Dương", "Công ty DEMO Bình Minh", "Hà Nội DEMO",
                      "Đà Nẵng DEMO", "Một triệu một trăm nghìn đồng DEMO",
                      "DEMO-0000123", "DEMO-CQT-0001", "DEMO-TRA-CUU", hashlib.sha256(raw).hexdigest()):
            assert value in text


def test_decimal_ngoai_mien_khong_lam_tron_tinh_lai(xml_demo):
    raw = (xml_demo.replace(b">1</SLuong>", b">0001.0000000</SLuong>")
           .replace(b">1000000<", b">0001000000.12345678901234567890<")
           .replace(b">1100000<", b">0009999999.99990000<"))
    _, data = dung.dung_mot_xml(raw)
    text = "\n".join(pages_pdf(data))
    assert "9.999.999,99990000 VND" in text
    assert "1.000.000,12345678901234567890 VND" in text
    assert "1,0000000" in text
    # Bộ đọc ngoài chứng minh phần thập phân dài được giữ đủ, không qua float.
    assert "9.999.999,99990000" in chu_bang_cong_cu(data)


@pytest.mark.parametrize("nguon,hien", [
    ("1000000", "1.000.000"), ("1000000.123456", "1.000.000,123456"),
    ("0.5", "0,5"), ("-1000000.123456", "-1.000.000,123456"),
    ("1000.000000", "1.000,000000"), ("-0.00", "-0,00"), ("0", "0"),
    ("0001000.0500", "1.000,0500"),
    ("0002.000000", "2,000000"), ("001000000.000000", "1.000.000,000000"),
    ("000.5", "0,5"), ("-0012", "-12"), ("000", "0"),
    ("-000.000000", "-0,000000"), ("-0012.00300", "-12,00300"),
    ("DEMO lạ", "DEMO lạ"), ("1.000,50", "1.000,50"), ("1.2.3", "1.2.3"),
    ("NaN", "NaN"), ("Infinity", "Infinity"), ("1e6", "1e6"),
    (" 1000 ", " 1000 "), ("1000.", "1000."), (".5", ".5"), ("", ""),
])
def test_dl_4b_so_viet_chi_hien_thi_pdf(xml_demo, nguon, hien, monkeypatch):
    # Cùng giá trị cho đủ ba cột số và ba tổng; thuế suất vẫn nguyên chuỗi.
    raw = re.sub(rb"<(SLuong|DGia|ThTien|TgTCThue|TgTThue|TgTTTBSo)>[^<]*</\1>",
                 lambda m: b"<" + m[1] + b">" + nguon.encode() + b"</" + m[1] + b">", xml_demo)
    result, bo_sung = doc_ban_xem_xml(raw)
    truoc = deepcopy((result, bo_sung))
    rows, ve_bang = [], pdf.BanXem.bang

    def ghi_bang(ve, cac_dong):
        rows.extend(cac_dong)
        ve_bang(ve, cac_dong)

    monkeypatch.setattr(pdf.BanXem, "bang", ghi_bang)
    data = pdf.tao_pdf(result, bo_sung)
    assert rows[0][3:6] == [hien] * 3
    assert rows[0][6] == "10%"
    assert (result, bo_sung) == truoc
    text = "\n".join(pages_pdf(data))
    for nhan in ("Tiền trước thuế", "Tiền thuế", "Tổng thanh toán"):
        assert f"{nhan}: {hien}" in text
    for text in (text, chu_bang_cong_cu(data)):
        # Cột số lượng hẹp có thể ngắt dòng; chữ số sau định dạng phải đủ, đúng thứ tự.
        assert hien in text.replace("\r", "").replace("\n", "")
        for nhan in ("Tiền trước thuế", "Tiền thuế", "Tổng thanh toán"):
            # PDFium gộp các khoảng trắng liên tiếp khi trích chữ.
            assert " ".join(f"{nhan}: {hien}".split()) in " ".join(text.split())
        assert "10%" in text
    assert pdf._so_viet(nguon) == hien
    assert data == dung.dung_mot_xml(raw)[1]


@pytest.mark.parametrize("nguon,hien", [
    ("2026-10-30", "30/10/2026"),
    ("2026-10-30T12:34:56", "30/10/2026"),
    ("2026-10-30 12:34:56+07:00", "30/10/2026"),
    ("2026-10-30T23:59:59.123456Z", "30/10/2026"),
    ("2024-02-29", "29/02/2024"), ("0001-01-01", "01/01/0001"),
    ("2026-02-29", "2026-02-29"), ("2026-13-30", "2026-13-30"),
    ("2026-10-30T25:00:00", "2026-10-30T25:00:00"),
    ("2026-10-30 DEMO", "2026-10-30 DEMO"), ("2026-1-3", "2026-1-3"),
    ("ngày DEMO lạ", "ngày DEMO lạ"), ("30/10/2026", "30/10/2026"), ("", ""),
])
def test_dl_4b_ngay_viet_va_chuoi_la(xml_demo, nguon, hien):
    raw = xml_demo.replace(b"2026-10-30", nguon.encode())
    _, data = dung.dung_mot_xml(raw)
    for text in ("\n".join(pages_pdf(data)), chu_bang_cong_cu(data)):
        assert f"Ngày lập: {hien}" in text
    assert pdf._ngay_viet(nguon) == hien


@pytest.mark.parametrize("thue", ["10%", "KCT", "1000000.123456"])
def test_dl_4b_dinh_danh_va_thue_suat_giu_nguyen(xml_demo, thue):
    raw = (xml_demo.replace(b"<KHMSHDon>1</KHMSHDon>", b"<KHMSHDon>0001000</KHMSHDon>")
           .replace(b"C26TAA", b"0001234567")
           .replace(b"10%", thue.encode()))
    _, data = dung.dung_mot_xml(raw)
    for text in ("\n".join(pages_pdf(data)), chu_bang_cong_cu(data)):
        assert "Mẫu số: 0001000" in text and "Ký hiệu: 0001234567" in text
        assert "Số hóa đơn: 0000123" in text
        assert "MST: 0100000001" in text and "MST: 0100000002" in text
        assert thue in text.replace("\r", "").replace("\n", "")


@pytest.mark.parametrize("fixture", ["hoa-don-DEMO.xml", "hoa-don-le-DEMO.xml", "hoa-don-thieu-DEMO.xml"])
def test_tat_dinh_va_khong_dong_ho(fixture, monkeypatch):
    raw = (GOI / "demo" / fixture).read_bytes()
    first = dung.dung_mot_xml(raw)[1]
    import time
    with monkeypatch.context() as m:
        m.setattr(time, "time", lambda: pytest.fail("Không được đọc đồng hồ khi dựng PDF."))
        second = dung.dung_mot_xml(raw)[1]
    assert first == second
    objects, _ = bo_pdf(first)
    assert not any(b"/CreationDate" in x or b"/ModDate" in x or b"/Info " in x for x in objects.values())
    assert len(pages_pdf(first)) >= 1


def test_1000_dong_phan_trang_lap_tieu_de_khong_mat_dong(xml_demo):
    raw = nhieu_dong(xml_demo, 1000)
    _, data = dung.dung_mot_xml(raw)
    pages = pages_pdf(data)
    assert len(pages) > 10
    for i, text in enumerate(pages, 1):
        assert pdf.DAI_DAU in text and f"Trang {i}/{len(pages)}" in text
        assert hashlib.sha256(raw).hexdigest() in text
        if "Hàng hóa" in text:
            for label in ("STT", "Tên hàng hóa, dịch vụ", "ĐVT", "Số lượng", "Đơn giá", "Thành tiền", "Thuế suất"):
                assert label in text
    all_text = "\n".join(pages)
    assert all_text.count("Hàng hóa DEMO Ánh Dương") == 1000
    for i in range(1, 1001):
        assert f"\n{i:04}\n" in all_text
    outside = chu_bang_cong_cu(data)
    assert outside.count(pdf.DAI_DAU) == len(pages)


def test_mot_dong_dai_tiep_trang_khong_cat_chu(xml_demo):
    value = "DEMO Ánh Dương " * 400
    _, data = dung.dung_mot_xml(nhieu_dong(xml_demo, 1, value))
    pages = pages_pdf(data)
    assert len(pages) > 1
    assert sum(p.count("Ánh Dương") for p in pages) == 400
    assert all(pdf.DAI_DAU in p and "Đơn giá" in p for p in pages if "Ánh" in p)


def test_truong_thieu_mo_ho_khong_bia(xml_demo):
    raw = (them_truong(xml_demo).replace(b"<SHDon>0000123</SHDon>", b"<SHDon>0000123</SHDon><SHDon>9999999</SHDon>")
           .replace(b"<Ten>", b"<Ten><DEMO/>", 1)
           .replace(b"<TgTTTBSo>1100000</TgTTTBSo>", b"")
           .replace(b"<MST>0100000002</MST>", b""))
    _, data = dung.dung_mot_xml(raw)
    text = "\n".join(pages_pdf(data))
    assert "Số hóa đơn:     Ngày lập:" in text
    assert "9999999" not in text and "1.100.000" not in text
    assert "0100000002" not in text
    assert "Tên: \n" in text


@pytest.mark.parametrize("mime", dung.MIME_ZIP)
def test_zip_hong_giu_pdf_tot_va_danh_sach(xml_demo, mime):
    raw = goi_zip([("tot-DEMO.xml", xml_demo), ("hong-DEMO.xml", b"<HDon>"),
                  ("le-DEMO.xml", (GOI / "demo/hoa-don-le-DEMO.xml").read_bytes())])
    tep, data = chay(raw, mime)
    assert tep["mime"] == "application/zip"
    assert data == dung.dung_goi_zip(raw)
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        assert z.testzip() is None
        assert z.namelist() == ["1C26TAA-0000123.pdf", "1C26TAA-0000123-2.pdf", "danh-sach.json"]
        report = json.loads(z.read("danh-sach.json"))
        entries = report["danh_sach_tep"]
        assert report["bam_zip"] == "sha256:" + hashlib.sha256(raw).hexdigest()
        assert [e["thu_tu"] for e in entries] == [1, 2, 3]
        assert [e["trang_thai"] for e in entries] == ["dung_duoc", "loi_doc", "dung_duoc"]
        assert entries[1] == dict(thu_tu=2, tep_nguon="hong-DEMO.xml",
                                 bam_xml="sha256:" + hashlib.sha256(b"<HDon>").hexdigest(),
                                 ten_pdf=None, trang_thai="loi_doc", ma_loi="HD_XML_KHONG_DOC_DUOC")
        for entry, source in zip(entries, [xml_demo, b"<HDon>", (GOI / "demo/hoa-don-le-DEMO.xml").read_bytes()]):
            assert entry["bam_xml"] == "sha256:" + hashlib.sha256(source).hexdigest()
            if entry["ten_pdf"]:
                assert pages_pdf(z.read(entry["ten_pdf"]))
        assert all(i.date_time == (1980, 1, 1, 0, 0, 0) and i.create_system == 3 for i in z.infolist())


def test_zip_ten_nguy_hiem_non_xml_va_khong_ghi_de(xml_demo):
    raw = goi_zip([("../DEMO.xml", xml_demo), ("DEMO.pdf", b"%PDF-DEMO"), ("thu-muc-DEMO/", b""),
                  ("tot1.xml", xml_demo), ("tot2.xml", xml_demo)])
    with zipfile.ZipFile(io.BytesIO(dung.dung_goi_zip(raw))) as z:
        entries = json.loads(z.read("danh-sach.json"))["danh_sach_tep"]
        assert len(entries) == 5
        assert [e["ma_loi"] for e in entries[:3]] == [
            "HD_ZIP_TEN_KHONG_AN_TOAN", "HD_ZIP_KHONG_HO_TRO", "HD_ZIP_THU_MUC"]
        assert len(z.namelist()) == len(set(z.namelist())) == 3
        assert all(re.fullmatch(r"[A-Za-z0-9_-]+\.pdf", n) for n in z.namelist() if n.endswith(".pdf"))


@pytest.mark.parametrize("raw,ma", [
    (b"<HDon>", "HD_XML_KHONG_DOC_DUOC"),
    (b"<!DOCTYPE HDon><HDon/>", "HD_XML_NGOAI_PROFILE"),
    (b"<khac-DEMO/>", "HD_XML_NGOAI_PROFILE"),
    (b"\xff", "HD_XML_NGOAI_PROFILE"),
])
def test_loi_xml_co_ma_an_toan(raw, ma):
    with pytest.raises(LoiNghiepVu) as ex:
        dung.dung_mot_xml(raw)
    assert ex.value.ma == ma
    assert raw.decode("utf-8", "replace") not in ex.value.thong_diep


def test_ky_tu_ngoai_phong_bao_loi_khong_thay_bang_o_vuong(xml_demo):
    raw = xml_demo.replace(b"</THHDVu>", "\U0001f600</THHDVu>".encode())
    with pytest.raises(LoiNghiepVu) as ex:
        dung.dung_mot_xml(raw)
    assert ex.value.ma == "HD_PDF_KY_TU_CHUA_HO_TRO"


def test_bo_doc_cu_khong_doi_va_khong_doc_xml_lan_hai(xml_demo, monkeypatch):
    import e_hoa_don.hoa_don_xml as doc
    raw = them_truong(xml_demo)
    old = doc_hoa_don_xml(raw)
    parser, calls = doc.ET.XMLParser, []

    def dem(*args, **kwargs):
        calls.append(1)
        return parser(*args, **kwargs)

    monkeypatch.setattr(doc.ET, "XMLParser", dem)
    result, view = doc_ban_xem_xml(raw)
    assert result == old and len(calls) == 1
    assert view["NBan/Ten"].duy_nhat.lexeme == "Công ty DEMO Ánh Dương"


def test_cmap_4_delta_va_range_offset():
    header = struct.pack(">HHHHI", 0, 1, 3, 1, 12)
    for use_range in (False, True):
        sub = (struct.pack(">7H", 4, 36 if use_range else 32, 0, 4, 4, 1, 0)
               + struct.pack(">3H", 0x42, 0xFFFF, 0)
               + struct.pack(">2H", 0x41, 0xFFFF)
               + struct.pack(">2H", 1 if use_range else (-62 & 0xFFFF), 1)
               + struct.pack(">2H", 4 if use_range else 0, 0)
               + (struct.pack(">2H", 3, 0) if use_range else b""))
        assert pdf.doc_cmap(header + sub) == ({0x41: 4} if use_range else {0x41: 3, 0x42: 4})


def test_cmap_12_va_tounicode_utf16():
    sub = struct.pack(">HHIII", 12, 0, 40, 0, 2) + struct.pack(">6I", 0x41, 0x42, 8, 0x1F600, 0x1F600, 99)
    assert pdf.doc_cmap(struct.pack(">HHHHI", 0, 1, 3, 10, 12) + sub) == {65: 8, 66: 9, 0x1F600: 99}
    font = pdf.PhongTrueType((GOI / "e_hoa_don/phong/NotoSans-Regular.ttf").read_bytes(), "NotoSans-Regular")
    font.cmap[0x1F600] = font.cmap[65]  # chỉ oracle encoding, không tạo tài liệu giả dùng thực tế
    writer = pdf._TepPDF()
    pdf._nhung_phong(writer, font, "\U0001f600")
    raw_streams = [zlib.decompress(obj.split(b"\nstream\n")[1][:-10])
                   for obj in writer.objects if b"\nstream\n" in obj]
    assert any(b"<0001> <D83DDE00>" in s for s in raw_streams)


def test_phong_nhung_nguyen_ven_hmtx_va_giay_phep(xml_demo):
    _, data = dung.dung_mot_xml(xml_demo)
    objects, streams = bo_pdf(data)
    for name, digest in (("Regular", "b85c38ecea8a7cfb39c24e395a4007474fa5a4fc864f6ee33309eb4948d232d5"),
                         ("Bold", "c976e4b1b99edc88775377fcc21692ca4bfa46b6d6ca6522bfda505b28ff9d6a")):
        raw = (GOI / f"e_hoa_don/phong/NotoSans-{name}.ttf").read_bytes()
        assert hashlib.sha256(raw).hexdigest() == digest
        assert raw in streams.values()
    assert sum(p.stat().st_size for p in (GOI / "e_hoa_don/phong").glob("*.ttf")) < 2 * 1024**2
    assert "SIL OPEN FONT LICENSE Version 1.1" in (GOI / "e_hoa_don/phong/OFL.txt").read_text()
    assert sum(b"/Subtype /CIDFontType2" in obj for obj in objects.values()) == 2
    font = pdf.cac_phong()[0]
    assert font.rong("WWW", 10) > font.rong("iii", 10)  # hmtx khác độ rộng, không monospace giả
    assert font.rong("Ánh Dương", 10) > 0


@pytest.mark.parametrize("kind", ["trang", "o", "byte", "zip_byte", "tong_pdf"])
def test_vuot_tran_tu_choi_khong_cat_ngam(xml_demo, monkeypatch, kind):
    raw, call = xml_demo, dung.dung_mot_xml
    if kind == "trang":
        monkeypatch.setattr(pdf, "SO_TRANG_TOI_DA", 1)
        raw = nhieu_dong(raw, 50)
    elif kind == "o":
        monkeypatch.setattr(pdf, "KY_TU_O_TOI_DA", 4)
    elif kind == "byte":
        monkeypatch.setattr(pdf, "PDF_TOI_DA_BYTE", 100)
    else:
        raw, call = goi_zip([("DEMO.xml", raw)]), dung.dung_goi_zip
        monkeypatch.setattr(dung, "PDF_TOI_DA_BYTE" if kind == "zip_byte" else "TONG_PDF_TOI_DA_BYTE", 100)
    with pytest.raises(LoiNghiepVu) as ex:
        call(raw)
    assert ex.value.ma == "HD_PDF_VUOT_GIOI_HAN"


@pytest.mark.parametrize("zip_input", [False, True])
def test_1001_dong_tu_choi(xml_demo, zip_input):
    raw = nhieu_dong(xml_demo, 1001)
    with pytest.raises(LoiNghiepVu) as ex:
        dung.dung_goi_zip(goi_zip([("DEMO.xml", raw)])) if zip_input else dung.dung_mot_xml(raw)
    assert ex.value.ma == ("HD_ZIP_VUOT_GIOI_HAN" if zip_input else "HD_QUA_NHIEU_DONG_HANG")


@pytest.mark.parametrize("zip_input", [False, True])
def test_huy_xuyen_suot_khong_upload(xml_demo, zip_input):
    class HuyDEMO(Exception):
        pass
    n, uploads = 0, []
    raw = goi_zip([("DEMO.xml", xml_demo)]) if zip_input else xml_demo

    def kiem():
        nonlocal n
        n += 1
        if n == 12:
            raise HuyDEMO()

    viec = SimpleNamespace(dau_vao={"tep": {"tep_id": "DEMO", "mime": "application/zip" if zip_input else "application/xml"}},
                           kiem_huy=kiem, tien_do=lambda *a: None, mo_tep=lambda _: io.BytesIO(raw),
                           tai_tep_ra=lambda *a: uploads.append(a))
    with pytest.raises(HuyDEMO):
        dung.dung_ban_xem(viec)
    assert not uploads


def test_upload_loi_khong_bao_xong_va_luong_khoi_ngan(xml_demo):
    class LuongNgan(io.BytesIO):
        def read(self, n):
            return super().read(min(n, 7))

    class LoiUploadDEMO(Exception):
        pass

    def upload(ten, data, mime):
        assert ten == "1C26TAA-0000123.pdf" and mime == "application/pdf"
        assert "0000123" in pages_pdf(data)[0]
        raise LoiUploadDEMO()

    viec = SimpleNamespace(dau_vao={"tep": {"tep_id": "DEMO", "mime": "application/xml"}},
                           kiem_huy=lambda: None, tien_do=lambda *a: None, mo_tep=lambda _: LuongNgan(xml_demo),
                           tai_tep_ra=upload)
    with pytest.raises(LoiUploadDEMO):
        dung.dung_ban_xem(viec)


def test_manifest_va_demo():
    cap = next(c for c in app.phieu["nang_luc"] if c["ma"] == NL)
    assert app.phieu["phien_ban"] == "1.2.0"
    assert cap["nhan"] == ["tep"] and cap["tra"] == "tep" and cap["tham_so"] == []
    assert cap["gioi_han"] == dict(tep_toi_da_mib=20, mime=[*dung.MIME_XML, *dung.MIME_ZIP], thoi_han_giay=600)
    assert cap["huy_duoc"]
    assert [c["dau_vao"]["tep_demo"] for c in app.phieu["chay_thu_demo"] if c["nang_luc"] == NL] == [
        "demo/hoa-don-DEMO.xml", "demo/hoa-don-le-DEMO.xml"]


@pytest.mark.parametrize("number", ["CON", "../../DEMO", "Ánh Dương DEMO", "0" * 180])
def test_ten_pdf_tu_dinh_danh_la_van_an_toan(xml_demo, number):
    raw = (xml_demo.replace(b"<KHMSHDon>1</KHMSHDon>", b"")
           .replace(b"<KHHDon>C26TAA</KHHDon>", b"")
           .replace(b"<SHDon>0000123</SHDon>", f"<SHDon>{number}</SHDon>".encode()))
    ten, data = dung.dung_mot_xml(raw)
    assert re.fullmatch(r"[A-Za-z0-9_-]+\.pdf", ten) and len(ten) <= 154
    assert ten[:-4].upper() not in {"CON", "PRN", "AUX", "NUL"}
    assert number in "".join(pages_pdf(data)).replace("\n", "")


def test_zip_crc_hong_khong_cap_bam_pdf_tot_van_du(xml_demo):
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", compression=zipfile.ZIP_STORED) as z:
        z.writestr("CRC-hong-DEMO.xml", xml_demo)
        z.writestr("tot-DEMO.xml", xml_demo)
    raw = buffer.getvalue().replace(xml_demo, b"x" + xml_demo[1:], 1)
    with zipfile.ZipFile(io.BytesIO(dung.dung_goi_zip(raw))) as z:
        entries = json.loads(z.read("danh-sach.json"))["danh_sach_tep"]
        assert entries[0]["ma_loi"] == "HD_ZIP_ENTRY_KHONG_DOC_DUOC"
        assert entries[0]["bam_xml"] is None and entries[0]["ten_pdf"] is None
        assert entries[1]["trang_thai"] == "dung_duoc"
        assert z.namelist() == ["1C26TAA-0000123.pdf", "danh-sach.json"]


@pytest.mark.parametrize("zip_input", [False, True])
def test_tran_nguon_thuc_xml_16_zip_20_mib(zip_input):
    tran = dung.ZIP_TOI_DA_BYTE if zip_input else dung.MAX_XML_BYTES
    raw = b" " * (tran + 1)
    uploads = []
    viec = SimpleNamespace(
        dau_vao={"tep": {"tep_id": "DEMO", "mime": "application/zip" if zip_input else "application/xml"}},
        kiem_huy=lambda: None, tien_do=lambda *a: None, mo_tep=lambda _: io.BytesIO(raw),
        tai_tep_ra=lambda *a: uploads.append(a),
    )
    with pytest.raises(LoiNghiepVu) as ex:
        dung.dung_ban_xem(viec)
    assert ex.value.ma == ("HD_ZIP_VUOT_GIOI_HAN" if zip_input else "HD_XML_QUA_LON")
    assert not uploads


@pytest.mark.parametrize("moc", ["truoc_upload", "sau_upload"])
def test_huy_sdk_sat_upload_khong_tra_thanh_cong(xml_demo, moc):
    from kho_tri_thuc_sdk.engine import ViecDaHuy
    huy, uploads = False, []

    def kiem():
        if huy:
            raise ViecDaHuy()

    def tien_do(phan_tram, cau):
        nonlocal huy
        if phan_tram == 80 and moc == "truoc_upload":
            huy = True

    def upload(ten, data, mime):
        nonlocal huy
        uploads.append(data)
        huy = True
        return dict(tep_id="PDF-DEMO", ten=ten, mime=mime, kich_thuoc=len(data))

    viec = SimpleNamespace(dau_vao={"tep": {"tep_id": "DEMO", "mime": "application/xml"}},
                           kiem_huy=kiem, tien_do=tien_do, mo_tep=lambda _: io.BytesIO(xml_demo),
                           tai_tep_ra=upload)
    with pytest.raises(ViecDaHuy):
        dung.dung_ban_xem(viec)
    assert len(uploads) == (0 if moc == "truoc_upload" else 1)
