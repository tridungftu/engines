"""Đăng ký năng lực và thao tác quản trị SDK ≥ 2.7; dữ liệu do Core cất."""
from kho_tri_thuc_sdk.engine import Engine

from .chon_model import bo_phat_hien
from .hoi import AdapterHoiAI
from .hoi_yeu_cau import goi_theo_yeu_cau
from .hoi_mask import goi_mask_cuc_bo
from .hoi_prompt import goi_theo_prompt
from . import quan_tri

app = Engine.tu_khai_bao("engine.json")
bo_hoi = AdapterHoiAI()


@app.thao_tac_quan_tri("kiem_ket_noi")
def kiem_ket_noi(tac):
    return quan_tri.kiem_ket_noi(tac)


@app.thao_tac_quan_tri("lay_danh_sach_model")
def lay_danh_sach_model(tac):
    return quan_tri.lay_danh_sach_model(tac)


@app.thao_tac_quan_tri("tim_may_ai")
def tim_may_ai(tac):
    return quan_tri.tim_may_ai(tac)


@app.khi_doi_cau_hinh
def doi_cau_hinh(cau_hinh):
    # Discovery chỉ đệm RAM; đổi cấu hình buộc phát hiện lại ở lượt tiếp theo.
    bo_phat_hien._dem.clear()


@app.nang_luc("ai.hoi_tai_lieu@1")
def hoi_tai_lieu(viec):
    return bo_hoi.goi(viec)


@app.nang_luc("ai.hoi_theo_yeu_cau@1")
def hoi_theo_yeu_cau(viec):
    return goi_theo_yeu_cau(viec, bo_hoi.cong_ai, phien_ban=app.phieu["phien_ban"])


@app.nang_luc("ai.hoi_mask_cuc_bo@1")
def hoi_mask_cuc_bo(viec):
    return goi_mask_cuc_bo(viec, bo_hoi.cong_ai, phien_ban=app.phieu["phien_ban"])


@app.nang_luc("ai.hoi_theo_prompt@1")
def hoi_theo_prompt(viec):
    return goi_theo_prompt(viec, bo_hoi.cong_ai)


if __name__ == "__main__":
    app.chay()
