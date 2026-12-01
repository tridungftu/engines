# VIỆC — danh sách việc duy nhất của project `e_hoa_don`

Trạng thái dùng một trong: **Chờ làm / Đang làm / Chờ Anh / Chờ Core / Xong** (ghi ngày và bằng chứng).

**Cập nhật 30/11/2026 — DL-4:** Anh đã duyệt dựng PDF khi được gọi theo phiếu module Download hóa đơn §4.1. Mở riêng `hoa_don.dung_pdf@1` trong gói 1.1.0; các ghi chú PDF “để sau” phía dưới là lịch sử. Phần tải và danh mục engine do lead phụ trách, không sửa trong lát này.

Các dòng 0–5 giữ dấu vết phiếu cũ. **Cập nhật 15/11/2026:** Anh đã chốt Q1–Q3: XML mốc 1; mở ZIP + bảng kê XLSX, PDF/tải cổng thuế để sau. HD-5/HD-6 đã hoàn tất lõi và cổng SDK ZIP trong RAM; HD-7 đã bổ sung XLSX trong RAM, HD-8 còn kiểm cài sạch ZIP/XLSX. Đã kiểm bằng Core giả (CoreGia), chưa nghiệm thu Core thật/quyền kho tệp hoặc Excel app. Các ghi chú “ZIP/bảng kê chờ Anh” và cấu hình/sổ JSON trên đĩa trong lịch sử bên dưới được thay bởi quyết định 15/11 và `GIAO-CODEX-DOT-2.md` §2: không lưu gì trên máy engine.

| # | Việc | Mã yêu cầu | Trạng thái | Ghi chú |
|---|---|---|---|---|
| HD-P78 | Đọc XML theo định dạng công bố TT78; sửa số 0 đầu trên PDF | Anh duyệt DL-Q14 và lệnh sửa ngày 01/12/2026 | Xong — 01/12/2026 | Engine 1.2.0; SDK 8/8; pytest 793 passed, 0 skipped; kiểm độc lập ĐẠT. PDF đúng số, giữ byte DEMO cũ; pattern tiền ZIP về bản cũ, chi tiết/XLSX giữ nguồn. Đã kiểm bằng Core giả (CoreGia). Chưa kiểm XSD/chữ ký số/hóa đơn thật. PR: chờ lead mở |
| DL-4 | Dựng bản xem PDF từ XML/ZIP bằng stdlib, có kiểm kê lỗi | Anh duyệt 30/11/2026, phiếu module §4.1 | Xong — 30/11/2026 | SDK 5/5; pytest 703 passed, 0 skipped; kiểm độc lập ĐẠT. Đã kiểm bằng Core giả (CoreGia). PR: chờ lead mở |
| 0 | Đọc `_chung\docs\YEU-CAU-CHUNG-ENGINE.md` và `docs\YEU-CAU-VA-HIEN-TRANG.md`; lập kế hoạch lát có giờ ước tính; trình Anh | — | Chờ làm | Kế hoạch phải đối chiếu 3 yêu cầu bắt buộc |
| 1 | Xin Anh **quyết định cuối** cho phiếu (9 lát, 29 giờ công ước tính) | — | Chờ Anh |  |
| 2 | G3-GOI-25: nguồn Node bảng kê trong gói | HD-2 | Chờ Anh | Quyền chép nguồn |
| 3 | HD-CONG-BO: mẫu ZIP/bảng kê | HD-5 | Chờ Anh |  |
| 4 | HD-NOI-PHIEN, HD-WIN: phiên Windows/Chromium thật | HD-3, 4 | Chờ Anh | Tài khoản Windows |
| 5 | HD-NOI-CORE, HD-GIAO-DIEN, HD-SO-TIEN, G3-GOI-26, HD-TONG | HD-6…10 | Chờ làm |  |
| 6 | HD-P — Lập phiếu giao Codex SDK 2.0 cho phần đọc XML đã rõ | HD-P | Xong — 14/11/2026 | `GIAO-CODEX-e_hoa_don.md`: 5 lát HD-0…HD-4, tổng 15 giờ **ước tính**, chưa triển khai; ZIP/bảng kê/tải và thử máy thật **chờ Anh chốt**. Chỉ tài liệu, không tạo `goi/`, không sửa `ma-nguon/`. PR: **chờ lead mở**. |
| 7 | HD-0 — Khung SDK 2.0 + XML DEMO thật + kiểm độc lập | HD-0 | Xong — 14/11/2026 (mốc giao việc) | Kiểm thực tế 15/11/2026: SDK 1/1 DEMO ĐẠT, pytest 63 passed/0 skipped, kiểm độc lập mã 0; đã kiểm bằng Core giả (CoreGia), chưa nghiệm thu Core thật. PR: **chờ lead mở**. |
| 8 | HD-1 — XML strict, tiền và vấn đề nguồn | HD-1 | Xong — 15/11/2026 | SDK 1/1 DEMO ĐẠT; pytest 157 passed, 0 skipped; kiểm độc lập mã 0. Đã kiểm bằng Core giả (CoreGia). Lead Claude duyệt doc.py + chay.py; trần 1.000 HHDVu chặn trước DTO/JSON. PR: **chờ lead mở**; xem mục Bàn giao HD-1. |
| 9 | HD-2 — Bàn giao tệp, hủy, mất lease và gửi lại qua SDK | HD-2 | Xong — 14/11/2026 (mốc giao việc) | Kiểm thực tế 15/11/2026: SDK 1/1 DEMO ĐẠT; pytest 259 passed, 0 skipped; kiểm độc lập mã 0. Đã kiểm bằng Core giả (CoreGia) và MayChuGia loopback. PR: **chờ lead mở**; xem Bàn giao HD-2 và `PR-HD-2.md`. |
| 10 | HD-3 — Bộ XML DEMO có đáp án và regression | HD-3 | Xong — 14/11/2026 (mốc giao việc) | Kiểm thực tế 15/11/2026: SDK 3/3 DEMO ĐẠT; pytest 283 passed, 0 skipped; kiểm độc lập mã 0. Đã kiểm bằng Core giả (CoreGia); 0 tệp runtime sửa. PR: **chờ lead mở**; xem Bàn giao HD-3 và `PR-HD-3.md`. |
| 11 | HD-4 — Ghim nguồn và cài sạch XML | HD-4 | Đang làm — 15/11/2026 (sửa CI Linux) | Mốc đầu: Windows đạt, 284 test. Lượt sửa: SDK 3/3 ĐẠT; pytest 298 passed, 0 skipped; kiểm độc lập và cài sạch Windows đạt. Đã kiểm bằng Core giả (CoreGia); chờ CI Linux/Python 3.11 xác nhận, Core thật chưa kiểm. PR: **chờ lead cập nhật mã**. |
| 12 | HD-P2 — Phiếu ZIP + bảng kê XLSX, chỉ tài liệu | HD-P2 | Xong — 15/11/2026 | Q1–Q3 đã chốt; thêm HD-5…HD-8, tổng **14 giờ ước tính**. SDK 3/3 DEMO ĐẠT; pytest **298 passed in 39.00s, 0 skipped**; kiểm độc lập ĐẠT. Đã kiểm bằng Core giả (CoreGia), chỉ hồi quy XML hiện có. PR: **chờ lead mở**. |
| 13 | HD-5 — Lõi ZIP, báo cáo từng entry, xác nhận không cấu hình tệp trên đường chạy | HD-5 | Xong — 15/11/2026 | SDK 3/3 DEMO ĐẠT; pytest 367 passed in 45.80s, 0 skipped; kiểm độc lập mã 0. Đã kiểm bằng Core giả (CoreGia); 69 ca HD-5, 2/4 tệp runtime. Chưa đăng ký ZIP. PR: **chờ lead mở**; xem Bàn giao HD-5. |
| 14 | HD-6 — Công bố `hoa_don.doc_zip@1`, JSON qua Core | HD-6 | Xong — 15/11/2026 | SDK 4/4 DEMO ĐẠT; pytest 472 passed in 79.93s, 0 skipped; kiểm độc lập mã 0. 105 ca HD-6, 2/2 runtime; đã kiểm bằng Core giả (CoreGia), chưa nghiệm thu Core thật/quyền kho tệp. PR: **chờ lead mở**; xem Bàn giao HD-6. |
| 15 | HD-7 — `hoa_don.bang_ke_xlsx@1`, tiền text exact + currency | HD-7 | Xong — 15/11/2026 | Python stdlib, 3/3 runtime; hai sheet OOXML trong RAM; đã kiểm bằng Core giả (CoreGia), chưa kiểm Core thật/Excel app/Linux. Kết quả thật và thời gian ở Bàn giao HD-7; PR: **chờ lead mở**. |
| 16 | HD-8 — Oracle ZIP/XLSX, nguồn và cài sạch | HD-8 | Chờ làm — 15/11/2026 | Sau HD-7; 2 giờ ước tính; Windows/Linux ghi đúng môi trường thực chạy, không suy thành kiểm Core thật. |

HD-P không thay quyết định cuối của Anh cho phiếu 9 lát/29 giờ cũ; **quyết định Anh 15/11 là căn cứ mới cho HD-P2**. Bản SDK 2.0 dùng `hoa_don.doc_xml@2`, không tự chuyển quy trình `@1`; ZIP `tep` → `truong` + JSON, XLSX nhận `truong` từ bước đọc rồi trả `truong` + tệp. Không loại dữ liệu riêng mới. XML 15 + ZIP/XLSX 14 = **29 giờ triển khai ước tính**, không gồm HD-P2 (1 giờ ước tính), PDF/portal hoặc thời gian chờ. Q1–Q3 đã chốt tại phiếu §5.2; Q5–Q8 tải/Windows/màn nghiệp vụ để sau.

Kiểm HD-P ngày 14/11/2026: regex theo đầu bài trích đủ **5/5 khối lệnh §4**, dòng mở khối là ba backtick trơn; khớp 5 mã lát HD-0…HD-4 và tổng 4 + 3 + 3 + 3 + 2 = **15 giờ ước tính**; `git diff --check` mã 0, phạm vi đúng hai tệp tài liệu. Ba lệnh kiểm engine AGENTS.md §5 **không áp dụng** theo đầu bài chỉ tài liệu. Chưa chạy kiểm chức năng engine hoặc CoreGia trong HD-P; các lệnh kiểm trong phiếu là yêu cầu của lát tương lai.

### Bàn giao HD-P2 — 15/11/2026, PR: chờ lead mở

**Điều chỉnh theo lead 15/11:** Python stdlib, đối chiếu nguồn cũ bằng đọc tĩnh. SDK 3/3 ĐẠT; pytest 298 passed, 0 skipped (39.33s); kiểm độc lập ĐẠT; regex 9/9; git diff --check đạt. Đã kiểm bằng Core giả (CoreGia), chỉ hồi quy XML; ZIP/XLSX chưa triển khai. PR: chờ lead mở. Cần Core: fixture tệp lồng trong truong. Thời gian điều chỉnh: 07:43–07:49, khoảng 0,10 giờ; ước tính HD-P2: 1 giờ.

Kết luận: **Đạt phạm vi tài liệu HD-P2** — đã kiểm bằng Core giả (CoreGia) đối với gói XML hiện có; chưa triển khai/nghiệm thu ZIP hoặc XLSX.

Đã làm: cập nhật phiếu với HD-5 (4 giờ), HD-6 (3 giờ), HD-7 (5 giờ), HD-8 (2 giờ), tổng **14 giờ triển khai ước tính**; đủ lệnh giao, phụ thuộc, trần tệp mã và điều kiện đạt. Thiết kế hai năng lực riêng, JSON từng entry + dấu trùng, XLSX hai sheet, cell tiền text exact/currency/số 0 đầu. Lead chốt Python stdlib; tham chiếu tĩnh cách chiếu cột/định dạng nguồn cũ theo CD-096 A1 chỉ nội bộ. Q1–Q3 đã chốt; PDF/portal để sau. Không lưu cấu hình/sổ/cache trên máy; khi cần giữ dữ liệu dùng Ngan/RAM. Bổ sung CHANGELOG theo AGENTS.md §5 và SHA tài liệu mới trong NGUON, giữ bảng hash lịch sử.

Kết quả thật trên Windows/Python 3.13.14: venv riêng worktree; SDK 2.0.0 cài wheel offline `--no-index --no-deps`, SHA-256 khớp SHA256SUMS.txt; pytest 9.1.1 và phụ thuộc kiểm thử chép offline từ môi trường có sẵn. Không thêm dependency runtime. Ba lệnh đặt `PYTHONDONTWRITEBYTECODE=1`:

| Lệnh | Kết quả | Mã thoát |
|---|---|---:|
| `.venv\Scripts\python -m kho_tri_thuc_sdk.thu e_hoa_don/goi/e_hoa_don` | **3/3 DEMO [ĐẠT]** | 0 |
| `.venv\Scripts\python -m pytest e_hoa_don/tests -q --basetemp=.pytest-tmp` | **298 passed in 39.00s, 0 skipped** | 0 |
| `.venv\Scripts\python e_hoa_don/tests/kiem_doc_lap.py` | **[ĐẠT] AST/import, cây gói và tiến trình sạch** | 0 |

Kiểm tài liệu: trích **9/9 khối lệnh HD-0…HD-8** bằng regex, bốn lát mới đủ giờ/điều kiện đạt và quy tắc tạm/finally; tổng 4 + 3 + 5 + 2 = 14 giờ. Đối chiếu SHA CHANGELOG bytes thực và chuẩn LF với NGUON; `git diff --check` đạt. Chỉ bốn tệp Markdown thay đổi; không sửa mã/manifest/schema/lock/DEMO, không commit/push. Thư mục DEMO tạm do pytest sinh đã chuyển nguyên vào venv được Git bỏ qua; không xóa tệp.

Thời gian thực tế: **0.214 giờ** (07:29:00–07:41:49, 15/11/2026, UTC+07; bắt đầu theo mốc lead). Ước tính HD-P2 trong DOT-2: **1 giờ**; không cộng 14 giờ các lát triển khai tương lai vào thời gian HD-P2.

Lệch khỏi phiếu / quyết định tạm đã dùng: không mở rộng sang mã; các trần tổng giải nén/XLSX/cell là **đề xuất kỹ thuật, chưa đo corpus**, cần kiểm ở HD-5…HD-8. Không sửa quyết định của Anh; lead chọn Python stdlib, không thêm dependency.

Cần Core / Chờ Anh mới phát sinh: fixture DEMO tệp lồng trong truong (ghi chi tiết ở mục Cần Core); không chặn hoàn tất tài liệu. Không hỏi lại Q1–Q3 hoặc quyền nội bộ A1. Chưa chạy Linux/Core thật/Excel app; không dùng tài khoản/cổng thuế hay nguồn ngoài worktree.

## Cần Core (chuyển lead Core qua Anh)
- **HD-P78 — 01/12/2026:** không phát sinh cửa Core/SDK mới. Giữ nợ context/quyền kho tệp/fixture chuỗi XLSX và hook nhật ký cũ; chỉ đã kiểm bằng Core giả (CoreGia). Cần lead sinh lại danh mục engine cho module vì manifest tăng 1.2.0/thêm DEMO; theo phạm vi lát này không sửa `_chung/**` và không chạy generator ghi vào đó. Chưa tải được XSD công bố, ghi hạn chế và nguồn ở NGUON.md; không thay bằng XSD tự dựng. Không phải yêu cầu API mới.
- **HD-7 — 15/11/2026:** giữ nợ fixture/chuỗi Chạy thử chung cho tệp lồng trong `truong.chi_tiet_nguon`: SDK 2.0.0 chưa cấp được. Lệnh `kho_tri_thuc_sdk.thu` chỉ phủ **3 XML + 1 ZIP**, không phủ XLSX trực tiếp. Pytest XLSX dùng `CoreGia.them_tep`, kết quả bước đọc thật, cổng bộ nhớ và HTTP MayChuGia; không ID giả, không sửa SDK. Chưa xác minh Core thật/quyền kho tệp/Excel app; Linux và cài sạch ZIP/XLSX tiếp tục HD-8. Chưa cần ngăn/cấu hình/màn riêng; không phát sinh cửa Core đặc thù mới.
- **HD-6 — 15/11/2026:** không phát sinh cửa Core/SDK mới. Chỉ đã kiểm bằng Core giả (CoreGia) và HTTP loopback giả; chưa nghiệm thu Core thật/quyền kho tệp theo pháp nhân. Giữ nợ hook nhật ký SDK công khai, context tin cậy và fixture chuỗi XLSX đã ghi; không tạo ngăn/cấu hình khi XML/ZIP chưa cần.
- **HD-5 — 15/11/2026:** không phát sinh yêu cầu Core/SDK mới. Giữ `context=None`, thuế UNKNOWN, ghi nhận NOT_PERFORMED; chưa nghiệm thu Core thật/quyền kho tệp. XML/ZIP không cần ngăn/cấu hình. Giữ nguyên `cau_hinh_may.py`, schema và `tests/test_cau_hinh_may.py` làm lịch sử, chờ chuyển `LUU-TRU/` ở lát riêng; đã kiểm `chay.py` không import/nạp cấu hình tệp. Không xóa hoặc chuyển tệp trong HD-5.
- **HD-P2 — 15/11/2026:** XML/ZIP/XLSX không cần ngăn hay cấu hình. `cau_hinh_may.py` còn là tệp tham chiếu trong gói, `chay.py` hiện không import/nạp nó; HD-5 phải giữ điều này và cập nhật hồ sơ, không xóa tệp. Khi phát sinh dữ liệu cần giữ, dùng `Ngan` (`app.ngan`, tạm `NganBoNho` RAM theo DOT-2 §2); không quay lại JSON ngoài gói/sổ/đệm bền. Chưa thêm trường SDK 2.1 vào manifest 2.0.
- **HD-P2 — fixture tệp tham chiếu trong `truong`:** đã đọc `CoreGia.chay_thu_demo` của SDK wheel 2.0.0: chỉ đổi `tep_demo` thành tham chiếu khi đầu vào là `loai=tep`, chưa cấp fixture lồng trong `truong.chi_tiet_nguon`. Cần cơ chế fixture/chuỗi DEMO chung để thử XLSX sau đọc XML/ZIP; trong lúc chờ, pytest dùng `CoreGia.them_tep`/kết quả bước đọc thật. Không tự tạo ID, sửa SDK hoặc khai DEMO XLSX thành công giả. Bộ DEMO XML/ZIP đang khai vẫn phải đạt; mức phủ XLSX ghi riêng.
- HD-4: SDK cần hook nhật ký công khai, không in traceback ra stderr; fail-closed khi thiếu `_ghi` là giải pháp tạm.
- HD-4 phần cũ không dùng cho XML: `ma-nguon/chay.py`, `tai.py`, `phien.py`, `bang_ke.cjs`, `portal.cjs`, `vendor/`, Node lock, contract cũ, shim và test tham chiếu; giữ nguyên, chưa xóa hoặc chuyển `LUU-TRU/`. HD-7 chỉ tham chiếu tĩnh cách chiếu cột/định dạng bảng kê theo phiếu mới. Cần Core context tin cậy, quyền tệp và lead/Core chuyển `@1` → `@2` giữ bản cũ; tải cần phiếu riêng sau này.
- HD-4 kiểm Windows/Python 3.13.14: SDK 3/3 DEMO, pytest 284 passed/0 skipped, kiểm độc lập và cài sạch Windows đạt, các mã thoát 0; đã kiểm bằng Core giả (CoreGia). Chưa kiểm Linux/Core thật. Venv chính dùng pytest có sẵn; venv cài sạch chỉ cài wheel SDK offline. Thời gian thực tế khoảng 0,12 giờ (02:22–02:29, 15/11/2026 UTC+07), phiếu 2 giờ ước tính; PR: chờ lead mở.
- Cổng engine chung: API HTTP v1, webhook, bộ cài engine từ thư mục/gói riêng (bỏ tiền tố `kho_tri_thuc.engines.`), K1–K5.
- Màn Chạy thử chung và màn cấu hình dựng từ schema; nạp giao diện quản trị của engine.
- Gỡ mã riêng của engine này khỏi Core (danh sách: `_chung\docs\YEU-CAU-CHUNG-ENGINE.md` mục 9).

### Sửa HD-4 — CI Linux/Python 3.11, 15/11/2026

Kết luận: **Đạt các kiểm tra tại Windows/Python 3.13.14; chờ CI xác nhận Linux/Python 3.11.18**. Đã kiểm bằng Core giả (CoreGia). Nhánh `codex/e_hoa_don-hd-4`; mã PR chưa được cung cấp, chờ lead cập nhật; không git add/commit/push.

Nguyên nhân: `Lib/copy.py` của CPython 3.11.18 dò tùy chọn `org.python.core.PyStringMap` cho Jython, bắt `ImportError` khi không có. Audit hook của kiểm độc lập lại ném `RuntimeError` cho import ngoài allowlist, làm phép dò này trở thành lỗi chí mạng. CPython 3.13 đã bỏ nhánh dò Jython nên Windows 3.13 không gặp. Đối chiếu nguồn chính thức: <https://github.com/python/cpython/blob/v3.11.18/Lib/copy.py>. Chạy nguyên mã copy.py 3.11.18 trong tiến trình `-I -B -S` trên Python 3.13: hook cũ mã 1/RuntimeError; hook mới mã 0 và đủ DEMO. Đây là tái hiện nhánh stdlib, **không phải bằng chứng đã chạy Linux hoặc interpreter 3.11**. Cú pháp cả năm tệp runtime đã qua AST với `feature_version=(3, 11)`; không cần sửa cú pháp, đường dẫn hoặc shell.

Đã làm: chỉ đổi bộ kiểm ngoài gói để từ chối import bằng `ModuleNotFoundError` (thuộc `ImportError`); giữ nguyên allowlist, audit chặn mạng/tiến trình, nạp SDK theo tệp cụ thể, `-I -B -S`, không thêm site-packages/Core/shim hoặc nạp trước copy để né kiểm. Khi tiến trình lỗi, chỉ in mã thoát và tên ngoại lệ trong danh sách cố định; lỗi lạ/thiếu xác nhận/không khởi chạy/quá hạn có mã cố định, không phản chiếu stdout/stderr hay traceback. Thêm 14 ca hồi quy: dò Jython, từ chối org/Core/thư viện chưa ghim dù tệp hiện hữu, chặn bốn sự kiện mạng/tiến trình, chẩn đoán an toàn và lỗi khởi chạy/quá hạn. **0 tệp runtime thay đổi**, không đổi API/SDK/phụ thuộc/CI/kịch bản shell.

Kết quả thật, `PYTHONDONTWRITEBYTECODE=1` và `-B`, SDK 2.0.0:

| Lệnh | Kết quả | Mã thoát |
|---|---|---:|
| `.venv\Scripts\python -B -m kho_tri_thuc_sdk.thu e_hoa_don/goi/e_hoa_don` | 3/3 DEMO [ĐẠT] | 0 |
| `.venv\Scripts\python -B -m pytest e_hoa_don/tests -q -p no:cacheprovider` | 298 passed in 39.46s, 0 skipped | 0 |
| `.venv\Scripts\python -B e_hoa_don/tests/kiem_doc_lap.py` | [ĐẠT] AST/import/cây gói/tiến trình sạch | 0 |
| `e_hoa_don\tests\KIEM-MAY-SACH.cmd` | Cài SDK offline trong venv mới, gói sao chép riêng; 3/3 DEMO và kiểm độc lập [ĐẠT] | 0 |

Không tìm thấy interpreter Python 3.11/launcher `py`; WSL chưa cài, không có Docker trên PATH. Chưa chạy `sh e_hoa_don/tests/kiem_may_sach.sh` bằng Linux thật hoặc chạy lại CI từ bản sửa chưa commit. Không thay đổi hệ thống Windows để bổ sung môi trường.

Thời gian thực tế: không ghi nhận mốc bắt đầu nên không báo giờ đo giả; pytest 39.46 giây, cài sạch Windows khoảng 6.60 giây. Phiếu HD-4: **2 giờ ước tính** (không có ước tính riêng lượt sửa).

Lệch khỏi phiếu / quyết định tạm: không mở rộng nghiệp vụ; chỉ sửa công cụ kiểm và bổ sung bằng chứng. Cần Core / Chờ Anh mới phát sinh: **không có**; giữ nợ context/quyền tệp/hook nhật ký cũ. Linux/Python 3.11 còn chờ CI xác nhận.

### Bổ sung HD-P — 14/11/2026 (lịch sử, cấu hình tệp đã bị quyết định 15/11 thay thế)

- Các dòng cổng ở trên là yêu cầu lịch sử; API v1/SDK 2.0.0 đã khóa theo bộ gửi engine hiện tại. Việc nối/vận hành Core thật chưa được kiểm trong HD-P. Không lấy mô tả socket/SDK cũ làm hợp đồng triển khai mới.
- Cấu hình máy: SDK đợt 1 chưa đưa `cau_hinh` cho engine; dùng lớp JSON ngoài gói theo `GIAO-CODEX-THU-TU.md` §2. XML thuần không cần cấu hình, không bị chặn vì thiếu tệp.
- Context nguồn/profile/company/raw binding: cần cửa chung do Core kiểm quyền theo pháp nhân; SDK hiện chỉ có `viec_id`, `buoc`, `phap_nhan_id`. Đợt XML truyền `context=None`, giữ lý do ứng viên và `can_kiem_tra=true`, không giả định danh/semantic digest hoặc đọc company từ cấu hình máy.
- Kho tệp và chuyển bản: SDK không cam kết `tep_id` là UUID. Gói XML dùng tham chiếu SDK; lead/Core giữ bản/quy trình `@1`, chuyển sang `@2` bằng khai báo khi được giao. Cần kiểm quyền tệp đầu vào/ra và lưu theo pháp nhân trên Core thật; CoreGia không thay bằng chứng này.
- Bí mật theo tên, ngăn engine/CAS, lượt bền #10 và trạng thái chờ nhập: chỉ chặn phần tải sau khi Anh chốt; không cần cho XML thuần. Không tự dựng pipe bí mật/socket/SQL để bù SDK, không lưu nội dung XML/cookie/profile vào sổ JSON tạm.
- Test cũ tham chiếu corpus/golden XML không nằm trong bộ mã nguồn hiện tại: cần lead bàn giao fixture DEMO có hash nếu yêu cầu chứng minh tương thích toàn bộ corpus. Đợt XML tự dựng DEMO có đáp án độc lập, không tuyên bố đã chạy golden cũ khi thiếu dữ liệu.

### Bổ sung HD-2 — 14/11/2026, kiểm thực tế 15/11/2026

- **SDK cần hook nhật ký an toàn công khai:** test canary chứng minh `Engine._lam` của wheel 2.0.0 ghi traceback, đường dẫn và nội dung exception qua `_ghi`. Lớp bọc tạm `CongHoaDon(Engine)` trong `chay.py` chỉ thay câu ghi thành mã cố định `HD_SDK_THONG_BAO`, không đổi luồng lỗi/hủy/lease hoặc sửa SDK. Lỗi invariant vẫn thành `ENGINE_LOI_XU_LY` do SDK. Đây là phụ thuộc vào phương thức nội bộ `_ghi` của bản SDK đã ghim; thay lớp bọc khi SDK có hook chính thức, không khôi phục in traceback nguyên văn.
- **SDK cần seam test công khai để mất lease/giao lại:** CoreGia 2.0.0 có `huy`/`gay_mat_xac_nhan` nhưng chưa có thao tác công khai giả lập 409/404/410, hết lease hoặc xếp lại cùng việc. Test dùng monkeypatch các phương thức CoreGia, riêng giao lại dùng `_lock`/`_viec`/`_hang`; chờ cờ `_huy` để đồng bộ ca gia hạn thật của SDK, không sửa bản cài SDK hoặc tạo server thay MayChuGia. Đề nghị SDK cung cấp seam lỗi/giao lại công khai; không chặn kiểm HD-2 hiện tại.
- Hủy ở mốc sau upload có một JSON đã lưu nhưng **không nộp kết quả**; vòng đời/dọn tệp không còn được kết quả tham chiếu thuộc Core. Chưa kiểm cơ chế dọn tệp và quyền kho tệp trên Core thật. Kiểm hai pháp nhân chỉ chứng minh handler đọc riêng, không cache/dedupe hay nhận nghiệp vụ, không chứng minh quyền truy cập chéo pháp nhân của kho thật.

### Bàn giao HD-0 — mốc 14/11/2026, kiểm thực tế 15/11/2026

Kết luận: Đạt phạm vi HD-0 XML bằng Core giả (CoreGia), chưa nghiệm thu Core thật. Đúng 5 tệp runtime trong `goi/e_hoa_don/e_hoa_don/`; 18 trường SDK, một DEMO qua bộ đọc strict thật, cấu hình JSON ngoài gói và hai schema, README/CHANGELOG/NGUON/lock. Không sửa `ma-nguon/`, Core, SDK hay tài liệu API; không commit/push. PR: **chờ lead mở**; tiêu đề đề nghị `[e_hoa_don] HD-0 — Khung SDK 2.0 và XML DEMO`.

Kết quả thật trên Windows, Python 3.13.14 + SDK 2.0.0; ba lệnh đều dùng `-B`:

| Lệnh | Kết quả | Mã thoát |
|---|---|---:|
| `.venv\Scripts\python -B -m kho_tri_thuc_sdk.thu e_hoa_don/goi/e_hoa_don` | 1/1 DEMO [ĐẠT] | 0 |
| `.venv\Scripts\python -B -m pytest e_hoa_don/tests -q` | 63 passed in 0.82s, 0 skipped | 0 |
| `.venv\Scripts\python -B e_hoa_don/tests/kiem_doc_lap.py` | [ĐẠT] AST/lazy/dynamic, cây gói, import/DEMO trong tiến trình sạch | 0 |

QA thêm: schema Draft 2020-12 khớp báo cáo thật; wheel SDK đúng SHA phát hành. Không đọc cấu hình máy thật, mọi test cấu hình ở thư mục DEMO tạm; chặn network trong test. Pytest 9.1.1 dùng bản có sẵn, chép offline vào venv. Chưa chạy Linux, bài máy sạch HD-4, Core thật/quyền tệp theo pháp nhân hay corpus/golden cũ.

Thời gian thực tế: 0.243 giờ (00:55:00–01:09:33, 15/11/2026, UTC+07; ước tính trong phiếu: 4 giờ).

Lệch khỏi phiếu: không mở rộng phạm vi nghiệp vụ. Báo cáo thêm `van_de_phep_chieu` để giữ mã/locator vấn đề khi chiếu đầu hóa đơn/tiền, `chi_tiet_nguon` vẫn đúng `ra_json(InvoiceReadResult)`. Dùng quyết định tạm đã giao: JSON cấu hình ngoài gói; handler `context=None`, `can_kiem_tra=true`, định danh/semantic digest null; trần báo cáo 32 MiB là giới hạn đề xuất chưa đo trên corpus lớn.

Cần Core / Chờ Anh mới phát sinh: không có. Giữ các mục HD-P: context tin cậy, quyền tệp vào/ra và kênh cấu hình máy. Chưa nghiệm thu Core thật. ZIP/bảng kê/tải và chuyển quy trình `@1` không thuộc HD-0; không tự mở các lát đó.

Phần cũ không đưa vào gói để lead xét `LUU-TRU/` sau: vỏ `ma-nguon/chay.py` socket/SDKEngine/Bootstrap, vòng UUID/cấp tham chiếu và contract `.v1` cũ, bridge/shim/Core cũ; `tai.py`, `phien.py`, Node/portal/bảng kê/vendor chỉ tham chiếu cho phạm vi đang chờ. **Giữ nguyên toàn bộ tệp cũ, chưa chuyển hoặc xóa**.

### Bàn giao HD-1 — 15/11/2026

Kết luận: **Đạt phạm vi HD-1 — đã kiểm bằng Core giả (CoreGia)**, chưa nghiệm thu Core thật. PR: **chờ lead mở**; tiêu đề `[e_hoa_don] HD-1 — XML strict, tiền và vấn đề nguồn`. Không git add/commit/push.

Đã làm:

- Giữ phần HD-1 trước: `doc.py` phân biệt XML hỏng với encoding/DOCTYPE/namespace/path ngoài profile bằng câu lỗi cố định; kiểm UTF-8 và trần bytes; không bắt tràn DataError. Nhiều TToan không chiếu scalar tiền mơ hồ. Giữ chuỗi định danh, Decimal exact, ABSENT/EMPTY/TEXT, mọi occurrence, money/relations/thuế và issue ngoài semantic envelope V1.
- `chay.py` trả đúng `HD_XML_QUA_LON` và `HD_KET_QUA_QUA_LON` theo phiếu. Chỉ ánh xạ `LoiDuongTruyen(VUOT_GIOI_HAN_KICH_THUOC)` hoặc `LoiNghiepVu(VUOT_GIOI_HAN)` trong khối mở/đọc tệp; mã khác, hủy, mất lease và lỗi invariant giữ nguyên. Vẫn đọc tối đa 16 MiB + 1, kiểm JSON 32 MiB trước upload.
- Trả nợ HD-0: trần vận hành **1.000 HHDVu/XML**. Mỗi dòng khuếch đại thành nhiều DTO/occurrence/locator; ca 200.000 dòng mất 66 giây do lead báo là căn cứ chọn trần bảo thủ cho DEMO, chưa có corpus thật để hiệu chỉnh. Đây không phải giới hạn pháp lý. XML parser tiền kiểm không dựng cây, đếm mọi phần tử HHDVu không namespace, dừng ngay ở dòng 1.001 **trước parser lõi/DTO/phép chiếu/JSON**, bằng `LoiNghiepVu("HD_QUA_NHIEU_DONG_HANG", "Tệp XML vượt giới hạn 1.000 dòng hàng hóa. Anh hãy gửi tệp ít dòng hơn.")`. Đếm cả dòng rỗng/trùng STT/mã hàng; không đếm comment/CDATA, không cắt ngầm. Trần JSON 32 MiB vẫn cần vì ít dòng nhưng nhiều occurrence/nội dung dài vẫn có thể vượt. README gói ghi giá trị và lý do.
- Thêm 20 test DEMO lượt bổ sung, tổng 157 test: năm ca đỏ cũ đã xanh; kiểm ánh xạ lỗi mở/đọc hẹp, giữ lỗi khác/hủy/mất lease/invariant, biên đúng 16 MiB và trần JSON, đúng 1.000 dòng giữ đủ thứ tự/occurrence, 1.001/200.000 dòng bị chặn trước parser lõi/JSON và không upload, comment/CDATA không bị đếm nhầm. Ca 400.000 occurrence SHDon vẫn kiểm thật JSON >32 MiB, không cắt occurrence. Không skip/xfail hoặc sinh expected từ parser.

Kết quả thật trên Windows, Python 3.13.14, SDK 2.0.0. Cả ba lệnh đặt `PYTHONDONTWRITEBYTECODE=1`:

```text
.venv\Scripts\python -m kho_tri_thuc_sdk.thu e_hoa_don/goi/e_hoa_don
→ 1/1 DEMO [ĐẠT], mã thoát 0
.venv\Scripts\python -m pytest e_hoa_don/tests -q -p no:cacheprovider
→ 157 passed in 5.57s; 0 skipped; mã thoát 0
.venv\Scripts\python e_hoa_don/tests/kiem_doc_lap.py
→ [ĐẠT] AST/import, cây gói và tiến trình sạch; mã thoát 0
```

Đo bổ sung một lần: XML DEMO 200.000 HHDVu rỗng, 1.600.597 bytes, `doc_xml` từ chối bằng `HD_QUA_NHIEU_DONG_HANG` sau **0.014118 giây**. Chỉ đo lượt gọi hàm thuần trên máy hiện tại, không gồm tạo fixture/I/O Core; không cam kết hiệu năng hoặc so trực tiếp với ca 66 giây khi chưa xác nhận cùng fixture.

Thời gian thực tế: lượt bổ sung khoảng **0.2 giờ**; cộng mốc trước **0.17 giờ**, tổng HD-1 khoảng **0.37 giờ** (ước tính trong phiếu: **3 giờ**); không tính chờ giữa lượt.

Lệch khỏi phiếu / quyết định đã dùng: **lead Claude**, theo phản hồi chuyển trong đầu bài, cho sửa `chay.py` cùng `doc.py`; đây là quyết định của lead, không phải của Anh. Chỉ hai tệp runtime thay đổi, trong trần ≤5; giữ nguyên parser `hoa_don_xml.py`. Thêm trần dòng theo đầu bài bổ sung. Giữ handler `context=None`, `can_kiem_tra=true`, identity/digest null; không ChuaRo cho thiếu context; không mở ZIP/bảng kê/portal/Cloud hoặc đổi API/SDK/Core/ma-nguon.

Cần Core / Chờ Anh mới phát sinh: **không có**. Giữ nợ SDK phát hiện lượt trước: CoreGia chặn bytes khi mở tệp bằng 413 `VUOT_GIOI_HAN_KICH_THUOC`; SDK 2.0.0 ánh xạ thành `KHONG_TRAO_DOI_DUOC_CORE`. Lớp bọc hẹp đã đáp ứng HD-1; đề nghị SDK có ánh xạ chung lỗi tải tệp vượt trần, không chặn bàn giao HD-1. Giữ các mục context tin cậy/quyền tệp/kênh cấu hình đã có. Chưa chạy Linux, máy sạch HD-4 hoặc Core thật.

Nội dung bản nháp PR lượt trước chuyển nguyên vào lịch sử dưới đây. Giữ tệp `PR-HD-1.md`, cập nhật theo kết quả cuối để lead dùng; không xóa tệp.

<details>
<summary>Bản nháp PR-HD-1 trước phản hồi của lead — lịch sử, đã được bàn giao trên thay thế</summary>

````markdown
# [e_hoa_don] HD-1 — XML strict, tiền và vấn đề nguồn

**Bản nháp bàn giao, chưa đủ điều kiện mở PR đạt; PR: chờ lead mở.** Không commit/push.

Kết luận: **Chưa đạt** — phép chiếu/lỗi nguồn đã sửa, còn hợp đồng lỗi vượt trần tại `chay.py` ngoài phạm vi tệp đã giao. Đã kiểm bằng Core giả (CoreGia), chưa nghiệm thu Core thật.

Đã làm: chỉ sửa runtime `doc.py`; giữ nguyên parser `hoa_don_xml.py`. Tách lỗi XML hỏng và ngoài profile, không phản chiếu nguồn, không bắt tràn DataError; nhiều TToan không còn chiếu scalar tiền mơ hồ. Giữ chuỗi định danh, Decimal exact, ABSENT/EMPTY/TEXT, occurrence, issue ngoài envelope V1, chi tiết tiền/thuế/quan hệ và handler context=None. Thêm 74 test DEMO với đáp án literal, cập nhật ca hợp đồng lỗi của HD-0.

Kết quả kiểm thực tế trên Windows, Python 3.13.14, SDK 2.0.0 cài wheel offline đúng SHA; ba lệnh dùng `-B`:

```text
.venv\Scripts\python -B -m kho_tri_thuc_sdk.thu e_hoa_don/goi/e_hoa_don
→ 1/1 DEMO [ĐẠT], mã thoát 0
.venv\Scripts\python -B -m pytest e_hoa_don/tests -q
→ 5 failed, 132 passed in 4.01s; 0 skipped; mã thoát 1
.venv\Scripts\python -B e_hoa_don/tests/kiem_doc_lap.py
→ [ĐẠT] AST/import, cây gói và tiến trình sạch; mã thoát 0
```

Năm test thất bại:

- `test_bytes_thuc_vuot_tran_core_metadata_nho`: CoreGia phát 413 `VUOT_GIOI_HAN_KICH_THUOC`, SDK trả `KHONG_TRAO_DOI_DUOC_CORE`; cần bọc riêng lỗi kích thước khi mở tệp.
- `test_gioi_han_read_16_mib_cong_1` và `test_vuot_16_mib_kiem_bytes_thuc_metadata_khai_thieu`: handler vẫn phát `HD_XML_VUOT_GIOI_HAN` thay `HD_XML_QUA_LON`.
- `test_bao_cao_thuc_vuot_32_mib_khong_upload` và `test_json_vuot_tran_tu_choi_truoc_upload`: handler vẫn phát `HD_JSON_VUOT_GIOI_HAN` thay `HD_KET_QUA_QUA_LON`.

Ca báo cáo quá trần sinh 400.000 occurrence SHDon trong RAM (XML <10 MiB, JSON >32 MiB); engine từ chối trước upload, nhưng mã/câu lỗi đang là bản HD-0. Ca luồng thực xác nhận `read(16 MiB + 1)`; không cắt occurrence hoặc làm xanh test bằng skip/xfail. Các test thuần kiểm context DEMO đầy đủ và mâu thuẫn không đưa context vào handler/manifest.

## Thay đổi cụ thể đề nghị cho `chay.py` (chưa áp dụng)

Vẫn chỉ hai tệp runtime tổng cộng: `doc.py` và `chay.py`; không sửa `hoa_don_xml.py`.

1. Đổi lỗi sau `read(MAX_XML_BYTES + 1)` thành `LoiNghiepVu("HD_XML_QUA_LON", "Tệp XML vượt giới hạn 16 MiB. Anh hãy gửi tệp nhỏ hơn.")`.
2. Riêng khối `viec.mo_tep`/đọc bytes: bọc `LoiDuongTruyen` có mã chính xác `VUOT_GIOI_HAN_KICH_THUOC` hoặc `LoiNghiepVu` có mã `VUOT_GIOI_HAN` thành lỗi trên; các mã khác `raise` nguyên trạng. Không bắt hủy, mất lease, DataError hoặc exception tổng quát.
3. Đổi lỗi sau kiểm `len(bao_cao) > JSON_TOI_DA_BYTE` thành `LoiNghiepVu("HD_KET_QUA_QUA_LON", "Kết quả đọc hóa đơn vượt giới hạn. Anh hãy chia nhỏ dữ liệu đầu vào.")`. Giữ vị trí trước upload, không đổi trần 32 MiB.
4. Bổ sung test lỗi mở tệp khác không bị đổi mã, kiểm biên trần và chạy lại toàn bộ ba lệnh. Chỉ đổi trạng thái HD-1 khi không còn lỗi.

Lệch khỏi phiếu / quyết định tạm: chưa mở rộng tệp khi chưa có xác nhận. Giữ context=None, không ChuaRo cho thiếu context, không ZIP/bảng kê/portal/Cloud. Giữ phạm vi XML DEMO, không sửa ma-nguon/SDK/Core.

Thời gian thực tế đến mốc chờ xác nhận: khoảng **0.17 giờ** (01:11–01:21, 15/11/2026, UTC+07); ước tính trong phiếu: **3 giờ**. Đây chưa phải báo cáo hoàn tất lát.

Cần Core / Chờ Anh mới phát sinh: cần chốt cặp tệp runtime `doc.py` + `chay.py`; ghi nợ SDK ánh xạ lỗi kích thước tải tệp 413 thành lỗi giới hạn chung. Không cần API/ngữ cảnh mới để hoàn tất HD-1. Chưa chạy Linux, máy sạch HD-4 hoặc Core thật.

````

</details>

### Bàn giao HD-2 — mốc 14/11/2026, kiểm thực tế 15/11/2026

Kết luận: **Đạt phạm vi HD-2 — đã kiểm bằng Core giả (CoreGia)** và MayChuGia loopback. PR: **chờ lead mở**; bản nháp đầy đủ tại `PR-HD-2.md`, tiêu đề `[e_hoa_don] HD-2 — Bàn giao tệp, hủy và gửi lại qua SDK`. Chưa nghiệm thu quyền kho tệp hoặc Core thật; không commit/push.

Đã làm: chỉ sửa runtime `chay.py` (1/2 tệp được phép), giữ nguyên `doc.py`/parser và phép chiếu HD-1. Kiểm hủy/tiến độ ở bốn mốc bằng câu cố định; mở theo `tep_id`, giữ nguyên `tep_xml`, bàn giao JSON qua Core trước khi trả đủ 18 trường. Không thêm kho tạm/cache/dedupe, ID, vòng retry/heartbeat, HTTP server hoặc ghi nhận nghiệp vụ. Lớp bọc nhật ký SDK chỉ in mã `HD_SDK_THONG_BAO`, giữ xử lý hủy/mất lease/lỗi invariant của SDK. Context vẫn `None`, kết quả cần kiểm tra, identity/digest null.

Kiểm thực tế trên Windows, Python 3.13.14, SDK wheel 2.0.0 cài offline đúng SHA; pytest 9.1.1 chép offline vào venv. Cả ba lệnh dùng `-B`:

| Lệnh | Kết quả | Mã thoát |
|---|---|---:|
| `.venv\Scripts\python -B -m kho_tri_thuc_sdk.thu e_hoa_don/goi/e_hoa_don` | 1/1 DEMO [ĐẠT] | 0 |
| `.venv\Scripts\python -B -m pytest e_hoa_don/tests -q` | **259 passed in 37.53s, 0 skipped** | 0 |
| `.venv\Scripts\python -B e_hoa_don/tests/kiem_doc_lap.py` | [ĐẠT] AST/import, cây gói và tiến trình sạch | 0 |

Thêm 102 ca HD-2: đường bộ nhớ + HTTP loopback kiểm bytes/hash/ID opaque; tên tệp chỉ metadata; upload lỗi/thiếu tham chiếu không XONG; mất 1 hoặc 3 ACK ở `tep`/`ket_qua`/`ket_thuc` giữ cùng Idempotency-Key và đúng một lần ghi mỗi thao tác; hủy bốn mốc; mất lease 409/404/410 tại đọc/tiến độ/upload và luồng gia hạn SDK; giao lại cùng việc không ghi nhận; hai pháp nhân DEMO cùng XML xử lý riêng; canary không vào stderr/lỗi/tiến độ. Hai ca tiến trình kiểm `app.chay` và module entry point nhận một dòng JSON stdin qua MayChuGia, stdin vẫn mở khi việc đã bàn giao. Hủy sau upload không nộp kết quả, tệp đã upload vẫn thuộc kho Core giả.

Thời gian thực tế: **0.195 giờ** (01:55:00–02:06:41, 15/11/2026, UTC+07) (ước tính trong phiếu: **3 giờ**).

Lệch khỏi phiếu / quyết định tạm: chỉ lớp bọc nhật ký `_ghi` và seam test CoreGia nội bộ được mô tả tại mục Cần Core; không sửa SDK/Core/ma-nguon hoặc hợp đồng đã khóa, không thay phiên bản gói. Test double HD-1 thêm `kiem_huy`; fixture test chỉ cho kết nối đúng cổng MayChuGia đã đăng ký. Không có skip/xfail. Chưa chạy Linux, máy sạch HD-4 hoặc bài Core thật 120 phút.

Cần Core / Chờ Anh mới phát sinh: hook nhật ký an toàn công khai và seam lease/giao lại cho SDK; quyền kho tệp/thu hồi tệp đã upload chưa kiểm trên Core thật. Không cần Anh chốt thêm để bàn giao HD-2; phần mở rộng ZIP/bảng kê/tải giữ nguyên trạng thái chờ.


### Bàn giao HD-3 — mốc 14/11/2026, kiểm thực tế 15/11/2026

Kết luận: **Đạt phạm vi HD-3 — đã kiểm bằng Core giả (CoreGia)**. PR: **chờ lead mở**; bản nháp `PR-HD-3.md`, tiêu đề `[e_hoa_don] HD-3 — Bộ XML DEMO có đáp án và regression`. Chưa nghiệm thu Core thật; không commit/push.

Đã làm:

- `engine.json` có đúng ba DEMO dương tính trong `demo/`: số 0000123/ngày 2026-10-30, 1000000 VND + 100000 VND = 1100000 VND; tiền lẻ 1000000.123456 VND + 100000.012345 VND = 1100000.135801 VND; mẫu thiếu KHHDon, MST mua rỗng và thiếu TgTTTBSo để kiểm null/ABSENT/EMPTY/cảnh báo/HOLD. Không thêm Ten ngoài allowlist; Công ty DEMO Ánh Dương là nhãn mô tả fixture. TToan ngoài semantic envelope V1 vẫn giữ issue, không nâng thành đầy đủ.
- Ba bản fixture độc lập ở `tests/demo/`, đáp án literal `dap-an.json` viết từ XML, pin SHA-256/số bytes `bam-fixture.json` tính độc lập với parser. `.gitattributes` giữ bytes XML UTF-8/LF trên Windows/Linux; chuẩn hóa bản checkout Windows về LF đã ghim của fixture tiền nguyên. Không nhận đã kiểm hash golden/overlay cũ khi thiếu bytes gốc. `tests/demo/README.md` đối chiếu ý đồ bốn test tham chiếu; không sửa/chạy nguyên trạng namespace Core hoặc thêm shim.
- Thêm **24 ca HD-3**: kiểm đủ 18 trường, từng header/dòng/occurrence/locator, bytes/hash và JSON qua CoreGia.doc_tep, Decimal trong context precision=2, tiền/thuế, context thiếu và identity/digest null; MIME sai chặn trước parser; lỗi cấu trúc đúng lớp LoiNghiepVu/mã/câu HD-1; DTO bất biến/snapshot bytes và Issue SDK. Hai ca XML 1.000/1.001 dòng sinh trong tmp_path/DEMO: 1.000 giữ đủ thứ tự/nguồn, 1.001 từ chối không upload/nộp kết quả. Ca thiếu TToan không tính tổng từ dòng.
- Chạy tiếp toàn bộ regression HD-0…HD-2: tiền/ngày sai, trùng/rỗng/thiếu/mixed, tiền vượt miền, tổng lệch, currency thiếu, bytes/JSON vượt trần, hủy, upload/retry/mất lease, canary. Không skip/xfail hoặc cắt dữ liệu. **0 tệp runtime thay đổi** (trần 2); không mở ZIP/bảng kê/tải/Cloud/Node. Cập nhật hiện trạng và README để phân biệt lịch sử @1 với gói @2, giữ HD-4 chờ làm.

Kết quả thật trên Windows, Python 3.13.14, SDK 2.0.0; wheel cài offline --no-index --no-deps và SHA-256 khớp SHA256SUMS.txt. Pytest 9.1.1 cùng phụ thuộc kiểm thử có sẵn được chép offline vào venv; không thêm dependency runtime.

| Lệnh | Kết quả | Mã thoát |
|---|---|---:|
| `.venv\Scripts\python -B -m kho_tri_thuc_sdk.thu e_hoa_don/goi/e_hoa_don` | **3/3 DEMO [ĐẠT]** | 0 |
| `.venv\Scripts\python -B -m pytest e_hoa_don/tests -q` | **283 passed in 38.65s, 0 skipped** | 0 |
| `.venv\Scripts\python -B e_hoa_don/tests/kiem_doc_lap.py` | **[ĐẠT] AST/import, cây gói và tiến trình sạch** | 0 |

Thời gian thực tế: **0.208 giờ** (02:08:00–02:20:27, 15/11/2026, UTC+07); ước tính trong phiếu **3 giờ**. Mốc giờ bắt đầu theo lead.

Lệch khỏi phiếu / quyết định tạm đã dùng: **không mở rộng phạm vi**, giữ context=None, tiền exact, identity/digest null, trạng thái thuế UNKNOWN/ghi nhận NOT_PERFORMED. Oracle lượt đầu được sửa sau đối chiếu định nghĩa lõi: TToan có TOTAL_SECTION_UNSUPPORTED (không thêm UNSUPPORTED_ELEMENT), quan hệ không có là ABSENT; không sửa runtime hoặc thêm cảnh báo để né lỗi cấu trúc. Pin chỉ xác nhận ba fixture mới có bytes hiện hữu, không chứng minh tương thích corpus/golden cũ.

Cần Core / Chờ Anh mới phát sinh: **không có**. Giữ nợ context tin cậy, quyền tệp theo pháp nhân, hook log/seam lease SDK và corpus cũ tại mục Cần Core. XML **đã kiểm bằng Core giả (CoreGia)**; ZIP/bảng kê/tải và quyền/Core thật còn chờ Anh/Core theo phiếu; HD-4 ghim nguồn/cài sạch chưa làm. Chưa chạy Linux, máy sạch HD-4 hoặc bài Core thật 120 phút. Không dùng tài khoản/cổng thuế thật.

### Bàn giao HD-5 — 15/11/2026, PR: chờ lead mở

Kết luận: **Đạt phạm vi HD-5** — lõi kiểm kê ZIP và hồi quy XML đã kiểm bằng Core giả (CoreGia); chưa nối Core thật.

Đã làm: thêm `zip.py` và `contract/bao_cao_zip.schema.json`; sửa đúng cổng `doc_goi_hoa_don_zip` trong `hoa_don_xml.py` (2/4 tệp runtime). Giữ nguyên parser XML/DTO/phép chiếu XML và `hoa_don.doc_xml@2`; không đổi manifest, `doc.py`, `chay.py`, dependency hoặc nguồn tham chiếu. Tên entry giữ gốc, ordinal 1-based và mở bằng ZipInfo; giữ mọi entry/trùng tên/trùng bytes, thư mục riêng. SHA-256 chỉ khi đọc hết và CRC đúng; đọc thiếu giữ băm/kích thước null với lý do. PDF/non-XML đọc có trần để băm; tên nguy hiểm/symlink/ZIP lồng không vào parser.

Kiểm metadata và byte thật: ZIP 64 MiB, 1.000 entry, 16 MiB/tệp, tổng giải nén 128 MiB, gate 1.000 HHDVu trước DTO, JSON UTF-8 32 MiB. Đối chiếu EOCD/central directory, kể cả ZIP nhiều đĩa và số entry giả. Vượt trần từ chối toàn việc; CRC/mã hóa/entry không mở được báo cục bộ. Không dùng COMPLETE của lõi để kết luận đã đọc hết; giữ UNKNOWN/NOT_PERFORMED/context=None, không suy đủ kỳ hoặc gộp trùng. Tất cả trong RAM; không tệp tạm, cấu hình, sổ, cache bền, ngăn hoặc gọi mạng.

Bổ sung 69 ca HD-5 với oracle độc lập: gói hỗn hợp, thứ tự khác từ điển, PDF/XML hỏng/ngoài profile, CRC/mã hóa/method, tên trùng khác bytes/NFC/casefold, tên gốc backslash, symlink/ZIP lồng, rỗng/chỉ thư mục, băm null và đọc tiếp sau lỗi, metadata giả/EOCD, biên thật 64/16/128 MiB và JSON vượt 32 MiB, 1.000/1.001 HHDVu trước DTO, hủy/mất lease và chặn filesystem. Điều chỉnh hai test lịch sử để thêm đúng zip.py và chỉ miễn phần cổng ZIP trong so sánh AST nguồn; toàn bộ parser XML/DTO còn lại phải nguyên AST. Nợ UTF-8 ở test_hd_2: giữ encoding=utf-8, thêm PYTHONUTF8=1/PYTHONIOENCODING=utf-8 cho subprocess.

Kết quả kiểm Windows/Python 3.13.14, SDK 2.0.0 (wheel offline, SHA-256 khớp SHA256SUMS), pytest 9.1.1 có sẵn qua venv system-site-packages; không thêm dependency runtime:

| Lệnh | Kết quả | Mã thoát |
|---|---|---:|
| `.venv\Scripts\python -B -m kho_tri_thuc_sdk.thu e_hoa_don/goi/e_hoa_don` | **3/3 DEMO ĐẠT** | 0 |
| `.venv\Scripts\python -B -m pytest e_hoa_don/tests -q --basetemp=.pytest-tmp` | **367 passed in 45.80s, 0 skipped** | 0 |
| `.venv\Scripts\python -B e_hoa_don/tests/kiem_doc_lap.py` | **ĐẠT AST/import, cây gói, tiến trình sạch** | 0 |

Mọi kết quả qua cổng engine là **đã kiểm bằng Core giả (CoreGia)**. Kiểm ZIP HD-5 là unit tests thuần, chưa có handler/DEMO ZIP đăng ký; không gán kết quả unit thành nghiệm thu Core thật. Chưa chạy Linux/CPython 3.11 hoặc cài sạch ZIP (HD-8).

Thời gian thực tế: **07:51:00–08:15:19, 15/11/2026 UTC+07; 0.406 giờ** (mốc bắt đầu theo lead); phiếu **4 giờ ước tính**. PR: **chờ lead mở**. Không git add/commit/push.

Lệch khỏi phiếu / quyết định tạm đã dùng: theo ghi chú lead bổ sung trần tỉ lệ nén **1.000:1**, lựa chọn kỹ thuật chưa đo corpus; chỉ đọc STORED/DEFLATE có trần, method khác báo chưa hỗ trợ/băm null. Dùng hook ZipExtFile `_left`/`_update_crc` để không cắt theo file_size giả và đếm cả chunk lỗi CRC; `_EndRecData` để đối chiếu metadata. Các hook stdlib phải kiểm lại khi nâng Python; chưa thay đổi API/SDK đã khóa. Không viết parser XML thứ hai: tái dùng nguyên gate HD-1 và parser strict hiện có.

Cần Core / Chờ Anh mới phát sinh: **không**; giữ các nợ context tin cậy/quyền tệp/hook nhật ký/fixture đã có. `cau_hinh_may.py`, schema và test cấu hình lịch sử vẫn nguyên, ngoài đường chạy chay.py; ghi việc chuyển `LUU-TRU/` sau ở mục Cần Core, không xóa/di chuyển. Chưa đăng ký `hoa_don.doc_zip@1`; phần nối cổng thuộc HD-6. Không suy đã kiểm Core thật, Excel app hoặc bài nghiệp vụ 120 phút.


### Bàn giao HD-6 — 15/11/2026, PR: chờ lead mở

Kết luận: **Đạt phạm vi HD-6** — đã kiểm bằng Core giả (CoreGia); chưa nghiệm thu Core thật/quyền kho tệp.

Đã làm: đăng ký `hoa_don.doc_zip@1`, đủ 13 trường tĩnh §2.4, nhận tệp ZIP/64 MiB/600 giây/hủy được; khai báo, ba DEMO và AST handler `doc_xml@2` giữ nguyên so HEAD. Handler đọc qua `viec.mo_tep`, kiểm bytes thật kể cả metadata giả/khối ngắn, truyền kiểm hủy giữa entry/chunk, trước upload/trả. Chỉ bàn giao trường sau khi upload `hoa-don-goi-chi-tiet.json` thành công; không cấp tep_id cho entry, không gọi engine khác, không ghi nhận nghiệp vụ. Không lưu tệp/cấu hình/sổ/cache; xử lý trong RAM, chưa cần Ngan. Giữ UNKNOWN/NOT_PERFORMED/context=None.

Đã đóng ba nợ HD-5: bọc warnings bằng `catch_warnings`, đổi UserWarning mở/đọc entry thành `BadZipFile` cố định để lõi giữ entry lỗi, băm/kích thước null và không lộ tên ra stderr; test chốt API riêng zipfile + CRC/EOF/EOCD và ghi lưu ý nâng Python trong NGUON; README ghi một entry vượt tỉ lệ nén 1.000:1, kể cả non-XML, từ chối cả việc.

DEMO ZIP dương: 6 entry gồm XML tốt/thư mục/XML hỏng/PDF/trùng bytes/trùng tên khác bytes; đủ 5 tệp, 3 đọc được/1 lỗi/1 chưa hỗ trợ/1 trùng nội dung. SDK XONG chỉ đã trả báo cáo, `da_doc_het=false`, `can_kiem_tra=true`. Oracle tự dựng từ literal, không lấy output bộ đọc làm expected: đối chiếu toàn JSON/DTO/occurrence/locator/từng băm/ordinal/đếm qua SDK bộ nhớ và HTTP. 105 ca HD-6 gồm ZIP rỗng/hỏng/trần/metadata giả/bytes thực 64 MiB+1/khối ngắn; hủy/mất lease giữa entry qua gia hạn và tại mốc upload/trả; mất ACK 1/3 lượt cùng Idempotency-Key; upload lỗi/thiếu tham chiếu; canary cho warning/exception/tiến độ/câu lỗi; không filesystem; API riêng trên STORED/DEFLATE. Điều chỉnh ba assertion lịch sử chỉ-XML để nhận ZIP, không bỏ hồi quy XML.

Kết quả thật trên **Windows, Python 3.13.14**, venv riêng worktree, SDK 2.0.0 cài offline `--no-index --no-deps`; SHA wheel `a507af85f40bbdb5e0dc541a46a17c1779800d0da39176dcfa43d54759790892` khớp SHA256SUMS.txt. pytest 9.1.1/phụ thuộc kiểm thử chép offline từ Python có sẵn, không thêm dependency runtime.

| Lệnh AGENTS.md §5 | Kết quả thật | Mã thoát |
|---|---|---:|
| `.venv\Scripts\python -B -m kho_tri_thuc_sdk.thu e_hoa_don/goi/e_hoa_don` | **4/4 DEMO [ĐẠT]**: 3 XML + 1 ZIP | 0 |
| `.venv\Scripts\python -B -m pytest e_hoa_don/tests -q --basetemp=.pytest-tmp` | **472 passed in 79.93s, 0 skipped** | 0 |
| `.venv\Scripts\python -B e_hoa_don/tests/kiem_doc_lap.py` | **[ĐẠT] AST/import, cây gói và tiến trình sạch** | 0 |

Lượt kiểm ban đầu từng phát hiện assertion lịch sử yêu cầu manifest chỉ có XML (1 failed/459 passed); đã sửa assertion theo phạm vi HD-6 và chạy lại toàn bộ đạt như bảng trên. Không che lỗi hay báo skip. Kiểm độc lập gồm DEMO trong tiến trình cô lập `-I -B -S`; không bytecode/symlink trong gói. Chưa chạy Linux; test không phụ thuộc Windows, cần CI Linux xác nhận. Không chạy Core thật/Excel app hoặc thử quyền kho tệp thật; không suy thành nghiệm thu nghiệp vụ.

Thời gian thực tế: **0.230 giờ**, 08:21:00–08:34:48, ngày 15/11/2026 UTC+07 (bắt đầu theo lead); ước tính phiếu **3 giờ**.

Lệch khỏi phiếu / quyết định tạm đã dùng: 2/2 runtime `chay.py`/`zip.py`; không sửa `hoa_don_xml.py`, `doc.py`, Core/SDK/ma-nguon, không thêm dependency. Bọc cảnh báo tại `zip.py` để giữ trần hai runtime; dùng hook showwarning trong phạm vi `catch_warnings` cho lõi bắt BadZipFile cục bộ (không sửa stdlib). Không thay quyết định nghiệp vụ; giữ phiên bản gói 1.0.0 hiện có tới bước ghim phát hành của lead/HD-8. Mọi bytes nghiệp vụ chỉ trong RAM/kho Core; không sổ JSON, chưa cần ngăn.

Cần Core / Chờ Anh mới phát sinh: **không**; giữ nợ Core chung ở mục Cần Core. Không commit/push, không xóa tệp; chỉ sửa trong worktree được giao. PR: **chờ lead mở**.


### Bàn giao HD-7 — 15/11/2026, PR: chờ lead mở

Kết luận: **Đạt phạm vi HD-7** — đã kiểm bằng Core giả (CoreGia), chưa kiểm Core thật/quyền kho tệp hoặc Excel app.

Đã làm: đăng ký `hoa_don.bang_ke_xlsx@1`, nhận `truong` sau XML/ZIP, trả đủ 11 trường §2.5. Đúng 3/3 runtime: `chay.py`, `bang_ke.py`, `xlsx_toi_thieu.py`. Kiểm hai schema JSON nội bộ, phiên bản, băm nguồn/raw_ref, binding XML/ZIP/entry, số đếm/ordinal/trùng và phép chiếu; không parse XML lại. Băm đầu vào đầu ra là SHA-256 bytes JSON thực; workbook ghi cả băm JSON và XML/ZIP. Giữ mọi entry, thư mục, lỗi và bản trùng.

Writer Python stdlib zipfile/OOXML trong buffer RAM, hai sheet Hoa don/Kiem ke tep, 17/8 cột theo thiết kế; cell inline string và format text @, style header, độ rộng cột, freeze header. Tiền exact, giữ trailing zero, âm/0, trên 2^53 và ngoài 18/6, kèm currency; sai/mơ hồ/thiếu currency để trống và cảnh báo. Không float/round/SUM/hyperlink, text bắt đầu = + - @ là literal. Escape XML và ST_Xstring giữ control/literal _xHHHH_, CR được giữ bằng character reference. Ngày dd/mm/yyyy không phụ thuộc locale/strftime.

Chặn JSON 32 MiB (metadata + bytes thực/luồng khối), 1.000 dòng/1.000 entry gồm thư mục, 16.000 ký tự/cell, XLSX 32 MiB, 600 giây; vượt HD_BANG_KE_VUOT_GIOI_HAN, không upload phần cắt. Kiểm hủy trong đọc/schema/entry/cell và trước upload/trả; SDK quản lease/retry. Upload buffer qua viec.tai_tep_ra, phải có tham chiếu Core mới trả. Không JSON/XLSX/cấu hình/sổ/cache/tệp tạm trên máy, chưa cần ngăn hoặc màn riêng.

Nguồn/quyền CD-096 A1 và SHA bytes thực/LF của bang_ke.cjs, vendor/config.js/build.js, NGUON.md tham chiếu được ghi trong NGUON.md gói; chỉ đọc tĩnh, không chạy Node/nguồn tham chiếu. Đối chiếu cột giữ thứ tự tương đối nguồn, bỏ nbten/nmten/nmcccd/tthai vì ngoài strict allowlist; bổ sung cột nguồn/kiểm tra/cảnh báo/trùng và sheet kiểm kê theo §2.5. SHA runtime/manifest cũng đã đo; không thay pin phát hành.

Kiểm Windows, Python 3.13.14, SDK 2.0.0 cài wheel offline --no-index --no-deps, SHA `a507af85f40bbdb5e0dc541a46a17c1779800d0da39176dcfa43d54759790892` khớp SHA256SUMS.txt. Venv riêng worktree, pytest 9.1.1 có sẵn qua system-site-packages; không thêm dependency runtime.

| Lệnh AGENTS.md §5 | Kết quả thật | Mã thoát |
|---|---|---:|
| `.venv\Scripts\python -B -m kho_tri_thuc_sdk.thu e_hoa_don/goi/e_hoa_don` | **4/4 DEMO ĐẠT: 3 XML + 1 ZIP** | 0 |
| `.venv\Scripts\python -B -m pytest e_hoa_don/tests -q --basetemp=.pytest-tmp` | **652 passed in 113.65s, 0 skipped** | 0 |
| `.venv\Scripts\python -B e_hoa_don/tests/kiem_doc_lap.py` | **ĐẠT AST/import, cây gói và tiến trình sạch** | 0 |

180 ca HD-7: oracle literal độc lập đọc lại OOXML bằng zipfile/XML, quan hệ/content types/sheet/thứ tự cột/text @/style/freeze/width/giá trị; tiền/currency/formula/null/EMPTY/tổng lệch; lỗi/trùng/băm null ZIP; sai schema/trộn nguồn/binding/đếm; giới hạn, hủy/mất lease trong xử lý và tại cổng, upload lỗi/mất ACK/canary, không ghi đĩa/không parse XML lại. Kiểm biên thật 1.000 hóa đơn/entry, JSON đúng 32 MiB và bytes thực 32 MiB+1, cell 16.000/16.001, buffer XLSX 32 MiB/+1; ép trần writer nhỏ để kiểm từ chối trước upload. Thời hạn 600 giây kiểm bằng clock giả, không chờ thật. Không suy kết quả biên thành đo corpus hoặc nghiệm thu Excel app.

Lượt toàn bộ trước có **1 failed/648 passed** do assertion HD-5 còn khóa manifest chỉ hai năng lực. Đã cập nhật assertion HD-5 và danh sách runtime/năng lực ở hai test cũ theo phạm vi HD-7; giữ kiểm cấu hình ngoài đường chạy, không bỏ hồi quy. Lượt cuối đạt như bảng. Đối chiếu với HEAD: manifest, bốn DEMO và AST hai handler XML/ZIP nguyên trạng; git diff --check đạt.

Thời gian thực tế: **08:37:00–08:59:29, 15/11/2026 UTC+07; 0.375 giờ** (bắt đầu theo lead); phiếu **5 giờ ước tính**. PR: **chờ lead mở**. Không xóa tệp, không commit/push, chỉ sửa worktree được giao.

Lệch khỏi phiếu / quyết định tạm đã dùng: **không**; giữ gói 1.0.0 theo nền hiện có tới bước ghim của lead/HD-8. Tái dựng phần DTO từ JSON để dùng lại phép chiếu đã có, không viết parser mới. Runtime đúng trần ba tệp; manifest/test/tài liệu ngoài số này. Không thêm dependency.

Cần Core / Chờ Anh mới phát sinh: không có cửa mới. **Giữ nợ fixture tệp lồng trong truong/chuỗi Chạy thử chung**: SDK 2.0.0 chưa cấp fixture JSON trong truong.chi_tiet_nguon. Vì vậy 4/4 DEMO chỉ phủ XML/ZIP; XLSX kiểm riêng qua pytest với CoreGia.them_tep và kết quả đọc thật, cả bộ nhớ và MayChuGia HTTP loopback, không ID giả/không sửa SDK. Đã kiểm bằng Core giả (CoreGia), chưa kiểm Core thật/quyền kho tệp/Excel app/Linux; kiểm cài sạch ZIP/XLSX thuộc HD-8.

### B?n giao HD-8 ? 15/11/2026, PR: ch? lead m?

B? sung ki?m chu?i ZIP ? XLSX trong ti?n tr?nh c? l?p c?a b?n g?i sao ch?p; gi? audit ch?n m?ng, ti?n tr?nh ngo?i v? import ngo?i SDK/stdlib. Oracle HD-5?7 ki?m entry, CRC/m? h?a, gi?i h?n, XML, OOXML, cell/style v? c?ng CoreGia; th?m ca pin SHA XML VND/USD, l?i v? ch?n ghi ??a. Runtime kh?ng ??i. C?i s?ch Windows d?ng wheel SDK ?? ??i chi?u SHA, kh?ng PYTHONPATH Core/ma-nguon. Ch?a ch?y Linux (WSL ch?a c?i), Core th?t, Excel app ho?c quy?n kho t?p; kh?ng coi b?i nghi?p v? 120 ph?t l? ??t. SDK ch?a c? fixture t?p l?ng trong `truong` cho Ch?y th? XLSX: c?n Core/SDK b? sung; hi?n ki?m b?ng CoreGia. Bytes/t?p b?n giao do Core qu?n. Kh?ng d?ng fixture l?m b?ng ch?ng quy?n t?p th?t.

K?t qu? Windows/Python 3.13.14: `kho_tri_thuc_sdk.thu` **4/4 ??T**, m? 0; pytest **653 passed in 115.12s, 0 skipped**, m? 0; `kiem_doc_lap.py` **??T**, m? 0; `KIEM-MAY-SACH.cmd` **??T**, m? 0. Test m?i sau ch?nh h?nh th?c c?ng ch?y ri?ng 1 passed. ?? ki?m b?ng Core gi? (CoreGia). Th?i gian th?c t? 09:06?09:12:19 ng?y 15/11/2026, kho?ng **0,105 gi?**, so ??c t?nh **2 gi?**; kh?ng ??i API hay runtime.
### HD-9 — 15/11/2026, PR: chờ lead mở

**Đạt theo phạm vi kiểm**: SDK 2.2.0 đã cài offline, SHA wheel khớp; manifest và lock đã nâng. Theo quyết định lead, hạ trần ZIP và JSON bảng kê đầu vào qua `mo_tep` xuống 20 MiB (20.971.520 byte), giữ XLSX và JSON đầu ra 32 MiB. Không có bảng ngăn hoặc cấu hình tạm trong đường chạy nên không cần migration. Đã kiểm bằng Core giả (CoreGia), chưa kiểm Core thật hoặc Linux.

Kết quả: `.venv\Scripts\python -B -m kho_tri_thuc_sdk.thu e_hoa_don/goi/e_hoa_don` 4/4 ĐẠT, mã 0; `.venv\Scripts\python -B -m pytest e_hoa_don/tests -q --basetemp=.pytest-tmp` 654 passed, 0 skipped, 129,85 giây, mã 0; `.venv\Scripts\python -B e_hoa_don/tests/kiem_doc_lap.py` ĐẠT, mã 0. Biên đúng 20 MiB ZIP và JSON đạt; thêm một byte bị từ chối với `HD_ZIP_VUOT_GIOI_HAN` hoặc `HD_BANG_KE_VUOT_GIOI_HAN`. Không có SQL nên không áp dụng kiểm kê SQL.

**Cần Core:** Nếu cần bảng kê từ JSON lớn hơn 20 MiB, Core/SDK phải nâng trần kênh tệp hoặc hỗ trợ đọc theo luồng. SDK chưa có fixture tệp lồng trong `truong` cho CLI DEMO XLSX; kiểm XLSX bằng CoreGia qua pytest. Không suy ra giới hạn Core thật từ CoreGia.

Thời gian lượt tiếp: 16:53–16:57 ngày 15/11/2026, khoảng 0,07 giờ; lượt trước 16:45–16:52, tổng khoảng 0,18 giờ so với ước tính 0,5 giờ. Chưa commit/push.


## LX-HD — đường cấu hình mặc định trên Linux, 28/11/2026

Trạng thái: **Đạt phạm vi LX-HD — đã kiểm bằng Core giả (CoreGia)**. PR: **chờ lead mở**. Bắt đầu **16:14 ngày 28/11/2026 (UTC+07)**; phiếu **0,5–1 giờ ước tính**.

Sửa helper `_tep_mac_dinh()` theo mẫu e_ocr: ưu tiên `KTT_ENGINE_CAU_HINH` tại `doc_cau_hinh()`, rồi `PROGRAMDATA`, thiếu biến thì Windows dùng `C:/ProgramData`, không phải Windows dùng `/var/lib`. Giữ các kiểm an toàn và helper ngoài đường chạy XML/ZIP/XLSX. Thêm 8 ca giả lập, nâng gói và oracle hiện hành 1.0.0 → 1.0.1; cập nhật README, CHANGELOG, danh mục sinh tự động và bảng SHA NGUON sau cùng. Không đổi lock, không thêm dependency runtime, không commit/push.

Môi trường kiểm: Windows/Python 3.13.14; venv `.venv`, SDK 2.2.0 cài offline, SHA wheel `0294ec69148313784e233913d60d402efdede4c14a44ff2fe424344839534984` khớp SHA256SUMS. Pytest 9.1.1 dùng công cụ kiểm thử sẵn có qua venv `--system-site-packages`, không đóng vào gói. Bộ cấu hình riêng: **23 passed in 0.75s**. Các ca Linux chỉ tính PurePath hoặc đọc DEMO tạm; không đọc/ghi `/var/lib` thật.

Cần Core / Chờ Anh mới phát sinh: **không**. Chưa thực hiện bài Ubuntu/WSL Python 3.13 và đọc cấu hình DEMO thật ở `/var/lib` theo phiếu gốc §6; lead kiểm WSL sau theo phân công LX. Gói không có SQL/ngăn nên không có `sql/kiem_ke.json`; không có công cụ sinh kiểm kê riêng cho e_hoa_don. Giữ cách bàn giao bảng SHA bytes thực/LF trong NGUON, không tự băm NGUON. Đã kiểm bằng Core giả (CoreGia).

Kết quả kiểm cuối (Windows/Python 3.13.14; mọi mã thoát 0):

| Lệnh thực chạy | Kết quả |
|---|---|
| `.venv\Scripts\python -X utf8 -B -m kho_tri_thuc_sdk.thu e_hoa_don/goi/e_hoa_don` | **4/4 ĐẠT** |
| `.venv\Scripts\python -X utf8 -B -m pytest e_hoa_don/tests -q --basetemp=.pytest-tmp` | **662 passed in 189.49s (0:03:09), 0 skipped** |
| `.venv\Scripts\python -X utf8 -B e_hoa_don/tests/kiem_doc_lap.py` | **ĐẠT**, AST/import/cây gói và tiến trình sạch |
| `.venv\Scripts\python -X utf8 -B _chung/cong-cu/sinh_danh_muc_engine.py --kiem` | **ĐẠT**, danh mục khớp và chuỗi mẫu nối đúng |
| `git diff --check` | Không lỗi khoảng trắng |

Bằng chứng tìm mã: `git grep -n -e '/var/lib' -e 'os.name' -e 'goc is None' -e 'KTT_ENGINE_CAU_HINH' -- e_hoa_don/goi/e_hoa_don/e_hoa_don/cau_hinh_may.py` trả:

```text
17:    if goc is None:
18:        goc = "C:/ProgramData" if os.name == "nt" else "/var/lib"
40:        ten = os.environ.get("KTT_ENGINE_CAU_HINH")
```

Đường Linux chỉ ở nhánh không phải Windows, trong điều kiện thiếu `PROGRAMDATA`; đường chỉ định vẫn được chọn trước helper. Test trả đúng đường đầy đủ, không ghi `/var/lib`. Kiểm nội dung lock với Git (chuẩn hóa CRLF/LF) không đổi, `git diff` lock rỗng; không bytecode trong gói. Bảng SHA toàn gói (trừ chính NGUON) được tính sau cùng bằng hashlib stdlib, theo cách bàn giao NGUON hiện có; không có kiểm kê SQL cần tái sinh.

Lệch khỏi phiếu / quyết định tạm đã dùng: **không**. Chỉ bổ sung danh mục sinh tự động theo AGENTS.md khi nâng manifest. Không sửa Core/SDK, không commit/push. Đã kiểm bằng Core giả (CoreGia); chưa kiểm Ubuntu/WSL, cấu hình ở `/var/lib` thật hoặc Core thật.

Thời gian thực tế: **16:14–16:32:30 ngày 28/11/2026 (UTC+07), 0.308 giờ**, so với **0,5–1 giờ ước tính**. PR: **chờ lead mở**.


## Bàn giao DL-4 — 30/11/2026 — PR: chờ lead mở

Kết luận: **Đạt** trong phạm vi DL-4, gói **1.1.0**; **đã kiểm bằng Core giả (CoreGia)**, chưa nghiệm thu Core thật hoặc chạy interpreter Linux.

Đã làm: thêm hoa_don.dung_pdf@1, tep XML → một PDF, ZIP → một ZIP gồm PDF từng tệp tốt và danh-sach.json ghi nguồn/SHA-256/tên PDF/trạng thái/mã lỗi. Tái dùng bộ đọc strict; bổ sung scalar bản xem trên chính cây đã đọc, không viết bộ đọc XML mới. Giữ nguyên hợp đồng và AST handler ba năng lực cũ; chỉ phiên bản trả về lên 1.1.0 theo phiếu. Đúng năm tệp mã runtime sửa/thêm: __init__.py, chay.py, hoa_don_xml.py, dung_pdf.py, pdf_toi_thieu.py.

PDF A4 1.7, Type0/CIDFontType2 Identity-H, TrueType Noto Sans 2.008 thường/đậm có OFL 1.1, cmap 4/12/hmtx/ToUnicode/CIDToGIDMap, zlib và xref/trailer. Phân trang/lặp tiêu đề bảng và dải không có giá trị pháp lý, SHA XML/số trang trên mọi trang; số nguồn giữ lexeme, không làm tròn/tính lại. Không giờ máy trong PDF; PDF và ZIP tất định. Không dependency/wheels/cấu hình/ngăn/cache dữ liệu/tệp tạm trên máy; không sửa requirements.lock hoặc khoảng SDK. NGUON có URL commit/version/SHA phông, giấy phép nguyên vẹn và bảng băm cuối 24 tệp gói (trừ NGUON), đã đối chiếu lại.

Kết quả kiểm thật trên Windows x64, Python 3.13.14, SDK 2.2.0 (wheel SHA khớp repo), pytest 9.1.1, PDFium 5.13.0; mọi mã thoát 0:

```text
.venv/Scripts/python -B -m pytest e_hoa_don/tests -q --basetemp=.pytest-tmp
703 passed in 109.53s (0:01:49); 0 skipped

.venv/Scripts/python -B e_hoa_don/tests/kiem_doc_lap.py
[ĐẠT] AST/import (kể cả lazy/dynamic), cây gói và tiến trình sạch; đã kiểm bằng Core giả (CoreGia).

.venv/Scripts/python -B -m kho_tri_thuc_sdk.thu e_hoa_don/goi/e_hoa_don
[ĐẠT] DEMO 0000123 — tiền nguyên
[ĐẠT] DEMO 0000123 — tiền lẻ exact
[ĐẠT] DEMO thiếu nguồn — null và cảnh báo
[ĐẠT] DEMO ZIP hỗn hợp — giữ tệp lỗi và trùng
[ĐẠT] DEMO dựng bản xem PDF từ XML — không có giá trị pháp lý
Engine e_hoa_don 1.1.0: mọi ví dụ chạy thử DEMO đều đạt.

git diff --check
Mã thoát 0, không có lỗi khoảng trắng.
```

41 test DL-4 kiểm xref/Length/trailer và ToUnicode độc lập, trích chữ tiếng Việt bằng PDFium, số 0 đầu/Decimal ngoài miền/không tính lại tổng, 1.000 dòng và dòng dài nhiều trang, byte tất định/không đồng hồ, ZIP XML hỏng/CRC hỏng/tên trùng/tên nguy hiểm, trần nguồn XML 16 MiB/ZIP 20 MiB/đầu ra, hủy trước/sau upload và upload lỗi. Lượt DL-4 đầu 30/32 xanh: số dài ở cột hẹp bị xuống dòng; đã sửa cỡ chữ số theo độ rộng hmtx và sai số biên float, giữ nguyên assertion chuỗi exact; lượt sau 32/32 xanh. Bổ sung chín ca bảo vệ cuối → 41/41 xanh; bộ toàn engine cuối 703/703 xanh, không skip hoặc bỏ ca cũ.

Tệp để lead xem: docs/anh-dl-4/hoa-don-DEMO.pdf (573.591 byte; SHA-256 4486b2123cef1ad5cfb2a67337810d5eb68fc7a8179adea10ea3571baebc16fd) và docs/anh-dl-4/hoa-don-DEMO-trang-1.png, dựng từ nguyên demo/hoa-don-DEMO.xml (SHA-256 06fe9986063ee65483c7d91880b948a1ab65856d05767508face98695c8d07fe). Đã xem PNG DEMO, mẫu đủ trường, trang giữa bảng và trang cuối dòng dài; không thấy mất chữ/chồng lấn/cắt dòng. Tên/địa chỉ/tiền bằng chữ vắng trong XML DEMO gốc được để trống.

Lệch khỏi phiếu / quyết định tạm đã dùng: **không mở rộng phạm vi**. Chọn tra: tep theo cổng SDK đã có. Chốt trần vận hành DL-4 16.000 ký tự/trường trình bày, 500 trang/PDF, 32 MiB/PDF hoặc ZIP ra, tổng PDF trong ZIP 128 MiB; vượt từ chối toàn việc, không cắt ngầm. Tên tệp dài rút riêng tên bằng hậu tố SHA; nội dung PDF vẫn nguyên nguồn. Các trần chưa đo trên corpus thật. Bộ đọc vẫn trong profile strict hiện hành.

Cần Core / Chờ Anh mới phát sinh: **không**; giữ các nợ Core cũ. **Lead sinh lại danh mục engine cho năng lực mới** theo phân công DL-4; không chạy công cụ sinh hoặc sửa _chung trong worktree này. PR: **chờ lead mở**. Chỉ sửa e_hoa_don trong worktree codex/e_hoa_don-dl-4, không đọc thư mục phần mềm download có dữ liệu thật, không commit/push.

Thời gian thực tế: **22:59:00–23:34:22, 30/11/2026 (UTC+07), 0.590 giờ**, so với **4–6 giờ ước tính** trong phiếu. Mốc bắt đầu theo lead giao; mốc kết thúc là lúc chốt hồ sơ bàn giao.

## Bàn giao DL-4B — 01/12/2026 — PR: chờ lead mở

Kết luận: **Đạt** phạm vi DL-4B, gói **1.1.1**; **đã kiểm bằng Core giả (CoreGia)**. Chưa nghiệm thu Core thật hoặc chạy interpreter Linux.

Đã làm: theo quyết định DL-Q24 của Anh Dũng ngày 01/12, chỉ lớp trình bày PDF đổi số tiền/đơn giá/số lượng/thành tiền/tổng sang dấu chấm hàng nghìn và dấu phẩy thập phân. Thao tác hoàn toàn trên chuỗi lexeme, giữ mọi chữ số thập phân, số 0 đầu/cuối và dấu âm; không float/Decimal/làm tròn hoặc tính lại tổng. Chuỗi ngoài ngữ pháp số thập phân hiện hành giữ nguyên. Ngày ISO hợp lệ, kể cả kèm giờ/offset/Z, hiện DD/MM/YYYY; ngày hoặc giờ sai giữ nguyên. Số hóa đơn/MST/ký hiệu/mẫu số/STT/thuế suất giữ nguyên.

Đúng hai tệp runtime: pdf_toi_thieu.py và __init__.py (ghim phiên bản). Đối chiếu HEAD xác nhận doc.py/zip.py/bang_ke.py/hoa_don_xml.py/dung_pdf.py/chay.py/xlsx_toi_thieu.py, schema, requirements.lock, toàn bộ XML/ZIP DEMO và hợp đồng nang_luc nguyên trạng. Dữ liệu nghiệp vụ trong truong/JSON chi tiết/bảng kê/XML giữ nguyên; metadata phien_ban_engine nâng 1.1.1 theo yêu cầu. Mọi chỗ ghim hiện hành và oracle đã nâng; các mục 1.1.0 còn lại trong CHANGELOG/NGUON/VIEC là lịch sử.

Thêm 35 ca DL-4B vào test_dl_4.py: tiền nguyên/lẻ sáu chữ số/âm/-0/số 0 cuối và đầu/chuỗi lạ/chuỗi khoảng trắng/NaN/Infinity/exponent; ba cột số và ba tổng đều kiểm; ngày hợp lệ/kèm giờ/múi giờ/năm nhuận/ngày sai/giờ sai/chuỗi lạ; mã và thuế suất giữ nguyên. Kiểm DTO không bị sửa và bytes dựng lại tất định; giữ các ca tất định/ZIP/phân trang/hủy/trần cũ. Ca Decimal 20 chữ số thập phân hiện hành vẫn giữ đủ chữ số sau định dạng. Lượt PDF đầu 72 passed/4 failed do assertion đòi PDFium giữ khoảng trắng liên tiếp; đã tách kiểm nguyên chuỗi bằng oracle ToUnicode và kiểm trích chữ PDFium có chuẩn hóa khoảng trắng. Không đổi runtime để vượt test, không bỏ hồi quy.

Thêm ca Chạy thử PDF tiền lẻ từ demo/hoa-don-le-DEMO.xml đã có, không sửa XML. Dựng lại PDF/PNG DEMO nguyên và bổ sung PDF/PNG DEMO lẻ tại docs/anh-dl-4/; đã xem trực quan cả hai PNG: số/ngày đúng, không thấy chồng lấn/mất chữ/cắt nội dung. PDF và PNG là chứng cứ DEMO ngoài gói runtime; phông và dependency không đổi.

Kết quả kiểm thật: Windows x64, Python 3.13.14, SDK 2.2.0 cài offline từ wheel repo (SHA-256 0294ec69148313784e233913d60d402efdede4c14a44ff2fe424344839534984 khớp SHA256SUMS), pytest 9.1.1, PDFium 5.13.0. Dùng venv riêng worktree; pytest/PDFium/Pillow là công cụ đã có qua system-site-packages, không thêm dependency runtime. Mọi mã thoát dưới đây đều 0; không skipped.

```text
.venv/Scripts/python -X utf8 -B -m pytest e_hoa_don/tests -q --basetemp=.pytest-tmp
738 passed in 185.88s (0:03:05)

.venv/Scripts/python -X utf8 -B e_hoa_don/tests/kiem_doc_lap.py
[ĐẠT] AST/import (kể cả lazy/dynamic), cây gói và tiến trình sạch; đã kiểm bằng Core giả (CoreGia).

.venv/Scripts/python -X utf8 -B -m kho_tri_thuc_sdk.thu e_hoa_don/goi/e_hoa_don
[ĐẠT] DEMO 0000123 — tiền nguyên
[ĐẠT] DEMO 0000123 — tiền lẻ exact
[ĐẠT] DEMO thiếu nguồn — null và cảnh báo
[ĐẠT] DEMO ZIP hỗn hợp — giữ tệp lỗi và trùng
[ĐẠT] DEMO dựng bản xem PDF từ XML — không có giá trị pháp lý
[ĐẠT] DEMO PDF tiền lẻ sáu chữ số, ngày Việt Nam — không có giá trị pháp lý
Engine e_hoa_don 1.1.1: mọi ví dụ chạy thử DEMO đều đạt.
```

NGUON ghi nguồn sửa và bảng kiểm kê cuối DL-4B cho đủ 24 tệp gói (trừ chính NGUON), SHA bytes thực và chuẩn LF, tính sau mọi thay đổi gói. Không có SQL/ngăn hoặc công cụ sinh kiểm kê riêng, không tạo sql/kiem_ke.json. Kiểm lại bảng băm khớp; gói không bytecode/symlink/wheels. git diff --check đạt.

| Chứng cứ DEMO | Bytes | SHA-256 |
|---|---:|---|
| `hoa-don-DEMO-trang-1.png` | 74930 | `57afd4c5216791391f5b85c6f6006735276d10557c3214581a36134c3e49b7df` |
| `hoa-don-DEMO.pdf` | 573620 | `a12201ac572384ea6271a02fed53a64cc609c5879796d45dc1d117c9942a546a` |
| `hoa-don-le-DEMO-trang-1.png` | 80373 | `90dca677ab1af0a072915e513d9fafa76ba27eb4bdb42f9f5a14aecdb30e2684` |
| `hoa-don-le-DEMO.pdf` | 573687 | `687f5ecefbe716b5296c1b161387976fc4ebc9862f26bee75d849344d4eace17` |

Thời gian thực tế (giờ bắt đầu theo lead): **07:55:00–09:09:41, 01/12/2026 (UTC+07), 1.245 giờ**, so với **1 giờ ước tính**. Thời gian đồng hồ gồm khoảng 59 phút chờ một lượt công cụ trả kết quả (3.542 giây theo công cụ), không coi toàn bộ là thời gian xử lý mã.

Lệch khỏi phiếu / quyết định tạm đã dùng: **không**. Không đổi API/SDK/kiến trúc, không thêm dependency. Chỉ sửa e_hoa_don trong worktree codex/e_hoa_don-dl-4b; không sửa engine khác, _chung/** hoặc docs/goi-gui-engine/**; không commit/push.

Cần Core / Chờ Anh mới phát sinh: **không**; giữ các nợ Core cũ. **Lead sinh lại danh mục engine** theo phân công vì engine.json nâng phiên bản/thêm DEMO, lát này bị giới hạn không sửa _chung/**. PR: **chờ lead mở**. Đã kiểm bằng Core giả (CoreGia).

### Bàn giao HD-P78 — 01/12/2026, lượt đầu (phần số/pattern được thay bằng lượt sửa bên dưới)

Kết luận: **Đạt phạm vi HD-P78** — engine 1.2.0 đọc được bộ XML DEMO tự dựng theo định dạng công bố TT78 qua XML/ZIP/XLSX/PDF, giữ nguyên khai báo năng lực và trường ra. **Đã kiểm bằng Core giả (CoreGia)**; chưa chạy với hóa đơn thật hoặc Core thật; chưa kiểm chữ ký số.

Đã làm: thêm profile `TCT_TT78_HDON_V1`, lấy tên/MST/địa chỉ hai bên, tỷ giá, chiết khấu, bảng thuế suất, tổng/bằng chữ, CQT/QR và quan hệ hóa đơn. Bỏ qua DSCKS/TTKhac/phần tử lạ có mã và số đếm; không xác thực chữ ký. Giữ lexeme/Decimal exact và số 0 đầu, tổng lệch chỉ cảnh báo; không tính lại tổng. Năm tệp mã runtime sửa; không thư viện runtime mới. Tám mẫu/46 tests mới có oracle literal; bytes DTO/PDF DEMO cũ và JSON sau thay riêng metadata version khớp baseline 1.1.1. Khai báo bốn năng lực bằng nguyên snapshot cũ; schema ZIP chỉ mở rộng ba pattern tiền nhận số 0 đầu, không thêm key.

Kết quả kiểm thật trên Windows, Python 3.13.14, SDK 2.2.0; mọi mã thoát cuối **0**:

| Lệnh đã chạy | Kết quả |
|---|---|
| `.venv/Scripts/python -B -m pytest e_hoa_don/tests -q --basetemp=.pytest-tmp` | **784 passed in 161.40s (0:02:41), 0 skipped** |
| `.venv/Scripts/python -B e_hoa_don/tests/kiem_doc_lap.py` | **[ĐẠT]** AST/import/cây gói/tiến trình sạch; chỉ SDK/stdlib |
| `.venv/Scripts/python -B -m kho_tri_thuc_sdk.thu e_hoa_don/goi/e_hoa_don` | **8/8 DEMO [ĐẠT]**, gồm hai TT78 mới |

PDF/PNG trang 1: `docs/anh-hd-p78/tt78-co-ma-DEMO.pdf`, `tt78-co-ma-DEMO-trang-1.png`; thêm cặp `tt78-ngoai-te-DEMO.pdf` và `tt78-ngoai-te-DEMO-trang-1.png`. Được tạo bằng năng lực thật qua CoreGia, render bằng PDFium 5.13.0, đã xem trực tiếp cả hai ảnh và kiểm chữ tiếng Việt/tên/địa chỉ/bằng chữ/CQT/cảnh báo; mỗi PDF một trang, không chồng hoặc cắt chữ. Script tái lập `tests/xuat_bang_chung_hd_p78.py`. Bảng băm NGUON và kiểm kê `docs/anh-hd-p78/kiem_ke.json` sinh sau cùng; script `tests/kiem_ke_hd_p78.py`.

Thời gian thực tế: **01/12/2026 10:02–10:37 (Asia/Saigon), 0,60 giờ**, mốc kết thúc 2026-12-01T10:38:54+07:00; phiếu **4–6 giờ ước tính**. PR: **chờ lead mở**. Không git commit/push.

Lệch khỏi phiếu / quyết định tạm: **chưa kiểm XSD** vì chưa tải được XSD công bố; đã tải DOCX QĐ 1233/2026 và PDF QĐ 1271/2025 từ liên kết công bố, lưu ngoài gói, ghi URL/ngày/SHA-256 trong NGUON. Bản hiện hành tìm thấy là QĐ 1233, không ghi QĐ 1450/1271 là hiện hành. Không dùng XSD tự dựng làm bằng chứng. Venv dùng system-site-packages chỉ cho công cụ kiểm có sẵn vì pip tải bị reset; runtime lock giữ nguyên, kiểm độc lập vẫn -I -B -S không site-packages. Cú pháp qua AST Python 3.11, **chưa chạy interpreter Linux**.

Cần Core / Chờ Anh mới phát sinh: **không có**. Giữ các nợ Core đã ghi trước. **Cần lead** chạy generator danh mục engine khi tích hợp manifest 1.2.0; không sửa `_chung/**` theo phạm vi lát. Không mở rộng năng lực/trường ra hoặc dùng dữ liệu thật.

### Bàn giao HD-P78 (sửa) — 01/12/2026, PR: chờ lead mở

Kết luận: **Đạt** — PDF bỏ số 0 thừa ở đầu phần nguyên trước khi chia nhóm hàng nghìn, giữ một số 0 nếu bằng 0, giữ dấu âm và toàn bộ phần thập phân theo DL-Q24. **Đã kiểm bằng Core giả (CoreGia)**.

Đã làm: sửa `_so_viet`; kiểm các ca `0002.000000` → `2,000000`, `001000000.000000` → `1.000.000,000000`, `000.5` → `0,5`, `-0012` → `-12`, `0` → `0`, zero âm và thập phân dài. Không đổi DTO khi dựng PDF. Hai cặp PDF/PNG tại `docs/anh-hd-p78/` đã xuất lại và xem trực tiếp; chữ/số không chồng hoặc cắt. Baseline 1.1.1 xác nhận ba PDF DEMO cũ giữ nguyên byte; so trực tiếp hai PDF/PNG `docs/anh-dl-4/` với HEAD đều nguyên byte nên giữ các bằng chứng này. Chỉ `tt78-co-ma-DEMO.xml` giữ số 0 đầu như ca biên; bảy mẫu khác dùng số chuẩn, giữ nguyên scale và mã định danh có số 0 đầu.

Kết quả kiểm thật, Windows/Python 3.13.14/SDK 2.2.0, đặt `PYTHONDONTWRITEBYTECODE=1`; mọi lệnh cuối mã thoát **0**:

| Lệnh | Kết quả |
|---|---|
| `.venv/Scripts/python -B -m pytest e_hoa_don/tests -q --basetemp=.pytest-tmp-p78-sua` | **793 passed in 168.47s (0:02:48), 0 skipped** |
| `.venv/Scripts/python -B e_hoa_don/tests/kiem_doc_lap.py` | **[ĐẠT]** AST/import/cây gói/tiến trình sạch chỉ SDK/stdlib |
| `.venv/Scripts/python -B -m kho_tri_thuc_sdk.thu e_hoa_don/goi/e_hoa_don` | **8/8 mẫu DEMO [ĐẠT]** |
| `git diff --check` | Mã thoát **0** |

Thời gian thực tế: **01/12/2026 10:41–10:56:42 (Asia/Saigon), 0.262 giờ**; ước tính phiếu sửa: **0,5–1 giờ**. Mốc kết thúc: 2026-12-01T10:56:42+07:00. Không git commit/push.

Lệch khỏi phiếu / quyết định tạm đã dùng: áp dụng **phương án dự phòng mục 3 của lệnh sửa**. Phụ lục công bố đã lưu chưa xác nhận cách viết số 0 thừa ở đầu tiền/số lượng; chưa có XSD. Việc nới ba pattern tiền ZIP lượt đầu chỉ để chứa chuỗi DEMO trong `truong_hoa_don`, không có căn cứ công bố đã kiểm chứng. Đã trả pattern về bản cũ (khớp HEAD khi chuẩn LF). Parser vẫn đọc XML có số 0 đầu, cảnh báo `TT78_NUMBER_NONCANONICAL` mức WARNING; tiền `truong`/`truong_hoa_don` dùng `format(Decimal, "f")`, giữ giá trị/dấu âm/scale. Đây là ngoại lệ với câu giữ nguyên `truong` ở mục 1, theo lựa chọn dự phòng đã cho phép ở mục 3. JSON chi tiết (occurrence/`exact_text`), XML và XLSX giữ chuỗi nguồn; không sửa hoặc từ chối XML chỉ vì số 0 đầu. Chi tiết căn cứ và ca biên ở `HD-P78-PROFILE.md`. Trong lượt kiểm trung gian có lỗi do đổi pattern giữa lúc tiến trình kiểm cũ còn chạy và một oracle tiền chưa cập nhật; đã sửa oracle, chạy lại toàn bộ trên trạng thái mã cố định và đạt như bảng trên.

Cần Core / Chờ Anh mới phát sinh: **không**; giữ nợ Core và việc lead sinh danh mục engine đã ghi. Không thay engine.json trong lượt sửa này, không sửa Core/SDK/engine khác hoặc `_chung/**`. Cập nhật CHANGELOG 1.2.0, NGUON/bảng băm/`docs/anh-hd-p78/kiem_ke.json` sau cùng, gồm cả bốn bằng chứng DL-4 nguyên byte. Chưa kiểm XSD/chữ ký số/hóa đơn thật/Core thật/Linux; không suy kết quả CoreGia thành nghiệm thu các phần đó.
