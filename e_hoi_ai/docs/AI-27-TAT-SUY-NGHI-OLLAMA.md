# PHIẾU CODEX — AI-27 Tùy chọn tắt "suy nghĩ" khi gọi Ollama trên máy (e_hoi_ai 0.14.0 → 0.15.0)

```
Lát: AI-27 — Anh Dũng duyệt 16/12/2026.
Nhánh: codex/ai-27-tat-suy-nghi-ollama    Worktree: ~/Claude/Module-wt/ai-27 (lead tạo từ origin/main 4471312)
Python: lead đặt PATH venv SDK 2.8.0 (~/Claude/Module/.venv-thd/bin). Không mạng, không cài thêm.
Đọc trước: AGENTS.md (gốc), e_hoi_ai/CLAUDE.md, e_hoi_ai/docs/GIAO-CODEX-e_hoi_ai.md.
```

## Căn cứ (lead đo trên Mac của Anh, 16/12/2026, dữ liệu DEMO)
- Ollama trên máy, model `gemma4-64k:latest` (gemma4 31.7B, runner mlx). Model này mặc định **suy nghĩ trước khi trả lời** (Ollama trả trường `message.thinking`).
- Câu ngắn có `format` JSON: mặc định 248 token, 9,4 s; gửi `"think": false` → 17 token, 0,8 s, nội dung JSON như nhau.
- Trích hợp đồng DEMO 37 tham số (review_xay_dung, prompt 12.833 ký tự, khuôn 3.075 ký tự) qua `ai.hoi_theo_yeu_cau@1`: **quá thời hạn 600 s** (3 lần). Gửi cùng thân với `"think": false` trực tiếp tới `/api/chat`: **296 s, JSON hợp lệ đủ 37 mã**.
- Mã hiện tại: `goi/e_hoi_ai/e_hoi_ai/ai_cuc_bo.py` (~dòng 282–305) dựng thân `/api/chat` không có `think`. Cấu hình `local_ai` trong `cau_hinh.schema.json` chỉ có `url`, `timeout_giay` (≤ 600), `additionalProperties: false`.

## Việc làm
1. `cau_hinh.schema.json` → `local_ai` thêm trường tùy chọn **`tat_suy_nghi`** (boolean, mặc định `false`; tiêu đề "Tắt suy nghĩ của model"; mô tả tiếng Việt: chỉ áp dụng khi máy Local AI là Ollama; bật để model trả lời thẳng, nhanh hơn với yêu cầu trích JSON dài).
2. `ai_cuc_bo.py`: khi `loai_api == "ollama"` và gọi `/api/chat` **và** `tat_suy_nghi` bật → thêm `"think": false` vào thân. Không gửi trường này khi tắt cấu hình hoặc khi API kiểu OpenAI (`/v1/...`). Không đổi gì khác (thời hạn, budget Mask, kiểm model, xử lý phản hồi).
   - Phản hồi có `message.thinking` thì **bỏ qua** phần đó, không đưa vào kết quả hay nhật ký (kiểm cả khi không bật cấu hình).
3. **Không** nâng giới hạn 600 s (`timeout_giay`, `gioi_han.thoi_han_giay`) — đó là hợp đồng với Core.
4. Màn cấu hình engine (nếu có trường local_ai trên giao diện): thêm ô chọn tương ứng, nhãn tiếng Việt, mặc định tắt.
5. `CHANGELOG.md`, `README.md` gói, `docs/VIEC.md`, phiên bản 0.15.0, sinh lại kiểm kê/danh mục nếu repo yêu cầu.

## Test (chỉ DEMO, Ollama giả trên 127.0.0.1 hoặc bộ mở giả như test hiện có)
- Bật `tat_suy_nghi` + Ollama `/api/chat` → thân gửi có `"think": false`; tắt hoặc thiếu → không có khóa `think`; API `/v1` → không có khóa `think`.
- Phản hồi giả có `message.thinking` dài → kết quả chỉ lấy `content`, thinking không xuất hiện trong kết quả/nhật ký.
- Schema: `tat_suy_nghi` sai kiểu → cấu hình bị từ chối với thông báo tiếng Việt.
- Cấu hình cũ (không có trường mới) vẫn hợp lệ, hành vi không đổi.

## Tự kiểm
```bash
python -B -m kho_tri_thuc_sdk.thu e_hoi_ai/goi/e_hoi_ai
python -B -m pytest e_hoi_ai/tests -q
python -B e_hoi_ai/tests/kiem_doc_lap.py   # nếu có
```
Ca nào sandbox chặn cổng 127.0.0.1 thì ghi rõ, lead chạy ngoài. Ghi "đã kiểm bằng Core giả (CoreGia)". Không commit, không push, không sửa Core/SDK/engine khác.

## Giả định tạm
- AI27-1: Mặc định tắt để không đổi hành vi bản đang dùng; module bật khi cần (review_xay_dung chế độ Mac bật).
