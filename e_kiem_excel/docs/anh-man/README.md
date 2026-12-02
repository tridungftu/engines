# Ảnh DEMO MAN — 02/12/2026

Đây là **trình soạn Cài đặt bước D2 đang chờ Core**, không phải màn quản trị
đã được Core nạp. Đã kiểm bằng Core giả (CoreGia); chưa nối Core thật.

Sinh bằng `node e_kiem_excel/tests/ui/chup_man.mjs`, Edge headless cục bộ,
không dependency Node ngoài. Header ghi DEMO, ngày và trạng thái chờ Core.
Harness cấp callback D2 dự kiến; không mô phỏng thành cửa quản trị SDK 2.7.

| Chế độ | Rộng 1180 px | Hẹp 390 px |
|---|---|---|
| Ô đích và bộ nhóm | `toan-ven-desktop.png` | `toan-ven-mobile.png` |
| Khuôn cột | `khuon-cot-desktop.png` | `khuon-cot-mobile.png` |

`ket-qua.json` ghi kích thước thật: không tràn ngang ở cả bốn ảnh,
không lỗi cấu trúc, nút Kiểm tra cài đặt hoạt động trong DOM trình duyệt.
Ảnh TS-EX cũ được giữ nguyên trong `../anh-TS-EX/`.
