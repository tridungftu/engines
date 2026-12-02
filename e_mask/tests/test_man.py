"""MAN: đã kiểm bằng Core giả (CoreGia); không thay cửa C-P4-06 còn thiếu."""
import hashlib
import json
from pathlib import Path
import re

import pytest
from kho_tri_thuc_sdk.engine import LoiDuongTruyen, kiem_phieu
from kho_tri_thuc_sdk.thu import CoreGia
from e_mask.chay import app

GOI = Path(app.thu_muc_goi)


def quet_man(ten, nguon):
    """Mô phỏng bảo thủ các nhóm luật Core D/E, không thay thế review Core.

    Kiểm cả chuỗi, chuẩn hóa escape/thuộc tính; cố ý cấm mọi primitive mạng
    trong màn này vì mọi dữ liệu phải đi qua sdk. Không thực thi mã quét.
    """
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



def test_phieu_man_tai_nguyen_va_nang_luc_khong_doi():
    phieu = json.loads((GOI / 'engine.json').read_text('utf-8'))
    assert kiem_phieu(phieu, GOI) == []
    assert phieu['phien_ban'] == '1.7.0'
    assert phieu['tuong_thich']['sdk'] == '>=2.7.0 <3.0.0'
    assert phieu['thao_tac_quan_tri'] == []  # C-P4-06 chưa có binding tin cậy.
    bam = hashlib.sha256(json.dumps(phieu['nang_luc'], sort_keys=True, ensure_ascii=False).encode()).hexdigest()
    assert bam == '79029abd63d3f733d5047940540a0e1b94e361c2208bda56acf269f1f77b69d9'
    man = phieu['giao_dien_quan_tri']
    assert man['diem_vao'] == 'ui/index.js' and man['quyen'] == 'admin'
    assert set(man['tai_nguyen']) == {p.relative_to(GOI).as_posix() for p in (GOI / 'ui').glob('*')}
    tong = 0
    for ten in man['tai_nguyen']:
        raw = (GOI / ten).read_bytes(); tong += len(raw)
        assert len(raw) <= 512 * 1024 and not quet_man(ten, raw.decode('utf-8')), ten
        for nhap in re.findall(r"\bfrom\s+['\"](.+?)['\"]", raw.decode('utf-8')):
            assert (Path(ten).parent / nhap).as_posix() in man['tai_nguyen']
    assert tong <= 4 * 1024 * 1024
    assert 'export async function hienThi' in (GOI / man['diem_vao']).read_text('utf-8')
    assert not (GOI / 'KHAI-SDK-2.1.json').exists()
    assert (GOI.parents[1] / 'LUU-TRU/MAN/KHAI-SDK-2.1.json').is_file()


@pytest.mark.parametrize('ma', ['xem_du_lieu', 'quyet_dinh_duyet'])
def test_core_gia_khong_khai_cua_duyet_thay_the_kiem_quyen_bien_nhan(ma):
    core = CoreGia(app)
    with pytest.raises(LoiDuongTruyen) as exc:
        core.chay_thao_tac(app.ma, ma, {})
    assert exc.value.ma == 'THAO_TAC_KHONG_KHAI'
    assert core.xem_ngan(app.ma, 'dinh_danh') == []


@pytest.mark.parametrize("ten,nguon", [
    ("x.js", "eval('DEMO')"), ("x.js", "new Function('DEMO')"),
    ("x.js", "el['innerHTML'] = du_lieu"), ("x.js", r"el.inn\u0065rHTML = du_lieu"),
    ("x.js", "fetch('https://demo.invalid')"), ("x.js", "document.createElement('style')"),
    ("x.js", "setTimeout('DEMO', 1)"), ("x.js", "import('https://demo.invalid/man.js')"),
    ("x.css", "@import 'https://demo.invalid/x.css'"),
    ("x.css", "body{background:url(https://demo.invalid/x.png)}"),
])
def test_quet_tinh_tu_choi_cac_nhom_vi_pham_core(ten, nguon):
    assert quet_man(ten, nguon)
