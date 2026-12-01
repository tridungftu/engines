"""Xuất PDF/PNG DEMO qua CoreGia; chỉ chạy thủ công, không thuộc gói runtime."""

import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True
ENGINE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ENGINE / "goi/e_hoa_don"))

import pypdfium2
from kho_tri_thuc_sdk.thu import CoreGia
from e_hoa_don.chay import app


def xuat():
    folder = ENGINE / "docs/anh-hd-p78"
    folder.mkdir(parents=True, exist_ok=True)
    inventory = []
    for name in ("tt78-co-ma-DEMO", "tt78-ngoai-te-DEMO"):
        raw = (ENGINE / "tests/demo/hd-p78" / (name + ".xml")).read_bytes()
        core = CoreGia()
        ref = core.them_tep(name + ".xml", raw, "application/xml")
        result = core.chay_thu(app, "hoa_don.dung_pdf@1", {"loai": "tep", "tep": ref})
        assert result["trang_thai"] == "XONG", result
        data = core.doc_tep(result["ket_qua"]["tep"]["tep_id"])
        (folder / (name + ".pdf")).write_bytes(data)
        with pypdfium2.PdfDocument(data) as pdf:
            page = pdf[0]
            image = page.render(scale=1.5)
            image.to_pil().save(folder / (name + "-trang-1.png"))
            image.close()
            text_page = page.get_textpage()
            text = text_page.get_text_range()
            if name == "tt78-co-ma-DEMO":
                assert "2,000000" in text and "1.000.000,000000" in text
                assert "0.002,000000" not in text and "001.000.000,000000" not in text
            for value in ("Công ty DEMO Ánh Dương", "Công ty DEMO Bình Minh", "Hà Nội", "Đà Nẵng", "Chưa kiểm chữ ký số"):
                assert value in text
            text_page.close()
            page.close()
            inventory.append({"mau": name, "so_trang": len(pdf), "nguon": "CoreGia", "render": "PDFium 1.5x"})
    (folder / "bang-chung.json").write_text(json.dumps(inventory, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("Đã kiểm bằng Core giả (CoreGia); đã xuất hai PDF DEMO và PNG trang 1.")


if __name__ == "__main__":
    xuat()
