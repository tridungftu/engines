"""MAN: giữ đúng ranh giới D2 của quy trình, không tạo cửa quản trị thay thế."""

from hashlib import sha256
import json

from e_kiem_excel import __version__
from e_kiem_excel.chay import app
from kiem_bam_goi import GOI


def test_d2_khong_bi_khai_thanh_man_quan_tri():
    assert app.phieu['phien_ban'] == __version__ == '0.2.0'
    assert app.phieu['tuong_thich']['sdk'] == '>=2.7.0 <3.0.0'
    assert not set(app.phieu) & {
        'giao_dien_quan_tri', 'thao_tac_quan_tri', 'giao_dien_tham_so',
        'cau_hinh', 'ngan_du_lieu',
    }
    luu = GOI.parents[1] / 'LUU-TRU/MAN/KHAI-SDK-2.1.json'
    assert sha256(luu.read_bytes()).hexdigest() == (
        'c13cac36753383fc6ae32abbd674ba3c5a677e1873ffa9bbc7bf2bd18558f096')
    assert not (GOI / luu.name).exists()
    khai = json.loads(luu.read_text(encoding='utf-8'))
    nang_luc = {n['ma']: {t['ma'] for t in n['tham_so']} for n in app.phieu['nang_luc']}
    assert {m['nang_luc'] for m in khai['giao_dien_tham_so']} == set(nang_luc)
    for man in khai['giao_dien_tham_so']:
        assert set(man['tham_so']) == nang_luc[man['nang_luc']]
        assert (GOI / man['tep']).is_file()


def test_giu_nguyen_bytes_trinh_soan_d2_da_kiem_ts_ex():
    # Băm bytes của TS-EX trước MAN: chưa có cửa D2, không chuyển điểm vào/CSS.
    bam = {
        'du_lieu.js': '185545b12d803edf4283840bab2f829dee81ca466c28642327dc30ede088ec08',
        'kieu_dang.js': 'a00bb04527ca52fdbf7ad913c3106353c96196ac9926f583c4f74688f58bbac8',
        'tham_so.js': '56875ca51e781c8150d4aaeeed7632fa78c6952174c257fa51d63bf314bd5952',
    }
    assert {p.name for p in (GOI / 'ui').iterdir()} == set(bam)
    for ten, mong in bam.items():
        assert sha256((GOI / 'ui' / ten).read_bytes()).hexdigest() == mong
