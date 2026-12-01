"""PDF 1.7 trong RAM: TrueType/Identity-H/ToUnicode, không đồng hồ hay thư viện ngoài."""

from __future__ import annotations

from datetime import date, datetime
from functools import lru_cache
from pathlib import Path
import re
import struct
import zlib

from kho_tri_thuc_sdk.engine import LoiNghiepVu

PDF_TOI_DA_BYTE = 32 * 1024 * 1024
SO_TRANG_TOI_DA = 500
KY_TU_O_TOI_DA = 16000
DAI_DAU = "BẢN DỰNG TỪ XML — KHÔNG CÓ GIÁ TRỊ PHÁP LÝ"
RONG, CAO = 595.276, 841.89
LE, DAY = 32, 779
RONG_BANG = RONG - 2 * LE


def vuot_tran():
    raise LoiNghiepVu("HD_PDF_VUOT_GIOI_HAN",
                     "Bản xem PDF vượt giới hạn xử lý. Anh hãy chia nhỏ dữ liệu đầu vào.")


def _so(value):
    return f"{value:.4f}".rstrip("0").rstrip(".") or "0"


def _so_viet(chu):
    """Bỏ số 0 đầu khi trình bày; giữ dấu âm và mọi chữ số thập phân nguồn."""
    if not re.fullmatch(r"-?[0-9]+(?:\.[0-9]+)?", chu):
        return chu
    dau = "-" if chu.startswith("-") else ""
    nguyen, cham, le = chu[len(dau):].partition(".")
    nguyen = nguyen.lstrip("0") or "0"
    nhom = [nguyen[max(0, i - 3):i] for i in range(len(nguyen), 0, -3)]
    return dau + ".".join(reversed(nhom)) + ("," + le if cham else "")


def _ngay_viet(chu):
    """Ngày ISO có thể kèm giờ; chuỗi sai giữ nguyên, không phụ thuộc locale."""
    if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}(?:[Tt ].+)?", chu):
        return chu
    try:
        ngay = date.fromisoformat(chu) if len(chu) == 10 else datetime.fromisoformat(chu)
    except ValueError:
        return chu
    return f"{ngay.day:02d}/{ngay.month:02d}/{ngay.year:04d}"


def doc_cmap(data):
    """Chọn Unicode cmap 12 ưu tiên hơn 4; idRangeOffset tính từ chính ô offset."""
    u16 = lambda at: struct.unpack_from(">H", data, at)[0]
    u32 = lambda at: struct.unpack_from(">I", data, at)[0]
    chon = []
    for i in range(u16(2)):
        platform, encoding, offset = struct.unpack_from(">HHI", data, 4 + i * 8)
        if platform == 0 or platform == 3 and encoding in (1, 10):
            fmt = u16(offset)
            if fmt in (4, 12):
                chon.append((fmt, platform, offset))
    if not chon:
        raise ValueError("Phông thiếu cmap Unicode định dạng 4/12.")
    fmt, _, base = max(chon)
    ket_qua = {}
    if fmt == 12:
        for i in range(u32(base + 12)):
            dau, cuoi, glyph = struct.unpack_from(">III", data, base + 16 + i * 12)
            if dau > cuoi or cuoi > 0x10FFFF:
                raise ValueError("cmap không hợp lệ.")
            for code in range(dau, cuoi + 1):
                if glyph + code - dau:
                    ket_qua[code] = glyph + code - dau
    else:
        n = u16(base + 6) // 2
        end_at, start_at = base + 14, base + 16 + n * 2
        delta_at, range_at = start_at + n * 2, start_at + n * 4
        for i in range(n):
            end, start = u16(end_at + i * 2), u16(start_at + i * 2)
            delta, offset = u16(delta_at + i * 2), u16(range_at + i * 2)
            for code in range(start, min(end, 0xFFFE) + 1):
                if offset:
                    glyph = u16(range_at + i * 2 + offset + 2 * (code - start))
                    glyph = (glyph + delta) & 0xFFFF if glyph else 0
                else:
                    glyph = (code + delta) & 0xFFFF
                if glyph:
                    ket_qua[code] = glyph
    return ket_qua


class PhongTrueType:
    """Chỉ đọc các bảng cần cho phông TrueType nguyên vẹn đóng cùng gói."""

    def __init__(self, data, ten):
        self.data, self.ten = data, ten
        if data[:4] != b"\x00\x01\x00\x00":
            raise ValueError("Phông không phải TrueType.")
        tables = {}
        for i in range(struct.unpack_from(">H", data, 4)[0]):
            tag, _, offset, length = struct.unpack_from(">4sIII", data, 12 + 16 * i)
            if offset + length > len(data):
                raise ValueError("Bảng phông không hợp lệ.")
            tables[tag] = data[offset:offset + length]
        head, hhea = tables[b"head"], tables[b"hhea"]
        self.don_vi = struct.unpack_from(">H", head, 18)[0]
        self.bbox = struct.unpack_from(">4h", head, 36)
        self.ascent, self.descent = struct.unpack_from(">2h", hhea, 4)
        self.cmap = doc_cmap(tables[b"cmap"])
        n = struct.unpack_from(">H", hhea, 34)[0]
        tong = struct.unpack_from(">H", tables[b"maxp"], 4)[0]
        if not self.don_vi or not 0 < n <= tong:
            raise ValueError("Thông số phông không hợp lệ.")
        self.do_rong = [struct.unpack_from(">H", tables[b"hmtx"], i * 4)[0] for i in range(n)]
        self.do_rong.extend([self.do_rong[-1]] * (tong - n))

    def glyph(self, chu):
        gid = self.cmap.get(ord(chu), 0)
        if not 0 < gid < len(self.do_rong):
            raise LoiNghiepVu("HD_PDF_KY_TU_CHUA_HO_TRO",
                             "XML có ký tự ngoài bộ phông bản xem. Anh hãy kiểm tra lại nội dung.")
        return gid

    def rong(self, chu, co):
        return sum(self.do_rong[self.glyph(c)] for c in chu) * co / self.don_vi

    def ngan_dong(self, chu, co, rong):
        if len(chu) > KY_TU_O_TOI_DA:
            vuot_tran()
        # Chỉ ngắt trình bày; không strip hoặc đổi chữ số đã định dạng.
        dong, dau, chieu, cach = [], 0, 0, None
        for i, c in enumerate(chu):
            if c == "\n":
                dong.append(chu[dau:i])
                dau, chieu, cach = i + 1, 0, None
                continue
            w = self.rong(c, co)
            if chieu + w > rong + 1e-7 and i > dau:
                cuoi = cach + 1 if cach is not None and cach >= dau else i
                dong.append(chu[dau:cuoi])
                dau = cuoi
                chieu = self.rong(chu[dau:i], co)
                cach = None
            chieu += w
            if c == " ":
                cach = i
        dong.append(chu[dau:])
        return dong


@lru_cache(maxsize=1)
def cac_phong():
    # Đệm duy nhất dữ liệu phông tĩnh; không giữ dữ liệu hóa đơn giữa các việc.
    goc = Path(__file__).resolve().parent / "phong"
    try:
        return tuple(PhongTrueType((goc / f"NotoSans-{kieu}.ttf").read_bytes(), f"NotoSans-{kieu}")
                     for kieu in ("Regular", "Bold"))
    except (OSError, ValueError, KeyError, IndexError, struct.error):
        raise LoiNghiepVu("HD_PDF_PHONG_KHONG_DOC_DUOC",
                         "Không đọc được phông bản xem. Admin hãy kiểm tra lại gói engine.") from None


class _TepPDF:
    def __init__(self):
        self.objects = []

    def them(self, data=b""):
        self.objects.append(data)
        return len(self.objects)

    def luong(self, raw, thuoc_tinh=""):
        data = zlib.compress(raw, 9)
        return self.them((f"<< /Length {len(data)} /Filter /FlateDecode {thuoc_tinh} >>\nstream\n"
                          ).encode("ascii") + data + b"\nendstream")

    def xuat(self, root):
        data = bytearray(b"%PDF-1.7\n%\xe2\xe3\xcf\xd3\n")
        offsets = [0]
        for i, obj in enumerate(self.objects, 1):
            offsets.append(len(data))
            if len(data) + len(obj) > PDF_TOI_DA_BYTE:
                vuot_tran()
            data.extend(f"{i} 0 obj\n".encode("ascii") + obj + b"\nendobj\n")
        xref = len(data)
        data.extend(f"xref\n0 {len(offsets)}\n0000000000 65535 f \n".encode("ascii"))
        for off in offsets[1:]:
            data.extend(f"{off:010d} 00000 n \n".encode("ascii"))
        data.extend((f"trailer\n<< /Size {len(offsets)} /Root {root} 0 R >>\n"
                     f"startxref\n{xref}\n%%EOF\n").encode("ascii"))
        if len(data) > PDF_TOI_DA_BYTE:
            vuot_tran()
        return bytes(data)


def _nhung_phong(pdf, phong, chu):
    """CID độc lập glyph ID; ToUnicode chứa cả UTF-16 surrogate pair nếu cần."""
    codes = sorted({ord(c) for c in chu})
    if len(codes) > 65535:
        vuot_tran()
    cid = {chr(code): i for i, code in enumerate(codes, 1)}
    glyphs = [0] + [phong.glyph(chr(code)) for code in codes]
    gid_map = pdf.luong(b"".join(struct.pack(">H", gid) for gid in glyphs))
    cmap = [
        "/CIDInit /ProcSet findresource begin", "12 dict begin", "begincmap",
        "/CIDSystemInfo << /Registry (Adobe) /Ordering (UCS) /Supplement 0 >> def",
        f"/CMapName /{phong.ten}-UCS def", "/CMapType 2 def",
        "1 begincodespacerange", "<0000> <FFFF>", "endcodespacerange",
    ]
    for start in range(0, len(codes), 100):
        group = codes[start:start + 100]
        cmap.append(f"{len(group)} beginbfchar")
        cmap.extend(f"<{cid[chr(c)]:04X}> <{chr(c).encode('utf-16-be').hex().upper()}>" for c in group)
        cmap.append("endbfchar")
    cmap.extend(["endcmap", "CMapName currentdict /CMap defineresource pop", "end", "end"])
    unicode_map = pdf.luong("\n".join(cmap).encode("ascii"))
    font_file = pdf.luong(phong.data, f"/Length1 {len(phong.data)}")
    metric = lambda v: _so(v * 1000 / phong.don_vi)
    desc = pdf.them((
        f"<< /Type /FontDescriptor /FontName /{phong.ten} /Flags 32 "
        f"/FontBBox [{' '.join(metric(v) for v in phong.bbox)}] "
        f"/ItalicAngle 0 /Ascent {metric(phong.ascent)} /Descent {metric(phong.descent)} "
        f"/CapHeight {metric(phong.ascent)} /StemV 80 /FontFile2 {font_file} 0 R >>"
    ).encode("ascii"))
    widths = " ".join(metric(phong.do_rong[g]) for g in glyphs[1:])
    descendant = pdf.them((
        f"<< /Type /Font /Subtype /CIDFontType2 /BaseFont /{phong.ten} "
        "/CIDSystemInfo << /Registry (Adobe) /Ordering (Identity) /Supplement 0 >> "
        f"/FontDescriptor {desc} 0 R /DW 1000 /W [1 [{widths}]] /CIDToGIDMap {gid_map} 0 R >>"
    ).encode("ascii"))
    font = pdf.them((
        f"<< /Type /Font /Subtype /Type0 /BaseFont /{phong.ten} /Encoding /Identity-H "
        f"/DescendantFonts [{descendant} 0 R] /ToUnicode {unicode_map} 0 R >>"
    ).encode("ascii"))
    return font, cid


class BanXem:
    """Bố cục A4; mọi tọa độ đầu vào tính từ mép trên trang."""

    def __init__(self, kiem_huy):
        self.phong = cac_phong()
        self.kiem_huy = kiem_huy
        self.trang = []
        self.moi_trang()

    def moi_trang(self):
        self.kiem_huy()
        if len(self.trang) >= SO_TRANG_TOI_DA:
            vuot_tran()
        self.trang.append([])
        self.hinh(LE, 27, RONG_BANG, 30, "0.98 0.93 0.91")
        w = self.phong[1].rong(DAI_DAU, 9)
        self.chu(DAI_DAU, (RONG - w) / 2, 46, 9, 1, "0.55 0.16 0.10")
        self.chu("BẢN XEM HÓA ĐƠN", LE, 84, 16, 1)
        self.y = 103

    def chu(self, text, x, y, co=10, dam=0, mau="0.12 0.18 0.22"):
        if text:
            self.trang[-1].append(("chu", text, x, y, co, dam, mau))

    def hinh(self, x, y, w, h, mau):
        self.trang[-1].append(("lenh", f"{mau} rg {_so(x)} {_so(CAO-y-h)} {_so(w)} {_so(h)} re f"))

    def gach(self, x, y, x2, y2):
        self.trang[-1].append(("lenh", f"0.76 0.80 0.82 RG 0.4 w {_so(x)} {_so(CAO-y)} m "
                              f"{_so(x2)} {_so(CAO-y2)} l S"))

    def van_ban(self, text, *, dam=0, co=10):
        for dong in self.phong[dam].ngan_dong(text, co, RONG_BANG):
            self.kiem_huy()
            if self.y + 15 > DAY:
                self.moi_trang()
            self.chu(dong, LE, self.y + co, co, dam)
            self.y += 15
        self.y += 4

    def bang(self, rows):
        cot = (27, 163, 34, 56, 91, 97, RONG_BANG - 468)
        header = ("STT", "Tên hàng hóa, dịch vụ", "ĐVT", "Số lượng", "Đơn giá", "Thành tiền", "Thuế suất")
        buoc = 12

        def ve(lines, start, n, cao, dam=0, co_chu=None):
            x, y = LE, self.y
            if dam:
                self.hinh(x, y, RONG_BANG, cao, "0.91 0.94 0.95")
            self.gach(x, y, x + RONG_BANG, y)
            for width, cell, co in zip(cot, lines, co_chu or [8.5] * len(cot)):
                self.gach(x, y, x, y + cao)
                for j, text in enumerate(cell[start:start + n]):
                    self.chu(text, x + 5, y + 14 + j * buoc, co, dam)
                x += width
            self.gach(x, y, x, y + cao)
            self.gach(LE, y + cao, x, y + cao)
            self.y += cao

        def dau_bang():
            ve([self.phong[1].ngan_dong(t, 8.5, w - 10) for t, w in zip(header, cot)], 0, 2, 34, 1)

        if self.y + 60 > DAY:
            self.moi_trang()
        self.y += 6
        dau_bang()
        for row in rows:
            self.kiem_huy()
            co_chu = [
                8.5 if i == 1 or not t or "\n" in t else
                max(6, min(8.5, (w - 10 - 0.05) / (self.phong[0].rong(t, 1) or 1)))
                for i, (t, w) in enumerate(zip(row, cot))
            ]
            lines = [self.phong[0].ngan_dong(t, co, w - 10) for t, co, w in zip(row, co_chu, cot)]
            n, start = max(map(len, lines)), 0
            # Dòng dài được tiếp trên trang sau, vẫn lặp đủ tiêu đề bảng.
            if n * buoc + 12 <= DAY - 143 and self.y + n * buoc + 12 > DAY:
                self.moi_trang()
                dau_bang()
            while start < n:
                du = int((DAY - self.y - 12) // buoc)
                if du <= 0:
                    self.moi_trang()
                    dau_bang()
                    continue
                lay = min(du, n - start)
                ve(lines, start, lay, lay * buoc + 12, co_chu=co_chu)
                start += lay
        self.y += 15

    def xuat(self, bam):
        n = len(self.trang)
        for i in range(n):
            self.trang[i].extend([
                ("chu", f"SHA-256 XML: {bam}", LE, 804, 6.6, 0, "0.35 0.40 0.43"),
                ("chu", f"Trang {i + 1}/{n}", LE, 819, 8, 0, "0.35 0.40 0.43"),
            ])
        pdf = _TepPDF()
        root, pages = pdf.them(), pdf.them()
        fonts = [_nhung_phong(pdf, phong, "".join(
            cmd[1] for trang in self.trang for cmd in trang if cmd[0] == "chu" and cmd[5] == dam
        )) for dam, phong in enumerate(self.phong)]
        kids = []
        for trang in self.trang:
            self.kiem_huy()
            commands = []
            for cmd in trang:
                if cmd[0] == "lenh":
                    commands.append(cmd[1])
                else:
                    _, text, x, y, co, dam, mau = cmd
                    cid = fonts[dam][1]
                    encoded = "".join(f"{cid[c]:04X}" for c in text)
                    commands.append(f"{mau} rg BT /F{dam} {_so(co)} Tf "
                                    f"1 0 0 1 {_so(x)} {_so(CAO-y)} Tm <{encoded}> Tj ET")
            content = pdf.luong("\n".join(commands).encode("ascii"))
            kids.append(pdf.them((
                f"<< /Type /Page /Parent {pages} 0 R /MediaBox [0 0 {_so(RONG)} {_so(CAO)}] "
                f"/Resources << /Font << /F0 {fonts[0][0]} 0 R /F1 {fonts[1][0]} 0 R >> >> "
                f"/Contents {content} 0 R >>"
            ).encode("ascii")))
        pdf.objects[root - 1] = f"<< /Type /Catalog /Pages {pages} 0 R >>".encode("ascii")
        pdf.objects[pages - 1] = (
            f"<< /Type /Pages /Count {n} /Kids [{' '.join(f'{k} 0 R' for k in kids)}] >>"
        ).encode("ascii")
        self.kiem_huy()
        return pdf.xuat(root)


def tao_pdf(result, bo_sung, *, kiem_huy=lambda: None):
    """Định dạng lexeme tại lớp trình bày; không sửa DTO hoặc tính lại số tiền."""
    def text(field):
        value = None if field is None else field.duy_nhat
        return value.lexeme if value is not None and value.state == "TEXT" else ""

    hd = {f.name: f for f in result.header_fields}
    money = {f.name: f for f in result.money.fields}
    # Một cha trùng không thể cho ra scalar rõ ràng, kể cả chỉ một cha có giá trị.
    def dau(key):
        field = hd.get(key)
        if field is not None and any(
            i.code == "STRUCTURE_DUPLICATE"
            and field.locator.startswith(i.locator.rsplit("#", 1)[-1] + "/")
            for i in result.issues
        ):
            return ""
        return text(field)

    def tien(key):
        chu = "" if "MONEY_SECTION_AMBIGUOUS" in result.money.reasons else text(money.get(key))
        return _so_viet(chu) + (" " + dau("DVTTe") if chu and dau("DVTTe") else "")

    ve = BanXem(kiem_huy)
    ve.van_ban(f"Mẫu số: {dau('KHMSHDon')}    Ký hiệu: {dau('KHHDon')}")
    ve.van_ban(f"Số hóa đơn: {dau('SHDon')}    Ngày lập: {_ngay_viet(dau('NLap'))}", dam=1)
    for ben, label in (("NBan", "BÊN BÁN"), ("NMua", "BÊN MUA")):
        ve.y += 7
        ve.van_ban(label, dam=1)
        ve.van_ban("Tên: " + text(bo_sung.get(f"{ben}/Ten")))
        ve.van_ban("MST: " + dau(f"{ben}/MST"))
        ve.van_ban("Địa chỉ: " + text(bo_sung.get(f"{ben}/DChi")))
    ve.bang([
        [(_so_viet if tag in {"SLuong", "DGia", "ThTien"} else str)(
            text({f.name: f for f in dong.fields}.get(tag)))
         for tag in ("STT", "THHDVu", "DVTinh", "SLuong", "DGia", "ThTien", "TSuat")]
        for dong in result.lines
    ])
    for label, key in (("Tiền trước thuế", "TgTCThue"), ("Tiền thuế", "TgTThue"),
                       ("Tổng thanh toán", "TgTTTBSo")):
        ve.van_ban(label + ": " + tien(key), dam=int(key == "TgTTTBSo"))
    ve.van_ban("Đơn vị tiền: " + dau("DVTTe"))
    ve.van_ban("Tiền bằng chữ: " + text(bo_sung.get("TgTTTBChu")))
    for tag, label in (("MTCuu", "Mã tra cứu (MTCuu)"), ("MaTraCuu", "Mã tra cứu (MaTraCuu)"),
                       ("MCCQT", "Mã CQT")):
        value = text(bo_sung.get(tag))
        if value:
            ve.van_ban(label + ": " + value)
    if result.source_profile_ref == "TCT_TT78_HDON_V1":
        ve.van_ban("Chưa kiểm chữ ký số; không xác thực chữ ký số.", co=9)
    return ve.xuat(result.raw_ref.native_sha256)
