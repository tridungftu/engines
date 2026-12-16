"""AI-27 — CoreGia và phản hồi Local DEMO trong bộ nhớ."""
from collections import OrderedDict
import json

import pytest
from kho_tri_thuc_sdk.engine import LoiDuongTruyen

from e_hoi_ai import ai_cuc_bo, chay, chon_model
from local_gia import core_demo
from test_hoi_yeu_cau import DU_LIEU, PHAN_HOI, hoi

GOC = "http://127.0.0.1:11434"


@pytest.mark.parametrize("sai", ["false", 1, None])
def test_tu_choi_sai_kieu(sai):
    with pytest.raises(LoiDuongTruyen, match="Cấu hình chưa đúng khai báo"):
        core_demo().dat_cau_hinh(chay.app.ma, {
            "local_ai": {"url": GOC, "timeout_giay": 60, "tat_suy_nghi": sai}
        })


@pytest.mark.parametrize("ollama,bat", [(True, True), (True, False), (True, None), (False, True)])
def test_than_gui_va_bo_qua_suy_nghi(monkeypatch, capsys, caplog, ollama, bat):
    local = {"url": GOC, "timeout_giay": 600}
    if bat is not None:
        local["tat_suy_nghi"] = bat
    core = core_demo()
    core.dat_cau_hinh(chay.app.ma, {"local_ai": local})
    if bat is None:
        assert core.duong_truyen(chay.app.ma).doc_cau_hinh()["cau_hinh"]["local_ai"]["tat_suy_nghi"] is False
    da_gui = []
    dau = "DEMO_SUY_NGHI_RIENG"

    def doc(bo_mo, url, thoi_han):
        if ollama and url == GOC + "/api/tags":
            return {"models": [{"name": "model-demo"}]}
        if not ollama and url == GOC + "/v1/models":
            return {"data": [{"id": "model-demo"}]}
        raise OSError

    def gui(url, nguon, thoi_han, than, kiem_huy):
        da_gui.append((url, json.loads(than)))
        tin = {"content": json.dumps(PHAN_HOI), "thinking": dau * 5000}
        if ollama:
            return {"message": tin, "done": True, "done_reason": "stop"}
        return {"choices": [{"message": tin, "finish_reason": "stop"}]}

    monkeypatch.setattr(chon_model.bo_phat_hien, "_dem", OrderedDict())
    monkeypatch.setattr(ai_cuc_bo, "_doc_json", doc)
    monkeypatch.setattr(ai_cuc_bo, "_gui_post", gui)
    kq = hoi(core=core)
    assert kq["trang_thai"] == "XONG", kq
    assert kq["ket_qua"]["tra_loi_ai"]["du_lieu"] == DU_LIEU
    [(url, than)] = da_gui
    assert url == GOC + ("/api/chat" if ollama else "/v1/chat/completions")
    if ollama and bat:
        assert than["think"] is False
    else:
        assert "think" not in than
    nhat_ky = capsys.readouterr()
    assert dau not in str(kq) + nhat_ky.out + nhat_ky.err + caplog.text


def test_ollama_qua_v1_khong_gui_think(monkeypatch):
    def gui(url, nguon, thoi_han, than, kiem_huy):
        assert url == GOC + "/v1/chat/completions"
        assert "think" not in json.loads(than)
        return {"choices": [{"message": {"content": "DEMO"}, "finish_reason": "stop"}]}

    monkeypatch.setattr(ai_cuc_bo, "_kiem_model", lambda *args: "ollama")
    monkeypatch.setattr(ai_cuc_bo, "_gui_post", gui)
    local = {"url": GOC, "timeout_giay": 60, "tat_suy_nghi": True}
    assert ai_cuc_bo.hoi_local(local, "model-demo", "DEMO") == "DEMO"
