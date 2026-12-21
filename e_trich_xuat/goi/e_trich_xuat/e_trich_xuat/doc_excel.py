"""TX-19. Đọc trong RAM, chỉ nhận bảng do bước xuất tạo."""
from io import BytesIO
import json
from pathlib import Path
import posixpath
import re
from xml.etree import ElementTree as ET
from zipfile import ZipFile, ZIP_DEFLATED, ZIP_STORED

from jsonschema import Draft202012Validator
from kho_tri_thuc_sdk.engine import LoiNghiepVu, ViecDaHuy

from .hau_kiem import THIEU_DAN_CHUNG, kiem_tep, loi, tom_tat
from .tham_so import bam_bytes, doc_bo, doc_json
from .xuat import MIME_EXCEL, cac_sheet, xuat_bang

TEP = 20 * 1024**2
GIAI_NEN = 50 * 1024**2
X = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
RID = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"
MAU = cac_sheet({"bang": []})
KIEM = Draft202012Validator(json.loads(
    (Path(__file__).resolve().parents[1] / "contract/bang_trich_xuat.schema.json").read_bytes()))


def can(dat, ma="EXCEL_KHONG_HOP_LE", cau="Tệp Excel không đúng cấu trúc kết quả trích."):
    if not dat:
        raise LoiNghiepVu(ma, cau) from None


class Cay(ET.TreeBuilder):
    """Chặn ngay khi gặp khai báo, trước khi XML xử lý nội dung DTD."""
    def __init__(self, ngan_sach):
        super().__init__()
        self.ngan_sach = ngan_sach
        self.so_dong = 0

    def doctype(self, name, pubid, system):
        can(False, "EXCEL_XML_KHONG_AN_TOAN", "Tệp Excel có khai báo XML không được phép.")

    def start(self, tag, attrs):
        self.ngan_sach[0] -= 1
        if tag == X + "row":
            self.so_dong += 1
        if self.ngan_sach[0] < 0 or self.so_dong > 2001:
            loi("VUOT_GIOI_HAN")
        can(tag != X + "f", "EXCEL_CO_CONG_THUC", "Hãy thay công thức bằng giá trị trước khi nạp.")
        return super().start(tag, attrs)


def chu(o):
    t = "".join(n.text or "" for n in o if n.tag == X + "t")
    if not t:
        t = "".join(n.text or "" for n in o.findall(f"{X}r/{X}t"))
    return re.sub(r"_x([0-9a-fA-F]{4})_", lambda m: chr(int(m[1], 16)), t)


def doc_dong(cay, cot, chung):
    ds = []
    tong = 0
    for hang in cay.find(X + "sheetData"):
        dong = [""] * len(cot)
        da_doc = set()
        for o in hang:
            ref = re.fullmatch(r"([A-Z])([1-9][0-9]*)", o.get("r", ""))
            can(ref and ref[2] == hang.get("r"))
            i = ord(ref[1]) - 65
            can(i < len(cot) and i not in da_doc)
            da_doc.add(i)
            k = o.get("t", "n")
            v = o.findtext(X + "v", "")
            # Khi lưu lại, phần mềm bảng tính có thể chỉ giữ kiểu và định dạng ô.
            noi_dung = o.find(X + "is")
            if not v and noi_dung is None and k in ("inlineStr", "s", "b", "n", "str"):
                continue
            if k == "inlineStr":
                can(noi_dung is not None)
                v = chu(noi_dung)
            elif k == "s":
                can(v.isdecimal())
                v = chung[int(v)]
            elif k == "b":
                can(v in ("0", "1"))
                v = "true" if v == "1" else "false"
            else:
                can(k in ("n", "str"))
            tong += len(v)
            if tong > GIAI_NEN:
                loi("VUOT_GIOI_HAN")
            dong[i] = v
        ds.append(dong)
    while ds and not any(ds[-1]):
        ds.pop()
    can(ds and ds[0] == cot, "EXCEL_SAI_TIEU_DE", "Hãy giữ nguyên hàng tiêu đề của bảng xuất.")
    return ds[1:]


def doc_goi(raw, kiem_huy):
    with ZipFile(BytesIO(raw)) as z:
        if sum(i.file_size for i in z.infolist()) > GIAI_NEN:
            loi("VUOT_GIOI_HAN")
        can(len(z.namelist()) == len(set(z.namelist())))
        # Giới hạn cả số nút nhỏ trong RAM, kể cả ở trang không lấy dữ liệu.
        ngan_sach = [500_000]
        cay = {}
        for i in z.infolist():
            kiem_huy()
            can(i.compress_type in (ZIP_STORED, ZIP_DEFLATED))
            if not i.filename.lower().endswith((".xml", ".rels")):
                continue
            du_lieu = z.read(i)
            can(len(du_lieu) == i.file_size)
            cay[i.filename] = ET.fromstring(du_lieu, parser=ET.XMLParser(target=Cay(ngan_sach)))
    chung = [chu(o) for o in cay.get("xl/sharedStrings.xml", []) if o.tag == X + "si"]
    lien_ket = {}
    for r in cay["xl/_rels/workbook.xml.rels"]:
        if r.get("Type", "").endswith("/worksheet"):
            can(r.get("TargetMode", "Internal") == "Internal")
            dich = posixpath.normpath(posixpath.join("xl", r.attrib["Target"])).removeprefix("/")
            can(dich.startswith("xl/worksheets/") and r.get("Id") not in lien_ket)
            lien_ket[r.attrib["Id"]] = dich
    bang = {}
    for s in cay["xl/workbook.xml"].find(X + "sheets"):
        ten = s.attrib["name"]
        can(ten not in bang)
        bang[ten] = cay[lien_ket[s.attrib[RID]]]
    can({"Kết quả", "Dẫn chứng", "Nguồn"} <= bang.keys(),
        "EXCEL_SAI_SHEET", "Tệp cần có đủ các trang Kết quả, Dẫn chứng và Nguồn.")
    return {ten: doc_dong(bang[ten], MAU[ten]["rows"][0], chung)
            for ten in ("Kết quả", "Dẫn chứng", "Nguồn")}


def doc_nguon(ds, bo, danh_muc, bam):
    # Chỉ khôi phục các trường của mẫu xuất. Không lấy đường dẫn hoặc tệp từ metadata.
    la = {}
    for khoa, kieu, v in ds:
        can(khoa not in la)
        la[khoa] = v if kieu == "string" else doc_json(v)

    def nhom(tien_to, khoa):
        return {k: la[tien_to + k] for k in khoa.split()}

    def mang(k):
        if k in la:
            can(la[k] == [])
            return []
        n = sum(x.startswith(k + "[") for x in la)
        can(n > 0)
        return [la[f"{k}[{i}]"] for i in range(n)]

    b = nhom("", "phien_ban don_vi_offset module loai_hop_dong phien_ban_bo bam_bo_tham_so "
                 "ma_bam_noi_dung bam_tep_goc ma_prompt phien_ban_prompt phien_ban_engine")
    can(all(b[k] == bo[k] for k in ("module", "loai_hop_dong", "phien_ban_bo"))
        and b["bam_bo_tham_so"] == bam and b["ma_bam_noi_dung"] == danh_muc.ma_bam_noi_dung
        and b["bam_tep_goc"] == bo.get("bam_tep_goc"),
        "EXCEL_SAI_BO", "Tệp không khớp với bộ tham số của bước.")
    b["ma_truong_can_trich"] = mang("ma_truong_can_trich")
    b["canh_bao"] = mang("canh_bao")
    b["nguon"] = nhom("nguon.", "nguon_doc bam_dau_vao bam_van_ban bam_ho_so_hau_kiem "
                                "phien_ban_engine_doc phien_ban_engine_chuan_bi")
    b["nguon"]["ho_so_hau_kiem"] = nhom("nguon.ho_so_hau_kiem.", "tep_id ten mime kich_thuoc")
    b["nguon"]["nguon"] = "nap_excel"
    b["ai"] = nhom("ai.", "nha_cung_cap model phien_ban_engine bam_dau_vao trang_thai")
    b["ai"]["kiem_trich_dan"] = {"dat": la["ai.kiem_trich_dan.dat"], "loi": mang("ai.kiem_trich_dan.loi")}
    return b


def tuy_chon(v):
    return None if v in ("", "null") else v


def kiem_tien(v, dv):
    # E1 giữ nguyên văn. Kiểm mã đi kèm số hoặc đứng riêng ở cột đơn vị,
    # tránh hiểu tên đơn vị, ký hiệu hợp đồng trong câu văn là tiền.
    def vnd(dat):
        can(dat, "EXCEL_SAI_TIEN_TE", "Chỉ nhận số tiền bằng VND.")

    if v.lstrip().startswith("{") and '"tien_te"' in v:
        vnd(doc_json(v)["tien_te"] == "VND")
    for text in (v, dv):
        vnd(not re.search(r"[$€£¥₹₩]", text))
        vnd(text.strip().upper() not in NGOAI_TE)
        for m in re.finditer(r"(?i)\d\s*([a-z]{3})(?![^\W\d_])|(?<![^\W\d_])([a-z]{3})\s*\d", text):
            vnd((m[1] or m[2]).upper() not in NGOAI_TE)


NGOAI_TE = frozenset("""
AED AFN ALL AMD ANG AOA ARS AUD AWG AZN BAM BBD BDT BGN BHD BIF BMD BND BOB BRL BSD BTN BWP BYN BZD
CAD CDF CHF CLP CNY COP CRC CUP CVE CZK DJF DKK DOP DZD EGP ERN ETB EUR FJD FKP GBP GEL GHS GIP GMD
GNF GTQ GYD HKD HNL HRK HTG HUF IDR ILS INR IQD IRR ISK JMD JOD JPY KES KGS KHR KMF KPW KRW KWD
KYD KZT LAK LBP LKR LRD LSL LYD MAD MDL MGA MKD MMK MNT MOP MRU MUR MVR MWK MXN MYR MZN NAD NGN
NIO NOK NPR NZD OMR PAB PEN PGK PHP PKR PLN PYG QAR RON RSD RUB RWF SAR SBD SCR SDG SEK SGD SHP SLE
SLL SOS SRD SSP STN SYP SZL THB TJS TMT TND TOP TRY TTD TWD TZS UAH UGX USD UYU UZS VES VUV WST XAF
XCD XOF XPF YER ZAR ZMW ZWG RMB
""".split())


def doc_bang(ds, bo, danh_muc, bam):
    b = doc_nguon(ds["Nguồn"], bo, danh_muc, bam)
    cac_ma = {p["ma"]: p for p in danh_muc.tham_so}
    bang = {}
    for ma, ten, kieu, v, goc, dv, note, soat, ly, logic, dau, chuyen in ds["Kết quả"]:
        can(ma in cac_ma, "EXCEL_MA_LA", "Có mã ngoài bộ tham số đang dùng.")
        can(ma not in bang, "EXCEL_TRUNG_MA", "Mỗi mã chỉ được xuất hiện một lần.")
        # E1 chưa khai kiểu riêng. Hậu kiểm hiện xuất nguyên văn cho mọi mã.
        can(ten == cac_ma[ma]["ten"] and kieu == "van_ban" and chuyen == "false",
            "EXCEL_SAI_THAM_SO", "Tên hoặc kiểu không khớp với bộ tham số.")
        can(soat in ("true", "false"), "EXCEL_SAI_CAN_SOAT", "Cột Cần soát chỉ nhận true hoặc false.")
        kiem_tien(v, dv)
        can_soat = soat == "true" or tuy_chon(v) is None
        ly_do = ly.split("\n") if ly and can_soat else []
        if can_soat and not ly_do:
            ly_do.append("Người soát đánh dấu trong tệp nạp." if tuy_chon(v) else "Chưa có giá trị.")
        bang[ma] = dict(ma=ma, ten=ten, kieu=kieu, gia_tri=tuy_chon(v), nguyen_van=tuy_chon(goc),
                        don_vi_nguyen_van=tuy_chon(dv), ghi_chu=tuy_chon(note), can_soat=can_soat,
                        ly_do=ly_do, kiem_tra_logic=logic.split("\n") if logic and can_soat else [],
                        dau_kiem_tam_e6=dau, kieu_da_chuyen=False, phan_hoi_ai=None, dan_chung=[])
    can(list(bang) == b["ma_truong_can_trich"], "EXCEL_SAI_BO", "Danh sách mã khác bảng gốc.")
    for ma, cau, dau, cuoi, loai, nhan, trang, hop in ds["Dẫn chứng"]:
        can(ma in bang, "EXCEL_SAI_DAN_CHUNG", "Dẫn chứng phải trỏ đến mã trong bảng kết quả.")
        bang[ma]["dan_chung"].append(dict(cau=cau, bat_dau=doc_json(dau), ket_thuc=doc_json(cuoi),
            vi_tri=dict(loai=loai, nhan=nhan, so_trang=doc_json(trang or "null"), hop=doc_json(hop or "null"))))
    for r in bang.values():
        if r["gia_tri"] is not None and not r["dan_chung"]:
            r["can_soat"] = True
            if THIEU_DAN_CHUNG not in r["ly_do"]:
                r["ly_do"].append(THIEU_DAN_CHUNG)
    b["bang"] = list(bang.values())
    b["tom_tat"] = tom_tat(b["bang"])
    pb = {"loai": "bang_trich_xuat", "bang_trich_xuat": b}
    for err in KIEM.iter_errors(pb):
        # Ngoại lệ TX-19 chỉ cho danh sách dẫn chứng trống đã gắn cờ ở trên.
        can(err.validator == "minItems" and err.path[-1] == "dan_chung")
    return pb


def doc_excel(viec):
    viec.kiem_huy()
    ts = dict(viec.tham_so)
    chuoi = ts.get("bo_tham_so_json")
    if isinstance(chuoi, str) and ts.get("bam_bo_tham_so", "") == "":
        try:
            ts["bam_bo_tham_so"] = bam_bytes(chuoi.encode())
        except UnicodeError:
            can(False, "BO_THAM_SO_KHONG_HOP_LE", "Bộ tham số không đúng cấu trúc.")
    bo = doc_bo(ts)
    tep = viec.dau_vao.get("tep")
    can(viec.dau_vao.get("loai") == "tep" and kiem_tep(tep, mime=MIME_EXCEL)
        and tep["ten"].lower().endswith(".xlsx"), "TEP_KHONG_HO_TRO", "Chỉ nhận tệp Excel .xlsx.")
    if tep["kich_thuoc"] > TEP:
        loi("VUOT_GIOI_HAN")
    with viec.mo_tep(tep["tep_id"]) as f:
        raw = f.read(TEP + 1)
    if len(raw) > TEP:
        loi("VUOT_GIOI_HAN")
    can(len(raw) == tep["kich_thuoc"])
    try:
        pb = doc_bang(doc_goi(raw, viec.kiem_huy), *bo)
    except (LoiNghiepVu, ViecDaHuy):
        raise
    except Exception:
        can(False)
    viec.kiem_huy()
    return xuat_bang(viec, pb, nap_excel=True)
