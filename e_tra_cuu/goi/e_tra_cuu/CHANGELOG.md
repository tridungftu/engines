# UI-TC — 21/11/2026: cấu hình Cơ bản/Nâng cao

## 0.3.0 — 02/12/2026 — MAN

- Bật một màn quản trị Admin với hai thẻ Cấu hình/Trạng thái bài đo qua
  `hienThi`; CSS ngoài, danh sách tài nguyên đầy đủ, hủy bằng signal.
- Sửa UI theo API 2.7: cấu hình dùng `cau_hinh` và CAS 0 khi chưa lưu;
  ngăn đọc theo ID, phân trang 100 dòng, phạm vi pháp nhân tường minh.
- Đăng ký `ghi_bai_do_demo` 10 giây, bọc seam tạo/gửi lại/CAS đã có;
  pháp nhân chỉ do Core cấp, không thay năng lực hoặc xử lý việc.
- Tương thích SDK >=2.7.0 <3.0.0; môi trường/lock kiểm SDK 2.8.0 offline.
  Chuyển nguyên bản khai cũ vào `LUU-TRU/MAN`, không xóa.
- Đóng lại bảy snapshot DEMO cho 0.3.0 và băm liên quan bằng công cụ có sẵn;
  giữ bộ ca, đáp án và tám năng lực. CLI chuẩn vẫn thiếu cấu hình/cửa nguồn.
- Thêm test CoreGia/quét tĩnh/Node và bốn ảnh DEMO rộng/hẹp. Đã kiểm bằng
  Core giả (CoreGia); kết quả và giới hạn chi tiết tại VIEC.md, biên bản MAN.

## 0.2.1 — 22/11/2026

- UI-TC: màn Cơ bản/Nâng cao, bỏ xưng hô. Theo `_chung/docs/GIAO-CODEX-UI-CAU-HINH.md`; không đổi xử lý việc. Màn chờ Core mở cửa D/D2/E/F mới hiện trong Core.

- Bố cục thẻ theo ảnh mẫu, hai cột desktop/một cột mobile; ngưỡng chỉ đọc,
  độ dài đoạn ở Cơ bản; bộ quy tắc và 15 trần hiện hữu ở Nâng cao thu gọn.
- Hướng dẫn/mẫu và lỗi cạnh từng ô; giữ CAS, khóa sửa/lưu lặp khi đang lưu;
  bỏ xưng hô ở cả màn cấu hình và trạng thái, bỏ thông báo ngăn RAM cũ.
- Bổ sung metadata tiếng Việt cho đủ 26 trường schema và mẫu/cấu trúc gốc;
  không đổi ràng buộc schema, Python runtime, mặc định hoặc engine.json.
- Khai dự kiến hai màn trong KHAI-SDK-2.1.json; không khôi phục ngăn cũ.
  Đã kiểm bằng Core giả (CoreGia)/KttCore giả; ảnh desktop/mobile kèm tài liệu.
  Chờ Core nạp màn; CLI chuẩn còn thiếu cấu hình/cửa quyền và nguồn.

# TC-11 — 15/11/2026: công cụ thử DEMO ngoài runtime

- Thêm công cụ ngoài gói và .cmd ASCII, chạy khô kiểm băm mặc định không
  mạng/ghi bền; chỉ xuất một artifact DEMO khi Anh chọn workspace/--bao-cao.
- Bộ chấm riêng từng model: bốn tỷ lệ tử/mẫu/chưa đo, bổ sung cắt đoạn/vị trí,
  câu hỏi/hàm/xếp hạng và tiền/ngày; số runtime thiếu là null + lý do. Không
  dùng ký tự/4 làm token runtime hoặc suy tải 20/150 người từ thời gian model.
- Kiểm context đầy đủ khung trước gửi; không cắt/chuyển Cloud/batch; HTTP 202/
  mất ACK/nguồn chưa trả giữ ChuaRo, không gửi lại mù. Báo cáo allowlist không
  khóa/địa chỉ/đường máy/nội dung nguồn; kết quả ưu tiên RAM/Core.
- Cửa thật khóa C-TC-06: chưa có hợp đồng public discovery/tokenizer/chuỗi/
  kết quả đo. Không có adapter HTTP đo thật, không hỏi khóa hoặc gọi máy thật;
  thiếu cửa từ chối đúng TC_CHUA_CO_MOI_TRUONG_THU. Đã kiểm bằng Core giả
  (CoreGia)/adapter giả; phép đo thật CHỜ ANH TỰ CHẠY sau khi Core đủ cửa.
- Không sửa runtime, manifest năng lực, SDK/Core hoặc engine khác. Chỉ đổi
  CHANGELOG trong gói và cập nhật băm kiểm kê tương ứng. TC-Q06 không tự xóa;
  TC-Q08/15 chưa có model/ngưỡng thật, không kích hoạt nhóm.

# TC-10 — 15/11/2026: DEMO toàn tuyến và cổng đo độc lập

- Giữ năm ví dụ nhận, thêm bảy ví dụ với snapshot/tệp con/băm thật, bao phủ
  đủ tám năng lực trong `chay_thu_demo`; không sửa Python/JS runtime.
- Bộ đáp án riêng 38 ca DEMO: tám nhóm, 03/04, CP/TNHH, nhựa/điện chờ,
  VAY-A/B, phiên bản/hiệu lực, nhóm 07, mâu thuẫn, thời điểm và từ chối.
  Đo riêng 12/12 trả lời, 12/12 trích dẫn, 6/6 từ chối, 20/20 phân loại;
  không trung bình, không accuracy model thật, chưa duyệt bộ nghiệp vụ.
- Harness CoreGia ngăn SDK/cấu hình/tệp thật đạt 55/55 hồi quy; kiểm năm tác
  vụ và bài đo `dot_kiem` gửi lại không nhân số đếm. 31 lượt Local giả qua
  consumer Hỏi AI trong bộ chấm, 0 Cloud/mạng ngoài/provider thật.
- Bổ sung kiểm adapter hợp đồng ba tầng/cache/quyền, lọc nguồn trước AI,
  M9/07 Local, hủy/mất lease/mất ACK/ChuaRo; hai ca MayChuGia bootstrap
  stdin HTTP loopback. Không đưa cache/RLS/runner vào engine.
- Node/KttCore giả 30/30; công cụ `.cmd/.sh` ASCII kiểm venv sạch offline,
  import gói riêng và không bytecode; Windows đã chạy, Linux chưa kiểm.
- CLI chuẩn **0/12, mã 1**: 5 `CHUA_CAU_HINH`, 7 `TC_CHUA_CO_CUA_CORE`.
  Chưa đạt cổng chung; harness không thay CLI. Không kích hoạt nhóm; bộ mẫu
  và ngưỡng thật chờ duyệt TC-Q15. Biên bản ở `docs/TC-10-KIEM-CHUNG.md`.

# Thay đổi

## 0.2.0 — 15/11/2026 — TC-S22

- Chuyển ngăn/cấu hình sang SDK 2.2.0, bỏ ngăn RAM/cổng cấu hình tạm khỏi
  runtime; ba tệp cũ chuyển LUU-TRU/TC-S22, không xóa. Manifest khai ngăn,
  schema cấu hình và migration thực; ghim wheel SHA đúng SHA256SUMS.txt.
- Bảng dot_kiem đi qua viec.ngan, pháp nhân do Core gắn; không khóa/lọc chứa
  pháp nhân, không xóa hoặc tự đặt hạn giữ khi TC-Q06 chưa chốt. Lô/CAS dùng
  KetQuaLenh thật; chi_so/bao_cao JSON có kiểm trong text vì SDK chưa có json/tep.
- Cấu hình dùng bản chụp viec.cau_hinh; thiếu trường bắt buộc giữ CHUA_CAU_HINH.
  Snapshot nội bộ row_version=null khi SDK chưa công khai phiên bản CAS, ghim
  giá trị bằng băm; không thay hợp đồng loại chung. Không cần đệm/callback riêng.
- Bốn khuôn AI gắn vai trò AI-12; giữ kiểm trích xuất/citation/offset và hậu kiểm
  nguồn độc lập. Fixture tích hợp dùng Hỏi AI 0.12.0 đã có trên origin/main.
- Giữ ca hồi quy, đổi môi trường sang ngăn CoreGia thật, dat_cau_hinh,
  gay_xung_dot_ngan, xem_ngan; bỏ đúng hai ca so băm cổng tạm theo yêu cầu.
- SQL chỉ CREATE TABLE trong eng_e_tra_cuu, đủ cột hệ thống, kiểm kê băm toàn
  gói; LF toàn gói để giữ bytes qua Windows/Linux. Không thêm dependency runtime.
- Đã kiểm bằng Core giả (CoreGia). CLI chuẩn vẫn 0/5 CHUA_CAU_HINH/mã 1:
  wheel chưa nạp cấu hình DEMO/tệp con/quyền nguồn. Không thêm cổng thay thế.
  Giới hạn UI/cursor/phiên bản cấu hình và số kiểm thật ghi trong VIEC.md.


## 0.1.0 — 15/11/2026 — TC-9

- Hai màn module cấu hình/trạng thái qua KttCore của chính engine; CAS cấu
  hình, ngưỡng chưa đo/đã đo chỉ đọc, không kích hoạt giả. UI dùng textContent,
  sự kiện DOM, không mạng ngoài; lỗi Việt không phản chiếu dữ liệu SDK.
- Trạng thái chỉ đọc bài đo theo pháp nhân, cursor cùng phạm vi, trần 500;
  quyền xem riêng đề nghị Core kiểm, không cấp Admin toàn engine cho user.
  Thu quyền xóa dữ liệu đang hiện, mỗi phần đọc/báo lỗi riêng.
- Seam Python bài đo DEMO qua Ngăn: lấy hoặc tạo chống trùng, số đếm tuyệt
  đối, cập nhật CAS ≤100 mục/lô, rollback cả lô. Chỉ metadata/băm, tử số/mẫu
  số và tham chiếu báo cáo Core; không nhật ký hỏi đáp/nội dung nguồn.
- Đúng 4 tệp mã TC-9; không thêm trường engine.json, dependency hoặc API quản
  trị giả. Đã kiểm bằng Core giả (CoreGia)/KttCore giả, chưa kiểm trình duyệt
  thật. Cổng CLI SDK chuẩn vẫn 0/5 CHUA_CAU_HINH; xem VIEC và Cần Core.

## 0.1.0 — 15/11/2026 — TC-8

- Xuất kết quả hậu kiểm thành JSON tại Core và các trường tĩnh; kiểm nguồn,
  băm, trạng thái, số đếm, quyền, nhãn và xác nhận tải; không lưu tệp cục bộ.
- Đã kiểm bằng Core giả (CoreGia); CLI SDK chuẩn vẫn thiếu cấu hình/ngăn (§2.5).

## 0.1.0 — 15/11/2026 — TC-7 sửa sau kiểm độc lập KHÔNG ĐẠT

- Sửa hai tệp runtime `kiem_chung.py`, `tra_loi.py`: giá trị phải gắn với
  thực thể và nhãn trường gần nhất đứng trước trong cùng dòng/mệnh đề/ô
  bảng. Xét nhãn cạnh tranh dù không phải trường được hỏi; không lấy ngày
  ký làm hạn trả, không lấy tiền của khoản vay khác. Mơ hồ thì không căn cứ.
- Tầng 2/3 kiểm cả trạng thái duyệt/mốc duyệt/độ tin cậy/ngưỡng. `tu_choi`
  bị loại cả khỏi mâu thuẫn; chờ duyệt/dưới ngưỡng/thiếu ngưỡng chỉ Vàng
  khi căn cứ đúng, có `ly_do` và cảnh báo Việt. Tầng 1 vẫn chặn khi chưa đủ.
- Chặn số mất %, ‰, quy mô, tiền tệ hoặc đơn vị đo; kiểm hậu tố toàn văn ở
  tầng 2/3 và từ chối quote số/tiền bị cắt ngay cuối giá trị. Đơn vị tường
  minh viết sát số/cách một dấu trắng vẫn được nhận nếu khớp nguyên nguồn.
- Thêm bộ test tham số hóa kiểm độc lập, gồm hai thực thể trong ô, đảo vị
  trí, ba ngày, trạng thái/ngưỡng và ca đúng giữ Xanh/Vàng: 258 ca mới,
  tổng 1210 passed, 0 skipped; harness 36/36, độc lập mã 0. Kết quả lệnh
  kiểm thật ở `docs/VIEC.md`; đã kiểm bằng Core giả (CoreGia), 0 Cloud/model
  thật. CLI chuẩn 0/5 CHUA_CAU_HINH/mã 1 (C-TC-01); không thêm dependency
  hoặc sửa Core/SDK.

## 0.1.0 — 15/11/2026 — TC-7 (chưa phát hành)

- Thực thi `soan_tra_loi@1` hai đường Python/Local, đúng bốn tệp runtime
  tra_loi.py/kiem_chung.py/bang_chung.py/chay.py. Kiểm lại snapshot/quyền,
  tác vụ, prompt/phiên bản/khuôn/map/ngân sách và băm toàn yêu cầu AI.
- Quan hệ từng trường/thực thể/đơn vị/hiệu lực do cửa Core cấp độc lập;
  quote/offset map về đúng nguồn/phiên bản/trang/hộp/Điều. Tiền int/Decimal
  kèm tiền tệ, không khớp một phần, đổi tỷ lệ/đơn vị/tính số mới; giữ mã 0 đầu.
  Sai căn cứ thì bỏ lời đề xuất, câu trả lời không số/nhãn null.
- TC-Q14 đã duyệt: Python tầng 1 đủ duyệt/hiệu lực/ngưỡng đo/đúng trường mới
  Xanh; mọi câu LLM và văn bản mới chờ duyệt tối đa Vàng. Tầng 1 không đọc
  ngược tệp; thiếu điều kiện trả lý do, Core chọn bước tiếp.
- Lớp bọc chuẩn bị AI tầng 1 chỉ mở khi Core cấp đủ profile đã kiểm, ghim
  profile/quote vào snapshot; kết quả vẫn Vàng. Mẫu trả lời xác định, chưa
  nhận diễn giải văn xuôi tự do như ngữ nghĩa đã chứng minh.
- Giữ cả hai nguồn/giá trị mâu thuẫn hiện hành, cờ cần duyệt và đề nghị K5;
  xuất tập nguồn/phiên bản/mốc duyệt/công bố/thực thể/phạm vi/cờ thời điểm.
  Không tạo cache/K5 hoặc dữ liệu đã duyệt; không đĩa bền/tệp tạm.
- Đã kiểm bằng Core giả (CoreGia), NganBoNho, Local giả theo protocol;
  0 Cloud/model thật. 952 passed (138 TC-7), 0 skipped; harness 36/36,
  độc lập mã 0. CLI chuẩn vẫn 0/5 CHUA_CAU_HINH/mã 1.
  Test consumer Hỏi AI hiện có với Local giả xác nhận nhánh khuôn bị từ
  chối và TC-7 không làm xanh; chờ lead Hỏi AI/Core rà cách kiểm metadata.
  Thời gian/chi tiết kiểm tại docs/VIEC.md; chưa kiểm Core/RLS/AI thật/Linux.

## 0.1.0 — 15/11/2026 — Gộp TC-6 với TC-5 (chưa phát hành)

- Giải sáu tệp xung đột khi gộp origin/main; giữ cả ba hậu kiểm Local của
  TC-5/TC-6 và chỉ để soạn/xuất ở CHUA_LAM. Giữ riêng cách xử lý lỗi từng lát.
- Harness chạy đủ 28 DEMO: 13 ca nền + 11 phân loại/hàng chờ + 4 câu hỏi/xếp hạng.
  Giữ nguyên test TC-5/TC-6 và toàn bộ hai biên bản bàn giao; cập nhật SHA-256 LF.
- Đã kiểm bằng Core giả (CoreGia): 814 passed, 0 skipped; harness 28/28, độc lập
  mã 0. CLI SDK vẫn 0/5 CHUA_CAU_HINH/mã 1 (C-TC-01), chưa đạt cổng chung.
  Không phát sinh phụ thuộc Core/SDK mới; chưa nối Core/RLS/model thật.

## 0.1.0 — 15/11/2026 — TC-6 (chưa phát hành)

- Thực thi hai hậu kiểm Local `phan_tich_cau_hoi@1`, `xep_hang_lai@1`, đúng
  3 tệp mã cau_hoi.py/xep_hang.py/chay.py. Đọc lại snapshot/nguồn/quyền,
  tái dựng prompt/khuôn/map/ngân sách và băm toàn yêu cầu AI; tự kiểm quote.
- Tập thực thể/ý định bám căn cứ câu hỏi và danh mục Core cấp ngoài payload;
  giữ mã 0 đầu. Mơ hồ cần làm rõ, không chọn bừa khoản vay/hợp đồng. Cờ
  thời điểm từ câu hỏi/chính sách Core; “tháng này” theo mốc Core có múi giờ.
- Hàm đúng tên/phiên bản/schema/ý định/binding tham số/phạm vi Core; từ chối
  SQL/code/URL/khóa thừa. Module chưa chạy ghi chờ, không dữ liệu tầng 1 giả;
  Core chọn tầng tiếp, engine không thực thi hàm hoặc truy vấn.
- Xếp hạng đủ hoán vị mã, điểm hữu hạn đúng thang, tie giữ thứ tự Core.
  Giữ nguyên mọi ứng viên/nguồn/phiên bản/nội dung, không top-k ngầm.
  Chặn nhánh chuẩn bị AI khi 0 ứng viên; Core rẽ nhánh không AI.
- Snapshot kết quả và nguyên tập phụ thuộc/thực thể gửi Core, kiểm ACK/hủy;
  không cache/chỉ mục/nhật ký/cấu hình bền/tệp tạm. Mẫu Ngan/schema giữ nguyên.
- Đã kiểm bằng Core giả (CoreGia), Local giả theo protocol, 0 model/provider
  thật/Cloud. Seam phân giải chỉ là quy ước tạm C-TC-03, không chứng nhận RLS.
  Harness 17/17; CLI chuẩn vẫn 0/5 CHUA_CAU_HINH/mã 1. Số kiểm thực và thời
  gian ở docs/VIEC.md; chưa kiểm Core thật/AI thật/Linux.

## 0.1.0 — 15/11/2026 — TC-5 (chưa phát hành)

- Thực thi `tra_cuu.phan_loai_tai_lieu@1`: nguồn Local, request/prompt/version/
  chuyển tiếp/băm/snapshot/quyền đúng; tự dựng lại map/khuôn/ngữ cảnh và kiểm
  nguyên văn/offset nguồn. Cloud/sai nguồn/sai khuôn có lỗi riêng an toàn.
- Áp quy tắc tám nhóm và bộ dấu hiệu/bên ký/loại hình/quan hệ đối tượng Core
  ghim; không có danh mục/chính sách thật mặc định. Thuê máy 03, công trình/
  thiết bị lắp/vật tư cấp/sửa chữa có thông tin 04, quy chế lao động 07;
  thiếu công trình/bên ký/ngưỡng đo, sai CP/TNHH, nhánh ngừng/chưa bật đều chờ.
  Gốc 08 cho phép loại/đối tượng null, không tạo loại/thư mục.
- Điểm model giữ nguyên và không gắn xác suất. Mọi kết quả cần Core duyệt;
  phụ lục đổi bản chất chỉ đề nghị chuyển cả bộ có căn cứ và trạng thái chờ.
  Không ghi ngăn/cây kho/danh mục/K5 hoặc đĩa bền; snapshot tải Core.
- Thêm 126 ca TC-5 và 11 ca harness. Đã kiểm bằng Core giả (CoreGia),
  NganBoNho; 0 Cloud/AI thật. Kiểm nối AI-2 0.5.0 với Local giả ghi đúng
  giới hạn kiểm metadata như giá trị nguyên văn, kết quả chuyển hàng chờ.
  Harness 24/24; CLI chuẩn vẫn 0/5 CHUA_CAU_HINH/mã 1. Chi tiết và các cửa
  Core/lead còn thiếu tại docs/VIEC.md; chưa kiểm Core/RLS/Linux/model thật.

## 0.1.0 — 15/11/2026 — TC-4 (chưa phát hành)

- Thực thi `tra_cuu.chuan_bi_ai@1` cho bốn tác vụ Local; kiểm lại snapshot,
  nguồn/quyền/cấu hình/tóm tắt. Prompt module bắt buộc, không dùng mặc định;
  model ưu tiên chỉ chuyển cho Hỏi AI. TC không gọi engine/model.
- Ngữ cảnh nguyên Unicode với mã đoạn/nguồn/ứng viên/hàm và map offset về
  nguồn/snapshot. Bốn khuôn đóng kết quả; xếp hạng đủ mã đúng một lần, hàm
  và tham số theo allowlist, giữ ref nội bộ. Không model cấp quyền/duyệt/Xanh.
- Ghim snapshot `cho_ai` tại Core với prompt/phiên bản/khuôn/ngữ cảnh/map/băm.
  `chuyen_tiep.tra_cuu` chỉ ref/băm/metadata, không toàn văn/danh mục/câu hỏi.
- Kiểm trần ký tự/bytes UTF-8/số lượng; vượt từ chối, không cắt/batch/Cloud.
  Token/context thực ghi chưa đo. Tầng 1 Python/thiếu bằng chứng đi nhánh
  Core bỏ AI, không tạo yêu cầu/phản hồi giả.
- Đã kiểm bằng Core giả (CoreGia), NganBoNho và consumer AI-2 có Local giả
  do tests điều phối, kể cả CHUA_RO; 0 Cloud/mạng. Harness thêm bốn tác vụ.
  CLI chuẩn vẫn 0/5 CHUA_CAU_HINH/mã 1; SDK còn lỗi tham số chung trước handler.
  Chi tiết kiểm thực và Cần Core trong docs/VIEC.md.

## 0.1.0 — 15/11/2026 — TC-3 (chưa phát hành)

- Thực thi `tra_cuu.cat_doan@1`: snapshot ghim qua Core, `cat_doan/da_nhan`
  → `da_cat_doan`; kiểm lại quyền/băm bytes/nguồn/cấu hình/metadata. Cấu hình
  lấy bản Ngan đã ghim, không đọc lại giá trị mới giữa chuỗi.
- Cắt Điều/Khoản rồi câu/khối/trang, ghép tới mục tiêu, giữ đủ đuôi và Unicode
  NFC/NFD. Mã đoạn ổn định theo nguồn/phiên bản/offset/bản thuật toán. Từ chối
  đơn vị không chia an toàn >8000, quá số đoạn/ngân sách; không cắt ngầm.
- Bảng giữ tiêu đề/ô gộp/ô rỗng và map từng ô; chỉ suy map khi chiếu TAB +
  LF/CRLF khớp chính xác, còn lại cần offset tường minh. Tiêu đề lặp đánh dấu
  ngữ cảnh, đoạn tổng hợp không giả một lát liên tục. Giữ hộp thực cấp khối/ô,
  DOCX không trang để null, không confidence/hộp suy đoán hoặc chỉ mục/vector.
- Đóng ba nợ TC-2: regex kênh ngoài chỉ ở định danh/tham chiếu; các object
  metadata/ứng viên/bằng chứng/mục danh mục từ chối khóa thừa; đọc luồng ngắn
  tiếp tới EOF/trần. Thêm .gitattributes cố định LF cho DEMO có băm bytes.
- Đã kiểm bằng Core giả (CoreGia), harness 9/9; AI/Cloud=0, không ghi bền/tệp
  tạm. CLI chuẩn vẫn 0/5 do CHUA_CAU_HINH/mã 1; C-TC-01/02/03/05 còn chờ.
  Kết quả kiểm thực ở docs/VIEC.md; không chứng nhận RLS/Core thật hoặc Linux.

## 0.1.0 — 15/11/2026 — TC-2 (chưa phát hành)

- Thay stub nội bộ bằng tám năng lực/bốn loại đã duyệt; nhận yêu cầu đã làm,
  bảy handler chờ TC-3…8 trả CHUA_LAM, không kết quả giả.
- JSON chính băm bytes chính xác/≤1 MiB trước parse; đọc tệp con qua mo_tep,
  kiểm metadata/băm/phiên bản/nguyên phong bì OCR, 20 MiB/tệp và 64 MiB tổng.
  JSON nghiêm, trần văn bản/trang/danh mục/hàm/câu hỏi/ứng viên, lỗi Việt an toàn.
- Cấu hình + row_version từ một lần đọc ngăn; snapshot đầy đủ tải Core,
  hồ sơ ≤64 KiB chỉ ref/băm/tóm tắt. Không ghi cấu hình/sổ/cache/tệp tạm trên máy.
- Cửa nguồn/quyền độc lập với JSON; thiếu cửa/khác phạm vi từ chối rõ, không
  suy quyền/module từ prompt. Adapter tin cậy chỉ trong tests; tầng 1 không
  mở lại gốc/OCR. Cần Core C-TC-01/02/03/05, chưa chứng nhận quyền thật.
- Năm chay_thu_demo với bytes/băm thật; harness nạp NganBoNho và tệp con,
  đã kiểm bằng Core giả (CoreGia), mạng ngoài/Cloud=0. CLI SDK gốc vẫn lỗi
  CHUA_CAU_HINH/mã 1, cổng chuẩn chưa đạt; không sửa SDK hoặc tạo config DEMO
  ở runtime. Kết quả pytest/độc lập/harness thật tại docs/VIEC.md.

## 0.1.0 — 15/11/2026 — TC-1 (contract, chưa phát hành)

- TC-Q13 đã duyệt chiều 15/11: thêm schema `ho_so_tra_cuu` nguồn chung và bản
  chép gói; chép nguyên ba schema văn bản/yêu cầu AI/trả lời AI, kiểm băm LF.
- TC-1-CONTRACT chốt required/enum/trần, snapshot năm tác vụ, state/summary,
  băm/nguồn/offset, ngữ cảnh tin cậy và tám năng lực để TC-2 triển khai.
- Giữ manifest/chay.py khung TC-0 và 0 demo theo lệnh giao mới nhất; TC-2 thay
  đồng thời manifest/stub trước phát hành. Không thêm handler thành công giả.
- Test contract có adapter tệp con/quyền chỉ trong tests; khung và lỗi hiện có
  đã kiểm bằng Core giả (CoreGia), không chứng nhận handler nghiệp vụ/RLS thật.
  Không thêm dependency, không Cloud/AI/Core thật, không lưu bền trên máy.
- Cần Core C-TC-02/03/05; CLI 0 demo trả mã 1 vẫn ghi C-TC-01. Kết quả thật tại
  docs/VIEC.md, không diễn giải 0 demo là nghiệp vụ đạt.

## 0.1.0 — 15/11/2026 — TC-0

- Tạo khung SDK 2.0 với năng lực nội bộ `tra_cuu.kiem_khung@1`, luôn lỗi CHUA_LAM;
  chay_thu_demo=[] (0 demo, chưa kiểm nghiệp vụ). Chưa có quy trình người dùng
  phụ thuộc stub; phải thay năng lực đích trước phát hành. Theo lệnh TC-0 ghi mốc
  TC-1; phiếu TC-1 hiện dời sửa handler sang TC-2, chờ lead thống nhất mốc.
- Chép nguyên hai mẫu NGAN-0, kiểm băm sau CRLF→LF; giữ ngăn SDK khi có,
  dùng một ngăn RAM khi thiếu và cảnh báo stderr một lần.
- Schema cấu hình chỉ từ khóa mẫu hỗ trợ, cấm trường thừa; khóa cấu hình {},
  không tạo mặc định khi chưa có bản ghi; ngưỡng mặc định chưa đo.
- Bản khai SDK 2.1 riêng cho cau_hinh/dot_kiem và hai màn dự kiến TC-9;
  manifest vẫn 2.0, chưa khai ho_so_tra_cuu trước TC-Q13.
- Test DEMO: stub/cổng cấu hình đã kiểm bằng Core giả (CoreGia);
  CAS/unique/rollback/pháp nhân/cursor trực tiếp bằng NganBoNho;
  bộ quét import/kênh cấm/bytecode/liên kết trả 0/1. Không mạng/Cloud/lưu bền.
- Chưa kiểm nghiệp vụ, Core thật, UI hoặc Linux. Kết quả lệnh thực ở docs/VIEC.md
  của engine (ngoài gói).
- Cổng CLI chuẩn chưa đạt: SDK 2.0.0 trả mã 1 khi danh sách demo rỗng dù phiếu
  hợp lệ. Giữ nguyên 0 demo theo TC-0, ghi C-TC-01; không sửa SDK hoặc báo đạt giả.
