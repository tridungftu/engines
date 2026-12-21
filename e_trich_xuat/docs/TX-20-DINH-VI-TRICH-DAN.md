# PHIẾU CODEX — TX-20 Hậu kiểm tự định vị lại câu dẫn chứng theo nguyên văn (e_trich_xuat 0.7.0 → 0.7.1)

```
Lát: TX-20. Hậu kiểm kiểm vị trí câu dẫn chứng do AI ghi. Nếu vị trí sai nhưng câu có nguyên văn trong tài liệu thì engine tự tìm vị trí đúng thay vì loại giá trị. Anh Dũng duyệt 16/12/2026.
Nhánh: codex/tx-20-dinh-vi-trich-dan    Worktree: ~/Claude/Module-wt/tx-20 (lead tạo từ codex/tx-19-doc-excel-ket-qua 8abb953, vì TX-19 chưa gộp main và cùng sửa e_trich_xuat)
Python: lead đặt PATH tới venv có SDK 2.8.0 (~/Claude/Module/.venv-thd/bin). Không mạng, không cài thêm thư viện.
Mức: vừa. Đọc trước: AGENTS.md (gốc repo engines), e_trich_xuat/CLAUDE.md, docs/GIAO-CODEX-e_trich_xuat.md.
```

## Bối cảnh (cài thử thật trên Mac 16/12)
- Module review_xay_dung chạy e_trich_xuat với model cục bộ gemma4 (Ollama) trên hợp đồng DEMO HD-DEMO-01, bộ 37 tham số.
- AI trả đúng giá trị và chép đúng nguyên văn câu dẫn chứng. Nhưng `bat_dau`/`ket_thuc` sai ở **cả 41/41** câu.
- `kiem_tra.trich_dan_dung` đòi `van_ban[bat_dau:ket_thuc] == cau` tuyệt đối, nên cả 37 ô bị null, `can_soat=true`, với lý do "Trích dẫn không khớp nguyên văn hoặc chỉ số Unicode." và "Giá trị không có nguyên văn trong trích dẫn đã kiểm.".
- Model không đếm được chỉ số ký tự Unicode, nhất là khi tài liệu nằm trong chuỗi JSON đã thoát `\n`. Lỗi này lặp lại trên Core vì Core dùng cùng engine.
- Dữ liệu thật (DEMO) lead đã đặt sẵn, **không sửa**:
  - `e_trich_xuat/tests/du_lieu_tx20/HD-DEMO-01-van-ban.txt`: `van_ban` engine đã gửi AI, sha256 của chuỗi UTF-8 = `e169224bb8b369be17290faae2493259629d4c8f0318be2ff72104eaec79465c` (khớp `nguon.bam_van_ban` của lần chạy).
  - `e_trich_xuat/tests/du_lieu_tx20/HD-DEMO-01-ai-tra-loi.json`: câu trả lời gốc của AI (khóa `du_lieu`, 37 mã). Mỗi câu `cau` xuất hiện đúng 1 lần trong văn bản, không câu nào đúng vị trí.

## Việc làm
1. Trong `kiem_tra.py`, mỗi câu dẫn chứng AI `q` được xử lý theo thứ tự:
   - **Đúng vị trí** (`trich_dan_dung` như hiện nay): giữ nguyên.
   - **Sai hoặc thiếu vị trí**, `cau` là chuỗi không rỗng và có **nguyên văn chính xác** trong `van_ban` (so khớp chuỗi tuyệt đối: không chuẩn hóa, không bỏ dấu, không gộp khoảng trắng):
     - xuất hiện 1 lần: dùng vị trí đó;
     - nhiều lần và AI có `bat_dau` kiểu int: chọn lần có `|vị trí - bat_dau|` nhỏ nhất; **bằng nhau thì không chọn** (không đoán);
     - nhiều lần, AI không có `bat_dau` hợp lệ: không chọn.
   - Không chọn được: câu là sai như hiện nay; lý do cũ giữ nguyên chữ.
   - Câu định vị lại dùng như câu đúng ở mọi bước sau (`co_nguyen_van`, `dan_chung_da_kiem`, `dinh_vi`, trang/hộp OCR). `cau` luôn là đoạn cắt từ `van_ban`.
2. **Không nới** các kiểm khác: giá trị vẫn phải có nguyên văn trong câu đã kiểm; "suy ra", ngoại tệ, kiểu, quy tắc bộ giữ nguyên. Không tìm kiếm mờ, không sửa `cau` của AI.
3. **Minh bạch:** có ít nhất 1 câu được định vị lại thì thêm **một** dòng vào `canh_bao` của bảng (đúng schema hiện có), ví dụ "Đã tự định vị lại N câu dẫn chứng do AI ghi sai vị trí ký tự; nội dung câu khớp nguyên văn.". Ô không thêm `ly_do` và không tự thành `can_soat` chỉ vì định vị lại. Nếu `canh_bao` không cho chuỗi tự do thì ghi cách đã chọn vào báo cáo, không đổi schema.
4. **Không đổi** khuôn trả lời AI (`contract/tra_loi_ai.schema.json`, `tich_hop.tao_khuon`) và prompt (`tich_hop.build_prompt`), để không đổi `bam_yeu_cau_ai` và dữ liệu DEMO. Đề xuất giảm nhấn mạnh offset trong prompt thì ghi vào báo cáo, không làm.
5. `engine.json` `phien_ban` 0.7.1; `CHANGELOG.md`; mục hậu kiểm trong `README.md` của gói (dòng ~75 và ~113) mô tả quy tắc định vị lại; `docs/VIEC.md` một dòng.

Tệp mã được sửa: `kiem_tra.py`, và `hau_kiem.py` chỉ nếu cần ghi `canh_bao` (≤ 5 tệp mã gồm test). Không sửa Core, SDK, engine khác hay module.

## Test (tệp mới `e_trich_xuat/tests/test_dinh_vi_trich_dan.py`)
- **Dữ liệu thật DEMO:** đọc 2 tệp `du_lieu_tx20`. Gọi `kiem_o` cho từng mã với `tai_lieu` nguồn docx dựng từ văn bản. Kỳ vọng:
  - 41/41 câu được định vị lại;
  - mọi ô có `gia_tri` của AI không còn lý do "Trích dẫn không khớp…";
  - TC-01 = `DEMO-HD-01` với dẫn chứng `bat_dau` đúng `van_ban.index(cau)`.
  - Ghi trong báo cáo số ô còn `can_soat` và lý do (do kiểm khác, không phải do vị trí).
- Câu xuất hiện 2 lần: chọn lần gần `bat_dau`. Hai lần cách đều: không chọn và vẫn lỗi cũ.
- Câu không có trong văn bản, hoặc chỉ khác hoa/thường, dấu, khoảng trắng: vẫn lỗi cũ (không tìm mờ).
- `bat_dau`/`ket_thuc` thiếu, âm, vượt độ dài hoặc không phải int nhưng câu có duy nhất: định vị lại được.
- Câu đúng vị trí sẵn: kết quả giống hệt bản 0.7.0.
- Nguồn OCR nhiều trang (dùng mẫu test hiện có): câu định vị lại vẫn tách trang/hộp đúng.
- `canh_bao` có đúng 1 dòng khi có định vị lại, không có khi không có.
- Toàn bộ test cũ (gồm test_hau_kiem, test_e6, test_doc_excel) vẫn đạt. Đầu ra vẫn qua kiểm cấu trúc trong `hau_kiem.py`.

## Tự kiểm (theo GIAO-CODEX §lệnh)
```bash
python -B -m kho_tri_thuc_sdk.thu e_trich_xuat/goi/e_trich_xuat
python -B -m pytest e_trich_xuat/tests -q
python -B e_trich_xuat/tests/kiem_doc_lap.py
```
Lệnh nào không chạy được trong sandbox thì ghi "chưa chạy được: <lý do>". Ghi "đã kiểm bằng Core giả (CoreGia)". Không commit, không push.

## Giả định tạm
- TX20-1: Định vị lại theo nguyên văn tuyệt đối không giảm độ chặt, vì giá trị vẫn phải nằm trong câu cắt đúng từ tài liệu. Nếu Core/Anh muốn mọi câu định vị lại phải `can_soat`, chỉ cần thêm lý do ở bước 1, không đổi cấu trúc.
- TX20-2: Khi câu lặp và cách đều, không đoán. Ô đó vẫn cần soát.

## Vòng 2 (lead, 16/12)
Lead chạy lại ngoài sandbox: 589 đạt, 2 lỗi `test_doc_excel.py::test_luu_lai_bang_phan_mem_bang_tinh`. Nguyên nhân: 2 tệp DEMO TX-19 lưu `phien_ban_engine` "e_trich_xuat 0.7.0", còn bản so sánh sinh bằng 0.7.1.
1. Lead duyệt sửa thêm `e_trich_xuat/tests/test_doc_excel.py` (tệp test thứ 6). Sửa test để không phụ thuộc phiên bản: so sánh mọi khóa trừ `phien_ban_engine`, và kiểm riêng `phien_ban_engine` bắt đầu bằng "e_trich_xuat ". Không sửa 2 tệp DEMO `du_lieu_tx19`, không sửa mã `doc_excel.py`.
2. Tự kiểm lại đủ các lệnh trên.

## Vòng 3 (lead, 21/12) — gộp cùng AI-27
Anh duyệt 21/12 gộp TX-19, TX-20, AI-27 vào main engines. Nhánh này đã gộp `codex/ai-27-tat-suy-nghi-ollama` (lead, commit `c963b3f`; danh mục engine sinh lại bằng `sinh_danh_muc_engine.py`).
Sau khi gộp, `e_trich_xuat/tests/test_nguon_tx6.py::test_cac_bam_trong_nguon_khop_tai_nguyen_thuc` lỗi: AI-27 đổi `e_hoi_ai/goi/e_hoi_ai/e_hoi_ai/ai_cuc_bo.py`, sổ nguồn còn băm cũ `b8c0155f…`.
1. Sửa **chỉ** `e_trich_xuat/goi/e_trich_xuat/NGUON.md`: cập nhật băm `ai_cuc_bo.py` theo bytes hiện hành (chuẩn hóa LF như test), thêm một câu ghi chú lý do (AI-27, e_hoi_ai 0.15.0) cạnh ghi chú băm Hỏi AI sẵn có. Không sửa `ai_cuc_bo.py`, test hay tệp khác. Nếu còn băm khác lệch thì dừng và báo, không tự sửa.
2. Nếu gói `e_trich_xuat` có kiểm kê/băm bao gồm `NGUON.md` thì báo lead (không tự đổi phiên bản gói).
3. Tự kiểm đủ: `python -m kho_tri_thuc_sdk.thu e_trich_xuat/goi/e_trich_xuat`, `python -m pytest e_trich_xuat/tests -q`, `python e_trich_xuat/tests/kiem_doc_lap.py`, `python -m pytest e_hoi_ai/tests -q`, `python _chung/cong-cu/sinh_danh_muc_engine.py --kiem`. Ghi "đã kiểm bằng Core giả (CoreGia)". Không commit, không push. Báo cáo ghi `/Users/nguyentridung/Claude/Module/var/codex/tx-20-vong3-ket-qua.md`.
