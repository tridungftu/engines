# PHIẾU CODEX — TX-19 Bước `trich.doc_excel_ket_qua@1`: đọc lại Excel kết quả trích (e_trich_xuat 0.6.0 → 0.7.0)

```
Lát: TX-19 — thêm một năng lực đọc tệp Excel do chính `trich.xuat_ket_qua@1` xuất (có thể đã được người soát sửa ô Giá trị), trả lại đúng dạng kết quả của `trich.xuat_ket_qua@1`. Mục đích: module review_xay_dung (RXD-35, nút "Nạp tham số đã trích (Excel)") nạp tham số đã soát trên Mac lên Core mà không chạy AI lại. Anh Dũng duyệt 15/12/2026.
Nhánh: codex/tx-19-doc-excel-ket-qua    Worktree: ~/Claude/Module-wt/tx-19 (lead tạo từ origin/main 4471312 của repo engines)
Python: lead đặt PATH tới venv có SDK 2.8.0 (~/Claude/Module/.venv-thd/bin; có jsonschema). Không mạng, không cài thêm thư viện: đọc .xlsx bằng thư viện chuẩn (zipfile + xml), KHÔNG thêm openpyxl.
Mức: vừa. Đọc trước: AGENTS.md (gốc repo engines), e_trich_xuat/CLAUDE.md, docs/GIAO-CODEX-e_trich_xuat.md.
```

## Căn cứ
- Xuất hiện có: `goi/e_trich_xuat/e_trich_xuat/xuat.py` (`cac_sheet`: sheet "Kết quả" 12 cột, "Dẫn chứng" 8 cột, "Nguồn", "AI nguyên văn"; giá trị JSON không phải chuỗi được ghi dạng text JSON qua `_o`), `xlsx_mini.py` (bộ ghi), `engine.json` mục `trich.xuat_ket_qua@1` (`tra: truong`, `truong_ra` `tep_json`, `tep_excel`, `so_can_soat`).
- Bộ tham số: `cai_dat_buoc` của `trich.chuan_bi@1` (`bo_tham_so_json`, `bam_bo_tham_so`).

## Việc làm
1. Năng lực mới `trich.doc_excel_ket_qua@1` trong `engine.json` + mã:
   - **Đầu vào:** một tệp `.xlsx` (tệp người dùng tải qua nút). **Cài đặt bước:** `bo_tham_so_json` (bắt buộc), `bam_bo_tham_so` (tùy chọn; có thì kiểm khớp băm).
   - **Đọc:** sheet "Kết quả" và "Dẫn chứng" đúng tên và đúng hàng tiêu đề như `cac_sheet`; giải mã ô theo đúng quy ước `_o` (text JSON ↔ giá trị). Chỉ đọc giá trị ô (shared strings/inline), **ô có công thức → từ chối**. Trần: tệp ≤ 20 MiB, giải nén ≤ 50 MiB, ≤ 2.000 dòng, chống zip bomb và XML entity (không giải DTD/entity).
   - **Kiểm:** mã duy nhất và thuộc bộ tham số; `Kiểu` khớp bộ; tiền chỉ VND (khác → lỗi như hậu kiểm hiện có); `Cần soát` là `true/false`; dẫn chứng trỏ mã có trong "Kết quả". Thiếu dẫn chứng cho ô có giá trị → `can_soat=true` kèm lý do "Không có dẫn chứng trong tệp nạp", không đoán.
   - **Đầu ra:** `tra: truong` **cùng `truong_ra` như `trich.xuat_ket_qua@1`** (`tep_json` chứa `bang_trich_xuat` cùng schema, `tep_excel` = xuất lại bằng `xuat.py`, `so_can_soat`). Ghi nguồn `"nguon": "nap_excel"` trong metadata, bỏ `phan_hoi_ai`.
2. Lỗi hữu hạn tiếng Việt (mã + câu), không phản chiếu nội dung ô.
3. `CHANGELOG.md`, `README.md` gói, `docs/VIEC.md`, phiên bản 0.7.0. Cập nhật `requirements.lock` không cần (không thêm thư viện).

## Test
- **Vòng tròn:** `bang_trich_xuat` DEMO → `xuat.cac_sheet` + `xlsx_mini.write_xlsx` → `trich.doc_excel_ket_qua@1` → `bang` bằng nhau (trừ `phan_hoi_ai`).
- Sửa tay ô Giá trị trong tệp (dựng bằng xlsx_mini) → kết quả mang giá trị mới; sửa thành ngoại tệ → lỗi.
- Tệp sai sheet/tiêu đề, mã lạ, mã trùng, ô công thức, zip bomb, XML có DOCTYPE → lỗi đúng mã.
- Chạy qua `CoreGia` của SDK (như các năng lực hiện có) + `chay_thu_demo`.

## Tự kiểm (theo GIAO-CODEX §lệnh)
```bash
python -B -m kho_tri_thuc_sdk.thu e_trich_xuat/goi/e_trich_xuat
python -B -m pytest e_trich_xuat/tests -q
python -B e_trich_xuat/tests/kiem_doc_lap.py
```
Lệnh nào chưa chạy được trên Mac (ví dụ thiếu wheel Mac của thư viện ghim) thì ghi "chưa chạy được: <lý do>". Ghi "đã kiểm bằng Core giả (CoreGia)". Không commit, không push, không sửa Core/SDK/engine khác/module.

## Giả định tạm
- TX19-1: Admin gắn quy trình **một bước** `trich.doc_excel_ket_qua@1` vào nút `nap_tham_so_hd_excel` / `nap_tham_so_pl_excel` của review_xay_dung, cùng bộ tham số với nút trích tương ứng.
- TX19-2: Người soát chỉ sửa cột "Giá trị", "Đơn vị nguyên văn", "Cần soát", "Ghi chú" và sheet "Dẫn chứng"; cột khác lệch so với bộ → lỗi.

## Vòng 2 (lead, 15/12)
Lead thử: tệp xuất của engine **mở và lưu lại bằng phần mềm bảng tính** (openpyxl, mô phỏng người soát sửa trong Excel/Numbers) → `EXCEL_KHONG_HOP_LE`. Đây là cách dùng chính, phải đạt.
1. Lead đã đặt 2 tệp DEMO trong `e_trich_xuat/tests/du_lieu_tx19/`: `DEMO-luu-lai-openpyxl.xlsx` (lưu lại, không sửa) và `DEMO-sua-gia-tri-openpyxl.xlsx` (ô D2 "Giá trị" của TT-01 đổi thành `DEMO-002`). Không sửa 2 tệp này.
2. Sửa `doc_excel.py` để đọc được tệp do phần mềm bảng tính lưu lại: đường dẫn quan hệ tương đối/tuyệt đối, `docProps`/`styles`/`theme`, thuộc tính thêm trên ô/hàng, ô trống bị lược hoặc có kiểu mà không có giá trị, hàng trống cuối bảng, chuỗi dùng chung có rich text, giá trị số kiểu `n`. Vẫn giữ: từ chối công thức, DOCTYPE, zip bomb, sai sheet/tiêu đề, mã lạ/trùng, ngoại tệ.
3. Test mới: 2 tệp trên nạp đạt; tệp sửa giá trị → TT-01 mang `DEMO-002`, các ô khác bằng vòng tròn.
4. Tự kiểm như trên.
