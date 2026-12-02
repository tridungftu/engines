# VIỆC — danh sách việc duy nhất của project `e_tra_cuu`

Trạng thái dùng một trong: **Chờ làm / Đang làm / Chờ Anh / Chờ Core / Xong** (ghi ngày và bằng chứng).

| # | Việc | Mã yêu cầu | Trạng thái | Ghi chú |
|---|---|---|---|---|
| MAN | Bật màn và thao tác quản trị SDK ≥2.7.0, bản 0.3.0 | Anh/lead giao 02/12/2026, 12:38; 2–4 giờ ƯỚC TÍNH | Chờ Core — 02/12/2026 | Mã MAN đã bật trong manifest: Cấu hình + Trạng thái bài đo, `ghi_bai_do_demo`; kiểm bằng SDK 2.8.0/CoreGia/KttCore giả; 4 ảnh tại `docs/anh-man/`. CLI chuẩn vẫn 0/12/mã 1 do cấu hình/cửa nguồn đã biết. Không có thành phần soạn D2 riêng. PR: **chờ lead mở**; xem biên bản MAN cuối tệp. |
| UI-TC | Màn Cơ bản/Nâng cao, hướng dẫn schema và bỏ xưng hô | Phiếu UI §2/§4; lead giao 21/11/2026, 21:43; 3 giờ ƯỚC TÍNH | Chờ Core — 21/11/2026 | Pytest 1431 passed, UI 37/37, CoreGia 55/55, độc lập mã 0, kiểm kê 142/142; 4 ảnh tại `docs/ui-tc/`. CLI chuẩn 0/12/mã 1; chờ cửa D nạp màn và cửa cấu hình/nguồn DEMO. Xem biên bản UI-TC cuối tệp. PR: **chờ lead mở**. |
| TC-11 | Công cụ thử DEMO ngoài runtime, báo cáo số đo thiếu và chốt cửa thật | Lead giao 15/11/2026, 19:53; sau TC-10; 4 giờ ƯỚC TÍNH | Chờ Core — 15/11/2026 | Công cụ Python + .cmd ASCII, mặc định chạy khô không mạng/ghi bền; adapter giả kiểm bốn tỷ lệ từng model và các chốt an toàn. Cửa thật còn khóa C-TC-06, không có adapter HTTP thực thi đo thật; phép đo thật **CHỜ ANH TỰ CHẠY** sau khi Core công bố đủ cửa. Kết quả kiểm xem biên bản TC-11 cuối tệp. PR: **chờ lead mở**. |
| TC-10 | DEMO toàn tuyến, đáp án/bốn chỉ số, adapter Core, máy sạch offline | Lead giao 15/11/2026, 18:45; sau TC-3…9 và TC-S22; 4 giờ ƯỚC TÍNH | Chờ Core — 15/11/2026 | 38 ca có đáp án riêng chưa duyệt nghiệp vụ; bốn chỉ số DEMO 12/12, 12/12, 6/6, 20/20; pytest 1330 passed, 0 skipped; harness 55/55, Node 30/30; độc lập mã 0, kiểm kê 141/141 tệp. CLI chuẩn 0/12/mã 1 (5 CHUA_CAU_HINH, 7 TC_CHUA_CO_CUA_CORE); chưa đạt cổng chung. Đã kiểm bằng Core giả (CoreGia), chưa Core/RLS/Linux/model thật; không kích hoạt nhóm. PR: **chờ lead mở**. |
| TC-S22 | Chuyển SDK 2.2.0, ngăn/cấu hình/SQL/CoreGia và vai trò AI-12 | Lead giao 15/11/2026, 17:51; xếp trên TC-9; phiếu chưa ghi giờ ước tính TC-S22 | Chờ Core — 15/11/2026 | Đã chuyển runtime/gói/test; pytest 1268 passed, 0 skipped; UI 29/29, hồi quy DEMO 43/43; độc lập mã 0, kiểm kê 38 tệp khớp. CLI chuẩn 0/5 CHUA_CAU_HINH/mã 1 do giới hạn wheel; không cổng thay thế. Xem Cần Core TC-S22 và biên bản cuối tệp. PR: **chờ lead mở**. |
| TC-9 | Màn cấu hình/trạng thái, CAS và bài đo DEMO theo pháp nhân | Lead giao 15/11/2026, 16:33; sau TC-8; 3 giờ ƯỚC TÍNH | Chờ Core — 15/11/2026 | Đã làm đúng 4 tệp mã, kiểm CoreGia/NganBoNho/KttCore giả; chưa kiểm trình duyệt thật. CLI chuẩn vẫn 0/5 CHUA_CAU_HINH/mã 1; số kiểm và giới hạn tại biên bản TC-9 cuối tệp. PR: **chờ lead mở**. |
| TC-7 | Soạn/kiểm chứng Python và Local, nhãn TC-Q14, mâu thuẫn và phụ thuộc nguồn | Lead giao 15/11/2026, 15:16; sửa sau kiểm độc lập KHÔNG ĐẠT từ 15:52; phiếu 5 giờ ƯỚC TÍNH | Chờ Core — 15/11/2026 | Đã sửa 4 lỗi kiểm độc lập trong 2 tệp runtime; thêm 258 ca hồi quy. Tổng 1210 passed, 0 skipped; độc lập mã 0, harness 36/36. CLI chuẩn 0/5 CHUA_CAU_HINH/mã 1. Đã kiểm bằng Core giả (CoreGia)/NganBoNho/Local giả theo protocol; 0 Cloud/model thật. TC-Q14 đã duyệt. PR: **chờ lead mở**; xem biên bản sửa TC-7 mới nhất và Cần Core dưới. |
| 0 | Đọc `_chung\docs\YEU-CAU-CHUNG-ENGINE.md` và `docs\YEU-CAU-VA-HIEN-TRANG.md`; lập kế hoạch lát có giờ ước tính; trình Anh | — | Chờ làm | Kế hoạch phải đối chiếu 3 yêu cầu bắt buộc |
| 1 | TC-0: khảo sát pgvector/unaccent/pg_trgm trên PostgreSQL; chọn và đo model vector | — | Chờ làm | Chỉ đọc, DEMO |
| 2 | TC-2 (phần engine): `phan_loai_tai_lieu@1`, `cat_doan@1` | §1.2 | Chờ làm |  |
| 3 | TC-3/TC-4 (phần engine): `phan_tich_cau_hoi@1`, `xep_hang_lai@1`, `soan_tra_loi@1` | §1.2 | Chờ làm |  |
| 4 | Bộ câu hỏi mẫu nhóm 02 và bài đo chất lượng | §1.3 | Chờ làm |  |
| 5 | Kho tài liệu, `loi_tra_cuu`, quy trình nạp/hỏi | TC-1 | Chờ Core |  |
| 6 | 9 câu trả lời sau (đặc tả §15) | — | Chờ Anh |  |
| TC-P | Lập phiếu giao Codex theo SDK 2.0, chỉ tài liệu | Anh giao 15/11/2026; QĐ 15/11 câu 12 | Xong — 15/11/2026 | `GIAO-CODEX-e_tra_cuu.md`: 12 lát TC-0…TC-11, 45 giờ công ƯỚC TÍNH; TC-P 1 giờ ƯỚC TÍNH ngoài tổng; đề xuất loại `ho_so_tra_cuu` ở cuối tài liệu loại chung; PR: **chờ lead mở** |
| TC-0 | Khung SDK 2.0 + Ngan/cấu hình + kiểm độc lập | Lead giao 15/11/2026, 12:17; phiếu TC-0 §4 | Chờ Core — 15/11/2026 | Đã làm đủ phạm vi 5 tệp mã; pytest/độc lập đạt. CLI SDK 2.0 trả 1 vì 0 demo, chưa đạt cổng chung; xem biên bản dưới. PR: **chờ lead mở** |
| TC-1 | Contract hồ sơ và chỗ nối dữ liệu | Lead giao 15/11/2026, 12:36; TC-Q13 đã duyệt chiều 15/11 | Chờ Core — 15/11/2026 | Hoàn thành schema/tài liệu/test trong phạm vi TC-1; 192 passed, độc lập mã 0, CLI mã 1 vì 0 demo. Giữ khung đến TC-2 theo lệnh mới nhất; chưa đạt cổng chung/nghiệp vụ. PR: **chờ lead mở** |
| TC-2 | Nhận JSON, kiểm nguồn/quyền/phạm vi, ghim cấu hình và snapshot Core | Lead giao 15/11/2026, 12:51; phiếu TC-2 §4 | Chờ Core — 15/11/2026 | Đã làm đúng 3 tệp mã; 315 passed, 0 skipped; độc lập mã 0; harness 5/5 ĐẠT. CLI SDK gốc 0/5 ĐẠT, mã 1 do CHUA_CAU_HINH. Đã kiểm bằng Core giả (CoreGia), chưa chứng nhận quyền Core thật. PR: **chờ lead mở** |
| TC-3 | Cắt Điều/Khoản/bảng, giữ nguyên nguồn/offset/vị trí; đóng ba nợ TC-2 | Lead giao 15/11/2026, 13:33; phiếu TC-3 §4 | Chờ Core — 15/11/2026 | Đã làm 3 tệp TC-3 + kiem_dau_vao.py cho nợ TC-2 (4 tệp mã); 457 passed, 0 skipped; độc lập mã 0; harness 9/9 ĐẠT. CLI SDK chuẩn 0/5, mã 1 do CHUA_CAU_HINH. Đã kiểm bằng Core giả (CoreGia); chưa chứng nhận quyền Core thật. PR: **chờ lead mở** |
| TC-4 | Chuẩn bị bốn tác vụ Local AI, snapshot/map/khuôn/chuyển tiếp/ngân sách | Lead giao 15/11/2026, 14:11; phiếu TC-4 §4 | Chờ Core — 15/11/2026 | Đã làm đúng 3 tệp mã; 548 passed, 0 skipped; độc lập mã 0, harness 13/13 ĐẠT. CLI chuẩn 0/5 do CHUA_CAU_HINH/mã 1; còn giới hạn SDK chặn tham số trước handler. Đã kiểm bằng Core giả (CoreGia), consumer AI-2/Local giả trong tests, 0 Cloud. PR: **chờ lead mở** |
| TC-5 | Hậu kiểm Local, phân loại tám nhóm/ranh giới và hàng chờ có lý do | Lead giao 15/11/2026, 14:34; phiếu TC-5 §4 | Chờ Core — 15/11/2026 | Đúng 3 tệp runtime; 674 passed (126 TC-5), 0 skipped; độc lập mã 0, harness 24/24 ĐẠT. CLI chuẩn 0/5 CHUA_CAU_HINH/mã 1. Đã kiểm bằng Core giả (CoreGia); giới hạn kiểm metadata của AI-2 giữ kết quả ở hàng chờ, chưa nghiệm thu pipeline/model thật. PR: **chờ lead mở** |

| TC-6 | Hậu kiểm câu hỏi/hàm/ý định/thực thể và xếp hạng Local | Lead giao 15/11/2026, 14:34; sau TC-4, 4 giờ ƯỚC TÍNH | Chờ Core — 15/11/2026 | Đã làm đúng 3 tệp mã; 688 passed, 0 skipped; độc lập mã 0, harness 17/17. CLI chuẩn 0/5 CHUA_CAU_HINH/mã 1. Đã kiểm bằng Core giả (CoreGia), Local giả theo protocol, 0 model/provider thật; chưa chứng nhận RLS. PR: **chờ lead mở** Sau gộp TC-5 ngày 15/11/2026: 814 passed, 0 skipped; harness 28/28; độc lập mã 0; CLI vẫn 0/5 CHUA_CAU_HINH/mã 1; xem biên bản việc gộp dưới đây. |

**Phạm vi sau TC-P (15/11/2026):** các mã TC ở dòng 1–5 của bảng cũ là mã lịch sử từ DAC-TA §14, không phải lát code mới. Dùng bảng §3 của `GIAO-CODEX-e_tra_cuu.md` làm phiếu giao mới: TC-0 = khung SDK 2.0 + Ngan/cấu hình + kiem_doc_lap + KHAI-SDK-2.1; khảo sát PostgreSQL/kho/cache/SDK JS/nạp hàng loạt vẫn thuộc Core. Tại thời điểm TC-P chưa giao hoặc làm TC-0…TC-11; cập nhật TC-0 ở dưới. Tại TC-P không có `ma-nguon/`, `goi/`, `tests/`, quyết định cuối/phiếu riêng trong worktree; không tạo chúng ở TC-P. TC-0 đã tạo goi/tests, tiếp tục không tạo ma-nguon.

**Quyết định cập nhật 15/11 chiều:** TC-Q13 đã duyệt loại `ho_so_tra_cuu`, mở
TC-1; TC-Q01…15 theo cột đề xuất, trừ TC-Q06 tiếp tục **không tự xóa**.
TC-Q14 đã chốt Xanh chỉ Python tầng 1 đủ điều kiện, mọi câu LLM soạn tối đa Vàng.
TC-Q09 là duyệt cách rà nghiệp vụ trước khi chốt danh mục chi tiết, không mặc
nhiên duyệt mọi loại hoặc bật nhựa/điện. Bảng chọn duy nhất tại phiếu §5.2 vẫn
là nơi theo dõi; các dòng “chưa duyệt” trong biên bản TC-P/TC-0 dưới đây là lịch sử.

**Kiểm TC-P:** theo ngoại lệ riêng của lát chỉ tài liệu, không áp dụng ba lệnh engine AGENTS.md §5 khi chưa có gói/tests. Kiểm 12/12 khối lệnh §4 bằng regex Anh yêu cầu (fence mở ``` trơn), đủ TC-0…TC-11, không trùng, tổng giờ bảng = 45; `git diff --check` không lỗi. SDK 2.0.0 cài offline trong `.venv`, SHA-256 wheel khớp SHA256SUMS.txt. Chỉ kiểm tài liệu và đọc mã SDK, **chưa chạy engine/CoreGia**. Không commit/push; không tạo `goi/`, không sửa nguồn cũ.

## Cần Core (chuyển lead Core qua Anh)

### Cập nhật UI-TC — 21/11/2026

- **Cửa D / C-TC-01:** nạp hai màn theo `goi/e_tra_cuu/KHAI-SDK-2.1.json`,
  kiểm quyền `admin_core` và `xem_dot_kiem_theo_phap_nhan` tại Core. Khai này
  chỉ còn dự kiến màn/quyền; không khôi phục ngăn RAM hoặc schema ngăn cũ.
  SDK 2.2.0 chưa nhận khóa màn nên không đổi `engine.json`.
- Ô JSON chung của Core cần hiện `title`/`description`/`examples` (kể cả
  trường lồng nhau), mẫu đầy đủ và cấu trúc gốc đã bổ sung. Core phụ trách
  kiểm ngay khi nhập/chèn mẫu/định dạng lại khi chưa nạp được màn engine.
- Tiếp tục **C-TC-01/02/05**: CLI chuẩn cần cửa chính thức nạp cấu hình DEMO,
  quyền và tệp con; không tự tạo cấu hình hoặc nới kiểm quyền trong runtime.
- UI-TC không cần thao tác quản trị, kiểm kết nối hoặc bí mật; cửa E/F
  không phát sinh cho lát này. Không có yêu cầu mới chờ Anh.

### Cập nhật TC-11 — 15/11/2026

- **C-TC-06 mới, chặn đo thật:** hợp đồng public cho công cụ đo qua cửa chung:
  discovery đúng ID/runtime/version/context của ba họ model và embedding
  tiếng Việt lead chọn; tokenizer đếm đầy đủ khung trước gửi; nguồn DEMO/
  danh mục/prompt/cấu hình ghim; ghép chuỗi/tệp con/quyền; nộp/đối soát lượt
  bằng mã tương quan; đọc JSON/số đo không cắt; giữ báo cáo tại Core.
  API-CORE-v1 §5 đã có chạy nút module nhưng chưa đủ hợp đồng các phần này;
  API-ENGINE-v1 là cửa engine nhận việc, không tự dùng để nộp bài đo.
  `cong-cu/thu_tra_cuu_that.py::CoreThat` hiện từ chối đúng
  `TC_CHUA_CO_MOI_TRUONG_THU` **trước mạng/nhập khóa**. Không có adapter HTTP
  thật hoặc đường bỏ chốt; không sửa Core/Hỏi AI để làm bù. Hợp đồng seam
  giả và yêu cầu lead nối sau ở `docs/TC-11-ADAPTER.md`.
- **C-TC-03/04, L-TC-01/02 vẫn chờ:** RLS/cache/mọi nguồn/ba tầng/202/K5/
  trang trích dẫn/UI host thật; PostgreSQL/extension và tải riêng 20 đồng
  thời/150 người thuộc lead Core. Công cụ chỉ nhận biên bản có băm, thiếu để
  chưa kiểm. Không suy tải/model/ngưỡng từ một lượt hoặc từ CoreGia.
- **Bộ đo:** TC-10 ghim 38 ca hiện chưa duyệt nghiệp vụ. Bốn tỷ lệ chấm từng
  model; ba tác vụ cắt đoạn/vị trí, câu hỏi/hàm và xếp hạng cần lead ghim thêm
  đáp án `du_lieu` đầy đủ trước phép đo thật. Thiếu để chưa đo; runtime thiếu
  token/thời gian/số đoạn/ứng viên để null + lý do. Ký tự/4 không là token đo.
- Không phát sinh câu hỏi mới chờ Anh. Bảng chọn duy nhất vẫn phiếu §5.2:
  TC-Q08/15 chưa có số đo thật; TC-Q06 giữ **không tự xóa**. Không chốt model,
  ngưỡng hoặc kích hoạt nhóm. Đã kiểm bằng Core giả (CoreGia)/adapter giả;
  phép đo thật **CHỜ ANH TỰ CHẠY**; Linux/trình duyệt thật chưa kiểm.

### Cập nhật TC-10 — 15/11/2026

- **C-TC-01/02/05, còn chặn cổng chuẩn:** `chay_thu_demo` hiện có **12 ví
  dụ** đủ tám năng lực: năm ví dụ nhận cũ + bảy ví dụ có snapshot/AI/tệp con
  thật. CLI `thu` chuẩn trả 0/12, mã 1; năm `CHUA_CAU_HINH`, bảy
  `TC_CHUA_CO_CUA_CORE`. Cần cửa chính thức nạp cấu hình DEMO, quyền nguồn,
  tệp con/metadata/băm và pháp nhân; lead review loader đóng băng ở
  `tests/vi_du_cong_chuan_tc_10.py` cùng fixture trong gói. Không sửa API v1,
  SDK hoặc thêm default runtime để làm xanh. Harness cùng 12 ví dụ đạt đủ;
  55/55 là hồi quy bổ sung, không thay cổng chuẩn.
- **C-TC-03/04:** `tests/core_hop_dong_tc_10.py` mô phỏng hợp đồng dừng tầng
  1/2, tầng 3 nền 202, cache đúng thực thể/pháp nhân/phạm vi, kiểm quyền
  **mọi** nguồn, sự kiện phiên bản/đổi nhóm/duyệt/công bố/thu quyền/hiệu lực,
  nút `bo_qua_cache`, không cache câu phụ thuộc thời điểm. Nguồn ngoài quyền
  bị lọc trước đọc nội dung/dựng AI; M9/07 luôn Local. Đây chỉ adapter test;
  **Core thật/RLS/cache/K5/runner/HTTP nghiệp vụ chưa kiểm**. Core cần chạy
  lại trên dịch vụ thật trước nghiệm thu; engine không làm bù các phần này.
- **C-TC-05:** đã kiểm hai ca bootstrap stdin/MayChuGia HTTP loopback thật:
  thiếu cấu hình/cửa nguồn từ chối đúng, không nộp kết quả XONG giả. Mất
  lease/hủy/mất ACK/ChuaRo được kiểm qua CoreGia; chưa chứng nhận log/lease
  hoặc truyền quyền tệp con trên Core thật. Không có phép đo thật thì giữ
  trạng thái chưa kiểm.
- **L-TC-02 / TC-Q15:** quyết định nguyên tắc đã duyệt; bộ 38 ca do Codex
  tạo **chưa được nghiệp vụ duyệt**, chưa phải bộ nghiệm thu. Cần lead/Anh
  duyệt bộ nguồn/đáp án nhóm 02 và đo model/ngưỡng theo TC-11 trước bật nhóm.
  Các điểm 0.95/ngưỡng 0.8/0.9 ở fixture chỉ mô phỏng; không accuracy hoặc
  ngưỡng thật. Không kích hoạt nhóm 05 nhựa/điện hoặc nhóm nào khác.
- **Môi trường:** venv sạch Windows chỉ SDK đã cài offline/import riêng/
  không bytecode; CLI vẫn lỗi như trên. Không có WSL/Linux nên **chưa kiểm
  Linux**; Git Bash chỉ kiểm cú pháp `.sh`. Harness/pytest có dependency test
  đã ghim chạy riêng. Trình duyệt Core thật, model, vector, tải 20/150 người
  và lưu bền chưa kiểm. TC-Q06 tiếp tục không tự xóa.

### Cập nhật TC-S22 — SDK 2.2.0, 15/11/2026

Mục này thay các nhận định ngăn/cấu hình tạm SDK 2.0 trong biên bản lịch sử.
Ngăn và cấu hình SDK 2.2.0 đã dùng thật trên CoreGia; chưa kiểm Core thật.

- **C-TC-01 / CLI DEMO, còn chặn nghiệm thu:** `thu.main()` tạo `CoreGia()`
  rỗng; `chay_thu_demo()` chỉ nạp `tep_demo` chính và truyền `tham_so`, không
  gọi `dat_cau_hinh` hoặc có fixture cấu hình/pháp nhân/quyền nguồn/tệp con.
  Năm ví dụ gốc giữ nguyên, đều `CHUA_CAU_HINH`, mã 1. Không đưa tham chiếu
  DEMO giả vào default schema, không tiêm Core giả vào runtime hoặc thay CLI.
  Cần SDK cấp cách khai/nạp cấu hình DEMO hợp lệ qua cổng chuẩn; nguồn/quyền
  bên dưới vẫn cần C-TC-02/03. Harness 43/43 chỉ là hồi quy, không nghiệm thu.
- **C-TC-01 / kiểu ngăn:** wheel chỉ nhận `van_ban,so,so_tien,ngay,thoi_diem,
  co_khong`; không nhận `json`/`tep` như bản đề nghị 2.1. `chi_so`/`bao_cao`
  của bài đo chuyển thành JSON có kiểm trong `van_ban`/SQL text, UI giải mã
  có trần. Ngăn vẫn là ngăn SDK thật, không fallback. Đề nghị SDK/Core xác
  nhận kiểu cấu trúc/tham chiếu trong bản sau; không chặn code hiện tại.
- **C-TC-01 / phiên bản cấu hình:** `viec.cau_hinh` là bản chụp đã kiểm nhưng
  `Viec` chưa công khai `phien_ban_cau_hinh`. Không dùng thuộc tính private
  của SDK; snapshot nội bộ để `row_version=null`, ghim giá trị/băm. Không bịa
  phiên bản CAS. Cần public phiên bản cùng snapshot; CAS bài đo không bị ảnh hưởng.
- **C-TC-01/03 / UI:** `giao_dien_quan_tri` chưa thuộc tập khóa manifest SDK
  2.2.0. Hai màn vẫn ở ui/ dùng KttCore.engine của chính engine; khai dự kiến
  giữ trong LUU-TRU/TC-S22/KHAI-SDK-2.1.json, không khai sai vào engine.json.
  Cần cơ chế nạp màn/quyền `xem_dot_kiem_theo_phap_nhan`, CAS cấu hình và
  host gắn phạm vi thật mỗi doc/tim. UI không gửi pháp nhân trong khoa/loc
  và kiểm pháp nhân trả về; không cấp Admin toàn engine cho user.
- **C-TC-01/03 / cursor:** CoreGia 2.2.0 dùng offset, chưa gắn cursor với
  bảng/loc/pháp nhân như cổng tạm. Truy vấn vẫn áp pháp nhân của việc nên
  không đọc chéo. Test giữ kiểm cô lập và báo đúng giới hạn tái dùng cursor;
  không giả CoreGia đã từ chối cursor chéo. Cần xác nhận Core/host thật.
- **C-TC-02/03/04/05:** cửa nguồn `doc_quyen`, quyền tệp con xuyên bước,
  danh mục/hàm/binding/ngưỡng/hiệu lực/RLS thật, cache/K5 và điều phối ba
  tầng vẫn như trước. Adapter quyền/tệp con chỉ ở tests. Thiếu cửa runtime
  từ chối, không coi tep_id/băm/cờ caller là quyền.
- **L-TC-01:** phần chặn nhầm metadata của Hỏi AI đã được kiểm lại với
  consumer 0.12.0/AI-12; bốn tác vụ có annotation và ca đúng/sai qua Local
  giả. Quote ngoài map vẫn bị TC từ chối; chưa đo chất lượng model thật.
- Không phát sinh câu mới chờ Anh. TC-Q06 tiếp tục không tự xóa/không tự
  đặt hạn giữ. Không sửa SDK/Core/_chung hoặc mã engine khác.


### Bổ sung từ TC-9 — 15/11/2026

- **C-TC-01:** nạp hai ES module bằng KttCore thật, đối chiếu giao thức
  `.cau_hinh.doc/luu` với `{gia_tri,phien_ban_cau_hinh}`, CAS tạo lần đầu
  phiên bản null; schema/sự kiện đổi cấu hình/ngăn bền/migration/audit còn chờ.
  CLI SDK 2.0 vẫn thiếu ngăn/cấu hình, không tự nạp DEMO ở runtime để làm xanh.
- **C-TC-01/03:** quyền đề nghị `xem_dot_kiem_theo_phap_nhan` trong bản khai
  SDK 2.1 cần Core thực thi cho user được phép xem từng pháp nhân. **Không
  đổi thành admin_core để mở toàn bộ bài đo.** Core chưa hỗ trợ phải từ chối
  mở màn. Core cấp ngữ cảnh host, kiểm quyền mỗi doc/tim và cursor gắn
  bảng/loc/pháp nhân; UI không tự xác thực bằng mã/băm/dropdown.
- **C-TC-01/03:** seam `ghi_bai_do_demo` và `trang_thai.py` chỉ được test gọi
  thuần/handler riêng trong tests. Chưa có cửa quản trị SDK 2.1 thật; không
  đăng ký API/năng lực mới, chưa tích hợp ghi bài đo thật. Core phải kiểm
  danh tính/quyền/provenance/báo cáo tệp và gọi seam qua cửa chung khi có.
- Đã kiểm bằng Core giả (CoreGia)/NganBoNho/KttCore giả, chưa kiểm trình
  duyệt thật/Core thật/RLS/Linux/độ chính xác model. Không có câu hỏi mới
  chờ Anh; TC-Q06 tiếp tục không tự xóa. Ngăn RAM mất khi khởi động lại.

- Cổng engine chung: API HTTP v1, webhook, bộ cài engine từ thư mục/gói riêng (bỏ tiền tố `kho_tri_thuc.engines.`), K1–K5.
- Màn Chạy thử chung và màn cấu hình dựng từ schema; nạp giao diện quản trị của engine.
- Gỡ mã riêng của engine này khỏi Core (danh sách: `_chung\docs\YEU-CAU-CHUNG-ENGINE.md` mục 9).

### Bổ sung từ TC-P — 15/11/2026

- **C-TC-01:** SDK 2.1 ngăn/cấu hình/UI và CLI/CoreGia nạp cấu hình/tệp DEMO. Mẫu NGAN-0 đã có; TC-0 chép nguyên hai tệp, so băm CRLF→LF; RAM không phải lưu bền. Cấu hình đúng khóa `{}`; không `cau_hinh_may`/`kho_tam` cũ.
- **C-TC-02:** cửa chung ghép nguồn nhiều bước và cấp quyền tệp con xuyên bước/ACK, điều phối nhánh OCR/Local/TX. Runtime thiếu thì từ chối; không tự gọi engine/CSDL/đường máy. Chưa chứng minh runner 2.0 có fan-in.
- **C-TC-03:** danh mục/hàm/bằng chứng duyệt và ngữ cảnh thời điểm/quyền tin cậy; RLS pháp nhân + nhóm + người trước khi nguồn tới engine/AI. Băm/cờ tự khai không chứng minh quyền. Phạm vi M9/07 chỉ Local do Core thực thi; test CoreGia không chứng nhận quyền thật.
- **C-TC-04:** Kho tài liệu/pgvector/tìm lai/cache và hết hạn khi nguồn/duyệt/công bố/quyền đổi, K5/ba tầng/SDK JS thuộc Core. Engine chỉ trả kết quả/nguồn/thực thể/cờ; không lập kho thứ hai hoặc tuyên bố cache/K5 đã lưu.
- **C-TC-05:** SDK log an toàn, giới hạn loại riêng, lease/lỗi trần. Đã đọc wheel: `Viec.mo_tep` dùng trần tệp chung của bước; phiếu khai 20 MiB và tự kiểm JSON chính 1 MiB, không sửa private SDK. Tách trần từng tệp chỉ là đề nghị SDK sau này, không cần lách cổng hiện tại.

- **L-TC-01/02:** lead giao bổ sung embedding Local của Hỏi AI, nguồn vị trí/bảng OCR, Trích xuất trường mục tiêu và adapter bằng chứng đã duyệt; phân định dịch vụ Kho tài liệu theo G14, cấp bộ câu hỏi/đáp án DEMO nghiệp vụ. TC không sửa các engine khác.
- Chi tiết cửa/chặn/làm tạm: phiếu §5.1. Đề xuất `ho_so_tra_cuu` **chưa duyệt**, không tạo schema ở TC-P. Chưa có số đo model/context/chất lượng hay kiểm Core thật; công cụ thử thật ở lát cuối TC-11 do Anh tự chạy.

### Bổ sung từ TC-2 — 15/11/2026

- **C-TC-01:** nay có 5 `chay_thu_demo` thật, không còn 0 demo. CLI SDK gốc
  chạy 5 ví dụ đều `CHUA_CAU_HINH`/mã 1 vì chưa có cửa nạp ngăn/cấu hình.
  `tests/chay_demo_voi_core_gia.py` nạp NganBoNho + cấu hình DEMO và đạt 5/5;
  đề nghị lead review cổng bổ sung theo phiếu §2.5. Không thay kết quả CLI chuẩn.
- **C-TC-02/03:** seam `app.cua_nguon.doc_quyen(viec_id)` mới ở biên dependency,
  **chưa phải API SDK/Core thật**. Chỉ tests gắn adapter cấp giấy độc lập theo
  việc/request/task, ngữ cảnh và từng ref/nguồn; runtime thiếu cửa trả rõ
  `TC_CHUA_CO_CUA_CORE`. Cần Core đối chiếu quyền sống mỗi lần mở tệp, dữ liệu
  danh mục/hàm/duyệt/hiệu lực, cấp tệp con xuyên bước và vòng đời/ACK snapshot.
  Giấy cấp/băm/cờ caller không chứng nhận RLS thật. Định dạng seam ở README.
- **C-TC-05:** manifest 20 MiB; engine tự chặn JSON chính 1 MiB, 20 MiB/tệp con,
  tổng 64 MiB, quy đổi lỗi đọc 413 và kiểm sâu loại riêng. Tệp con 20 MiB đã
  chạy bằng `Viec.mo_tep` thật trên adapter CoreGia; không sửa trần/private SDK.
  Biên handler giữ hủy/mất lease/ChuaRo, chặn lỗi bất ngờ chứa dữ liệu trước
  traceback SDK. Log/lỗi/lease ở tầng SDK ngoài handler vẫn cần Core/SDK xử lý.
- Không phát sinh câu hỏi mới cần Anh. TC-Q06 tiếp tục không tự xóa. Không
  triển khai kho/chỉ mục/cache/SQL/AI hoặc phần Core/engine khác để bù cửa thiếu.

### Bổ sung từ TC-4 — 15/11/2026

- **C-TC-01:** CLI SDK gốc vẫn thiếu cấu hình/ngăn/tệp con xuyên bước, 0/5
  `CHUA_CAU_HINH`, mã 1. Harness bổ sung nay 13/13, không thay cổng chuẩn;
  cần lead review §2.5, không tự nạp DEMO ở runtime để làm xanh.
- **C-TC-02/03:** Core ghim nguyên phong bì `dau_vao` vào giấy cấp cho bước
  chuẩn bị; giữ scope/ngữ cảnh/quyền sống của snapshot/gốc/OCR xuyên bước và
  ACK/vòng đời tệp kể cả việc hủy. Snapshot `cho_ai` ghim toàn nguồn/danh mục/
  cấu hình/prompt/khuôn/ngữ cảnh/map; chuyển tiếp chỉ ref/băm. Core chọn nhánh
  bỏ AI cho tầng 1 Python hoặc thiếu bằng chứng; không dựng phản hồi AI giả.
- **C-TC-05 / SDK 2.1 §7.3:** SDK kiểm required/enum/độ dài tham số trước
  handler. Thiếu hẳn prompt/tác vụ, tác vụ ngoài enum hoặc quá trần khai báo
  trả `CAI_DAT_BUOC_KHONG_HOP_LE`, chưa thể đạt mã riêng THIEU_PROMPT/
  TC_SAI_GIAI_DOAN/ngân sách ở cửa SDK. Handler kiểm đúng mã nghiệp vụ;
  prompt trắng qua SDK trả THIEU_PROMPT. Giữ nguyên manifest/private SDK.
- **L-TC-01, C-TC-02/04:** Hỏi AI/Core thực thi Local-only; kiểm token/context
  thật theo model được chọn, giới hạn đầu ra/reasoning. TC-4 chỉ đo ký tự/
  bytes, token thực null/chưa đo; không coi đủ context hoặc chất lượng thật.
  TC-5…7 phải tự kiểm quote/map/nguồn/thực thể/đơn vị, không tin riêng cờ
  AI-2; chữ nhãn kỹ thuật trong ngữ cảnh không là bằng chứng nguồn.

### Bổ sung từ TC-5 — 15/11/2026

Theo các mã cửa và **một bảng chọn duy nhất** của phiếu §5; không lập bảng
câu hỏi mới. Anh đã duyệt hướng TC-Q02/03/09/10/11 theo cột đề xuất ngày
15/11 chiều. TC-Q09 vẫn yêu cầu rà danh mục chi tiết trước áp dụng thật;
không coi đã bật nhựa/điện hoặc đã đo ngưỡng. TC-Q06 giữ **không tự xóa**.
Không phát sinh câu cần Anh quyết mới trong TC-5.

| Mã ở phiếu §5 | Cần Core / lead và bằng chứng TC-5 | Làm tạm / giới hạn |
|---|---|---|
| C-TC-01/05 | CLI 2.0 chưa nạp Ngan/cấu hình/tệp con; chạy thật vẫn 0/5 CHUA_CAU_HINH, mã 1 | Harness ngăn/quyền giả 24/24, cần lead review cổng §2.5; không thay kết quả CLI hoặc sửa SDK |
| C-TC-02/03 | Cấp nguyên yêu cầu AI độc lập phản hồi và provenance `nguon_ai` theo việc; tệp snapshot/gốc/OCR/bộ quy tắc phải có quyền sống xuyên bước và ACK/vòng đời | Seam tests `doc_quyen` thêm `yeu_cau_ai`, `nguon_ai`; thiếu trả TC_CHUA_CO_CUA_CORE. Tự dựng lại request/hash/map/khuôn, không tin caller/model/cờ đã lọc |
| C-TC-03, L-TC-02 | Core cấp bộ quy tắc ghim theo ref+băm cấu hình: bên ký/CP–TNHH, dấu hiệu loại, quan hệ đối tượng/công trình/tài sản, phạm vi phép đo; danh mục trạng thái đúng | Bộ miền phiên bản 1 mô tả ở README, kiểm đóng bằng Python; chỉ fixture DEMO, không có bộ nghiệp vụ mặc định. So khớp dấu hiệu không là nghiệm thu ngữ nghĩa/accuracy thật |
| L-TC-01, C-TC-02 | AI-2 0.5.0 kiểm mọi lá `du_lieu` như giá trị phải ở nguyên văn: mã/điểm/offset/boolean phân loại bị DU_LIEU_NGOAI_TRICH_DAN dù quote nguồn đúng | Ca nối consumer thật/Local giả giữ nguyên `khong_thay_can_cu`; TC-5 trả hàng chờ THIEU_CAN_CU. Lead Hỏi AI/Core cần rà phân biệt metadata và giá trị nghiệp vụ; không sửa Hỏi AI hoặc làm phản hồi thành công giả |
| C-TC-04 | Core duyệt/xếp/chuyển cả bộ/ghi nhật ký và tạo K5; kiểm quyền pháp nhân/nhóm/người | TC-5 chỉ đề xuất, luôn can_duyet; không ghi ngăn/cây kho/danh mục/K5. CoreGia không chứng nhận RLS hoặc nghiệp vụ đã kích hoạt |

### Bổ sung từ TC-6 — 15/11/2026

- **C-TC-01:** CLI chuẩn chạy đủ 5 ví dụ nhưng 0/5 ĐẠT, `CHUA_CAU_HINH`,
  mã 1. Cổng bổ sung §2.5 nay 17/17 DEMO; cần lead review, không thay cổng
  chuẩn và không tự nạp cấu hình DEMO vào runtime.
- **C-TC-02/03:** Core cấp `dau_vao` nguyên phản hồi Local và quyền sống của
  snapshot/gốc/OCR xuyên bước. TC-6 tái dựng nguyên yêu cầu TC-4, đối chiếu
  băm/prompt/khuôn/map/tác vụ/ngữ cảnh. Cửa này vẫn chỉ adapter CoreGia;
  runtime thiếu trả `TC_CHUA_CO_CUA_CORE`.
- **C-TC-03 — quy ước phân giải cần lead/Core review:** giấy cấp ngoài payload
  có `phan_giai_cau_hoi={bam_cau_hoi,thuc_the,y_dinh,can_lam_ro,ham}`. Core
  cấp danh mục thực thể đúng quyền/đủ câu hỏi, bộ ý định có cụm từ/cờ thời điểm;
  binding tham số thực thể/ngữ cảnh/tập giá trị, ý định được phép cho từng
  hàm, trạng thái module và mốc công bố. Định dạng chi tiết và giới hạn ở
  README gói. Chưa là API Core/SDK thật, không tin model tự khai metadata.
  Kiểm literal bảo thủ: thiếu/đa nghĩa cần làm rõ, chưa chứng minh hiểu ngữ
  nghĩa tổng quát hoặc chất lượng AI. Core phải đánh dấu tham chiếu chưa
  phân giải; thiếu căn cứ không chọn bừa hợp đồng/khoản vay.
- **C-TC-03/04:** RLS pháp nhân/nhóm/người phải lọc trước ứng viên vào engine/
  AI; giả lập lọc/tệp con không chứng minh RLS thật. Module chưa chạy hiển
  thị chờ, Core chọn tầng 2; engine chỉ đề xuất hàm. Câu có 0 ứng viên rẽ
  nhánh từ hồ sơ `da_nhan` không AI. Xếp hạng ghim cờ thời điểm Core, xuất
  nguyên tập nguồn/thực thể/phạm vi/hàm/phiên bản/mốc cho Core quản cache;
  câu thời điểm không tái dùng bản đầu, TC-Q06 tiếp tục không tự xóa.
- **C-TC-05/L-TC-01:** log an toàn/lease/ACK và token/context/model thật vẫn
  chờ Core/Hỏi AI; TC-6 không sửa SDK hoặc chạy model/provider thật. Các
  bộ đếm token TC-4 giữ null/chưa đo, không thay bằng số giả.
- Không phát sinh câu cần Anh quyết định thêm; không mở Core/SQL/kho/cache
  hoặc sửa TC-5 (phan_loai.py/quy_tac_nhom.py).

### TC-0 — biên bản bàn giao ngày 15/11/2026

**Kết luận: Chưa đạt cổng kiểm chung AGENTS.md §5** — đã hoàn thành khung được
lead giao, nhưng CLI SDK 2.0.0 trả mã 1 khi `chay_thu_demo=[]` theo yêu cầu TC-0.
PR: **chờ lead mở**; không commit/push.

Đã làm đúng 5 tệp mã: `__init__.py`, `chay.py`, `ngan.py`, `cau_hinh.py`,
`cau_hinh.schema.json`. Metadata/tài liệu: engine.json 2.0, KHAI-SDK-2.1.json,
README/CHANGELOG/NGUON/requirements.lock. Không tạo ma-nguon; không sửa nguồn cũ,
Core/SDK, mẫu chung, hợp đồng chung hoặc phiếu giao.

- Hai mẫu chép nguyên bytes; SHA-256 sau CRLF→LF khớp (xem NGUON).
- Một ngăn RAM được gắn khi thiếu app.ngan; giữ ngăn SDK có sẵn, cảnh báo RAM
  stderr đúng một lần. Không cấu hình/sổ/cache bền hoặc mạng ngoài/Cloud.
- Cấu hình qua ngăn khóa {}; thiếu không tạo default; sai trả lỗi Việt an toàn.
  Default chỉ trên bản sao; ngưỡng chưa đo không tự có số đẹp; schema cấm trường thừa.
- Stub nội bộ nhận tep JSON → khai truong.trang_thai van_ban, luôn CHUA_LAM,
  không nộp kết quả giả. Không có quy trình người dùng phụ thuộc stub.
- KHAI-SDK-2.1 có cau_hinh/dot_kiem, khóa/unique/phạm vi/trường và hai màn dự kiến;
  chưa triển khai UI (TC-9), không đưa khóa SDK 2.1 vào manifest.
- Stub và cổng cấu hình **đã kiểm bằng Core giả (CoreGia)**. Handler kiểm cấu hình
  chỉ trong tests, runtime stub giữ nguyên. Hợp đồng CAS/unique/rollback, hai luồng
  lấy hoặc tạo, pháp nhân từng lệnh, không đọc/cursor chéo kiểm trực tiếp bằng
  NganBoNho; không gọi đó là ngăn của CoreGia 2.0 hoặc chứng nhận RLS thật.
- Bộ quét AST phát hiện import Core/engine khác, socket/kênh cũ, bytecode/liên kết,
  mã thoát 0/1; symlink được kiểm bằng giả lập cờ, chưa tạo symlink Windows thật.
- Test chặn kết nối mạng; kiểm điểm vào gọi app.chay khi chưa cấu hình, không ghi
  bền. Môi trường Windows/Python 3.13.14, pytest 9.1.1 có sẵn qua venv, SDK 2.0.0
  cài offline, wheel khớp SHA256SUMS. Chưa chạy Linux/Core thật/UI/nghiệp vụ.

Kết quả thật lần kiểm cuối, PYTHONUTF8=1, PYTHONDONTWRITEBYTECODE=1:

```text
.venv/Scripts/python -B -m kho_tri_thuc_sdk.thu e_tra_cuu/goi/e_tra_cuu
Đang lưu tạm trong bộ nhớ; khởi động lại sẽ mất hạn mức/dấu chống trùng
Phiếu chưa có ví dụ chay_thu_demo.
Mã thoát: 1

.venv/Scripts/python -B -m pytest e_tra_cuu/tests -q
.......................................................................  [100%]
71 passed in 0.28s
Mã thoát: 0; 0 skipped

.venv/Scripts/python -B e_tra_cuu/tests/kiem_doc_lap.py
[ĐẠT] Gói độc lập; không import cấm, bytecode hoặc liên kết.
Mã thoát: 0
```

0/0 ví dụ = **chưa kiểm nghiệp vụ**, không diễn giải thành 0/0 ĐẠT.
Phiếu được SDK kiểm hợp lệ khi nạp, pytest cũng kiểm trực tiếp `kiem_phieu=[]`.
Đã đọc `thu.main` của wheel xác nhận nhánh không có demo trả 1, không phải lỗi
cấu hình, handler hoặc lỗi phiếu. `git diff --check` không lỗi.
Lượt kiểm đầu chỉ lấy mã thoát của lệnh cuối PowerShell nên đã báo nhầm cả ba
mã 0 trong cập nhật tiến độ; đã sửa và ghi riêng mã của từng lệnh như trên.

**Lệch / quyết định tạm:** không đổi phạm vi runtime. Dùng RAM NGAN-0 theo quyết
định 15/11, giữ 0 demo theo TC-0. Có mâu thuẫn mốc thay stub: lệnh TC-0/Anh ghi
TC-1, phiếu TC-1 mục 4 giữ khung tới TC-2. Không sửa phiếu gốc; lead cần thống nhất
mốc trước giao lát sau, stub bắt buộc thay trước phát hành. TC-Q13 vẫn chặn loại mới.

**Cần Core bổ sung C-TC-01:** CLI SDK 2.0.0 đang trả 1 cho khung 0 demo hợp lệ.
Đề nghị bản SDK sau có chế độ kiểm phiếu/khung 0 demo rõ ràng, tách khỏi nghiệm thu
nghiệp vụ; lead review ngoại lệ TC-0 nếu cần. Không tự sửa SDK/AGENTS hay thêm demo
thành công giả. Các phụ thuộc C-TC-01…05 và L-TC-01/02 từ TC-P vẫn giữ nguyên;
chưa có ngăn bền/CAS/quyền/cấu hình/UI Core thật. Chưa phát sinh câu nghiệp vụ mới
cần Anh ngoài bảng TC-Q01…15 hiện có.

**Thời gian thực tế TC-0:** bắt đầu 15/11/2026 12:17 theo lead; kết thúc 15/11/2026 12:30:13 (UTC+07:00), khoảng 0.22 giờ; phiếu 3 giờ **ƯỚC TÍNH**. Thời gian gồm đọc tài liệu, cài venv offline, triển khai, kiểm và báo cáo; không phải số đo vận hành engine.

### TC-1 — biên bản bàn giao ngày 15/11/2026

**Kết luận: Chưa đạt cổng chung AGENTS.md §5** — đã hoàn thành phạm vi contract
TC-1 được giao; CLI SDK 2.0.0 vẫn trả 1 khi 0 demo. Không coi là nghiệp vụ đạt.
PR: **chờ lead mở**; không commit/push.

Đã làm:

- Tạo schema nguồn `ho_so_tra_cuu` theo TC-Q13 đã duyệt, bản chép gói và ba bản
  chép schema chung nguyên trạng: **đúng 5 tệp schema nguồn/bản chép**.
  SHA-256 chỉ chuẩn hóa CRLF→LF và nguyên bytes đều khớp 4/4 cặp; NGUON có băm.
- `TC-1-CONTRACT.md`: required/enum/trần/phong bì một đầu vào, snapshot riêng
  năm tác vụ, tám năng lực để TC-2 triển khai, chuyển trạng thái/summary,
  canonical JSON/băm bytes, map Unicode nguồn/AI, ngữ cảnh và quyền Core tin cậy,
  lỗi Việt cố định. Băm/tep_id/cờ caller không thay quyền, không có `nhan_2`.
- Nêu rõ bộ đọc `cau_hinh.py` không phải validator chung cho `$ref/oneOf/type`
  mảng. Không thêm dependency. Python kiểm miền thực ở TC-2…7; mô hình TC-1 và
  bộ đánh giá giới hạn schema mới chỉ ở tests, không handler/runtime chung.
- DEMO nạp bytes thật vào kho RAM CoreGia, tính metadata/băm thật; kiểm bảng
  task/stage, ref/băm/size/config/danh mục sai, số đoạn/ứng viên lệch, hoán vị
  thiếu/thêm/trùng/đổi nguồn, pháp nhân giả khác ngữ cảnh, offset Unicode,
  JSON nghiêm và trần. Tổng bytes quá trần mô phỏng bộ đếm, không tạo tệp lớn.
- Khung/lỗi hiện có **đã kiểm bằng Core giả (CoreGia)** qua các test TC-0 giữ
  nguyên. Contract là mô hình test, không chứng nhận handler TC-2…8 hoặc RLS
  thật. Không Core/AI thật, không mạng/Cloud; chưa chạy Linux/UI/máy thật.
- Giữ nguyên manifest/chay.py và 0 demo theo lệnh Anh/lead mới nhất. TC-2 thay
  đồng thời manifest/stub `kiem_khung` trước phát hành; không còn cần hỏi mốc.
  Hai mẫu ngăn/config, schema nguồn đã khóa, ma-nguon/Core/SDK đều không sửa.
  Không tệp cấu hình/sổ/cache bền: dữ liệu cần giữ qua Ngan, snapshot qua Core.

Môi trường: venv `.venv` trong worktree, Python 3.13.14, SDK 2.0.0 cài offline
`--no-index --no-deps`; SHA-256 wheel khớp SHA256SUMS. Pytest 9.1.1 có sẵn qua
`--system-site-packages`, không tải hoặc thêm dependency runtime.

Kết quả thật lần kiểm cuối (`PYTHONUTF8=1`, `PYTHONDONTWRITEBYTECODE=1`):

```text
.venv/Scripts/python -B -m kho_tri_thuc_sdk.thu e_tra_cuu/goi/e_tra_cuu
Đang lưu tạm trong bộ nhớ; khởi động lại sẽ mất hạn mức/dấu chống trùng
Phiếu chưa có ví dụ chay_thu_demo.
Mã thoát: 1 — 0 demo, chưa kiểm nghiệp vụ, không ghi 0/0 ĐẠT.

.venv/Scripts/python -B -m pytest e_tra_cuu/tests -q
........................................................................ [ 37%]
........................................................................ [ 75%]
................................................                         [100%]
192 passed in 0.83s
Mã thoát: 0; 0 skipped.

.venv/Scripts/python -B e_tra_cuu/tests/kiem_doc_lap.py
[ĐẠT] Gói độc lập; không import cấm, bytecode hoặc liên kết.
Mã thoát: 0.
```

Lượt pytest đầu có 4 lỗi do test đưa schema vào bộ đọc khi ngăn chưa có cấu
hình (hàm trả None trước kiểm schema). Đã sửa fixture test nạp bản ghi DEMO,
không sửa mẫu dùng chung; lần cuối không lỗi. `git diff --check` không lỗi.

**Lệch khỏi phiếu / quyết định tạm:** không mở phạm vi. Giữ 0 demo/khung đúng
lệnh TC-1 mới nhất, không làm demo thành công giả để đổi mã CLI. Mẫu Ngan RAM
theo quyết định 15/11; schema được tạo sau khi xác minh duyệt TC-Q13 chiều 15/11.

**Cần Core / Chờ Anh:** giữ **C-TC-02** ghép nguồn/quyền tệp con/vòng đời/ACK,
**C-TC-03** dữ liệu/ngữ cảnh/danh mục/hàm/bằng chứng/quyền tin cậy và RLS trước AI,
**C-TC-05** log an toàn/kiểm loại riêng/lỗi trần/lease. Runtime thiếu cửa phải từ
chối, adapter chỉ ở tests. **C-TC-01** CLI khung 0 demo trả 1/ngăn thật còn tồn
tại; không sửa SDK. Không phát sinh câu hỏi cần Anh; TC-Q06 giữ không tự xóa.

**Thời gian thực tế TC-1:** 15/11/2026 12:36–12:49 (UTC+07:00), khoảng **0,22
giờ**, so với **3 giờ ƯỚC TÍNH** của phiếu. Gồm đọc, cài venv, schema/tài liệu,
test và báo cáo; không phải phép đo hiệu năng/chất lượng nghiệp vụ.

### TC-2 — biên bản bàn giao ngày 15/11/2026

**Kết luận: Chưa đạt cổng chuẩn AGENTS.md §5** — đã hoàn thành phạm vi TC-2,
harness nhận đủ năm tác vụ DEMO đạt; CLI SDK gốc vẫn thiếu ngăn/cấu hình.
Đã kiểm bằng Core giả (CoreGia), **chưa chứng nhận quyền Core thật**.
PR: **chờ lead mở**; nhánh `codex/e_tra_cuu-tc-2`; không commit/push.

**Đã làm:**

- Đúng **3 tệp mã runtime**: `ho_so.py`, `kiem_dau_vao.py`, `chay.py`.
  Manifest đăng ký tám năng lực/bốn loại đã duyệt, bỏ stub nội bộ `kiem_khung`;
  bảy handler chưa triển khai luôn `LoiNghiepVu CHUA_LAM`, không thành công giả.
- Nhận `tep` JSON bằng `viec.mo_tep`, băm bytes chính xác trước parse;
  JSON chính ≤1 MiB, manifest 20 MiB cho tệp con. Khóa trùng, NaN/Infinity/
  overflow, UTF-8/surrogate hỏng, URL/đường máy/base64 và cờ caller bị từ chối.
  Không đọc môi trường/tệp cấu hình để cho DEMO qua.
- Năm cấu trúc tác vụ; ref chỉ mở khi Core cấp, kiểm metadata/kích thước/băm/
  phiên bản, giữ nguyên phong bì OCR và quan hệ băm gốc/toàn văn. Pháp nhân lấy
  từ ngu_canh; quyền/module không suy từ prompt. Giấy cấp ràng buộc ngoài JSON,
  không có adapter test trong runtime. Khác pháp nhân/phạm vi/quyền chưa xác
  thực → `TC_CHUA_CO_CUA_CORE` theo lệnh TC-2 mới nhất; sai băm → `TC_SAI_NGUON`.
- Kiểm 20 MiB/tệp con, tổng 64 MiB, 500000 ký tự/60 trang, câu hỏi 4000,
  hàm 100, tổng mục danh mục 1000, ứng viên 50; ngân sách cấu hình chỉ giảm.
  Không cắt ngầm. Tầng 1 không mở lại gốc/OCR theo QĐ-4; tầng 2–3 đối chiếu
  đoạn với nguồn/phiên bản/băm/offset khi nhận, chưa soạn câu trả lời nghiệp vụ.
- Cấu hình và row_version từ **một lần đọc** nhất quán; điền default trên bản
  sao, thiếu → CHUA_CAU_HINH, lỗi mẫu đổi câu Việt an toàn. Snapshot đầy đủ lên
  Core bằng tai_tep_ra; hồ sơ ≤64 KiB chỉ ref/băm/tóm tắt, ket_qua=null ở bước
  nhận. Giữ ChuaRo/hủy/mất lease; lỗi bất ngờ trong handler không lộ dữ liệu
  qua traceback SDK. Không câu hỏi/toàn văn trong log.
- Dữ liệu/cấu hình chỉ Ngan/kho Core, RAM mất khi dừng và cảnh báo rõ. Không
  cache/sổ/tệp cấu hình hoặc tệp tạm runtime trên máy; không cần dọn tạm local.
  Tệp upload còn treo khi mất ACK do vòng đời kho Core quản, chờ C-TC-02.
- Năm ví dụ DEMO có bytes/metadata/băm thật; harness nạp ba tệp con DEMO từ gói,
  NganBoNho/cấu hình và giấy cấp quyền giả theo từng việc rồi chạy cùng ví dụ.
  Hai mẫu NGAN-0 và bốn cặp schema giữ nguyên, test so băm LF tiếp tục đạt.
  Không sửa ma-nguon/Core/SDK/tài liệu loại chung hoặc thêm dependency.

**Kết quả kiểm thật lần cuối** (`PYTHONUTF8=1`, `PYTHONDONTWRITEBYTECODE=1`):

```text
.venv/Scripts/python -B -m kho_tri_thuc_sdk.thu e_tra_cuu/goi/e_tra_cuu
Đang lưu tạm trong bộ nhớ; khởi động lại sẽ mất hạn mức/dấu chống trùng
[LỖI] Nhận DEMO — Phân loại: "Engine chưa được cấu hình. Admin vào Quản lý engine › Tra cứu tài liệu › Cấu hình."
[LỖI] Nhận DEMO — Cắt đoạn: "Engine chưa được cấu hình. Admin vào Quản lý engine › Tra cứu tài liệu › Cấu hình."
[LỖI] Nhận DEMO — Phân tích câu hỏi: "Engine chưa được cấu hình. Admin vào Quản lý engine › Tra cứu tài liệu › Cấu hình."
[LỖI] Nhận DEMO — Xếp hạng lại: "Engine chưa được cấu hình. Admin vào Quản lý engine › Tra cứu tài liệu › Cấu hình."
[LỖI] Nhận DEMO — Soạn trả lời tầng 1: "Engine chưa được cấu hình. Admin vào Quản lý engine › Tra cứu tài liệu › Cấu hình."
Engine e_tra_cuu 0.1.0: có ví dụ chạy thử DEMO chưa đạt.
Mã thoát: 1; 0/5 ĐẠT. Test qua CoreGia SDK gốc xác nhận cả 5 mã CHUA_CAU_HINH.

.venv/Scripts/python -B -m pytest e_tra_cuu/tests -q
........................................................................ [ 22%]
........................................................................ [ 45%]
........................................................................ [ 68%]
........................................................................ [ 91%]
...........................                                              [100%]
315 passed in 2.39s
Mã thoát: 0; 0 skipped.

.venv/Scripts/python -B e_tra_cuu/tests/kiem_doc_lap.py
[ĐẠT] Gói độc lập; không import cấm, bytecode hoặc liên kết.
Mã thoát: 0.

.venv/Scripts/python -B e_tra_cuu/tests/chay_demo_voi_core_gia.py
Đang lưu tạm trong bộ nhớ; khởi động lại sẽ mất hạn mức/dấu chống trùng
[ĐẠT] Nhận DEMO — Phân loại
[ĐẠT] Nhận DEMO — Cắt đoạn
[ĐẠT] Nhận DEMO — Phân tích câu hỏi
[ĐẠT] Nhận DEMO — Xếp hạng lại
[ĐẠT] Nhận DEMO — Soạn trả lời tầng 1
5/5 DEMO ĐẠT; mạng ngoài/Cloud=0.
Đã kiểm bằng Core giả (CoreGia); chưa chứng nhận quyền Core thật; ngăn RAM mất khi dừng.
Mã thoát: 0.
```

315 tests gồm hồi quy TC-0/1 và handler TC-2: năm yêu cầu hợp lệ; sai băm bytes/
metadata/phiên bản; JSON chính đúng/quá 1 MiB trước parse; tệp con >1 MiB đến
**đúng 20 MiB** đọc được; >20 MiB bị từ chối; bốn nguồn thực 17 MiB/tệp vượt
tổng 64 MiB; JSON OCR >1 MiB; JSON nghiêm cả chính/con; không quyền/khác pháp
nhân/module/nhóm/người/phạm vi; OCR rỗng/quá chữ/quá trang; trần danh mục/hàm/
câu hỏi/ứng viên/đầu ra; nguồn/offset ứng viên sai; cấu hình thay ngay sau đọc
vẫn ghim đúng bản+version; hủy trong ba mốc đọc; mất lease trước upload/nộp;
mất ACK tệp/kết quả/kết thúc 1 hoặc 3 lần chỉ ghi một lần cùng idempotency key;
mất ACK hết lượt không tự báo XONG; ChuaRo không thành XONG; lỗi adapter bất
ngờ không lộ nội dung log. Mạng ngoài/Cloud=0, không AI/Core thật.

Lượt kiểm đầu đã phát hiện 14 lỗi fixture TC-0 còn đăng ký một handler trên
manifest tám năng lực và 2 lỗi setup do ID parametrized quá dài trên Windows.
Đã sửa fixture test cô lập đúng năng lực và đặt ID ngắn, không sửa SDK/mẫu.
Lần kiểm cuối như trên không lỗi/skip. Không dùng số test thay chất lượng tra cứu.

Môi trường: Windows, Python 3.13.14, pytest 9.1.1 có sẵn qua venv
`--system-site-packages`; SDK 2.0.0 cài offline `--no-index --no-deps`, SHA-256
wheel khớp SHA256SUMS.txt. Chưa chạy Linux, UI, RLS/Core thật hoặc đo model.

`git diff --check` không lỗi; đối chiếu cuối xác nhận hai mẫu/bốn schema nguyên
trạng, 5 băm DEMO khớp, không bytecode; tệp lớn nhất gói 23472 bytes.

**Thời gian thực tế:** 15/11/2026 12:51–13:25:19 (UTC+07:00), khoảng **0,57 giờ**.
Phiếu **4 giờ ƯỚC TÍNH**; thời gian gồm
đọc/triển khai/kiểm/tài liệu, không phải phép đo hiệu năng hoặc giờ chờ Core.

**Lệch khỏi phiếu / quyết định tạm:** không mở phạm vi. RAM theo quyết định
15/11; adapter quyền/tệp con chỉ tests như lệnh giao. Cổng bổ sung 5/5 ĐẠT
không thay CLI chuẩn 0/5; cần lead review §2.5, không sửa AGENTS/SDK để đổi
điều kiện. Khác pháp nhân dùng mã TC_CHUA_CO_CUA_CORE theo lệnh TC-2, giữ
mô hình test TC-1 như bằng chứng lịch sử. Bản 0.1.0 còn nội bộ, chưa phát hành.

**Cần Core / Chờ Anh:** C-TC-01 ngăn/cấu hình/CLI; C-TC-02 ghép nguồn/quyền
tệp con/xuyên bước/vòng đời/ACK; C-TC-03 ngữ cảnh/dữ liệu/quyền Core thật;
C-TC-05 an toàn SDK ngoài handler/loại riêng/lỗi trần/lease. Chưa chứng nhận
quyền Core thật; không phát sinh câu hỏi cần Anh, TC-Q06 giữ không tự xóa.

### TC-3 — biên bản bàn giao ngày 15/11/2026

**Kết luận: Chưa đạt cổng chung AGENTS.md §5** — hoàn thành phần TC-3 được giao
và ba nợ TC-2, **đã kiểm bằng Core giả (CoreGia)**. CLI SDK chuẩn vẫn lỗi
`CHUA_CAU_HINH`/mã 1 theo giới hạn phiếu §2.5; không thay bằng kết quả harness.
Nhánh `codex/e_tra_cuu-tc-3`; PR: **chờ lead mở**; không commit/push.

**Đã làm:**

- `cat_doan.py`, `vi_tri.py`, `chay.py`: đăng ký `tra_cuu.cat_doan@1`, chỉ nhận
  hồ sơ `cat_doan/da_nhan`; kiểm lại snapshot/băm bytes/phiên bản/quyền sống
  từng tệp và metadata Core, trả cùng loại `da_cat_doan`. Giữ nguyên phong bì
  `van_ban_tai_lieu`, tách băm bytes gốc và băm UTF-8 toàn văn. Cấu hình và
  row_version lấy bản Ngan đã ghim, không đọc lại bản hiện tại giữa chuỗi.
- Cắt Điều/Khoản rồi câu/khối/xuống dòng/trang, ghép tới mục tiêu; không cắt
  từng N ký tự. Mã ổn định theo nguồn/phiên bản/offset/bản thuật toán. Đơn vị
  không chia an toàn vượt 8000 → `TC_KHONG_CAT_DUOC`; quá số đoạn/ngân sách →
  `TC_QUA_GIOI_HAN`, không bỏ đuôi hoặc nộp kết quả dở.
- Bảng giữ hàng/cột, ô gộp/ô rỗng, tiêu đề do nguồn khai, map từng ô. Dùng
  offset tường minh hoặc phép chiếu TAB + LF/CRLF khớp toàn bộ nguồn; không
  kiểm được map thì từ chối. Tiêu đề lặp là `ngu_canh_lap`, đoạn tổng hợp có
  offset tổng null và map từng phần. Vùng `noi_dung` phủ toàn văn đúng một
  lần, kể cả khoảng trắng/trang rỗng/cuối tài liệu. Giữ dấu/NFC/NFD, tiền/ngày.
- Hộp chỉ lấy từ khối/ô nguồn ở đúng cấp; không tạo confidence/hộp bao hoặc
  mượn hộp bảng cho ô. DOCX chưa render giữ `so_trang=0,trang=[]`, vị trí đoạn
  null. Nhóm/loại/hiệu lực/tình trạng duyệt giữ từ metadata tin cậy, không
  nâng phân loại đề xuất thành đã duyệt. Snapshot/danh sách đoạn gửi bằng
  `tai_tep_ra`, `so_doan=len(doan)`; hủy theo cụm, tiến độ không có nội dung.
- `kiem_dau_vao.py` đóng nợ TC-2: regex đường dẫn/URL/base64 chỉ ở khóa và
  định danh/tham chiếu, không chặn câu hỏi/quote/giá trị hợp lệ; object
  metadata/ứng viên/bằng chứng/mục danh mục từ chối trường thừa (loại văn bản
  chung vẫn cho phần mở); luồng đọc ngắn đọc tiếp tới EOF/trần và đóng handle.
- Bổ sung test/harness và hướng dẫn README/CHANGELOG/NGUON. Cố định LF cho DEMO
  có băm bytes bằng `.gitattributes` cục bộ; nội dung LF bằng nguyên bytes
  HEAD, không đổi băm hoặc chữa nguồn ở runtime. Giữ nguyên mẫu NGAN-0/schema/
  requirements.lock; chỉ thư viện chuẩn + SDK. Không chỉ mục/vector/cache/AI,
  không lưu bền hoặc tạo tệp tạm nên không có tệp tạm cần dọn.

**Kết quả kiểm thực** trên Windows, Python 3.13.14, pytest 9.1.1 qua venv
`--system-site-packages`; SDK 2.0.0 cài offline `--no-index --no-deps`, SHA-256
wheel khớp SHA256SUMS.txt. Không tải mạng hoặc thêm dependency.

```text
.venv/Scripts/python -B -m kho_tri_thuc_sdk.thu e_tra_cuu/goi/e_tra_cuu
[LỖI] Nhận DEMO — Phân loại: "Engine chưa được cấu hình. Admin vào Quản lý engine › Tra cứu tài liệu › Cấu hình."
[LỖI] Nhận DEMO — Cắt đoạn: "Engine chưa được cấu hình. Admin vào Quản lý engine › Tra cứu tài liệu › Cấu hình."
[LỖI] Nhận DEMO — Phân tích câu hỏi: "Engine chưa được cấu hình. Admin vào Quản lý engine › Tra cứu tài liệu › Cấu hình."
[LỖI] Nhận DEMO — Xếp hạng lại: "Engine chưa được cấu hình. Admin vào Quản lý engine › Tra cứu tài liệu › Cấu hình."
[LỖI] Nhận DEMO — Soạn trả lời tầng 1: "Engine chưa được cấu hình. Admin vào Quản lý engine › Tra cứu tài liệu › Cấu hình."
Engine e_tra_cuu 0.1.0: có ví dụ chạy thử DEMO chưa đạt.
0/5 ĐẠT; mã thoát 1; mã lỗi mỗi ca CHUA_CAU_HINH.

.venv/Scripts/python -B -m pytest e_tra_cuu/tests -q
457 passed in 9.17s
0 failed, 0 skipped; mã thoát 0.

.venv/Scripts/python -B e_tra_cuu/tests/kiem_doc_lap.py
[ĐẠT] Gói độc lập; không import cấm, bytecode hoặc liên kết.
Mã thoát 0.

.venv/Scripts/python -B e_tra_cuu/tests/chay_demo_voi_core_gia.py
[ĐẠT] Nhận DEMO — Phân loại
[ĐẠT] Nhận DEMO — Cắt đoạn
[ĐẠT] Nhận DEMO — Phân tích câu hỏi
[ĐẠT] Nhận DEMO — Xếp hạng lại
[ĐẠT] Nhận DEMO — Soạn trả lời tầng 1
[ĐẠT] DOCX DEMO không trang
[ĐẠT] Điều/Khoản DEMO xuyên trang rỗng
[ĐẠT] Bảng DEMO ô gộp/trống
[ĐẠT] Bảng DOCX DEMO không trang
9/9 DEMO ĐẠT; mạng ngoài/AI/Cloud=0 (không có provider trong harness).
Đã kiểm bằng Core giả (CoreGia); chưa chứng nhận quyền Core thật; ngăn RAM mất khi dừng.
Mã thoát 0.
```

Cả CLI/harness đều có cảnh báo mẫu ngăn ra stderr một lần: “Đang lưu tạm
trong bộ nhớ; khởi động lại sẽ mất hạn mức/dấu chống trùng”. CLI không tự nạp
cấu hình DEMO để làm xanh. Harness giữ năm ví dụ nhận của manifest và bốn ca
nhận → cắt bổ sung, Core cấp snapshot/tệp con cho việc kế tiếp.

457 tests gồm 315 hồi quy và 142 ca TC-3/nợ TC-2: Điều/Khoản xuyên trang,
tiêu đề trùng/trang rỗng/đuôi; bảng gộp ngang/dọc/ô rỗng/tiêu đề lặp, phép
chiếu LF/CRLF và DOCX không trang; source/map/hộp sai bị từ chối; Unicode
NFC/NFD/emoji, quote/offset lát Python, tái dựng đủ nguồn; đơn vị đúng 8000
và 8001 ký tự, Điều dài chia được theo câu, hàng bảng không chia an toàn;
5001 đoạn và trần cấu hình thấp hơn; trần snapshot kết quả; sửa băm/nguồn/
phiên bản/config/metadata, thiếu quyền/pháp nhân/cửa Core; hủy lúc đọc/cắt,
mất lease/ACK, ChuaRo; log không chứa nội dung, 0 AI/Cloud/ghi đĩa. Ba nợ
TC-2 có kiểm nội dung hợp lệ/traversal/khóa thừa và đọc ngắn 1/7/97 bytes.
Không lấy số test làm độ chính xác nghiệp vụ hoặc bằng chứng RLS thật.

Lượt đầu TC-3 phát hiện regex Khoản chưa nhận dấu chấm sau số; đã sửa và kiểm
lại xuyên trang. Hồi quy TC-0 còn coi cắt đoạn là stub; chuyển kiểm stub sang
`xuat_ket_qua` chưa triển khai. Baseline trước sửa có 314 passed/1 failed do
auto-CRLF DEMO; đã sửa quy tắc checkout, không đổi tiêu chí/băm cho test qua.

**Lệch khỏi phiếu / quyết định tạm:** 4 tệp mã thay vì 3 do lead giao thêm
`kiem_dau_vao.py` để đóng nợ TC-2, vẫn trong trần khoảng 5. Thêm metadata
`.gitattributes` cho DEMO; không mở năng lực mới ngoài TC-3. RAM và seam Core
giả theo phiếu; cổng bổ sung không thay CLI chuẩn. Bản 0.1.0 chưa phát hành.

**Cần Core (bổ sung TC-3):**

- **C-TC-01:** ngăn/cấu hình/CLI SDK thật; cổng chuẩn còn chưa đạt, cần lead
  review cổng bổ sung §2.5. Không đổi AGENTS/API/SDK để làm xanh.
- **C-TC-02/03:** Core phải ghim nguyên phong bì bước trước vào giấy cấp
  `dau_vao`, cung cấp `metadata_core` tin cậy, cùng scope và quyền sống từng
  snapshot/gốc/OCR xuyên bước/vòng đời/ACK. Seam này mới kiểm bằng adapter
  tests, chưa là API SDK đã phát hành. Ref/băm/cờ caller không thay quyền.
- **C-TC-02/03, L-TC-01:** nguồn bảng ngoài phép chiếu TAB + LF/CRLF phải có
  map Unicode tường minh cho khối và từng ô, kể cả ô trống; nguồn cấp nhãn
  hàng tiêu đề. DOCX có cấu trúc dùng phần mở `khoi`, giữ phong bì không trang.
  Chưa có map kiểm được thì từ chối, không tự viết reader/render/OCR mới.
- **C-TC-05:** an toàn log/loại riêng/lease ngoài handler còn thuộc SDK/Core.
  Chưa kiểm Linux, Core/RLS thật, UI, model hoặc chất lượng nghiệp vụ.

**Chờ Anh mới phát sinh:** không có; TC-Q06 giữ **không tự xóa**.

**Kiểm bàn giao:** `git diff --check` mã 0; 6/6 cặp mẫu/schema băm LF khớp,
5/5 băm yêu cầu DEMO khớp; nguồn DEMO LF bằng nguyên bytes HEAD. Không có
bytecode/liên kết trong gói; tệp lớn nhất 25137 bytes. Tất cả thay đổi thuộc
`e_tra_cuu/` trong worktree này; không sửa ma-nguon/Core/SDK hoặc contract chung.

**Thời gian thực tế TC-3:** bắt đầu 15/11/2026 **13:33** theo lead; kết thúc
kiểm bàn giao **14:09:46 (UTC+07:00)**, khoảng **0,61 giờ**. Phiếu **4 giờ
ƯỚC TÍNH**. Gồm đọc tài liệu, tạo venv/cài SDK offline, triển khai, kiểm và
tài liệu; không phải thời gian vận hành hoặc đo chất lượng model.

### TC-4 — biên bản bàn giao ngày 15/11/2026

**Kết luận: Chưa đạt cổng CLI chuẩn; đã hoàn thành triển khai và kiểm phạm vi
TC-4 bằng Core giả (CoreGia).** Trạng thái **Chờ Core**, PR: **chờ lead mở**.
Không ghi nghiệm thu Core/RLS/model thật. TC-Q06 giữ **không tự xóa**.

**Đã làm:** đúng 3 tệp runtime `chuan_bi_ai.py`, `ngu_canh_ai.py`, `chay.py`:

- Kiểm task/stage, tham số module, nguồn/băm/phiên bản/tóm tắt và cấu hình đã
  ghim; không đọc cấu hình mới giữa chuỗi. Mở snapshot/gốc/OCR bằng `mo_tep`,
  so giấy cấp `dau_vao`, request/task/ngữ cảnh và từng nguồn. Thiếu cửa tin
  cậy từ chối, không coi băm/prompt/cờ payload là quyền.
- Dựng đủ bốn khuôn/ngữ cảnh Local, mã vùng nguồn/ứng viên/hàm, map Unicode
  ngữ cảnh → nguồn và chuỗi snapshot. Phân loại chỉ chọn mã Core; phân tích
  dùng hàm/phiên bản/schema tham số; ref nội bộ chuyển gốc riêng mỗi hàm,
  đóng thuộc tính chưa khai, không tải mạng. Xếp hạng đủ tập mã đúng một lần,
  điểm đúng thang. Soạn tầng 2–3 có khẳng định/nguồn/câu trích; không model
  tạo quyền/duyệt/Xanh. Tầng 1 Python hoặc không bằng chứng từ chối chuẩn bị
  để Core đi nhánh bỏ AI, không yêu cầu/phản hồi giả.
- Snapshot `cho_ai` tải Core giữ tác vụ/nguồn/danh mục/cấu hình/prompt/phiên
  bản/khuôn/ngữ cảnh chính xác/map/băm UTF-8 và số đo ký tự/bytes. Token thực
  null, trạng thái `chua_do`. Chuyển tiếp đúng tám trường ref/băm/metadata,
  mẫu bình thường ≤4 KiB; không toàn văn/danh mục/câu hỏi dài. Consumer AI-2
  giữ nguyên chuyển tiếp và không đưa vào prompt provider.
- Trần ngữ cảnh/khuôn/chuyển tiếp/số hàm/danh mục/ứng viên được kiểm theo cấu
  hình ghim; vượt trả TC_QUA_NGAN_SACH_AI, không cắt/batch/Cloud. Giữ nguyên
  Unicode/NFC/NFD/CRLF/emoji; nhãn kỹ thuật không là chứng cứ. Map câu hỏi/
  mô tả hàm chỉ tới snapshot, `ma_nguon=null`, không giả nguồn tài liệu.
- Bổ sung 91 ca TC-4 và bốn mẫu harness; cập nhật hồi quy TC-2 để chỉ kiểm
  stub chưa làm. Consumer AI-2 có thật trong test, app test giữ nguyên khai
  báo năng lực `ai.hoi_theo_yeu_cau@1`; provider Local giả do CoreGia điều
  phối, không HTTP/model thật. Không sửa Hỏi AI hoặc import nó trong gói TC.
- Mọi dữ liệu cần giữ qua Ngan/tệp Core; không tệp tạm hay lưu bền trên máy.
  Không thêm dependency, giữ nguyên schema/mẫu NGAN-0/manifest/requirements.
  README/NGUON/CHANGELOG đã cập nhật; không sửa nguồn cũ/Core/SDK/mẫu chung.

**Kết quả kiểm thực:** Windows, Python 3.13.14, pytest 9.1.1, venv
`--system-site-packages`; SDK 2.0.0 cài wheel offline `--no-index --no-deps`,
SHA-256 khớp SHA256SUMS.txt. Biến môi trường PYTHONUTF8/PYTHONDONTWRITEBYTECODE=1.

```text
.venv/Scripts/python -B -m kho_tri_thuc_sdk.thu e_tra_cuu/goi/e_tra_cuu
[LỖI] Nhận DEMO — Phân loại: "Engine chưa được cấu hình. Admin vào Quản lý engine › Tra cứu tài liệu › Cấu hình."
[LỖI] Nhận DEMO — Cắt đoạn: "Engine chưa được cấu hình. Admin vào Quản lý engine › Tra cứu tài liệu › Cấu hình."
[LỖI] Nhận DEMO — Phân tích câu hỏi: "Engine chưa được cấu hình. Admin vào Quản lý engine › Tra cứu tài liệu › Cấu hình."
[LỖI] Nhận DEMO — Xếp hạng lại: "Engine chưa được cấu hình. Admin vào Quản lý engine › Tra cứu tài liệu › Cấu hình."
[LỖI] Nhận DEMO — Soạn trả lời tầng 1: "Engine chưa được cấu hình. Admin vào Quản lý engine › Tra cứu tài liệu › Cấu hình."
Engine e_tra_cuu 0.1.0: có ví dụ chạy thử DEMO chưa đạt.
0/5 ĐẠT; mã thoát 1, CHUA_CAU_HINH. Không đổi kết quả CLI chuẩn.

.venv/Scripts/python -B -m pytest e_tra_cuu/tests -q
548 passed in 8.27s
0 failed, 0 skipped; mã thoát 0.

.venv/Scripts/python -B e_tra_cuu/tests/kiem_doc_lap.py
[ĐẠT] Gói độc lập; không import cấm, bytecode hoặc liên kết.
Mã thoát 0.

.venv/Scripts/python -B e_tra_cuu/tests/chay_demo_voi_core_gia.py
[ĐẠT] Nhận DEMO — Phân loại
[ĐẠT] Nhận DEMO — Cắt đoạn
[ĐẠT] Nhận DEMO — Phân tích câu hỏi
[ĐẠT] Nhận DEMO — Xếp hạng lại
[ĐẠT] Nhận DEMO — Soạn trả lời tầng 1
[ĐẠT] DOCX DEMO không trang
[ĐẠT] Điều/Khoản DEMO xuyên trang rỗng
[ĐẠT] Bảng DEMO ô gộp/trống
[ĐẠT] Bảng DOCX DEMO không trang
[ĐẠT] Chuẩn bị AI DEMO — phan_loai
[ĐẠT] Chuẩn bị AI DEMO — phan_tich_cau_hoi
[ĐẠT] Chuẩn bị AI DEMO — xep_hang_lai
[ĐẠT] Chuẩn bị AI DEMO — soan_tra_loi
13/13 DEMO ĐẠT; mạng ngoài/lượt provider/Cloud=0 (không có provider trong harness).
Đã kiểm bằng Core giả (CoreGia); chưa chứng nhận quyền Core thật; ngăn RAM mất khi dừng.
Mã thoát 0.
```

Cảnh báo mẫu RAM ra stderr: “Đang lưu tạm trong bộ nhớ; khởi động lại sẽ mất
hạn mức/dấu chống trùng”. Test toàn bộ gồm 457 hồi quy + 91 ca TC-4: bốn
khuôn/ngữ cảnh, map/quote khứ hồi và nguyên văn trùng ở nhiều ứng viên, UTF-8/
NFC/NFD/emoji/CRLF; prompt thiếu/trắng/sai task/băm/snapshot/cấu hình/nguồn/
quyền, injection bất hoạt, giới hạn số lượng và byte thật. Ngữ cảnh **đúng
100000 ký tự đạt, thêm 1 từ chối**; khuôn dưới 32768 ký tự nhưng quá 32768
bytes UTF-8 bị từ chối; khuôn tại trần bytes và thấp hơn 1 byte; mã yêu cầu
opaque Unicode kiểm byte chuyển tiếp. Có hủy lúc đọc/dựng/trước/sau tải,
mất lease/ACK, ChuaRo không nộp XONG giả, không ghi tệp trên máy. Local giả
trả đúng metadata và ChuaRo được Core giữ CHUA_RO; 0 Cloud/mạng. Không lấy
số test hoặc fixture injection làm số đo chất lượng/chống injection model thật.

**Lệch khỏi phiếu / quyết định tạm:** đúng 3 tệp mã; RAM/seam tin cậy trong
tests theo phiếu. Giữ nguyên manifest/API/SDK; giới hạn mã lỗi tham số tại
cửa SDK nêu ở C-TC-05 bên trên, không che bằng test handler. Khuôn chỉ nhận
tập từ khóa AI-2 hỗ trợ, ref nội bộ không đệ quy; schema ngoài tập từ chối.
Không chạy AI thật/Linux/Core thật, chưa đo token/context hay chất lượng.

**Cần Core / Chờ Anh:** C-TC-01/02/03/05, L-TC-01 và Core điều phối nhánh/
Local/context như mục “Bổ sung từ TC-4”. Không phát sinh câu chờ Anh; TC-Q06
giữ không tự xóa. Lead review cổng bổ sung §2.5 và mở PR.

**Kiểm bàn giao:** `git diff --check` mã 0; 6/6 cặp mẫu/schema khớp SHA-256
sau CRLF→LF, 5/5 băm yêu cầu DEMO khớp bytes. Không bytecode/liên kết trong
gói; tệp lớn nhất 25137 bytes. Chỉ thay đổi trong `e_tra_cuu/` tại worktree
`codex/e_tra_cuu-tc-4`; không commit/push.

**Thời gian thực tế TC-4:** bắt đầu **15/11/2026 14:11** theo lead; kết thúc
kiểm bàn giao **14:32:43 (UTC+07:00)**, khoảng **0,36 giờ**; phiếu **4 giờ
ƯỚC TÍNH**. Gồm đọc tài liệu, cài venv/SDK offline, triển khai, kiểm và tài
liệu; không gồm thời gian chờ Core/model thật hay đo chất lượng thực tế.

### TC-5 — biên bản bàn giao ngày 15/11/2026

**Kết luận: Chưa đạt cổng CLI chuẩn; đã hoàn thành triển khai và kiểm phạm vi
TC-5 bằng Core giả (CoreGia).** Trạng thái **Chờ Core**, PR: **chờ lead mở**.
Không ghi nghiệm thu Core/RLS/model thật. TC-Q06 giữ **không tự xóa**.

**Đã làm:** đúng 3 tệp runtime `phan_loai.py`, `quy_tac_nhom.py`, `chay.py`:

- Đăng ký hậu kiểm `tra_cuu.phan_loai_tai_lieu@1`, nhận `tra_loi_ai`, xuất
  `ho_so_tra_cuu` với `da_phan_loai` hoặc `cho_phan_loai`. Cloud từ chối
  TC_CHI_LOCAL; lệch nguồn/request/task/prompt/version/model/chuyển tiếp/băm
  TC_SAI_NGUON; sai khuôn/quote/offset TC_AI_SAI_KHUON. Câu lỗi Việt cố định,
  không nội dung nguồn/path/khóa, không XONG rỗng khi lỗi.
- Mở snapshot/gốc/OCR/bộ quy tắc qua Core; kiểm bytes/băm/phiên bản/quyền
  nguồn, cấu hình ngăn đã ghim. Dựng lại ngữ cảnh/map/đoạn/khuôn/request
  canonical và băm AI-2. Tự kiểm cả quote ngoài và căn cứ từng quyết định,
  Unicode code point/offset gốc, không tin riêng kiem_trich_dan.dat.
- Bộ quy tắc Core cấp bằng ref+băm cấu hình, không bộ mặc định trên máy:
  danh mục/nhóm/loại/trạng thái/đối tượng, dòng bên ký, CP/TNHH và quan hệ
  công trình/tài sản. Chọn mã snapshot; thiếu/bên ký khác/hỗn hợp/ngoài phạm
  vi/chưa đo/sai phạm vi phép đo đều chờ. Điểm model không là xác suất đã
  hiệu chỉnh; mọi quyết định vẫn cần Core duyệt.
- Áp thứ tự 04 cho công trình/thiết bị lắp/vật tư cấp/sửa chữa có thông tin;
  thuê máy thi công vẫn 03; quy chế thưởng phạt người lao động 07, quy chế
  khác 08. Vật tư/sửa chữa thiếu thông tin công trình không suy 03 vì thiếu
  BOQ. Có tài sản/công trình Core cấp dù không dự án vẫn đề xuất 04; nhựa/
  điện chờ kích hoạt, loại ngừng nhận mới chờ. Model cố chọn loại bị loại
  khỏi enum là sai khuôn; Python nhận diện loại đó với lựa chọn null thì
  trả hàng chờ đúng lý do. Gốc 08 cho phép loại/đối tượng null, không tạo
  loại/thư mục. Không nhận diện được loại không tự ép 08.
- Phụ lục đổi nhóm hoặc bản chất loại: chỉ đề nghị chuyển cả bộ khi có mã
  bộ/quan hệ Core và căn cứ, luôn chờ. Không tự ghi ngăn, cây kho, danh mục,
  K5 hoặc nhật ký; Core sở hữu duyệt/xếp/chuyển. Chỉ snapshot được tải Core,
  không tệp tạm/cấu hình/sổ/cache bền trên máy.
- Thêm 126 ca TC-5, harness thêm 11 ca (8 nhóm + 3 hàng chờ) và giữ toàn bộ
  hồi quy. Test consumer AI-2 0.5.0 có thật với một provider Local giả do
  CoreGia điều phối ghi đúng giới hạn metadata của upstream và hàng chờ,
  không sửa Hỏi AI. Không import engine khác trong gói TC.
- Cập nhật README/NGUON/CHANGELOG và trạng thái một bảng chọn phiếu §5.2;
  không thêm dependency/schema, không sửa ma-nguon/Core/SDK/mẫu chung.

**Kết quả kiểm thực:** Windows, Python 3.13.14, pytest 9.1.1, venv
`--system-site-packages`; SDK 2.0.0 cài wheel offline `--no-index --no-deps`,
SHA-256 `a507af85f40bbdb5e0dc541a46a17c1779800d0da39176dcfa43d54759790892`
khớp SHA256SUMS.txt. PYTHONUTF8/PYTHONDONTWRITEBYTECODE=1, mọi lệnh Python -B.

```text
.venv/Scripts/python -B -m kho_tri_thuc_sdk.thu e_tra_cuu/goi/e_tra_cuu
[LỖI] Nhận DEMO — Phân loại: "Engine chưa được cấu hình. Admin vào Quản lý engine › Tra cứu tài liệu › Cấu hình."
[LỖI] Nhận DEMO — Cắt đoạn: "Engine chưa được cấu hình. Admin vào Quản lý engine › Tra cứu tài liệu › Cấu hình."
[LỖI] Nhận DEMO — Phân tích câu hỏi: "Engine chưa được cấu hình. Admin vào Quản lý engine › Tra cứu tài liệu › Cấu hình."
[LỖI] Nhận DEMO — Xếp hạng lại: "Engine chưa được cấu hình. Admin vào Quản lý engine › Tra cứu tài liệu › Cấu hình."
[LỖI] Nhận DEMO — Soạn trả lời tầng 1: "Engine chưa được cấu hình. Admin vào Quản lý engine › Tra cứu tài liệu › Cấu hình."
Engine e_tra_cuu 0.1.0: có ví dụ chạy thử DEMO chưa đạt.
0/5 ĐẠT; mã thoát 1, CHUA_CAU_HINH. Chưa đạt cổng chuẩn, không thay kết quả CLI.

.venv/Scripts/python -B -m pytest e_tra_cuu/tests -q
674 passed in 18.56s
0 failed, 0 skipped; mã thoát 0.

.venv/Scripts/python -B e_tra_cuu/tests/kiem_doc_lap.py
[ĐẠT] Gói độc lập; không import cấm, bytecode hoặc liên kết.
Mã thoát 0.

.venv/Scripts/python -B e_tra_cuu/tests/chay_demo_voi_core_gia.py
[ĐẠT] Nhận DEMO — Phân loại
[ĐẠT] Nhận DEMO — Cắt đoạn
[ĐẠT] Nhận DEMO — Phân tích câu hỏi
[ĐẠT] Nhận DEMO — Xếp hạng lại
[ĐẠT] Nhận DEMO — Soạn trả lời tầng 1
[ĐẠT] DOCX DEMO không trang
[ĐẠT] Điều/Khoản DEMO xuyên trang rỗng
[ĐẠT] Bảng DEMO ô gộp/trống
[ĐẠT] Bảng DOCX DEMO không trang
[ĐẠT] Chuẩn bị AI DEMO — phan_loai
[ĐẠT] Chuẩn bị AI DEMO — phan_tich_cau_hoi
[ĐẠT] Chuẩn bị AI DEMO — xep_hang_lai
[ĐẠT] Chuẩn bị AI DEMO — soan_tra_loi
[ĐẠT] Phân loại DEMO — 01
[ĐẠT] Phân loại DEMO — 02
[ĐẠT] Phân loại DEMO — 03
[ĐẠT] Phân loại DEMO — 04
[ĐẠT] Phân loại DEMO — 05
[ĐẠT] Phân loại DEMO — 06
[ĐẠT] Phân loại DEMO — 07
[ĐẠT] Phân loại DEMO — 08
[ĐẠT] Hàng chờ DEMO — ngưỡng chưa đo
[ĐẠT] Hàng chờ DEMO — vật tư thiếu công trình
[ĐẠT] Hàng chờ DEMO — nhựa chưa bật
24/24 DEMO ĐẠT; mạng ngoài/lượt provider/Cloud=0 (không có provider trong harness).
Đã kiểm bằng Core giả (CoreGia); chưa chứng nhận quyền Core thật; ngăn RAM mất khi dừng.
Mã thoát 0.
```

Cảnh báo RAM ra stderr đúng mẫu: “Đang lưu tạm trong bộ nhớ; khởi động lại
sẽ mất hạn mức/dấu chống trùng”. Test TC-5 riêng **126 passed in 4.83s**;
tổng 548 hồi quy + 126 TC-5 = 674, không skip. Các ca có nguồn/băm/bytes thật
trong kho RAM CoreGia; test chặn mạng, số liệu/nhận diện/ngưỡng đều DEMO.
Không lấy số test làm accuracy hoặc đo hiệu chỉnh thực tế. Ca nối consumer
AI-2 thật giữ nguyên phản hồi `khong_thay_can_cu` do kiểm mọi lá metadata,
TC-5 đưa chờ THIEU_CAN_CU; 0 Cloud/AI thật trong toàn bộ bài kiểm.

**Lệch khỏi phiếu / quyết định tạm đã dùng:** đúng 3 tệp runtime, ngăn và seam
Core giả theo phiếu. Bộ quy tắc miền 1 qua ref cấu hình được mô tả trong README
để lead/Core review dữ liệu thực; không thêm loại dữ liệu hoặc cổng SDK mới.
Không sửa API/manifest/schema/SDK để làm xanh CLI. Chưa kiểm Linux, Core/RLS,
model/token/context/chất lượng thật; chưa kích hoạt danh mục/ngưỡng nghiệp vụ.

**Cần Core / Chờ Anh mới phát sinh:** chi tiết tại bảng “Bổ sung từ TC-5” ở
mục Cần Core và bảng chọn duy nhất phiếu §5.2. Cần cấp nguyên yêu cầu/provenance
AI độc lập, quyền tệp/bộ quy tắc xuyên bước, rà bộ dấu hiệu/quan hệ/phạm vi bài
đo; lead Hỏi AI/Core rà lỗi coi metadata phân loại là giá trị nguyên văn.
C-TC-01/02/03/04/05 và L-TC-01/02 vẫn chờ. Không có câu hỏi mới cần Anh;
TC-Q06 không tự xóa. PR **chờ lead mở**, không commit/push.

**Kiểm bàn giao:** `git diff --check` mã 0; 6/6 cặp mẫu/schema khớp SHA-256
sau chỉ đổi CRLF→LF. Không bytecode/liên kết trong gói; tệp lớn nhất 25318
bytes. Chỉ thay đổi trong `e_tra_cuu/` tại worktree `codex/e_tra_cuu-tc-5`;
không sửa cau_hoi.py/xep_hang.py của TC-6, không commit/push.

**Thời gian thực tế TC-5:** bắt đầu **15/11/2026 14:34** theo lead; kết thúc
kiểm bàn giao **15:05:04 (UTC+07:00)**, khoảng **0,52 giờ**. Phiếu **4 giờ
ƯỚC TÍNH**. Gồm đọc tài liệu, tạo venv/cài SDK offline, triển khai, kiểm và
tài liệu; không gồm chờ Core hoặc đo/nghiệm thu nghiệp vụ/model thật.

### TC-6 — biên bản bàn giao ngày 15/11/2026

**Kết luận: Chưa đạt cổng kiểm chung AGENTS.md §5** — TC-6 đã hoàn thành
trong phạm vi adapter CoreGia, nhưng CLI SDK chuẩn 0/5 ĐẠT/mã 1 do thiếu
cấu hình Ngan. PR: **chờ lead mở**. Đã kiểm bằng Core giả (CoreGia), không
chứng nhận RLS/Core/AI thật; không commit/push.

**Đã làm:** đúng ba tệp mã `cau_hoi.py`, `xep_hang.py`, `chay.py`:

- `tra_cuu.phan_tich_cau_hoi@1`: Local → `da_phan_tich`; kiểm cùng snapshot/
  nguồn/băm/prompt/tác vụ/chuyển tiếp và căn cứ câu hỏi. Thực thể giữ đúng
  mã/loại/giá trị, kể cả 0 đầu; VAY-A/B không trùng theo ngữ nghĩa. Ý định và
  tập thực thể bám danh mục Core ngoài payload, không để model tự cấp quyền.
  Mơ hồ đánh dấu cần làm rõ và bỏ hàm, không chọn bừa hợp đồng/khoản vay.
- Cờ thời điểm từ câu hỏi/ý định Core; “tháng này” lấy mốc Core có múi giờ,
  kiểm cả tháng nhuận và mốc khác năm, không dùng đồng hồ máy/model. Giữ
  bằng chứng Unicode code point, không đổi NFD/NFC hoặc số 0 đầu.
- Hàm đúng allowlist tên/phiên bản/schema/ý định/binding tham số/phạm vi.
  Từ chối SQL/code/URL/khóa thừa kể cả object con/schema mở. Không bỏ tham
  số thực thể/ngữ cảnh để mở rộng phạm vi. Module chưa chạy ghi chờ/không
  khả dụng, Core chọn tầng 2; không thực thi hàm hay trả dữ liệu tầng 1 giả.
- `tra_cuu.xep_hang_lai@1`: Local → `da_xep_hang`; đủ đúng tập mã, mỗi mã
  một lần, điểm hữu hạn trong thang ghim. Điểm giảm, tie giữ thứ tự tập gốc
  Core. Giữ nguyên ứng viên/nội dung/vị trí/nguồn/phiên bản, không top-k.
  0 ứng viên chặn nhánh chuẩn bị AI sau kiểm nguồn, Core rẽ nhánh không AI.
- Snapshot kết quả chỉ tải Core, kiểm ACK/hủy. Xuất nguyên tập nguồn phụ
  thuộc/thực thể/phạm vi/hàm/phiên bản/mốc cho downstream/cache; điểm chỉ
  sắp thứ tự, không độ tin cậy được duyệt. Token thực vẫn null/chưa đo.
- Không tệp tạm hoặc lưu bền/cấu hình/cache/chỉ mục/nhật ký trên máy. Cấu
  hình giữ snapshot Ngan, hai mẫu NGAN-0 và bốn schema giữ nguyên. Không
  sửa ma-nguon, Core, SDK hoặc mã TC-5; không thêm dependency.

**Kết quả kiểm thực:** Windows, Python 3.13.14, pytest 9.1.1, venv
`--system-site-packages`; SDK 2.0.0 cài offline `--no-index --no-deps`,
SHA-256 wheel khớp SHA256SUMS.txt. PYTHONUTF8/PYTHONDONTWRITEBYTECODE=1.

```text
.venv/Scripts/python -B -m kho_tri_thuc_sdk.thu e_tra_cuu/goi/e_tra_cuu
[LỖI] Nhận DEMO — Phân loại: "Engine chưa được cấu hình. Admin vào Quản lý engine › Tra cứu tài liệu › Cấu hình."
[LỖI] Nhận DEMO — Cắt đoạn: "Engine chưa được cấu hình. Admin vào Quản lý engine › Tra cứu tài liệu › Cấu hình."
[LỖI] Nhận DEMO — Phân tích câu hỏi: "Engine chưa được cấu hình. Admin vào Quản lý engine › Tra cứu tài liệu › Cấu hình."
[LỖI] Nhận DEMO — Xếp hạng lại: "Engine chưa được cấu hình. Admin vào Quản lý engine › Tra cứu tài liệu › Cấu hình."
[LỖI] Nhận DEMO — Soạn trả lời tầng 1: "Engine chưa được cấu hình. Admin vào Quản lý engine › Tra cứu tài liệu › Cấu hình."
Engine e_tra_cuu 0.1.0: có ví dụ chạy thử DEMO chưa đạt.
0/5 ĐẠT; CHUA_CAU_HINH; mã thoát 1.

.venv/Scripts/python -B -m pytest e_tra_cuu/tests -q
688 passed in 18.10s
0 failed, 0 skipped; mã thoát 0.

.venv/Scripts/python -B e_tra_cuu/tests/kiem_doc_lap.py
[ĐẠT] Gói độc lập; không import cấm, bytecode hoặc liên kết.
Mã thoát 0.

.venv/Scripts/python -B e_tra_cuu/tests/chay_demo_voi_core_gia.py
[ĐẠT] Nhận DEMO — Phân loại
[ĐẠT] Nhận DEMO — Cắt đoạn
[ĐẠT] Nhận DEMO — Phân tích câu hỏi
[ĐẠT] Nhận DEMO — Xếp hạng lại
[ĐẠT] Nhận DEMO — Soạn trả lời tầng 1
[ĐẠT] DOCX DEMO không trang
[ĐẠT] Điều/Khoản DEMO xuyên trang rỗng
[ĐẠT] Bảng DEMO ô gộp/trống
[ĐẠT] Bảng DOCX DEMO không trang
[ĐẠT] Chuẩn bị AI DEMO — phan_loai
[ĐẠT] Chuẩn bị AI DEMO — phan_tich_cau_hoi
[ĐẠT] Chuẩn bị AI DEMO — xep_hang_lai
[ĐẠT] Chuẩn bị AI DEMO — soan_tra_loi
[ĐẠT] Câu hỏi VAY-A DEMO
[ĐẠT] Câu hỏi VAY-B DEMO
[ĐẠT] Mã giữ 0 đầu DEMO
[ĐẠT] Xếp hạng tie giữ toàn nguồn DEMO
17/17 DEMO ĐẠT; mạng ngoài/lượt provider/Cloud=0 (không có provider trong harness).
Đã kiểm bằng Core giả (CoreGia); chưa chứng nhận quyền Core thật; ngăn RAM mất khi dừng.
Mã thoát 0.
```

Cảnh báo RAM ra stderr đúng mẫu: “Đang lưu tạm trong bộ nhớ; khởi động lại
sẽ mất hạn mức/dấu chống trùng”. Test gồm **548 hồi quy + 140 ca TC-6**:
thực thể A/B/AB/0007/007/mơ hồ, ý định/thời điểm/Unicode, hàm lạ/sai version/
SQL/code/URL/kiểu/schema/ref/nested/khóa thừa/ràng buộc/ngữ cảnh/module chưa
chạy; đổi/trùng/thiếu/thêm mã, NaN/Infinity/bool/điểm ngoài thang/thang khác,
tie, 0/50/51 ứng viên/ngân sách; hai nguồn và thu quyền, khác pháp nhân/
nhóm 07/Cloud, nguồn/prompt/băm/chuyển tiếp/snapshot/khuôn/map/quote giả;
hủy theo cụm/từng ứng viên/trước/sau upload, mất lease/ACK/ChuaRo và chặn ghi
đĩa/mạng. Ca lọc giả trước ứng viên chỉ kiểm adapter, không chứng nhận RLS.

**Lệch khỏi phiếu / quyết định tạm:** đúng ba tệp mã. Mã chung hậu kiểm/khuôn
đặt trong `cau_hoi.py` để `xep_hang.py` tái dùng trong phạm vi ba tệp. Bổ sung
quy ước metadata phân giải tại seam chưa phát hành (README và Cần Core),
thiếu metadata từ chối rõ. Đây là kiểm literal bảo thủ; chưa đo semantic
accuracy/model/context, chưa kiểm Core thật hoặc Linux. Test TC-2 chỉ bỏ
hai handler TC-6 khỏi danh sách stub CHUA_LAM; không bỏ ca hồi quy nghiệp vụ.

**Cần Core / Chờ Anh:** C-TC-01/02/03/04/05 và L-TC-01 như mục bổ sung
TC-6. Core/lead review metadata phân giải/allowlist/binding, cấp quyền sống/
RLS trước AI, trạng thái module/thời điểm và nhánh không AI. Lead review
cổng bổ sung §2.5 rồi mở PR. Không phát sinh câu hỏi mới cần Anh; TC-Q06
tiếp tục không tự xóa.

**Kiểm bàn giao:** `git diff --check` mã 0; 6/6 cặp mẫu/schema SHA-256 LF
khớp, 5/5 băm yêu cầu DEMO khớp bytes. Không bytecode/liên kết trong gói;
tệp lớn nhất 27044 bytes. Mọi thay đổi trong worktree này, nhánh
`codex/e_tra_cuu-tc-6`; không commit/push.

**Thời gian thực tế TC-6:** bắt đầu **15/11/2026 14:34** theo lead; kết thúc **15:06:11 (UTC+07:00)**, khoảng **0,54 giờ**; phiếu **4 giờ ƯỚC TÍNH**. Gồm đọc tài liệu, cài venv/SDK offline, triển khai, kiểm và tài liệu; không gồm chờ Core/model thật hoặc đo chất lượng thực tế.

### TC-6 — biên bản việc gộp TC-5 ngày 15/11/2026

**Kết luận: Đạt việc gộp; chưa đạt cổng kiểm chung AGENTS.md §5** vì CLI SDK
chuẩn vẫn thiếu cấu hình (C-TC-01 đã có). Trạng thái TC-6: **Chờ Core —
15/11/2026**. PR: **chờ lead mở**. Đã kiểm bằng Core giả (CoreGia).

**Đã làm:** giải đủ sáu tệp xung đột; giữ handler phân loại TC-5 và hai handler
câu hỏi/hàm/xếp hạng TC-6, lỗi riêng từng lát, nhánh 0 ứng viên và hai stub
soạn/xuất. Giữ nguyên test TC-5/TC-6 và mọi hàm test TC-2; harness gọi cả hai
bộ DEMO. README hợp nhất hành vi hiện tại, CHANGELOG và VIEC giữ nguyên hai
biên bản gốc cùng số liệu/thời gian lịch sử. NGUON cập nhật SHA-256 CRLF→LF.
Không sửa mã nghiệp vụ bốn mô-đun, Core/SDK, engine khác hoặc dependency.

**Kết quả kiểm thực:** venv Windows/Python 3.13.14, SDK 2.0.0 (wheel khớp
SHA256SUMS.txt), pytest 9.1.1; PYTHONUTF8/PYTHONDONTWRITEBYTECODE=1.

```text
.venv/Scripts/python -B -m pytest e_tra_cuu/tests -q --basetemp=.pytest-tmp
814 passed in 43.27s
0 failed, 0 skipped; mã thoát 0.
Gồm 548 hồi quy + 126 ca TC-5 + 140 ca TC-6; hai tệp test lát giữ nguyên bytes LF.

.venv/Scripts/python -B e_tra_cuu/tests/chay_demo_voi_core_gia.py
28/28 DEMO ĐẠT; mạng ngoài/lượt provider/Cloud=0 (không có provider trong harness).
Đã kiểm bằng Core giả (CoreGia); chưa chứng nhận quyền Core thật; ngăn RAM mất khi dừng.
Mã thoát 0; gồm đủ 11 ca phân loại/hàng chờ và 4 ca câu hỏi/xếp hạng.

.venv/Scripts/python -B e_tra_cuu/tests/kiem_doc_lap.py
[ĐẠT] Gói độc lập; không import cấm, bytecode hoặc liên kết.
Mã thoát 0.

.venv/Scripts/python -B -m kho_tri_thuc_sdk.thu e_tra_cuu/goi/e_tra_cuu
5/5 ví dụ lỗi CHUA_CAU_HINH; 0/5 ĐẠT; mã thoát 1.
Cả năm báo: Engine chưa được cấu hình. Admin vào Quản lý engine › Tra cứu tài liệu › Cấu hình.
```

**Thời gian thực tế việc gộp:** bắt đầu **15/11/2026 15:07**, kết thúc
**15:15:27 (UTC+07:00)**, khoảng **0.14 giờ**. Phiếu TC-6 ước tính
**4 giờ** cho triển khai; không có dự toán riêng cho việc gộp. Giờ code TC-6
trước đó giữ nguyên trong biên bản gốc, không cộng nhầm vào việc gộp.

**Lệch khỏi phiếu / quyết định tạm đã dùng:** chỉ việc gộp theo lệnh lead;
không thay đổi kiến trúc/nghiệp vụ. Giữ ngăn RAM và adapter CoreGia đã có.
Không commit/push hoặc merge --continue. Index merge nằm ngoài writable root
của phiên này; lead cần git add các tệp đã giải trước khi kết thúc merge.

**Cần Core / Chờ Anh mới phát sinh:** không có. C-TC-01/02/03/04/05 và các
mục lead đã ghi ở cả hai lát vẫn giữ nguyên; CLI chuẩn chưa đạt, chưa kiểm
Core/RLS/AI thật hoặc Linux. Không phát sinh câu cần Anh quyết thêm.

## Cần Core — bổ sung TC-7, 15/11/2026

- **C-TC-01/02/05:** giữ khoảng trống CLI §2.5: chạy thật cả 5 ví dụ chuẩn
  đều `CHUA_CAU_HINH`, mã 1; harness bổ sung đạt 36/36 với NganBoNho và
  quyền/tệp con giả. Chờ lead review cổng bổ sung, không sửa SDK để làm xanh.
- **C-TC-03:** cần binding trường/thực thể/đơn vị/hiệu lực/quote/offset đã xác
  thực do Core cấp ngoài payload ở `doc_quyen(viec_id).kiem_chung_tra_loi`.
  Profile ghim băm dữ liệu, tập trường câu hỏi, ngưỡng đo đã duyệt và mốc
  công bố/duyệt của bằng chứng. Tầng 1 cần quote/locator lưu cùng trường đã
  duyệt để tuân QĐ-4, không đọc ngược gốc/OCR. Metadata caller không thay
  profile. Đặc tả/seam và giới hạn tại `TC-7-KIEM-CHUNG.md`; **chưa phải API
  SDK thật**, thiếu cửa thì lỗi. Ngưỡng trong test chỉ DEMO, không kích hoạt
  nhóm thật hoặc thay ngưỡng từ phép đo được duyệt TC-Q15.
- **C-TC-04:** Core thực thi dừng tầng, RLS/quyền mọi nguồn, cache/hết hạn và
  K5 theo tập nguồn/phiên bản/mốc công bố/duyệt/thực thể/phạm vi/cờ thời điểm.
  TC-7 chỉ đề nghị K5 và cờ chưa lưu/chưa duyệt; adapter tầng 3 trong test
  không chứng minh OCR/TX hoặc ba tầng thật đã chạy.
- **L-TC-01 / lead Hỏi AI:** test nối **consumer Hỏi AI hiện có + Local giả**
  xác nhận `khong_thay_can_cu/kiem_trich_dan.dat=false`; kiểm mọi lá metadata
  và văn bản theo khuôn như giá trị nguyên văn đang chặn đường này, như
  giới hạn TC-5 đã ghi. TC-7 giữ không căn cứ, không sửa response để qua
  cổng. Cần lead review phân biệt metadata/binding và giá trị nghiệp vụ;
  nhánh Local đạt trong harness là fixture **theo protocol**, chưa xác nhận
  đường consumer/model thật trả lời thành công. Không sửa engine Hỏi AI.
- **TC-Q14 đã duyệt:** đã cập nhật cùng bảng chọn duy nhất ở phiếu §5.2.
  Không phát sinh câu hỏi cần Anh; TC-Q06 tiếp tục không tự xóa. Không sửa
  `_chung/docs/LOAI-DU-LIEU-RIENG.md`, Core, SDK hoặc nguồn cũ.

## Biên bản bàn giao TC-7 ban đầu — 15/11/2026

Biên bản lịch sử trước kiểm độc lập. Lead kết luận **KHÔNG ĐẠT** vì bốn lỗi
giá trị/thực thể/trường/đơn vị và trạng thái duyệt. Kết quả vòng sửa mới nhất
ở cuối tệp thay cho nhận định đủ phạm vi nghiệp vụ trong biên bản này.

**Kết luận: Chưa đạt cổng chuẩn** — đã hoàn thành và kiểm phạm vi TC-7 bằng
Core giả; CLI chuẩn vẫn lỗi thiếu cấu hình/ngăn của SDK 2.0. PR: **chờ lead mở**.

**Đã làm:** đúng bốn tệp runtime `tra_loi.py`, `kiem_chung.py`, `bang_chung.py`,
`chay.py`. Hai đường Python/Local, kiểm snapshot/quyền/prompt/chuyển tiếp/băm,
quote/offset/nguồn/phiên bản/vị trí, từng trường/thực thể/giá trị/đơn vị/hiệu
lực. Không khớp một phần `5` trong `5.000.000`, không lấy số của khoản vay B
cho A. Tiền nguyên/Decimal kèm mã tiền tệ, ngày ISO, giữ mã số 0 đầu. Thiếu
căn cứ/sai quan hệ thì xóa câu đề xuất và khẳng định, trả câu không số/nhãn null.
Thiếu ngưỡng/duyệt/hiệu lực/trường có lý do để Core quyết tầng tiếp.

TC-Q14 áp theo quyết định chiều: chỉ Python tầng 1 đủ điều kiện Xanh, có
LLM/văn bản mới chờ duyệt tối đa Vàng. Mâu thuẫn hiện hành giữ hai nguồn/giá
trị và cờ cần duyệt; bản hết hiệu lực không giả thành mâu thuẫn hiện hành.
Xuất phụ thuộc nguồn/cache và đề nghị K5, không tạo cache/duyệt/K5, không
ghi đĩa hoặc tệp tạm. Sau upload báo tiến độ/kiểm hủy để không nộp khi Core
đã hủy. Nguồn lỗi/thiếu quyền/chưa rõ/mất lease/ACK sai không XONG giả.

**Kết quả kiểm thực:** Windows, Python 3.13.14, pytest 9.1.1; venv riêng
`--system-site-packages`, SDK 2.0.0 cài wheel offline, SHA-256 khớp
`a507af85f40bbdb5e0dc541a46a17c1779800d0da39176dcfa43d54759790892`.
Hai mẫu NGAN-0 và schema không đổi; bộ test so băm CRLF→LF chạy trong hồi quy.
Đặt `PYTHONUTF8=1`, `PYTHONDONTWRITEBYTECODE=1`.

```text
.venv/Scripts/python -B -m kho_tri_thuc_sdk.thu e_tra_cuu/goi/e_tra_cuu
[LỖI] Nhận DEMO — Phân loại: Engine chưa được cấu hình.
[LỖI] Nhận DEMO — Cắt đoạn: Engine chưa được cấu hình.
[LỖI] Nhận DEMO — Phân tích câu hỏi: Engine chưa được cấu hình.
[LỖI] Nhận DEMO — Xếp hạng lại: Engine chưa được cấu hình.
[LỖI] Nhận DEMO — Soạn trả lời tầng 1: Engine chưa được cấu hình.
Thông điệp đầy đủ chung: Engine chưa được cấu hình. Admin vào Quản lý engine › Tra cứu tài liệu › Cấu hình.
0/5 ĐẠT; 5 lỗi CHUA_CAU_HINH; mã thoát 1.

.venv/Scripts/python -B -m pytest e_tra_cuu/tests -q
952 passed in 21.65s
0 failed, 0 skipped; mã thoát 0 (814 hồi quy + 138 TC-7).

.venv/Scripts/python -B e_tra_cuu/tests/kiem_doc_lap.py
[ĐẠT] Gói độc lập; không import cấm, bytecode hoặc liên kết.
Mã thoát 0.

.venv/Scripts/python -B e_tra_cuu/tests/chay_demo_voi_core_gia.py
36/36 DEMO ĐẠT; mạng ngoài/lượt provider/Cloud=0 (không có provider trong harness).
Đã kiểm bằng Core giả (CoreGia); chưa chứng nhận quyền Core thật; ngăn RAM mất khi dừng.
Mã thoát 0 (28 ca nền + 8 ca TC-7).
```

138 ca TC-7 gồm hai đường/nhiều tầng giả, money/date/Decimal/số lớn/0 đầu,
quote bịa/offset Unicode/UTF-16/trang giả/trang có thật nhưng sai đoạn,
nhầm trường/thực thể/tiền tệ/đơn vị/tiền với tỷ lệ, chuyển ngày khai rõ,
chưa duyệt/hết hiệu lực/ngưỡng thấp/thiếu ngưỡng/ngoài trường, văn bản mới,
hai nguồn mâu thuẫn/AI giấu một bên, không căn cứ không số, metadata/Cloud/
hủy/mất lease/ChuaRo/ACK/gửi lại/quá trần, không ghi đĩa/mạng thật. Test
consumer Hỏi AI thật trong repo với Local **giả** được đếm riêng là ca từ
chối đúng, không là ca pipeline trả lời thành công. Toàn bộ **đã kiểm bằng
Core giả (CoreGia)**; chưa kiểm Linux/Core/RLS/model thật hoặc chất lượng
nghiệp vụ, không công bố ba tầng thật đã chạy.

**Lệch khỏi phiếu / quyết định tạm đã dùng:** trong bốn tệp runtime, thêm lớp
bọc chuẩn bị AI tầng 1 vì TC-4 trước đó chỉ mở AI tầng 2/3. Chỉ Core cấp đủ
profile thì mới mở; không có profile vẫn từ chối như TC-4. Để kiểm chứng
được ngữ nghĩa, câu AI chỉ nhận mẫu xác định, chưa hỗ trợ diễn giải tự do.
Profile/binding/ngưỡng đo là seam C-TC-03 tạm cần Core review; ngăn vẫn dùng
mẫu nguyên trạng. Chi tiết tại `TC-7-KIEM-CHUNG.md` và README trong gói.
Không thêm dependency, không sửa nguồn cũ/Core/SDK/schema chung, không commit/push.

**Cần Core / Chờ Anh mới phát sinh:** cụ thể hóa C-TC-03/profile và nhánh AI
tầng 1; ghi giới hạn consumer Hỏi AI nêu trên. Không có quyết định mới chờ
Anh. Cổng CLI và quyền/ba tầng/K5/cache thật vẫn chờ C-TC-01…05/lead.

**Thời gian thực tế TC-7:** bắt đầu **15/11/2026 15:16**, kết thúc chốt
biên bản **15/11/2026 15:48:29 (UTC+07:00)**, khoảng **0.54 giờ**;
ước tính trong phiếu **5 giờ**. Đây là thời gian thực trong phiên, không phải
phép đo hiệu năng/model hoặc ước tính lại khối lượng triển khai thật.

### Cần Core sau kiểm độc lập TC-7 — 15/11/2026

- **C-TC-03 (đã có):** profile cần quote đủ ngữ cảnh trước/sau giá trị,
  quan hệ trường/thực thể chính xác và ngưỡng đã đo/được duyệt. Engine nay
  tự kiểm thực thể/nhãn gần nhất trong đoạn; không lấy profile làm bằng
  chứng duy nhất. Nguồn ngoài ngữ pháp được từ chối để Core cấp binding đã
  review, không mở lại tệp tầng 1 hoặc suy đoán nhãn.
- **C-TC-01 (đã có):** CLI SDK 2.0 vẫn chưa nạp ngăn/cấu hình/tệp con; 0/5
  CHUA_CAU_HINH, mã 1. Harness 36/36 không thay kết quả cổng chuẩn.
- Không phát sinh API/loại dữ liệu hoặc câu hỏi mới chờ Anh. Không sửa
  `_chung/**`, `ngan.py`, `cau_hinh.py`, Core, SDK hoặc engine khác.

## Biên bản sửa TC-7 sau kiểm độc lập KHÔNG ĐẠT — 15/11/2026

**Kết luận: Chưa đạt cổng chuẩn** — đã sửa bốn lỗi lead chỉ ra và kiểm lại
bằng Core giả; CLI chuẩn còn thiếu cấu hình/ngăn SDK 2.0. PR: **chờ lead mở**.

**Đã làm:** sửa đúng hai tệp runtime `kiem_chung.py`, `tra_loi.py`.
Giá trị phải thuộc thực thể và nhãn trường gần nhất đứng trước trong cùng
dòng/mệnh đề/ô bảng; map ô tầng 2/3 được kiểm từ nguồn thực. Nhãn cạnh
tranh ngoài trường đang hỏi vẫn được xét. Sai quan hệ/mơ hồ trả không căn
cứ, nhãn null và câu trả lời không số. Ngăn số bị bỏ %, ‰, quy mô/tiền tệ/
đơn vị đo, kể cả quote cắt ngay trước đơn vị hoặc chỉ giữ khoảng trắng.

`tu_choi` mọi tầng bị loại khỏi căn cứ/mâu thuẫn. Tầng 2/3 chờ duyệt,
mốc duyệt tương lai, dưới ngưỡng hoặc thiếu ngưỡng chỉ Vàng khi quan hệ
đúng, có `ly_do` và cảnh báo Việt; tầng 1 tiếp tục chặn. Ca đúng và điểm
bằng ngưỡng vẫn Xanh/Vàng theo TC-Q14. Cập nhật TC-7-KIEM-CHUNG, CHANGELOG,
NGUON với SHA-256 sau chuẩn hóa CRLF→LF; không thêm dependency.

**Kết quả kiểm thực:** Windows, Python 3.13.14, SDK 2.0.0 từ wheel trong
repo, SHA-256 khớp SHA256SUMS.txt; pytest 9.1.1. Đặt PYTHONUTF8=1 và
PYTHONDONTWRITEBYTECODE=1; chạy trong venv `.venv` của worktree.

```text
.venv/Scripts/python -B -m pytest e_tra_cuu/tests -q --basetemp=.pytest-tmp
1210 passed in 46.01s
0 failed, 0 skipped; mã thoát 0.

.venv/Scripts/python -B e_tra_cuu/tests/chay_demo_voi_core_gia.py
36/36 DEMO ĐẠT; mạng ngoài/lượt provider/Cloud=0 (không có provider trong harness).
Đã kiểm bằng Core giả (CoreGia); chưa chứng nhận quyền Core thật; ngăn RAM mất khi dừng.
Mã thoát 0.

.venv/Scripts/python -B e_tra_cuu/tests/kiem_doc_lap.py
[ĐẠT] Gói độc lập; không import cấm, bytecode hoặc liên kết.
Mã thoát 0.

.venv/Scripts/python -B -m kho_tri_thuc_sdk.thu e_tra_cuu/goi/e_tra_cuu
[LỖI] Nhận DEMO — Phân loại: Engine chưa được cấu hình.
[LỖI] Nhận DEMO — Cắt đoạn: Engine chưa được cấu hình.
[LỖI] Nhận DEMO — Phân tích câu hỏi: Engine chưa được cấu hình.
[LỖI] Nhận DEMO — Xếp hạng lại: Engine chưa được cấu hình.
[LỖI] Nhận DEMO — Soạn trả lời tầng 1: Engine chưa được cấu hình.
Thông điệp đầy đủ chung: Engine chưa được cấu hình. Admin vào Quản lý engine › Tra cứu tài liệu › Cấu hình.
0/5 ĐẠT; 5 lỗi CHUA_CAU_HINH; mã thoát 1.
```

258 ca mới trong `tests/test_kiem_chung_tc_7.py`, cộng 952 ca nền; riêng
TC-7 nay 396 ca. Bộ tham số hóa bao gồm hai thực thể/hai dòng/hai thực thể
trong một ô, đảo thứ tự thực thể/giá trị, ô khác nhau không có TAB, ba ngày
trong cùng câu, nhãn sau giá trị/nhãn trùng, trạng thái duyệt/ngưỡng, đơn
vị bị bỏ/quote bị cắt và các ca đúng. Đã chạy bộ test ban đầu trước sửa để
tái hiện lỗi, không chỉ kiểm một bộ test luôn xanh.

**Lệch khỏi phiếu / quyết định tạm đã dùng:** vẫn trong TC-7, vòng sửa chỉ
2 tệp runtime. Giữ ngữ pháp hạn chế và từ chối khi chưa chứng minh được,
kể cả quote số/tiền kết thúc ngay tại giá trị; không suy đơn vị hoặc đọc
ngược gốc tầng 1. Đã kiểm bằng Core giả (CoreGia), NganBoNho và Local giả;
chưa kiểm Linux/Core/RLS/model thật. Không sửa Core/SDK/mẫu/schema chung,
không xóa tệp, không commit/push.

**Cần Core / Chờ Anh mới phát sinh:** không có; tiếp tục C-TC-01/03 và
các giới hạn tích hợp đã ghi. Lead kiểm độc lập lại và mở PR.

**Thời gian thực tế vòng sửa:** bắt đầu **15/11/2026 15:52**, kết thúc chốt
biên bản **15/11/2026 16:15:02 (UTC+07:00)**, khoảng **0.38 giờ**;
ước tính lát TC-7 trong phiếu **5 giờ**, không có ước tính riêng vòng sửa.


## TC-8 — 15/11/2026 — PR: chờ lead mở

- Đã triển khai xuất JSON qua Core, đối chiếu quyền, snapshot, băm, tác vụ, giai đoạn,
  tóm tắt và số đếm; giữ nguyên chi tiết, phụ thuộc cache và cờ đề nghị K5.
- Đã kiểm bằng Core giả (CoreGia): pytest 1229 passed; kiểm độc lập ĐẠT;
  harness có ngăn và nguồn DEMO 43/43 ĐẠT, không gọi mạng/provider/Cloud.
- CLI SDK chuẩn 0/5, mã thoát 1: năm ví dụ báo CHUA_CAU_HINH do SDK 2.0
  chưa cấp ngăn/cấu hình/tệp con; vì vậy **chưa đạt cổng chuẩn** theo §2.5.
- Cần Core: C-TC-01/02/03/05 vẫn cần cửa ngăn, cấu hình, tệp con xuyên bước,
  ngữ cảnh và kiểm quyền nguồn/ACK thực; Core thực thi cache, hết hạn và K5.
  Cổng harness bổ sung cần lead review; chưa kiểm Core thật, Linux hay RLS thật.
- Không commit/push; không phát sinh câu hỏi chờ Anh.

## TC-9 — Biên bản trả việc 15/11/2026 — PR: chờ lead mở

**Kết luận: Chưa đạt cổng chuẩn** — đã hoàn thành phạm vi TC-9 và kiểm giả;
CLI SDK 2.0 vẫn thiếu ngăn/cấu hình (C-TC-01), chưa tích hợp Core thật.

**Đã làm:** đúng bốn tệp mã `ui/cau_hinh.js`, `ui/trang_thai.js`,
`e_tra_cuu/trang_thai.py`, `e_tra_cuu/chay.py`. Cấu hình bám schema sẵn có,
đọc/lưu phien_ban_cau_hinh/CAS, không tự ghi default hay bật ngưỡng giả.
Màn trạng thái chỉ doc/tim dot_kiem, pháp nhân từng khoa/loc, cursor cùng
phạm vi và phân trang ≤500. Có hai phần danh sách/chi tiết đọc riêng, lỗi
từng phần bằng câu Việt cố định; thu quyền 401/403 ẩn dữ liệu đang hiện.
TextContent/sự kiện DOM an toàn, định dạng ngày/tiền kiểm bằng Node, không
mạng ngoài/eval/HTML chuỗi; không URL/model/khóa AI của engine khác.

Seam Python lấy hoặc tạo chống trùng, cùng khóa gửi lại không nhân số đếm;
sửa ảnh số đếm tuyệt đối có row_version trong một lô ≤100 mục, xung đột
rollback toàn bộ và yêu cầu đọc lại/thử lại. Chỉ metadata đã khai, bốn cặp
tử số/mẫu số và tham chiếu+băm báo cáo Core; không câu hỏi/nguyên văn/nguồn.
Mã DEMO/băm không xác thực người dùng; Core kiểm quyền. Không tự ghi bài đo
thật từ pipeline hoặc giả API quản trị SDK 2.1 đã tồn tại.

**Kết quả kiểm thực:** Windows, Python 3.13.14, SDK 2.0.0 cài offline vào
`.venv`, SHA-256 wheel khớp SHA256SUMS.txt; Node 24.18.0, không npm/mạng.

```text
.venv/Scripts/python -B -m kho_tri_thuc_sdk.thu e_tra_cuu/goi/e_tra_cuu
0/5 ĐẠT; 5 lỗi CHUA_CAU_HINH; mã thoát 1.
Năm ví dụ: Phân loại / Cắt đoạn / Phân tích câu hỏi / Xếp hạng lại / Soạn trả lời tầng 1.
Thông điệp chung: Engine chưa được cấu hình. Admin vào Quản lý engine › Tra cứu tài liệu › Cấu hình.

.venv/Scripts/python -B -m pytest e_tra_cuu/tests -q
1251 passed in 32.24s; 0 failed, 0 skipped; mã thoát 0.
Trong đó TC-9 có 22 ca; hai mẫu NGAN-0 tiếp tục khớp băm LF.

.venv/Scripts/python -B e_tra_cuu/tests/kiem_doc_lap.py
[ĐẠT] Gói độc lập; không import cấm, bytecode hoặc liên kết; mã thoát 0.

.venv/Scripts/python -B e_tra_cuu/tests/chay_demo_voi_core_gia.py
43/43 DEMO ĐẠT; mạng ngoài/lượt provider/Cloud=0; mã thoát 0.

node --test e_tra_cuu/tests/ui/*.test.js
29 passed, 0 failed, 0 skipped; mã thoát 0.

git diff --check
Không lỗi; mã thoát 0.
```

**Đã kiểm bằng Core giả (CoreGia)/NganBoNho/KttCore giả; chưa kiểm trình
duyệt thật**, Core/SDK 2.1 thật, lưu bền, RLS, Linux hoặc chất lượng model.
Test seam CoreGia dùng handler chỉ có trong tests, không thêm API SDK vào
runtime. KttCore giả kiểm quyền/bảng/loc/pháp nhân/cursor từng truy vấn,
test XSS, CAS xung đột đọc lại, lỗi quyền không lộ dữ liệu, null/chưa đo không
thành 0%. Test Python kiểm đồng thời lấy hoặc tạo, CAS cả lô rollback,
pháp nhân từng lệnh và ưu tiên ngăn việc; không có lượt Cloud/model thật.

**Lệch khỏi phiếu / quyết định tạm:** không vượt bốn tệp mã, không thay
schema/manifest khóa; KHAI-SDK-2.1 đổi quyền xem trạng thái từ admin_core
sang đề nghị `xem_dot_kiem_theo_phap_nhan` đúng yêu cầu không cấp Admin cho
user. Quyền này chưa có Core thật; phải từ chối mở màn khi chưa hỗ trợ.
Các phản hồi KttCore/phạm vi host và seam Python được ghi rõ là quy ước
test chờ Core đối chiếu trong README. RAM cảnh báo mất dữ liệu khi khởi
động lại. Không ghi tệp cấu hình/sổ/cache/tệp tạm, không thêm dependency,
không sửa ma-nguon/Core/SDK/mẫu chung, không xóa tệp, không commit/push.

**Cần Core / Chờ Anh mới phát sinh:** không có câu hỏi mới chờ Anh; tiếp
C-TC-01/03 cho SDK ngăn/cấu hình/UI, quyền xem theo pháp nhân, kiểm cursor,
nguồn báo cáo và cửa chung ghi bài đo thật. C-TC-02/04/05 giữ các giới hạn
trước. Harness là cổng bổ sung §2.5 cần lead review, không thay CLI chuẩn.

**Thời gian thực tế:** bắt đầu **15/11/2026 16:33**, kết thúc **15/11/2026 16:55:19 (UTC+07:00)**, khoảng **0.37 giờ** (ước tính trong phiếu: **3 giờ**).


## Biên bản TC-S22 — 15/11/2026 — PR: chờ lead mở

**Kết luận: Chưa đạt cổng chuẩn** — chuyển SDK 2.2.0 đã kiểm bằng Core giả
(CoreGia), toàn bộ test xanh; CLI chuẩn vẫn 0/5 vì wheel chưa có cách cấp
cấu hình DEMO và cửa nguồn. Không đổi điều kiện nghiệm thu để nhận đạt.

**Đã làm:** năm tệp mã có thay đổi ngữ nghĩa gồm chay.py, trang_thai.py,
ngu_canh_ai.py, ui/trang_thai.js và sql/001_tao_dot_kiem.sql. Manifest 0.2.0
khai ngăn/cấu hình/migration đúng SDK; SQL chỉ CREATE TABLE trong schema
eng_e_tra_cuu, đủ bảy cột hệ thống, kiểu text khớp truong. Ngăn pháp nhân
chỉ viec.ngan, không truyền pháp nhân trong khóa/lọc và không fallback.
Cấu hình đọc bản chụp viec.cau_hinh; không bảng cau_hinh, không xóa/đặt hạn
giữ khi TC-Q06 chưa chốt. Giữ CHUA_CAU_HINH, CAS/lô và chống trùng thật.
Bốn khuôn gắn đủ vai trò AI-12; quote/giá trị/offset sai tiếp tục bị chặn.

Venv mới không dùng system-site-packages, cài SDK --no-index --no-deps.
Phiên bản in thực 2.2.0; SHA wheel khớp SHA256SUMS.txt:
`0294ec69148313784e233913d60d402efdede4c14a44ff2fe424344839534984`.
Phụ thuộc test ghim riêng trong tests/requirements.lock, cài offline từ
các distribution đã có; không thêm dependency runtime. JSON Schema đầy đủ
được nạp trong CoreGia, không dựa vào validator tối giản khi thiếu jsonschema.

Chuyển KHAI-SDK-2.1.json, ngan.py, cau_hinh.py vào LUU-TRU/TC-S22 và lưu
README trước chuyển ở đó; 4/4 tệp giữ nguyên nội dung LF so với f2d73fc.
Bốn schema loại chung chỉ chuẩn hóa LF, không thay nội dung. Các tệp mã khác
trong gói chỉ đổi CRLF→LF: phải đi cùng kiểm kê bytes toàn gói và quy tắc eol
để checkout Windows/Linux không phá băm. Không tách riêng phần đổi LF làm
kiểm kê của lát này lệch bytes; không sửa logic ngoài năm tệp nêu trên.
Cập nhật VIEC/CHANGELOG/README/NGUON, không xóa tệp.

**Kết quả kiểm thực:** Windows, Python 3.13.14, SDK 2.2.0, pytest 9.1.1;
PYTHONUTF8=1 và PYTHONDONTWRITEBYTECODE=1.

```text
.venv/Scripts/python -B -m kho_tri_thuc_sdk.thu e_tra_cuu/goi/e_tra_cuu
[LỖI] Nhận DEMO — Phân loại: "Engine chưa được cấu hình. Admin vào Quản lý engine › Tra cứu tài liệu › Cấu hình."
[LỖI] Nhận DEMO — Cắt đoạn: "Engine chưa được cấu hình. Admin vào Quản lý engine › Tra cứu tài liệu › Cấu hình."
[LỖI] Nhận DEMO — Phân tích câu hỏi: "Engine chưa được cấu hình. Admin vào Quản lý engine › Tra cứu tài liệu › Cấu hình."
[LỖI] Nhận DEMO — Xếp hạng lại: "Engine chưa được cấu hình. Admin vào Quản lý engine › Tra cứu tài liệu › Cấu hình."
[LỖI] Nhận DEMO — Soạn trả lời tầng 1: "Engine chưa được cấu hình. Admin vào Quản lý engine › Tra cứu tài liệu › Cấu hình."
Engine e_tra_cuu 0.2.0: có ví dụ chạy thử DEMO chưa đạt.
0/5 ĐẠT, mã thoát 1. Không cổng thay thế.

.venv/Scripts/python -B -m pytest e_tra_cuu/tests -q --basetemp=.pytest-tmp --tb=short
1268 passed in 462.51s (0:07:42)
0 failed, 0 skipped; mã thoát 0.

.venv/Scripts/python -B e_tra_cuu/tests/kiem_doc_lap.py
[ĐẠT] Gói độc lập; không import cấm, bytecode hoặc liên kết.
Mã thoát 0.

.venv/Scripts/python -B e_tra_cuu/tests/chay_demo_voi_core_gia.py
43/43 DEMO ĐẠT; mạng ngoài/lượt provider/Cloud=0 (không có provider trong harness).
Đã kiểm bằng Core giả (CoreGia); chưa chứng nhận quyền Core thật;
ngăn SDK được kiểm trong bộ nhớ CoreGia, chưa kiểm lưu bền thật.
Mã thoát 0. Chỉ hồi quy bổ sung, không thay CLI chuẩn.

node --test e_tra_cuu/tests/ui/*.test.js
29 passed, 0 failed, 0 skipped; mã thoát 0.

Kiểm SQL/kiểm kê: 38/38 tệp khớp bytes/SHA-256; không băm chính kiểm kê.
Chỉ kiểm tĩnh DDL/schema/cột, chưa chạy migration trên Core/CSDL thật.
```

Giữ **1249 ca cũ** sau khi bỏ đúng **2 ca so băm cổng tạm** theo lệnh;
thêm **19 ca TC-S22**, tổng 1268. Đối chiếu AST với đầu nhánh xác nhận không
mất hàm test cũ nào khác. Các ca dùng API cũ đổi sang hành vi SDK 2.2.0:
KetQuaLenh sau commit, không xóa, pháp nhân từ việc, cursor offset không
vượt phạm vi. Không skip để làm xanh. Test tích hợp nạp consumer Hỏi AI
0.12.0 qua dat_cau_hinh, không import cổng tạm. Bốn tác vụ nhận metadata
đúng, tham số bịa vẫn sai; chuỗi Hỏi AI → TC tầng 2/3 đúng căn cứ chỉ Vàng,
sai tiền/offset không căn cứ. Quote toàn ngữ cảnh ngoài map tiếp tục bị TC
chặn dù consumer kiểm schema đạt. Không sửa phản hồi runtime để qua cổng.

Ngăn dùng CoreGia 2.2.0, gay_xung_dot_ngan và xem_ngan; có ca nguyên tử,
CAS/unique, hai luồng cùng khóa chỉ tạo một dòng, không đọc/ghi chéo pháp
nhân, không fallback app.ngan, dữ liệu còn khi engine khởi động lại trên
cùng CoreGia. Đổi cấu hình giữa việc không đổi bản chụp hiện tại, chỉ áp
vào việc kế tiếp. Không ghi tệp bền, không kết nối ngoài/Cloud. UI là DOM/
KttCore giả, chưa kiểm host thật. Không chứng nhận Core/RLS/Linux/model thật.

**Nhánh và main:** đầu phiên f2d73fc đã chứa origin/main 12ed8db cùng AI-11/
AI-12, xác nhận ancestor mã 0. Lệnh git merge --no-commit origin/main bị
chặn ghi ORIG_HEAD.lock ngoài writable root, không tạo commit. Trong lúc
làm phía lead cập nhật HEAD thành edab48a (merge main 8b8fb1d); Codex không
chạy commit/push. Tại chốt biên bản origin/main đã tiến tới a72384a, phần
chưa vào HEAD chỉ hai tài liệu _chung/docs/QUYET-DINH-ANH-20261115-CHIEU.md
(quyết định Mask) và e_trich_xuat/goi/e_trich_xuat/NGUON.md. Không đổi mã TC
hoặc Hỏi AI; lead cần đồng bộ mốc main này khi mở PR. Codex không chép/sửa
các tệp ngoài phạm vi để thay một merge Git.

**Thời gian thực tế:** bắt đầu **15/11/2026 17:51**, kết thúc chốt biên bản
**15/11/2026 18:38:27 (UTC+07:00)**, khoảng **0.79 giờ**.
**Ước tính trong phiếu: chưa ghi cho TC-S22** (CHUYEN-SDK-2.2 §4 chưa có dòng
Tra cứu); không lấy 3 giờ TC-9 làm ước tính TC-S22.

**Lệch khỏi phiếu / quyết định tạm đã dùng:** CLI chưa thể đạt bằng wheel
được giao; không tự sửa SDK hoặc thêm cổng DEMO. json/tep ở ngăn đổi thành
JSON có kiểm trong text; snapshot phiên bản cấu hình chưa biết để null;
khai UI chưa được SDK nhận nên chỉ lưu bản dự kiến; cursor kiểm theo khả
năng thật, không giữ giả định từ cổng tạm. Các điểm này được ghi ở Cần Core
TC-S22, không tuyên bố đã nối Core thật hoặc đo model.

**Cần Core / Chờ Anh mới phát sinh:** nạp cấu hình DEMO qua CLI chuẩn, public
phiên bản cấu hình trên Viec, kiểu ngăn cấu trúc/tham chiếu, đăng ký UI/
quyền host và cursor; tiếp tục C-TC-02/03/04/05. Không có câu hỏi mới chờ
Anh. Lead đồng bộ main mới, kiểm độc lập, commit và mở PR: **chờ lead mở**.

## Biên bản TC-10 — DEMO toàn tuyến, 15/11/2026

PR: **chờ lead mở**. Bắt đầu **18:45** theo lead; kết thúc **15/11/2026 19:25:59 (UTC+07:00)**, **0.68 giờ** so với **4 giờ ƯỚC TÍNH**.
Phạm vi: 0 tệp Python/JS runtime thay đổi; chỉ DEMO,
`engine.json.chay_thu_demo`, tests/công cụ offline, kiểm kê và tài liệu.

- Pytest **1330 passed, 0 skipped, 80.06 giây**, mã 0; kiểm độc lập mã 0; kiểm kê **141/141** tệp khớp bytes/SHA.
- Harness **55/55** hồi quy + bộ đáp án **38/38** ca, không gộp hai mẫu số.
  Bốn chỉ số DEMO: **12/12 trả lời, 12/12 trích dẫn, 6/6 từ chối, 20/20
  phân loại**; riêng nhóm 02 **11/11, 11/11, 6/6, 2/2**. Không ca skip/chưa
  đo trong bộ DEMO đã chạy; accuracy model thật/null, không ngưỡng thật.
- Ghi một bài `DEMO-TC10` qua `viec.ngan` thật trên CoreGia; báo cáo Core
  có bytes/băm thật, gửi lại không nhân đếm. Node/KttCore giả **30/30**.
- CLI chuẩn **0/12/mã 1**: giữ năm ca cũ thiếu cấu hình; bảy ca tệp con thiếu
  cửa Core. Máy sạch Windows import/cài SDK/không bytecode đạt, vẫn CLI
  0/12/mã 1. Không tính cổng lỗi là đạt; Linux/Core thật chưa kiểm.
- Artifact: `TC-10-KET-QUA-DEMO.json`, `TC-10-MAY-SACH-WINDOWS.json`,
  `TC-10-KIEM-CHUNG.md`. Đã kiểm bằng Core giả (CoreGia); 0 Cloud/provider
  thật. Không sửa Core/SDK/schema chung/ma-nguon, không commit/push.

## Biên bản TC-11 — công cụ đo DEMO ngoài runtime, 15/11/2026

**Kết luận: Chưa đạt cổng nghiệm thu chung.** Phần công cụ chạy khô và seam
đo đã kiểm; CLI chuẩn còn lỗi đã biết, adapter thật khóa C-TC-06. Phép đo thật
**CHỜ ANH TỰ CHẠY** sau khi Core công bố đủ hợp đồng và lead nối adapter.
PR: **chờ lead mở**.

**Đã làm:** `cong-cu/thu_tra_cuu_that.py`, `THU-TRA-CUU-THAT.cmd` ASCII và
README; 2 tệp mã ngoài runtime. Chỉ đọc đúng bộ DEMO đã ghim, JSON nghiêm và
băm nguồn/đáp án/phiên bản. Manifest ghim bài đo chỉ tham chiếu phiên bản/băm
trên Core, không giá trị cấu hình trên đĩa. Chạy khô không tạo adapter/mạng/
tệp; tùy chọn artifact có workspace, không ghi đè/thoát phạm vi/ghi goi/.
Không tạo tệp tạm; không có tệp tạm runtime cần dọn.

Bộ chấm lấy kết quả xuất thật của TC-10 trên CoreGia, kiểm riêng từng model:
12/12 trả lời, 12/12 trích dẫn, 6/6 từ chối, 20/20 phân loại. Ba ID trong test
đều DEMO giả, **không** là gpt-oss/Qwen/Gemma đã phát hiện thật. Đếm số này chỉ
kiểm cơ chế bộ chấm, không chất lượng model. Bổ sung chấm đoạn/vị trí,
câu hỏi/hàm/xếp hạng theo đáp án ghim; thiếu đáp án để chưa đo. Kiểm tiền/
ngày/thực thể/nguồn/bản/offset, context/tokenizer đầy đủ, không dùng ký tự/4
làm số runtime, không cắt/chuyển Cloud/batch. ChuaRo/202/mất ACK dừng nộp,
không gửi lại mù; hủy không khẳng định Core đã hủy việc. Telemetry thiếu
null + lý do, thời gian công cụ tính giây riêng. Biên bản Core/tải không có
bằng chứng giữ chưa kiểm. Báo cáo allowlist không nội dung nguồn/đáp án/
đường máy/URL/khóa; ưu tiên RAM/Core.

**Kết quả kiểm thực chạy** trên Windows, venv worktree Python 3.13.14,
SDK **2.2.0** cài wheel offline; SHA-256
`0294ec69148313784e233913d60d402efdede4c14a44ff2fe424344839534984`
khớp `SHA256SUMS.txt`. Dependency test chép offline từ bản đã cài, theo
`tests/requirements.lock`, không thêm dependency runtime.

```text
.venv/Scripts/python -B -m kho_tri_thuc_sdk.thu e_tra_cuu/goi/e_tra_cuu
0/12 ĐẠT, mã thoát 1:
5 CHUA_CAU_HINH: Engine chưa được cấu hình.
7 TC_CHUA_CO_CUA_CORE: Core chưa cấp đủ cửa nguồn và quyền tra cứu.
Giới hạn CLI theo phiếu §2.5; chưa đạt, không thay cổng.

.venv/Scripts/python -B -m pytest e_tra_cuu/tests -q
1431 passed in 164.53s (0:02:44); 0 failed, 0 skipped; mã 0.
Trong đó TC-11: 101 ca; không bỏ/skip ca cũ.

.venv/Scripts/python -B e_tra_cuu/tests/kiem_doc_lap.py
[ĐẠT] Gói độc lập; không import cấm, bytecode hoặc liên kết. Mã 0.

.venv/Scripts/python -B e_tra_cuu/tests/chay_demo_voi_core_gia.py
55/55 DEMO ĐẠT; bộ đáp án 38/38 ca, 31 lượt Local giả.
Trả lời 12/12; trích dẫn 12/12; từ chối 6/6; phân loại 20/20.
Ngăn SDK trên CoreGia: 1 bài DEMO-TC10, gửi lại không nhân số đếm.
Mạng ngoài/provider thật/Cloud=0; mã 0. Không thay CLI chuẩn.

node --test e_tra_cuu/tests/ui/*.test.js
30 passed, 0 failed, 0 skipped; mã 0.

.venv/Scripts/python -B e_tra_cuu/cong-cu/thu_tra_cuu_that.py
CHẠY KHÔ: đã kiểm băm bộ DEMO; không mạng/ghi bền mặc định.
Phép đo thật CHỜ ANH TỰ CHẠY. Mã 0.

Kiểm kê: 141/141 tệp khớp bytes/SHA-256; chỉ đổi mục CHANGELOG.md.
CMD ASCII, bytecode trong goi/=0; git diff --check mã 0.
```

**Đã kiểm bằng Core giả (CoreGia)/adapter giả/KttCore giả.** Không chạy
CLI `--that`, không provider/Cloud/máy thật, không thay đổi Windows, không
đo PostgreSQL/extension/tải/model/RLS/UI host thật. Linux chưa kiểm. Test
CoreThat chỉ dùng địa chỉ `.invalid` và seam từ chối trước mạng/nhập khóa.

**Thời gian thực tế:** bắt đầu **15/11/2026 19:53**, kết thúc **20:16
(UTC+07:00)**, khoảng **0,38 giờ**, so với **4 giờ ƯỚC TÍNH** trong phiếu.

**Lệch khỏi phiếu / quyết định tạm đã dùng:** chưa triển khai adapter HTTP
đo thật vì không có hợp đồng public đủ các cửa, không tự đoán route/schema
hoặc sửa Core/Hỏi AI. Chốt thiếu môi trường là hành vi từ chối theo phiếu,
không báo đã nối Core. Ba tác vụ bổ sung cần lead cấp đáp án; không lấy
assert đơn vị thay chất lượng thật. Không sửa Python/JS runtime, SQL DDL,
manifest năng lực, SDK/Core/engine khác/ma-nguon; CHANGELOG và kiểm kê gói
chỉ metadata tài liệu. Không commit/push.

**Cần Core / Chờ Anh mới phát sinh:** C-TC-06 như mục Cần Core; tiếp tục
C-TC-01…05, L-TC-01/02. TC-Q08/15 cập nhật tại **bảng chọn duy nhất** phiếu
§5.2; TC-Q06 không tự xóa; không có câu hỏi mới. Chưa chốt model/ngưỡng
hoặc công bố accuracy thật. Lead review biên bản và nối adapter sau khi
có hợp đồng; Anh tự chạy công cụ trên môi trường thật khi đủ cửa.

Tại kiểm cuối: HEAD `e17bf86`, origin/main `e84e83f` tiến thêm 4 commit chỉ
ở e_mask; chưa đổi mã TC/Hỏi AI. Các số kiểm trên HEAD hiện tại; lead đồng
bộ main trước mở PR. Codex không merge/commit/push hoặc sửa tệp ngoài phạm vi.

## Biên bản UI-TC — 21/11/2026 — PR: chờ lead mở

**Kết luận: Chưa đạt cổng nghiệm thu chung** — màn UI-TC và kiểm hồi quy
đã đạt bằng môi trường giả, CLI chuẩn còn thiếu cửa Core đã biết.

**Đã làm:** hai màn bỏ xưng hô; màn cấu hình chia Cơ bản/Nâng cao theo ảnh
mẫu, hai cột desktop/một cột mobile. Cơ bản giữ ngưỡng chỉ đọc và độ dài
mục tiêu mỗi đoạn; Nâng cao thu gọn chứa bộ quy tắc và toàn bộ trần hiện có.
Mỗi ô có nhãn, hướng dẫn, mẫu; lỗi cạnh ô và tự mở phần chứa lỗi khi lưu.
Giữ CAS, đọc lại bản mới khi tranh chấp; khóa sửa/đọc lại/lưu lặp trong
lúc lưu. Bỏ cảnh báo ngăn RAM lỗi thời sau chuyển SDK 2.2.0.

Bổ sung title/description/examples tiếng Việt cho đủ **26 trường**, kể cả
trường đối tượng/lồng nhau; mô tả gốc có cấu trúc/kiểu/điều kiện bắt buộc/
giá trị cho phép/mặc định và mẫu DEMO đầy đủ. Đối chiếu với HEAD: **mọi
ràng buộc schema giữ nguyên**; mẫu qua JSON Schema và kiểm nghiệp vụ JS.
Không sửa Python runtime, engine.json, mặc định hoặc hành vi xử lý việc.

`KHAI-SDK-2.1.json` chỉ khai dự kiến hai màn/quyền, danh sách thao tác/bí mật
rỗng; không phục hồi ngăn RAM/schema ngăn cũ. Cập nhật kiểm kê SHA-256 và
byte count **142/142 tệp** (không tính chính kiểm kê), giữ LF theo
`.gitattributes` để không lệch băm khi checkout. Phạm vi kỹ thuật: hai tệp
JS, schema, khai màn và kiểm kê; không thêm dependency runtime.

**Kết quả kiểm thực chạy** bằng `.venv/Scripts/python`, Python 3.13.14,
SDK **2.2.0** cài wheel offline. SHA-256 wheel
`0294ec69148313784e233913d60d402efdede4c14a44ff2fe424344839534984`
khớp `SHA256SUMS.txt`. Dependency test chép offline đúng lock hiện có.
Đặt `PYTHONUTF8=1` để xuất báo cáo tiếng Việt trên Windows.

```text
.venv/Scripts/python -B -m kho_tri_thuc_sdk.thu e_tra_cuu/goi/e_tra_cuu
0/12 ĐẠT; mã thoát 1.
5 CHUA_CAU_HINH: Engine chưa được cấu hình.
7 TC_CHUA_CO_CUA_CORE: Core chưa cấp đủ cửa nguồn và quyền tra cứu.
Không thay CLI bằng harness hoặc tạo cấu hình DEMO trong runtime.

.venv/Scripts/python -B -m pytest e_tra_cuu/tests -q
1431 passed in 695.74s (0:11:35)
0 failed, 0 skipped; mã thoát 0.

.venv/Scripts/python -B e_tra_cuu/tests/kiem_doc_lap.py
[ĐẠT] Gói độc lập; không import cấm, bytecode hoặc liên kết.
Mã thoát 0.

node --test e_tra_cuu/tests/ui/*.test.js
37 passed, 0 failed, 0 skipped; mã thoát 0.

.venv/Scripts/python -B e_tra_cuu/tests/chay_demo_voi_core_gia.py
55/55 DEMO ĐẠT; mạng ngoài/provider thật/Cloud=0; mã thoát 0.
TC-10: 38/38 ca theo đáp án DEMO, 31 lượt Local giả.

Kiểm kê: 142/142 khớp bytes/SHA-256; bytecode trong goi/=0.
git diff --check: mã thoát 0.
```

Lượt pytest ban đầu phát hiện kiểm kê gói chưa cập nhật; đã cập nhật đủ
tệp/băm và chạy lại toàn bộ, không bỏ hoặc skip ca kiểm.

**Đã kiểm bằng Core giả (CoreGia)** cho nghiệp vụ, KttCore giả cho UI.
Các đường UI: đọc/lưu, nhập sai, CAS, thu quyền, phản hồi chậm/unmount,
chống lưu lặp, ngưỡng chỉ đọc và XSS/cấm mạng. UI-TC không có máy/dịch vụ
hoặc bí mật: nút kiểm kết nối/bốn ký tự cuối không áp dụng; test xác nhận
không chạm cổng thao_tac/bi_mat, không thêm ô API key. Chưa kiểm Linux,
khung Core thật hoặc chất lượng model thật.

**Ảnh bàn giao:** `docs/ui-tc/README.md` liên kết 4 ảnh thật của mã màn với
KttCore giả: Cơ bản desktop/mobile, Nâng cao và lỗi nhập trần số trang.
Đã xem và rà bố cục; không dùng ảnh dựng thay cho kiểm trình duyệt Core.

**Thời gian thực tế:** bắt đầu **21/11/2026 21:43**, kết thúc **22:20
(UTC+07:00)**, khoảng **0,62 giờ**, so với **3 giờ ƯỚC TÍNH** trong phiếu.

**Lệch khỏi phiếu / quyết định tạm đã dùng:** schema thực tế có **13 trần
ngân sách + 2 trần cắt đoạn**, không phải 14; chuyển đủ 15 vào Nâng cao,
không bỏ trường/nới trần. Ngưỡng giữ chỉ đọc theo quyết định engine TC-9,
không tự đo hoặc kích hoạt. Không đổi engine.json nên không sinh lại danh
mục; không commit/push. PR: **chờ lead mở**.

**Cần Core / Chờ Anh mới phát sinh:** cửa D nạp màn/kiểm quyền và hiển thị
hướng dẫn schema; tiếp tục C-TC-01/02/05 cho CLI cấu hình/quyền/tệp DEMO.
Không phát sinh câu hỏi mới chờ Anh; chi tiết ở mục Cần Core — UI-TC.

## Cần Core — MAN, 02/12/2026

- **Đã bật ở gói 0.3.0:** một `giao_dien_quan_tri`, quyền `admin`, hai thẻ
  Cấu hình (`ui/cau_hinh.js`) và Trạng thái bài đo (`ui/trang_thai.js`);
  thao tác `ghi_bai_do_demo` 10 giây. Core cần cài gói/review tài nguyên theo
  cửa D/E SDK ≥2.7.0, kiểm quyền/CAS/asset băm trên môi trường thật. Các ghi
  chú UI-TC “chưa có cửa D” ở trên là lịch sử trước MAN.
- **Phân loại D2:** không có thành phần riêng soạn Cài đặt bước/bộ tham số
  quy trình trong `ui/`; không có tệp D2 bị khai nhầm hoặc cần chuyển cửa.
  Cả hai tệp cũ đều là màn quản trị. Ngưỡng cấu hình vẫn chỉ đọc.
- **Danh sách chọn pháp nhân cho màn engine:** hợp đồng `hienThi` và sdk
  engine 2.7 chỉ cấp cổng đọc ngăn với phạm vi tường minh, chưa cấp danh sách
  tên pháp nhân/đổi phạm vi. Hiện Admin nhập UUID được Core cấp; màn tạo
  `KttCore.engine(ma,{phap_nhan_id,signal})`, Core kiểm quyền mỗi lần.
  Cần cửa chung cung cấp danh sách pháp nhân được phép để thay ô UUID bằng
  danh sách tên, không tự đặt API hoặc lấy danh sách của module khác.
- **Pháp nhân khi ghi:** `ghi_bai_do_demo` lấy duy nhất ngữ cảnh việc Core
  đã xác thực; không lấy từ ô UUID đọc trạng thái hoặc payload. Đã kiểm
  cô lập/thiếu phạm vi bằng CoreGia. Lead cần đối chiếu pháp nhân của việc
  QUAN_TRI với ngăn `dot_kiem` trên Core thật; thao tác thiếu phạm vi từ chối
  `TC_THIEU_NGU_CANH`. Không diễn giải test `pn-demo` thành xác nhận RLS thật.
- **Người dùng thường:** màn quản trị mới chỉ dành Admin Core; màn xem bài
  đo theo quyền nghiệp vụ cho user thường vẫn cần host/cửa module phù hợp,
  không cấp Admin toàn engine để dùng màn.
- **CLI chuẩn:** tiếp tục C-TC-01/02/05: 5 `CHUA_CAU_HINH`, 7
  `TC_CHUA_CO_CUA_CORE`, 0/12, mã 1. Không bỏ ví dụ hoặc tạo cấu hình DEMO
  trong runtime để làm xanh.
- **Danh mục engine cho module:** phiếu MAN cấm sửa `_chung/**`, nên không
  chạy công cụ ghi danh mục tại worktree này. Lead cần chạy
  `python _chung/cong-cu/sinh_danh_muc_engine.py` khi tích hợp; không có
  năng lực/chuỗi quy trình mới cần thêm GHI_CHU/CHUOI.

## Biên bản MAN — 02/12/2026 — PR: chờ lead mở

**Kết luận: Chưa đạt cổng nghiệm thu chung** — phần MAN hoàn tất bằng
CoreGia/KttCore giả; CLI chuẩn còn lỗi cấu hình/cửa nguồn đã biết.

**Đã làm:** nâng minor 0.2.1 → **0.3.0**, tương thích SDK >=2.7.0 <3.0.0,
venv riêng cài SDK **2.8.0** wheel repo offline (băm khớp SHA256SUMS).
Dependency test chép đúng lock có sẵn, không dùng system-site-packages.
Không có `phu_thuoc_python`/wheels ngoài SDK cần đổi.

Gộp hai màn quản trị qua `hienThi`, tab/bàn phím, signal hủy và bỏ phản hồi
chậm khi đổi phạm vi/đóng màn; CSS ngoài để qua quét tĩnh. Sửa hợp đồng cấu
hình thành `{cau_hinh,phien_ban_cau_hinh}`, bản chưa lưu null/0; CAS, hướng
dẫn/lỗi từng ô và ngưỡng chỉ đọc giữ nguyên. Trạng thái đọc ngăn theo ID,
trần 100 dòng, cursor và pháp nhân tường minh; màn chỉ đọc ngăn.

Đăng ký `ghi_bai_do_demo` bọc seam hiện có: tạo/gửi lại không nhân số đếm,
cập nhật lô CAS nguyên tử, chỉ metadata DEMO đã kiểm. Không lấy pháp nhân từ
payload; lọc lỗi, kiểm ngân sách 10 giây và hướng dẫn đọc lại sau lỗi/quá hạn
(không giả rollback hoặc tự gửi lại). Màn không thêm nút ghi ngăn/ô JSON.

Chuyển nguyên bản `KHAI-SDK-2.1.json` sang `LUU-TRU/MAN/`, không xóa. Đóng lại
bảy snapshot DEMO cho 0.3.0 bằng công cụ có sẵn, cập nhật băm liên quan và
manifest ví dụ; giữ nguyên bộ ca/đáp án, tám năng lực và xử lý việc. Đúng
**5 tệp mã runtime**: chay.py, index.js, cau_hinh.js, trang_thai.js, style.css.
Cập nhật README, CHANGELOG, NGUON/bảng băm và kiểm kê sau cùng.

**Kết quả kiểm cuối thực chạy:** Python 3.13.14, SDK 2.8.0 wheel nội bộ,
SHA-256 `070700e4690643d48e4a1a20d9e69b9d9b201c0b35a15942c562197398149598`.

```text
.venv/Scripts/python -B -m kho_tri_thuc_sdk.thu e_tra_cuu/goi/e_tra_cuu
0/12 ĐẠT; mã thoát 1.
5 CHUA_CAU_HINH; 7 TC_CHUA_CO_CUA_CORE (lỗi Core đã biết).

.venv/Scripts/python -B -m pytest e_tra_cuu/tests -q
1451 passed in 63.83s (0:01:03)
0 failed, 0 skipped; mã thoát 0.

.venv/Scripts/python -B e_tra_cuu/tests/kiem_doc_lap.py
[ĐẠT] Gói độc lập; không import cấm, bytecode hoặc liên kết.
Mã thoát 0.

node --test e_tra_cuu/tests/ui/*.test.js
43 passed, 0 failed, 0 skipped; mã thoát 0.

.venv/Scripts/python -B e_tra_cuu/tests/ui/chup_man.py
[ĐẠT] 4 ảnh DEMO rộng/hẹp, hai thẻ; không lỗi trang hoặc tràn ngang.
Mã thoát 0.

.venv/Scripts/python -B e_tra_cuu/tests/kiem_may_sach.py --bao-cao e_tra_cuu/docs/anh-man/may-sach-DEMO.json
Cài SDK offline/import độc lập: mã 0; bytecode=0; đã dọn tạm.
CLI chuẩn giữ 0/12, mã 1; 5 CHUA_CAU_HINH, 7 TC_CHUA_CO_CUA_CORE.

Kiểm kê: 143/143 khớp bytes/SHA-256, trừ chính kiểm kê.
Năng lực/ngăn/schema so với HEAD giữ nguyên; lưu trữ nguyên bytes.
git diff --check: mã thoát 0; chỉ sửa e_tra_cuu/.
```

Test MAN gồm 20 ca CoreGia/quét tĩnh: tạo/gửi lại, cập nhật CAS/thất bại,
đầu vào sai, thiếu ngữ cảnh, lỗi dịch vụ giả, quá hạn bằng đồng hồ/dịch vụ
giả và lọc lỗi. Thêm 6 ca Node qua điểm vào mới, bao gồm hai thẻ/bàn phím,
sdk được cấp/fallback, hủy trong lúc đọc, phạm vi UUID/đổi phạm vi chậm,
thu quyền và đọc ngăn bằng ID. 37 ca UI cũ tiếp tục xanh.

Lượt pytest đầu: 1449 passed, 2 failed do fixture đóng băng còn phiên bản
cũ sau tăng minor. Đã tái đóng băng bảy ví dụ bằng công cụ có sẵn, kiểm hai
ca lỗi trở lại xanh rồi chạy lại **toàn bộ** như số cuối ở trên. Không bỏ,
skip hoặc nới assertion. CLI chuẩn trở lại đúng nhóm lỗi Core cũ 5/7.


**Đã kiểm bằng Core giả (CoreGia)** cho thao tác/nghiệp vụ, KttCore giả và
Chromium headless cho UI. Ảnh rộng/hẹp của cả hai thẻ tại
`docs/anh-man/README.md`; đã xem bốn ảnh, không lỗi trang hoặc tràn ngang.
Chưa nối khung Core thật/RLS/lưu bền/Linux/model thật; không kích hoạt nhóm.

**Thời gian thực tế:** bắt đầu **02/12/2026 12:38**, kết thúc **13:01
(UTC+07:00)**, khoảng **0.38 giờ**; so với **2–4 giờ ƯỚC TÍNH** trong phiếu.

**Lệch khỏi phiếu / quyết định tạm:** nhập UUID pháp nhân để dùng cửa đọc
ngăn đã phát hành trong lúc SDK màn engine chưa có danh sách tên pháp nhân;
đã ghi Cần Core. Không có trình soạn D2 riêng. Không sửa `_chung/**`, SDK,
Core, engine khác; danh mục để lead sinh khi tích hợp theo giới hạn phiếu.
Không commit/push. Không thêm câu hỏi mới chờ Anh.
