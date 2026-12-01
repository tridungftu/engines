# Bằng chứng PDF TT78 HD-P78

Ngày 01/12/2026. Đã kiểm bằng Core giả (CoreGia), chưa kiểm Core thật. Chỉ dữ liệu DEMO tự dựng; không đọc hóa đơn thật, chưa kiểm chữ ký số.

| Mẫu | PDF | PNG trang 1 |
|---|---|---|
| Có mã CQT, VND, chữ ký và khối mở rộng giả | `tt78-co-ma-DEMO.pdf` | `tt78-co-ma-DEMO-trang-1.png` |
| USD có tỷ giá | `tt78-ngoai-te-DEMO.pdf` | `tt78-ngoai-te-DEMO-trang-1.png` |

Sinh qua năng lực `hoa_don.dung_pdf@1` và kho tệp CoreGia, không dựng bằng một công cụ thay engine. Script tái lập: `.venv/Scripts/python -B e_hoa_don/tests/xuat_bang_chung_hd_p78.py`. XML ở `tests/demo/hd-p78/` và hai bản sao byte trong gói.

Không có Poppler trên PATH; PNG được render bằng PDFium 5.13.0, scale 1.5 (893 × 1263 px). Đã xem trực tiếp cả hai ảnh và trích chữ PDFium: tên/địa chỉ hai bên, tiền bằng chữ, mã CQT, cảnh báo chưa kiểm chữ ký và chân trang SHA-256 đều đủ; bảng không tràn hoặc chồng chữ, tiếng Việt có dấu đúng. Mỗi PDF một trang. Giữ số 0 đầu và tất cả chữ số thập phân khi trình bày theo định dạng Việt Nam, không sửa số tiền nguồn.

`bang-chung.json` ghi số trang/cách render. `kiem_ke.json` có SHA-256 bytes thực của PDF/PNG, mẫu, tài liệu nguồn và gói, được sinh sau cùng; không tự băm chính nó. Không lấy PNG/trích chữ làm bằng chứng hợp lệ thuế, chữ ký hoặc XSD.
