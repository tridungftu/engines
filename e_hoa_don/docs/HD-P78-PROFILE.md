# Profile TT78 HD-P78

Ngày 01/12/2026. Mã `TCT_TT78_HDON_V1`, engine 1.2.0, SDK 2.2.0. Chỉ đọc dữ liệu XML; chưa kiểm chữ ký số, chưa chạy với hóa đơn thật. Đã kiểm bằng Core giả (CoreGia).

## Căn cứ và giới hạn

Nguồn công bố được đối chiếu: QĐ 1450/QĐ-TCT (2021), sửa đổi QĐ 1510/QĐ-TCT (2022), QĐ 1271/QĐ-CT (30/05/2025), thay thế bởi QĐ 1306/QĐ-CT (13/06/2025), sau đó QĐ 1233/QĐ-CT (27/08/2026). Điều 2 QĐ 1233 quy định hiệu lực từ ngày ký và giai đoạn tiếp nhận song song 2.1.0/2.1.1 đến hết 31/12/2026. Tên TT78 của lát là nhãn họ cấu trúc phục vụ đọc hóa đơn lịch sử, không phải kết luận pháp lý về hiệu lực Thông tư 78/NĐ 123.

Tài liệu gốc được tải và SHA-256 được ghi trong NGUON.md. `profile_document_sha256` của profile mới trỏ tới bytes DOCX công bố QĐ 1233 lưu ngoài gói. Hash này là binding tài liệu tham chiếu, không chứng minh XML đầu vào đã được xác nhận hợp lệ. Chưa lấy được XSD công bố qua hai cổng thuế trong phiên; không có bằng chứng XSD validation, không thay bằng XSD tự dựng. Các mẫu chỉ được đối chiếu đường dẫn, dữ kiện và kiểu số bằng oracle literal độc lập.

## Nhận dạng và cấu trúc

Chỉ gốc `HDon` không namespace nghiệp vụ và đường dẫn trực tiếp `HDon/DLHDon/TTChung/PBan`. Các version nhận: 2.0.0, 2.0.1, 2.1.0, 2.1.1. Có THDon mà thiếu PBan thì nhận và cảnh báo. PBan DEMO đi nguyên đường cũ, kể cả các biến thể DEMO kiểm biên. Version khác trả mã ngoài profile. Không bỏ namespace, không tìm field trong cây con tùy ý.

`DLHDon`, `TTChung`, `NDHDon` cần đúng một bản; `DSHHDVu` không được lặp. Scalar trùng/mixed content giữ occurrence, không chọn đầu/cuối. Cha NBan/NMua trùng được cảnh báo, các giá trị chiếu ra/PDF của cha đó để trống. Các khối chính mơ hồ bị từ chối bằng mã ngoài profile hiện hành. Khối TToan lặp giữ bằng chứng, ba trường tiền chiếu ra null.

## Ánh xạ vào DTO và JSON v1 hiện có

| Nguồn trực tiếp | Chỗ giữ dữ liệu |
|---|---|
| `TTChung/PBan,KHMSHDon,KHHDon,SHDon,NLap,DVTTe,THDon,TGia,HTTToan,MSTTCGP` | `header_fields` với cùng tên trường |
| `NDHDon/NBan` và `NMua` gồm `MST,Ten,DChi` | `header_fields`, tên `NBan/…`, `NMua/…` |
| `HDon/MCCQT,DLQRCode` | `header_fields` |
| `NDHDon/DSHHDVu/HHDVu` gồm `STT,TChat,MHHDVu,THHDVu,DVTinh,SLuong,DGia,ThTien,TSuat,TLCKhau,STCKhau` | `lines[].fields`; số nguồn chính trong quantity/unit_price/source_amount |
| `NDHDon/TToan/TgTCThue,TgTThue,TgTTTBSo,TGTKCThue,TgTTTBChu,TTCKTMai,TgPhi,TgTGTKhac` | `money.fields` và ba DecimalFact tổng nguồn |
| `TToan/THTTLTSuat/LTSuat/TSuat,ThTien,TThue` | `money.tax_components` giữ thứ tự nguồn; mã thuế suất không bị tính lại |
| `TTChung/TTHDLQuan/TCHDon,LHDCLQuan,KHMSHDCLQuan,KHHDCLQuan,SHDCLQuan,NLHDCLQuan,MSTCLQuan,LDDCTThe,GChu,SBKCLQuan,NBKCLQuan` | `relations.items[].fields`, loại thay thế/điều chỉnh và ngày ISO |

Các trường ngoài tập trên được bỏ qua có số đếm. Không cấp semantic digest M2/XML_CONTENT_V1 hoặc định danh DEMO cho profile TT78. Context ở API hiện có không làm authority của profile TT78.

## Số nguồn và đối chiếu

Không trim chuỗi scalar; không float, round hoặc mặc định số không/currency. `exact_text` giữ toàn bộ chuỗi nguồn hợp ngữ pháp `-?[0-9]+(\.[0-9]+)?`, kể cả số 0 đầu và âm zero. `exact_value` là Decimal; serialization dùng format f, nên có thể khác chính tả của exact_text nhưng phải bằng cùng giá trị Decimal. Chuỗi sai giữ occurrence và cảnh báo; không đoán locale/dấu phân cách.

Rà căn cứ số ngày 01/12/2026: phụ lục DOCX QĐ 1233 đã ghim, Phần I, mục “Quy định về biểu diễn dữ liệu” → “Định dạng dữ liệu”, mô tả tối đa 21 chữ số, tối đa 6 chữ số thập phân và tổng tiền VND không ghi phần thập phân. Đoạn này không xác nhận cách viết số 0 thừa ở đầu tiền/số lượng; chưa có XSD công bố để kết luận lexical space. Vì vậy mẫu có mã với số 0 đầu và tổng VND sáu chữ số thập phân là ca biên của bộ đọc, không phải bằng chứng hóa đơn phát hành hợp chuẩn. Engine vẫn giữ số nguồn, không tự làm tròn VND theo tài liệu; tuân theo phạm vi đọc nguồn và DL-Q24.

Giữ miền phép chiếu SDK 18/6 trên giá trị chuẩn. Ngoài miền thì trường tiền SDK null, báo `HOADON_MONEY_OVER_DOMAIN`; chi tiết/XLSX giữ exact_text, không làm tròn. **Trả ba pattern `so` của schema ZIP v1 về nguyên bản** `^-?(0|[1-9][0-9]{0,17})(\.[0-9]{1,6})?$`; không thêm key/trường/năng lực hoặc version schema. Lần nới pattern trước chỉ phục vụ giữ chuỗi mẫu DEMO có số 0 đầu ở `truong_hoa_don`, không có căn cứ công bố đã kiểm chứng. Theo phương án dự phòng mục 3 của lệnh sửa HD-P78, tiền trong `truong`/`truong_hoa_don` dùng `format(exact_value, "f")` như contract cũ: chỉ bỏ số 0 thừa ở phần nguyên, giữ dấu âm/scale. Đây là ngoại lệ đối với yêu cầu giữ nguyên `truong` ở mục 1; JSON chi tiết (occurrence/`exact_text`)/XML/XLSX vẫn giữ nguyên chuỗi nguồn. Parser vẫn nhận XML có số 0 đầu, thêm `TT78_NUMBER_NONCANONICAL` mức WARNING tại từng trường, không từ chối hoặc sửa XML; không làm hỏng đầu vào chỉ vì pattern báo cáo chặt hơn. XLSX kiểm lại exact_value/exact_text bằng Decimal cho TT78, vẫn dùng so chuỗi của DEMO cũ và đối chiếu ba trường đã chiếu. Số mâu thuẫn bị từ chối khi đọc báo cáo giả mạo.

Chỉ đối chiếu khi đủ số: tổng cơ sở theo thuế suất, tổng thuế theo thuế suất, net + tax với total khi không có trường phí/giảm trừ đang đọc. Sai tổng → `MONEY_TOTAL_CONFLICT`, severity WARNING, giữ mọi số nguồn; không cập nhật lại XML hoặc tổng. Không suy tiền thuế từ thuế suất, không suy dòng hàng từ tổng, không cộng hóa đơn khác currency.

## Bỏ qua và an toàn

Đếm phần tử của từng subtree bị bỏ qua, gồm gốc và toàn bộ con, không đếm hai lần; cộng theo nhóm. Chỉ ghi số đếm, mã và câu cố định, không đưa tên/text/thuộc tính lạ vào cảnh báo.

| Mã | Nội dung |
|---|---|
| `TT78_SIGNATURE_IGNORED` | Toàn bộ DSCKS tại HDon, kể cả XMLDSig/XAdES; không đọc chứng thư/chữ ký |
| `TT78_EXTENSION_IGNORED` | TTKhac/TTin ở đường dẫn được duyệt |
| `TT78_UNKNOWN_IGNORED` | Các subtree khác chưa đọc, kể cả namespace lạ |
| `TT78_ATTRIBUTE_IGNORED` | Số thuộc tính chưa đọc; DLHDon/Id được nhận làm thuộc tính cấu trúc |
| `TT78_NUMBER_NONCANONICAL` | Số nguồn có số 0 thừa ở phần nguyên; giữ chuỗi chi tiết, tiền trường SDK dùng dạng chuẩn |
| `TT78_SIGNATURE_UNCHECKED` | Luôn có: chưa kiểm chữ ký số, không xác thực chữ ký số |

Lỗi DOCTYPE/entity/encoding lạ/XML hỏng và trần vẫn đi gate hiện có. Trần runtime: XML 16 MiB, 1.000 dòng/XML, JSON 32 MiB; ZIP 20 MiB, 1.000 entries, 16 MiB/member, tổng giải nén 128 MiB, ratio 1.000:1. Bảng kê nhận JSON tối đa 20 MiB theo năng lực hiện có. Vượt trần từ chối việc, không cắt ngầm. Không mạng, CSDL, ghi đĩa hoặc dependency runtime mới.

## Bộ DEMO và hồi quy

Tám XML tự dựng trong `tests/demo/hd-p78/`, gồm có/không mã CQT, nhiều thuế suất, chiết khấu, ngoại tệ/tỷ giá, thay thế/điều chỉnh, version 2.1.1. Tên công ty và dữ liệu đều DEMO; MST chỉ đúng dạng 10 chữ số, không xác nhận MST thực; DSCKS base64 giả. Bộ này có thể thiếu điều kiện pháp lý/semantic/schema của một hóa đơn phát hành, không dùng để phát hành.

Rà lại ngày 01/12/2026 (lượt sửa lúc 10:41): số 0 đầu ở tiền/số lượng là dữ kiện cố ý của bộ DEMO để kiểm bảo toàn chuỗi nguồn, không lấy từ mẫu hóa đơn công bố. Chỉ giữ `tt78-co-ma-DEMO.xml` làm ca biên với `SLuong=0002.000000`, `ThTien=001000000.000000` và các tổng có số 0 đầu; bảy mẫu khác dùng phần nguyên chuẩn không có số 0 thừa. Mã hóa đơn/MST/mã CQT vẫn giữ số 0 đầu vì là mã định danh. Bản sao trong gói và oracle literal đã cập nhật đồng bộ.

Chỉ khi in PDF, bỏ số 0 thừa ở phần nguyên trước khi chia nhóm ba, giữ một chữ số 0 nếu phần nguyên bằng 0, giữ dấu âm và mọi chữ số phần thập phân theo DL-Q24. Không dùng float/round. Ảnh `docs/anh-hd-p78/tt78-co-ma-DEMO-trang-1.png` hiển thị `2,000000` và `1.000.000,000000`. Hai PDF cũ tại `docs/anh-dl-4/` đã so trực tiếp với PDF sinh lại: nguyên byte, nên giữ nguyên PDF/PNG bằng chứng cũ; baseline 1.1.1 kiểm cả ba PDF DEMO cũ.

Oracle trường, tiền, dòng, quan hệ viết literal trong `tests/test_hd_p78.py`, không gọi parser để sinh đáp án. Mỗi mẫu đi XML → XLSX, XML → PDF, ZIP → XLSX và ZIP → ZIP PDF qua CoreGia. Có ZIP trộn DEMO cũ/TT78/XML hỏng, các mã thuế suất đặc biệt, trường trùng/namespace/mixed, khối lạ, DOCTYPE/entity/encoding, zero âm, số ngoài miền và trần dòng.

`hoi-quy-demo-cu.json` là SHA-256 chốt từ bản 1.1.1 trước sửa: giữ nguyên bytes serialization DTO và PDF của ba XML, DTO của ZIP và JSON báo cáo cũ. JSON báo cáo chỉ thay giá trị metadata phiên bản engine bằng placeholder VERSION để so sánh (vì yêu cầu tăng 1.2.0); mọi byte còn lại giữ nguyên. Không lấy baseline cũ làm oracle TT78. `nang-luc-cu.json` giữ toàn bộ khai báo năng lực để kiểm bằng nhau.

Không sửa `_chung/**` theo phạm vi HD-P78. Cập nhật danh mục engine do đổi manifest phải để lead chạy công cụ chung khi tích hợp; ghi rõ trong VIEC.md, không tự sinh/sửa danh mục trong worktree này.
