"""Kiểm phiếu thật, SHA nguồn chung, quét độc lập và chạy UI bằng Node."""

import ast
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys

import pytest
from kho_tri_thuc_sdk.engine import kiem_phieu

from kiem_doc_lap import kiem_tra
from phu_thuoc_python import cac_module_da_ghim


GOC = Path(__file__).resolve().parents[2]
GOI = GOC / "e_trich_xuat/goi/e_trich_xuat"


def test_phieu_man_va_thanh_phan_cho_core():
    phieu = json.loads((GOI / "engine.json").read_text(encoding="utf-8"))
    assert kiem_phieu(phieu, GOI) == []
    assert [n["ma"] for n in phieu["nang_luc"]] == [
        "trich.doc_docx@1", "trich.chuan_bi@1", "trich.hau_kiem@1", "trich.xuat_ket_qua@1", "trich.doc_excel_ket_qua@1"]
    assert phieu["tuong_thich"]["sdk"] == ">=2.7.0 <3.0.0"
    assert phieu["cau_hinh"] == {"schema": "cau_hinh.schema.json"}
    assert "ngan_du_lieu" not in phieu and "du_lieu" not in phieu
    assert phieu["giao_dien_quan_tri"]["diem_vao"] == "ui/index.js"
    assert "ui/soan_bo_tham_so.js" not in phieu["giao_dien_quan_tri"]["tai_nguyen"]
    assert not (GOI / "KHAI-SDK-2.1.json").exists()
    khai = json.loads((GOC / "e_trich_xuat/LUU-TRU/MAN/KHAI-SDK-2.1.json").read_text(encoding="utf-8"))
    assert khai["giao_dien_quan_tri"][0]["tep"] == "ui/cau_hinh.js"
    # TS-TX khai dự kiến màn/thao tác; không khôi phục ngăn/cấu hình tạm TX-7.
    assert "TS-TX" in khai and "ngan_du_lieu" not in khai
    assert khai["TS-TX"]["giao_dien_tham_so"][0]["tep"] == "ui/soan_bo_tham_so.js"
    assert (GOC / "e_trich_xuat/LUU-TRU/TX-7/KHAI-SDK-2.1.json").is_file()


@pytest.mark.parametrize("ten", ["van_ban_tai_lieu.schema.json", "yeu_cau_ai.schema.json"])
def test_schema_chung_khop_tung_byte_va_sha(ten):
    a = (GOC / "_chung/contract" / ten).read_bytes()
    b = (GOI / "contract" / ten).read_bytes()
    assert a == b and hashlib.sha256(a).digest() == hashlib.sha256(b).digest()


@pytest.mark.parametrize("ten", ["ngan.py", "cau_hinh.py"])
def test_cong_tam_da_luu_tru_khong_con_duong_chay(ten):
    assert not (GOI / "e_trich_xuat" / ten).exists()
    assert (GOC / "e_trich_xuat/LUU-TRU/TX-7" / ten).is_file()
    for p in (GOI / "e_trich_xuat").glob("*.py"):
        assert ("from ." + ten[:-3] + " import") not in p.read_text(encoding="utf-8")


def test_goi_doc_lap_va_import_chi_sdk_thu_vien_da_ghim():
    assert kiem_tra(GOI.parent) == []
    thu_vien = cac_module_da_ghim(GOI)
    for p in (GOI / "e_trich_xuat").glob("*.py"):
        cay = ast.parse(p.read_text(encoding="utf-8"))
        for n in ast.walk(cay):
            if isinstance(n, ast.Import):
                ten = [a.name.split(".")[0] for a in n.names]
            elif isinstance(n, ast.ImportFrom) and not n.level:
                ten = [n.module.split(".")[0]]
            else:
                continue
            assert all(t in sys.stdlib_module_names or t == "kho_tri_thuc_sdk" or t in thu_vien for t in ten)


def test_quet_phat_hien_core_kenh_cu_bytecode_va_symlink(tmp_path):
    for du_lieu in [b"from kho_tri_thuc.loi import X", b"SDKEngine", b"Bootstrap", b"kenh_engine"]:
        (tmp_path / "DEMO.py").write_bytes(du_lieu)
        assert kiem_tra(tmp_path)
    (tmp_path / "DEMO.py").write_text("# DEMO", encoding="utf-8")
    (tmp_path / "DEMO.pyc").write_bytes(b"DEMO")
    assert kiem_tra(tmp_path)
    # Không cần tạo symlink Windows đòi quyền; kiểm cả reparse point bằng metadata.
    from kiem_doc_lap import _lien_ket
    from types import SimpleNamespace
    import stat
    assert _lien_ket(SimpleNamespace(st_mode=stat.S_IFLNK, st_file_attributes=0))
    assert _lien_ket(SimpleNamespace(st_mode=stat.S_IFDIR, st_file_attributes=0x400))


def test_ui_node():
    node = shutil.which("node")
    assert node, "Cần Node để kiểm màn bằng KttCore giả."
    cac_tep = [Path(__file__).parent / "ui" / ten for ten in ("cau_hinh.test.mjs", "man.test.mjs")]
    kq = subprocess.run([node, "--test", *map(str, cac_tep)],
                        capture_output=True, text=True, encoding="utf-8", timeout=30)
    assert kq.returncode == 0, kq.stdout + kq.stderr
