# Ảnh DEMO màn MAN e_mask — 02/12/2026

Đã kiểm bằng Core giả (CoreGia) và KttCore giả trên Chromium headless qua loopback; chưa nạp Core thật. Chỉ dữ liệu DEMO. Điểm vào dùng chính `ui/index.js` trong gói.

- `cau-hinh-rong.png` / `cho-duyet-rong.png`: viewport 1440 × 1100.
- `cau-hinh-hep.png` / `cho-duyet-hep.png`: viewport 390 × 844, chụp cả trang.
- Đã thử lưu 700 giây bằng CAS rồi tải lại; hai thẻ, không tràn ngang trang, không nút xem/duyệt khi thiếu C-P4-06, không lỗi JavaScript. Kiểm trực quan đủ 4 ảnh: chữ/nút không bị cắt, bố cục hẹp xếp một cột, bảng metadata nằm trong khung cuộn.

Tái tạo: `.venv/Scripts/python e_mask/tests/chup_man_demo.py` (cần Playwright/Chromium có sẵn). Fixture `tests/ui/xem_thu.html` nằm ngoài gói chạy; không giả lập duyệt thành công. Ảnh không chứng minh quyền/transport của Core thật.
