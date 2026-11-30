"""Năng lực DL-4: XML → PDF, ZIP → ZIP bản xem + kiểm kê, RAM thuần."""

from __future__ import annotations

import hashlib
import io
import json
import re
import warnings
import zipfile

from kho_tri_thuc_sdk.engine import LoiDuongTruyen, LoiNghiepVu
from kho_tri_thuc_sdk.primitives import DataError

from .doc import _kiem_tran_dong_hang
from .hoa_don_xml import MAX_XML_BYTES, doc_ban_xem_xml, doc_goi_hoa_don_zip
from .pdf_toi_thieu import PDF_TOI_DA_BYTE, tao_pdf, vuot_tran
from .zip import (
    CAU_KHONG_DOC, CAU_VUOT_TRAN, ZIP_TOI_DA_BYTE,
    _BO_QUA, _canh_bao_zip_hong, _kiem_xml,
)

MIME_XML = ("application/xml", "text/xml")
MIME_ZIP = ("application/zip", "application/x-zip-compressed")
TONG_PDF_TOI_DA_BYTE = 128 * 1024 * 1024


def dung_mot_xml(raw, *, kiem_huy=lambda: None):
    """Dùng gate và parser hiện có, giữ lỗi nguồn tiếng Việt cố định như doc_xml."""
    if len(raw) > MAX_XML_BYTES:
        raise LoiNghiepVu("HD_XML_QUA_LON", "Tệp XML vượt giới hạn 16 MiB. Anh hãy gửi tệp nhỏ hơn.")
    try:
        raw.decode("utf-8")
    except UnicodeDecodeError:
        raise LoiNghiepVu("HD_XML_NGOAI_PROFILE",
                         "Tệp XML chưa thuộc phạm vi bộ đọc đang hỗ trợ.") from None
    kiem_huy()
    _kiem_tran_dong_hang(raw)
    result, bo_sung = doc_ban_xem_xml(raw)
    if result.shape == "XML_MALFORMED":
        raise LoiNghiepVu("HD_XML_KHONG_DOC_DUOC", "Không đọc được cấu trúc tệp XML hóa đơn.")
    if result.shape != "SUPPORTED_SUBSET":
        raise LoiNghiepVu("HD_XML_NGOAI_PROFILE", "Tệp XML chưa thuộc phạm vi bộ đọc đang hỗ trợ.")
    kiem_huy()
    hd = {f.name: f for f in result.header_fields}

    def chu(tag):
        value = hd[tag].duy_nhat
        return value.lexeme if value is not None and value.state == "TEXT" else ""

    goc = chu("KHMSHDon") + chu("KHHDon") + "-" + chu("SHDon")
    goc = re.sub(r"[^A-Za-z0-9_-]+", "_", goc).strip("_-") or "hoa-don"
    if re.fullmatch(r"CON|PRN|AUX|NUL|COM[1-9]|LPT[1-9]", goc, re.I):
        goc = "hoa-don-" + goc
    # Chỉ tên tệp rút gọn; nội dung nguồn trong PDF vẫn nguyên vẹn.
    if len(goc) > 150:
        goc = goc[:120] + "-" + hashlib.sha256(goc.encode("ascii")).hexdigest()[:24]
    return goc + ".pdf", tao_pdf(result, bo_sung, kiem_huy=kiem_huy)


class _BoDem(io.BytesIO):
    def write(self, data):
        if max(len(self.getbuffer()), self.tell() + len(data)) > PDF_TOI_DA_BYTE:
            vuot_tran()
        return super().write(data)


def _ghi_zip(goi, ten, data):
    # ZIP không đọc đồng hồ hoặc phụ thuộc hệ điều hành tạo gói.
    info = zipfile.ZipInfo(ten, (1980, 1, 1, 0, 0, 0))
    info.create_system = 3
    info.external_attr = 0o100644 << 16
    info.compress_type = zipfile.ZIP_DEFLATED
    goi.writestr(info, data, compresslevel=9)


def dung_goi_zip(raw, *, kiem_huy=lambda: None):
    if len(raw) > ZIP_TOI_DA_BYTE:
        raise LoiNghiepVu("HD_ZIP_VUOT_GIOI_HAN", CAU_VUOT_TRAN)
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("always", UserWarning)
            warnings.showwarning = _canh_bao_zip_hong
            goi = doc_goi_hoa_don_zip(raw, contexts=(), kiem_xml=_kiem_xml, kiem_huy=kiem_huy)
    except DataError as loi:
        if loi.code != "ZIP_LIMIT":
            raise
        raise LoiNghiepVu("HD_ZIP_VUOT_GIOI_HAN", CAU_VUOT_TRAN) from None
    if any(i.code == "ZIP_MALFORMED" for i in goi.issues):
        raise LoiNghiepVu("HD_ZIP_KHONG_DOC_DUOC", CAU_KHONG_DOC)
    buffer, danh_sach, da_dung, tong = _BoDem(), [], set(), 0
    with zipfile.ZipFile(buffer, "w") as dich:
        for entry in goi.entries:
            kiem_huy()
            codes = {i.code for i in entry.issues}
            # Kể cả thư mục và entry chưa hỗ trợ đều có dòng kiểm kê.
            record = {
                "thu_tu": entry.entry_ordinal, "tep_nguon": entry.entry_name,
                "bam_xml": None if entry.raw_sha256 is None else f"sha256:{entry.raw_sha256}",
                "ten_pdf": None, "trang_thai": "loi_doc", "ma_loi": None,
            }
            if entry.state == "READ_ERROR":
                record["ma_loi"] = "HD_ZIP_ENTRY_KHONG_DOC_DUOC"
            elif entry.result is None:
                record["ma_loi"] = next((_BO_QUA[c] for c in _BO_QUA if c in codes),
                                        "HD_ZIP_THU_MUC" if "ZIP_ENTRY_DIRECTORY" in codes else "HD_ZIP_KHONG_HO_TRO")
            else:
                try:
                    ten, pdf = dung_mot_xml(entry.result.raw_xml, kiem_huy=kiem_huy)
                except LoiNghiepVu as loi:
                    # Vượt trần là lỗi cả việc, không âm thầm trả tập con.
                    if loi.ma in {"HD_PDF_VUOT_GIOI_HAN", "HD_XML_QUA_LON", "HD_QUA_NHIEU_DONG_HANG",
                                  "HD_PDF_PHONG_KHONG_DOC_DUOC"}:
                        raise
                    record["ma_loi"] = loi.ma
                else:
                    goc, so = ten[:-4], 2
                    while ten.casefold() in da_dung:
                        ten, so = f"{goc}-{so}.pdf", so + 1
                    da_dung.add(ten.casefold())
                    tong += len(pdf)
                    if tong > TONG_PDF_TOI_DA_BYTE:
                        vuot_tran()
                    kiem_huy()
                    _ghi_zip(dich, ten, pdf)
                    record.update(ten_pdf=ten, trang_thai="dung_duoc")
            danh_sach.append(record)
        kiem_huy()
        _ghi_zip(dich, "danh-sach.json", json.dumps({
            "phien_ban": 1, "bam_zip": f"sha256:{hashlib.sha256(raw).hexdigest()}",
            "danh_sach_tep": danh_sach,
        }, ensure_ascii=False, allow_nan=False, separators=(",", ":")).encode("utf-8"))
    kiem_huy()
    return buffer.getvalue()


def dung_ban_xem(viec):
    tep = viec.dau_vao["tep"]
    la_zip = tep.get("mime") in MIME_ZIP
    if not la_zip and tep.get("mime") not in MIME_XML:
        raise LoiNghiepVu("HD_PDF_DINH_DANG", "Anh hãy gửi XML hóa đơn hoặc gói ZIP chứa XML.")
    tran = ZIP_TOI_DA_BYTE if la_zip else MAX_XML_BYTES
    viec.kiem_huy()
    viec.tien_do(10, "Đang đọc nguồn để dựng bản xem PDF.")
    try:
        with viec.mo_tep(tep["tep_id"]) as luong:
            raw = bytearray()
            while len(raw) <= tran:
                viec.kiem_huy()
                data = luong.read(min(64 * 1024, tran + 1 - len(raw)))
                if not data:
                    break
                raw.extend(data)
    except (LoiDuongTruyen, LoiNghiepVu) as loi:
        if not (isinstance(loi, LoiDuongTruyen) and loi.ma == "VUOT_GIOI_HAN_KICH_THUOC"
                or isinstance(loi, LoiNghiepVu) and loi.ma == "VUOT_GIOI_HAN"):
            raise
        raise LoiNghiepVu("HD_ZIP_VUOT_GIOI_HAN" if la_zip else "HD_XML_QUA_LON",
                         CAU_VUOT_TRAN if la_zip else "Tệp XML vượt giới hạn 16 MiB. Anh hãy gửi tệp nhỏ hơn.") from None
    if len(raw) > tran:
        raise LoiNghiepVu("HD_ZIP_VUOT_GIOI_HAN" if la_zip else "HD_XML_QUA_LON",
                         CAU_VUOT_TRAN if la_zip else "Tệp XML vượt giới hạn 16 MiB. Anh hãy gửi tệp nhỏ hơn.")
    viec.kiem_huy()
    if la_zip:
        ten, data, mime = "ban-xem-hoa-don.zip", dung_goi_zip(bytes(raw), kiem_huy=viec.kiem_huy), "application/zip"
    else:
        ten, data = dung_mot_xml(bytes(raw), kiem_huy=viec.kiem_huy)
        mime = "application/pdf"
    viec.tien_do(80, "Đang lưu bản dựng từ XML; không có giá trị pháp lý.")
    viec.kiem_huy()
    ket_qua = viec.tai_tep_ra(ten, data, mime)
    viec.kiem_huy()
    viec.tien_do(100, "Đã dựng bản xem; Anh hãy kiểm tra nội dung nguồn.")
    viec.kiem_huy()
    return {"loai": "tep", "tep": ket_qua}
