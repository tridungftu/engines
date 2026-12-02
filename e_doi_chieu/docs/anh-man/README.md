# Ảnh DEMO màn quản trị Đối chiếu bản ký — MAN

Ngày 02/12/2026. Đã kiểm bằng Core giả (CoreGia), DOM/KttCore giả trong
Chrome headless; chưa nạp trong Core thật. Trang dùng chính điểm vào và
CSS của gói, CSP chặn mạng ngoài và script/style nhúng. Chỉ dữ liệu DEMO.

| Ảnh | Kích thước | Trạng thái |
|---|---|---|
| `cau-hinh-rong.png` | 1200 × 1050 | Cấu hình, hai cột |
| `cau-hinh-hep.png` | 390 × 1600 | Cấu hình, một cột |
| `loi-ocr-rong.png` | 1200 × 850 | Danh mục theo pháp nhân, chỉ đọc |
| `loi-ocr-hep.png` | 390 × 1250 | Danh mục trên màn hẹp |
| `cau-hinh-cas.png` | 1200 × 1075 | Xung đột cấu hình, khóa lưu tới khi tải lại |
| `cau-hinh-nang-cao.png` | 1200 × 2350 | Bộ kiểm và các trần Nâng cao |

Đã kiểm tự động cả sáu ảnh không tràn ngang, không lỗi JavaScript/CSP;
đã xem lại ảnh rộng và hẹp. Kiểm dọn màn thực trong trình duyệt: DOM rỗng
sau hủy signal và gọi hàm dọn.

Tái dựng/chụp (từ gốc worktree):

```powershell
node e_doi_chieu/tests/ui/chup_anh_man.mjs
```

Công cụ chỉ phục vụ allowlist bốn tài nguyên quản trị của gói và ba tệp
DEMO qua loopback, tự đóng Chrome/server. Có thể đặt `UI_CHROME` nếu
chương trình Chrome nằm ở vị trí khác. Không truy cập hồ sơ hoặc dịch vụ thật.
Không mở trực tiếp `index.html` qua file URL; import tài nguyên dùng server
loopback của công cụ chụp.
