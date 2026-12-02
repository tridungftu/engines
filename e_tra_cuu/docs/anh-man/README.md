# Ảnh màn quản trị MAN — 02/12/2026

Ảnh chụp Chromium headless từ **mã màn thật** qua điểm vào `hienThi`, với
KttCore giả theo API 2.7. Chỉ dữ liệu DEMO, CSP chặn kết nối mạng; không phải
ảnh trong khung Core thật. Đã xem đủ bốn ảnh, kiểm không lỗi trang/tràn ngang.

| Ảnh | Thẻ | Chiều rộng |
|---|---|---:|
| [Cấu hình rộng](cau-hinh-rong.png) | Cơ bản/Nâng cao | 1100 px |
| [Cấu hình hẹp](cau-hinh-hep.png) | Cơ bản/Nâng cao | 390 px |
| [Trạng thái rộng](trang-thai-rong.png) | Bốn chỉ số DEMO | 1100 px |
| [Trạng thái hẹp](trang-thai-hep.png) | Bốn chỉ số DEMO | 390 px |

Dựng lại từ gốc worktree với Playwright/Chromium đã cài offline:

```powershell
.venv/Scripts/python -B e_tra_cuu/tests/ui/chup_man.py
```

Harness là `tests/ui/xem_man.html`, nằm ngoài gói runtime. Dùng API cấu hình
`{cau_hinh, phien_ban_cau_hinh}`, tìm ngăn tối đa 100 dòng và đọc chi tiết
bằng ID; không ghi ngăn. Ô UUID pháp nhân là mã DEMO. SDK màn engine chưa
cấp danh sách tên pháp nhân; nhu cầu danh sách chọn đã ghi trong VIEC.md.

Đã kiểm bằng Core giả (CoreGia) cho thao tác Python, KttCore giả cho UI.
Chưa kiểm Core thật, RLS, lưu bền, model thật hoặc Linux.
